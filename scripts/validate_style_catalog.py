#!/usr/bin/env python3
"""Validate breadth and structure of the iOS style catalog."""

from __future__ import annotations

import argparse
import json
from collections import Counter
from pathlib import Path


DEFAULT_CATALOG = Path(__file__).resolve().parent.parent / "references" / "style-catalog.json"
REQUIRED = {
    "id",
    "name",
    "evidence_cluster",
    "categories",
    "emotions",
    "density",
    "media",
    "motion",
    "chroma",
    "signature",
    "prompt_seed",
}


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("catalog", type=Path, nargs="?", default=DEFAULT_CATALOG)
    args = parser.parse_args()

    payload = json.loads(args.catalog.read_text(encoding="utf-8"))
    styles = payload.get("styles", [])
    minimum = int(payload.get("minimum_style_count", 20))
    errors: list[str] = []

    if len(styles) < minimum:
        errors.append(f"expected at least {minimum} styles, found {len(styles)}")

    ids = [style.get("id") for style in styles]
    names = [style.get("name") for style in styles]
    signatures = [style.get("signature") for style in styles]
    clusters = [style.get("evidence_cluster") for style in styles]

    for label, values in (
        ("id", ids),
        ("name", names),
        ("signature", signatures),
        ("evidence_cluster", clusters),
    ):
        duplicates = [value for value, count in Counter(values).items() if value and count > 1]
        if duplicates:
            errors.append(f"duplicate {label}: {duplicates}")

    for index, style in enumerate(styles, 1):
        missing = sorted(REQUIRED.difference(style))
        if missing:
            errors.append(f"style {index} missing fields: {missing}")
            continue
        if len(style["categories"]) < 3:
            errors.append(f"{style['id']} needs at least 3 categories")
        if len(style["emotions"]) < 3:
            errors.append(f"{style['id']} needs at least 3 emotions")
        if not style["density"] or not style["media"]:
            errors.append(f"{style['id']} has empty routing dimensions")
        if len(style["signature"].split()) < 8:
            errors.append(f"{style['id']} signature is too vague")
        if len(style["prompt_seed"].split()) < 10:
            errors.append(f"{style['id']} prompt seed is too vague")

    chroma_modes = {style.get("chroma") for style in styles}
    motion_levels = {style.get("motion") for style in styles}
    media_modes = {mode for style in styles for mode in style.get("media", [])}
    if len(chroma_modes) < 5:
        errors.append(f"catalog lacks chroma breadth: {sorted(chroma_modes)}")
    if motion_levels != {"low", "medium", "high"}:
        errors.append(f"catalog lacks motion breadth: {sorted(motion_levels)}")
    if not {"none", "data", "photo", "illustration", "3d"}.issubset(media_modes):
        errors.append(f"catalog lacks media breadth: {sorted(media_modes)}")

    if errors:
        raise SystemExit("\n".join(errors))

    print(
        f"valid: {len(styles)} styles, {len(chroma_modes)} chroma modes, "
        f"{len(motion_levels)} motion levels, {len(media_modes)} media modes"
    )


if __name__ == "__main__":
    main()
