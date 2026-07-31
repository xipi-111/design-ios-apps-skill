#!/usr/bin/env python3
"""Rank the iOS style atlas against a compact product brief."""

from __future__ import annotations

import argparse
import json
from pathlib import Path


DEFAULT_CATALOG = Path(__file__).resolve().parent.parent / "references" / "style-catalog.json"


def normalize(values: list[str] | None) -> set[str]:
    result: set[str] = set()
    for value in values or []:
        result.update(part.strip().lower() for part in value.split(",") if part.strip())
    return result


def score_style(style: dict, args: argparse.Namespace) -> tuple[float, list[str]]:
    score = 0.0
    reasons: list[str] = []
    category = args.category.lower() if args.category else None
    emotions = normalize(args.emotion)
    media = normalize(args.media)

    if category and category in style["categories"]:
        score += 5.0
        reasons.append(f"category:{category}")
    elif category:
        score -= 1.0

    emotion_hits = emotions.intersection(style["emotions"])
    if emotion_hits:
        score += 2.0 * len(emotion_hits)
        reasons.append("emotion:" + ",".join(sorted(emotion_hits)))

    if args.density:
        if args.density.lower() in style["density"]:
            score += 1.5
            reasons.append(f"density:{args.density.lower()}")
        else:
            score -= 0.5

    media_hits = media.intersection(style["media"])
    if media_hits:
        score += 2.0 * len(media_hits)
        reasons.append("media:" + ",".join(sorted(media_hits)))
    elif media:
        score -= 0.5

    if args.motion:
        requested = args.motion.lower()
        actual = style["motion"]
        if requested == actual:
            score += 1.0
            reasons.append(f"motion:{actual}")
        elif {requested, actual} == {"low", "high"}:
            score -= 1.0

    if args.chroma:
        requested = args.chroma.lower()
        actual = style["chroma"]
        if requested == actual or requested in actual:
            score += 1.0
            reasons.append(f"chroma:{actual}")
        else:
            score -= 0.25

    return score, reasons


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--catalog", type=Path, default=DEFAULT_CATALOG)
    parser.add_argument("--category")
    parser.add_argument("--emotion", action="append")
    parser.add_argument("--density", choices=["sparse", "balanced", "dense"])
    parser.add_argument("--media", action="append")
    parser.add_argument("--motion", choices=["low", "medium", "high"])
    parser.add_argument(
        "--chroma",
        choices=[
            "restrained",
            "expressive",
            "expressive-soft",
            "immersive",
            "content-derived",
            "brand-derived",
            "restrained-warm",
        ],
    )
    parser.add_argument("--top", type=int, default=3)
    parser.add_argument("--json", action="store_true")
    parser.add_argument("--list", action="store_true")
    args = parser.parse_args()

    payload = json.loads(args.catalog.read_text(encoding="utf-8"))
    styles = payload["styles"]

    if args.list:
        for style in styles:
            print(f"{style['id']}\t{style['name']}")
        return

    ranked = []
    for style in styles:
        score, reasons = score_style(style, args)
        ranked.append(
            {
                "id": style["id"],
                "name": style["name"],
                "score": round(score, 2),
                "reasons": reasons,
                "signature": style["signature"],
                "prompt_seed": style["prompt_seed"],
                "evidence_cluster": style["evidence_cluster"],
            }
        )
    ranked.sort(key=lambda item: (-item["score"], item["name"]))
    result = ranked[: max(1, args.top)]

    if args.json:
        print(json.dumps(result, indent=2, ensure_ascii=False))
        return

    for index, item in enumerate(result, 1):
        reasons = ", ".join(item["reasons"]) or "no direct match"
        print(f"{index}. {item['name']} [{item['score']:.2f}] — {reasons}")
        print(f"   Signature: {item['signature']}")
        print(f"   Seed: {item['prompt_seed']}")


if __name__ == "__main__":
    main()
