#!/usr/bin/env swift

import Foundation
import CoreGraphics
import ImageIO

struct WeightedPoint {
    let r: Double
    let g: Double
    let b: Double
    let l: Double
    let a: Double
    let bb: Double
    let weight: Int
}

struct Centroid {
    var l: Double
    var a: Double
    var bb: Double
}

func linearize(_ value: Double) -> Double {
    value <= 0.04045 ? value / 12.92 : pow((value + 0.055) / 1.055, 2.4)
}

func rgbToOKLab(r: Double, g: Double, b: Double) -> (Double, Double, Double) {
    let lr = linearize(r)
    let lg = linearize(g)
    let lb = linearize(b)

    let l = 0.4122214708 * lr + 0.5363325363 * lg + 0.0514459929 * lb
    let m = 0.2119034982 * lr + 0.6806995451 * lg + 0.1073969566 * lb
    let s = 0.0883024619 * lr + 0.2817188376 * lg + 0.6299787005 * lb

    let lRoot = cbrt(l)
    let mRoot = cbrt(m)
    let sRoot = cbrt(s)

    return (
        0.2104542553 * lRoot + 0.7936177850 * mRoot - 0.0040720468 * sRoot,
        1.9779984951 * lRoot - 2.4285922050 * mRoot + 0.4505937099 * sRoot,
        0.0259040371 * lRoot + 0.7827717662 * mRoot - 0.8086757660 * sRoot
    )
}

func distance(_ point: WeightedPoint, _ centroid: Centroid) -> Double {
    let dl = point.l - centroid.l
    let da = point.a - centroid.a
    let db = point.bb - centroid.bb
    return dl * dl + da * da + db * db
}

func loadBuckets(path: String, maxDimension: Int = 220) throws -> [WeightedPoint] {
    let url = URL(fileURLWithPath: path) as CFURL
    guard let source = CGImageSourceCreateWithURL(url, nil) else {
        throw NSError(domain: "Palette", code: 1, userInfo: [NSLocalizedDescriptionKey: "Cannot open \(path)"])
    }

    let options: [CFString: Any] = [
        kCGImageSourceCreateThumbnailFromImageAlways: true,
        kCGImageSourceCreateThumbnailWithTransform: true,
        kCGImageSourceThumbnailMaxPixelSize: maxDimension
    ]
    guard let image = CGImageSourceCreateThumbnailAtIndex(source, 0, options as CFDictionary) else {
        throw NSError(domain: "Palette", code: 2, userInfo: [NSLocalizedDescriptionKey: "Cannot decode \(path)"])
    }

    let width = image.width
    let height = image.height
    let bytesPerPixel = 4
    let bytesPerRow = width * bytesPerPixel
    var pixels = [UInt8](repeating: 0, count: height * bytesPerRow)
    let colorSpace = CGColorSpace(name: CGColorSpace.sRGB)!
    guard let context = CGContext(
        data: &pixels,
        width: width,
        height: height,
        bitsPerComponent: 8,
        bytesPerRow: bytesPerRow,
        space: colorSpace,
        bitmapInfo: CGImageAlphaInfo.premultipliedLast.rawValue
    ) else {
        throw NSError(domain: "Palette", code: 3, userInfo: [NSLocalizedDescriptionKey: "Cannot create bitmap context"])
    }

    context.setFillColor(CGColor(red: 1, green: 1, blue: 1, alpha: 1))
    context.fill(CGRect(x: 0, y: 0, width: width, height: height))
    context.draw(image, in: CGRect(x: 0, y: 0, width: width, height: height))

    var histogram: [Int: (r: Double, g: Double, b: Double, count: Int)] = [:]
    for y in 0..<height {
        for x in 0..<width {
            let offset = y * bytesPerRow + x * bytesPerPixel
            let r8 = Int(pixels[offset])
            let g8 = Int(pixels[offset + 1])
            let b8 = Int(pixels[offset + 2])
            let key = (r8 >> 3) << 10 | (g8 >> 3) << 5 | (b8 >> 3)
            var bucket = histogram[key] ?? (0, 0, 0, 0)
            bucket.r += Double(r8) / 255
            bucket.g += Double(g8) / 255
            bucket.b += Double(b8) / 255
            bucket.count += 1
            histogram[key] = bucket
        }
    }

    return histogram.values.map { bucket in
        let count = Double(bucket.count)
        let r = bucket.r / count
        let g = bucket.g / count
        let b = bucket.b / count
        let lab = rgbToOKLab(r: r, g: g, b: b)
        return WeightedPoint(r: r, g: g, b: b, l: lab.0, a: lab.1, bb: lab.2, weight: bucket.count)
    }
}

