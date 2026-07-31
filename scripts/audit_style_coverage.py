#!/usr/bin/env python3
"""Audit whether every atlas style has a passing archived validation render."""

from __future__ import annotations

import argparse
import json
from pathlib import Path


DEFAULT_CATALOG = Path(__file__).resolve().parent.parent / "references" / "style-catalog.json"
REQUIRED_FILES = {
    "brief.md",
    "style-contract.md",
    "color-contract.md",
    "source-notes.md",
    "prompt.md",
    "design.png",
    "palette.json",
    "score-input.json",
    "score.json",
    "style-score.json",
    "color-score.json",
    "evaluation.md",
    "delta.md",
    "manifest.json",
}


def read_json(path: Path) -> dict:
    return json.loads(path.read_text(encoding="utf-8"))


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("archive_root", type=Path)
    parser.add_argument("--catalog", type=Path, default=DEFAULT_CATALOG)
    parser.add_argument("--overall-threshold", type=float, default=85.0)
    parser.add_argument("--style-threshold", type=float, default=8.0)
    parser.add_argument("--color-threshold", type=float, default=8.0)
    parser.add_argument("--json", action="store_true")
    args = parser.parse_args()

    catalog = read_json(args.catalog)
    expected = {style["id"]: style["name"] for style in catalog["styles"]}
    attempts: dict[str, list[dict]] = {style_id: [] for style_id in expected}

    if args.archive_root.exists():
        for manifest_path in args.archive_root.rglob("manifest.json"):
            try:
                manifest = read_json(manifest_path)
            except (OSError, json.JSONDecodeError):
                continue
            style_id = manifest.get("style_id")
            if style_id not in attempts:
                continue
            folder = manifest_path.parent
            missing = sorted(name for name in REQUIRED_FILES if not (folder / name).exists())
            overall = None
            gates: list[str] = []
            style_total = None
            color_total = None
            color_gates: list[str] = []
            if not missing:
                score = read_json(folder / "score.json")
                style_score = read_json(folder / "style-score.json")
                color_score = read_json(folder / "color-score.json")
                overall = float(score.get("final_total", 0))
                gates = score.get("gates", [])
                style_total = float(style_score.get("total", 0))
                color_total = float(color_score.get("final_total", color_score.get("total", 0)))
                color_gates = color_score.get("gates", [])
            passed = (
                not missing
                and overall is not None
                and overall >= args.overall_threshold
                and style_total is not None
                and style_total >= args.style_threshold
                and color_total is not None
                and color_total >= args.color_threshold
                and not gates
                and not color_gates
            )
            attempts[style_id].append(
                {
                    "folder": str(folder.resolve()),
                    "round": manifest.get("round"),
                    "overall": overall,
                    "style_score": style_total,
                    "color_score": color_total,
                    "gates": gates,
                    "color_gates": color_gates,
                    "missing": missing,
                    "passed": passed,
                }
            )

    rows = []
    for style_id, name in expected.items():
        style_attempts = attempts[style_id]
        passing = [attempt for attempt in style_attempts if attempt["passed"]]
        best = max(
            style_attempts,
            key=lambda attempt: (
                attempt["passed"],
                attempt["style_score"] or 0,
                attempt["color_score"] or 0,
                attempt["overall"] or 0,
            ),
            default=None,
        )
        rows.append(
            {
                "style_id": style_id,
                "name": name,
                "validated": bool(passing),
                "attempt_count": len(style_attempts),
                "best_attempt": best,
            }
        )

    validated = sum(row["validated"] for row in rows)
    result = {
        "validated": validated,
        "required": len(expected),
        "complete": validated == len(expected),
        "styles": rows,
    }

    if args.json:
        print(json.dumps(result, indent=2, ensure_ascii=False))
    else:
        print(f"validated {validated}/{len(expected)} styles")
        for row in rows:
            mark = "PASS" if row["validated"] else "MISS"
            best = row["best_attempt"]
            detail = ""
            if best:
                detail = (
                    f" overall={best['overall']} style={best['style_score']} "
                    f"color={best['color_score']} "
                    f"round={best['round']}"
                )
            print(f"{mark}\t{row['style_id']}\t{row['name']}{detail}")

    if not result["complete"]:
        raise SystemExit(1)


if __name__ == "__main__":
    main()