func cluster(_ points: [WeightedPoint], count requestedCount: Int) -> [(Centroid, Double, Double, Double, Int)] {
    let count = min(requestedCount, points.count)
    guard count > 0 else { return [] }

    let first = points.max { $0.weight < $1.weight }!
    var centroids = [Centroid(l: first.l, a: first.a, bb: first.bb)]

    while centroids.count < count {
        let candidate = points.max { lhs, rhs in
            let leftDistance = centroids.map { distance(lhs, $0) }.min() ?? 0
            let rightDistance = centroids.map { distance(rhs, $0) }.min() ?? 0
            return leftDistance * Double(lhs.weight) < rightDistance * Double(rhs.weight)
        }!
        centroids.append(Centroid(l: candidate.l, a: candidate.a, bb: candidate.bb))
    }

    var assignments = [Int](repeating: 0, count: points.count)
    for _ in 0..<24 {
        for (index, point) in points.enumerated() {
            var best = 0
            var bestDistance = Double.greatestFiniteMagnitude
            for (centroidIndex, centroid) in centroids.enumerated() {
                let candidateDistance = distance(point, centroid)
                if candidateDistance < bestDistance {
                    bestDistance = candidateDistance
                    best = centroidIndex
                }
            }
            assignments[index] = best
        }

        var totals = Array(repeating: (l: 0.0, a: 0.0, b: 0.0, weight: 0), count: count)
        for (index, point) in points.enumerated() {
            let clusterIndex = assignments[index]
            let weight = Double(point.weight)
            totals[clusterIndex].l += point.l * weight
            totals[clusterIndex].a += point.a * weight
            totals[clusterIndex].b += point.bb * weight
            totals[clusterIndex].weight += point.weight
        }
        for index in 0..<count where totals[index].weight > 0 {
            let weight = Double(totals[index].weight)
            centroids[index] = Centroid(
                l: totals[index].l / weight,
                a: totals[index].a / weight,
                bb: totals[index].b / weight
            )
        }
    }

    var results = Array(repeating: (centroid: Centroid(l: 0, a: 0, bb: 0), r: 0.0, g: 0.0, b: 0.0, weight: 0), count: count)
    for index in 0..<count {
        results[index].centroid = centroids[index]
    }
    for (index, point) in points.enumerated() {
        let clusterIndex = assignments[index]
        let weight = Double(point.weight)
        results[clusterIndex].r += point.r * weight
        results[clusterIndex].g += point.g * weight
        results[clusterIndex].b += point.b * weight
        results[clusterIndex].weight += point.weight
    }
    for index in 0..<count where results[index].weight > 0 {
        let weight = Double(results[index].weight)
        results[index].r /= weight
        results[index].g /= weight
        results[index].b /= weight
    }
    return results
        .map { ($0.centroid, $0.r, $0.g, $0.b, $0.weight) }
        .sorted { $0.4 > $1.4 }
}

func hex(r: Double, g: Double, b: Double) -> String {
    let ri = min(255, max(0, Int(round(r * 255))))
    let gi = min(255, max(0, Int(round(g * 255))))
    let bi = min(255, max(0, Int(round(b * 255))))
    return String(format: "#%02X%02X%02X", ri, gi, bi)
}

func rounded(_ value: Double, digits: Int = 3) -> Double {
    let scale = pow(10.0, Double(digits))
    return (value * scale).rounded() / scale
}

let arguments = CommandLine.arguments
guard arguments.count >= 2 else {
    fputs("usage: extract_palette.swift <image-directory> [cluster-count] [output-json]\n", stderr)
    exit(2)
}

let directory = arguments[1]
let clusterCount = arguments.count >= 3 ? Int(arguments[2]) ?? 8 : 8
let fileManager = FileManager.default
let supported = Set(["png", "jpg", "jpeg", "webp"])
let enumerator = fileManager.enumerator(atPath: directory)
var files: [String] = []
while let relativePath = enumerator?.nextObject() as? String {
    if supported.contains(URL(fileURLWithPath: relativePath).pathExtension.lowercased()) {
        files.append(relativePath)
    }
}
files.sort()

var reports: [[String: Any]] = []
for file in files {
    let path = URL(fileURLWithPath: directory).appendingPathComponent(file).path
    let points = try loadBuckets(path: path)
    let clusters = cluster(points, count: clusterCount)
    let totalWeight = Double(clusters.reduce(0) { $0 + $1.4 })
    var weightedChroma = 0.0
    var lightnessValues: [Double] = []
    var palette: [[String: Any]] = []

    for item in clusters where item.4 > 0 {
        let centroid = item.0
        let chroma = sqrt(centroid.a * centroid.a + centroid.bb * centroid.bb)
        var hue = atan2(centroid.bb, centroid.a) * 180 / Double.pi
        if hue < 0 { hue += 360 }
        let area = Double(item.4) / totalWeight
        weightedChroma += chroma * area
        lightnessValues.append(centroid.l)
        palette.append([
            "hex": hex(r: item.1, g: item.2, b: item.3),
            "area_pct": rounded(area * 100, digits: 1),
            "oklch": [
                "l": rounded(centroid.l),
                "c": rounded(chroma),
                "h": rounded(hue, digits: 1)
            ]
        ])
    }

    let fileURL = URL(fileURLWithPath: file)
    let reportID: String
    if fileURL.lastPathComponent == "design.png" {
        reportID = fileURL.deletingLastPathComponent().deletingLastPathComponent().lastPathComponent
    } else {
        reportID = fileURL.deletingPathExtension().lastPathComponent
    }
    reports.append([
        "id": reportID,
        "file": file,
        "palette": palette,
        "metrics": [
            "weighted_chroma": rounded(weightedChroma),
            "lightness_span": rounded((lightnessValues.max() ?? 0) - (lightnessValues.min() ?? 0)),
            "dominant_area_pct": palette.first?["area_pct"] ?? 0
        ]
    ])
}

let output = try JSONSerialization.data(withJSONObject: reports, options: [.prettyPrinted, .sortedKeys])
if arguments.count >= 4 {
    var saved = output
    saved.append(Data("\n".utf8))
    try saved.write(to: URL(fileURLWithPath: arguments[3]), options: .atomic)
    print(arguments[3])
} else {
    FileHandle.standardOutput.write(output)
    FileHandle.standardOutput.write(Data("\n".utf8))
}
