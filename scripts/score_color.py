#!/usr/bin/env python3
"""Calculate a measured color-craft score for an iOS design iteration."""

from __future__ import annotations

import argparse
import json
from pathlib import Path


KEYS = (
    "palette_intent",
    "area_discipline",
    "tone_chroma_ladder",
    "adjacency_semantics",
    "accessibility_adaptation",
)

GATES = {
    "generic_color_theming",
    "dominant_field_without_intent",
    "color_only_status",
    "copied_reference_palette",
    "inaccessible_pairing",
}


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("input", type=Path)
    parser.add_argument("--output", type=Path)
    args = parser.parse_args()

    payload = json.loads(args.input.read_text(encoding="utf-8"))
    scores = payload.get("scores", {})
    missing = [key for key in KEYS if key not in scores]
    unknown = [key for key in scores if key not in KEYS]
    if missing or unknown:
        raise SystemExit(f"color score keys invalid; missing={missing}, unknown={unknown}")

    numeric = {}
    for key in KEYS:
        value = float(scores[key])
        if not 0 <= value <= 2:
            raise SystemExit(f"{key} must be between 0 and 2")
        numeric[key] = value

    gates = payload.get("gates", [])
    unknown_gates = [gate for gate in gates if gate not in GATES]
    if unknown_gates:
        raise SystemExit(f"unknown color gates: {unknown_gates}")

    raw_total = round(sum(numeric.values()), 1)
    final_total = 0.0 if gates else raw_total
    result = {
        "style_id": payload.get("style_id"),
        "reference_basis": payload.get("reference_basis", []),
        "measured_palette": payload.get("measured_palette", "palette.json"),
        "scores": numeric,
        "raw_total": raw_total,
        "final_total": final_total,
        "gates": gates,
        "evidence": payload.get("evidence", {}),
    }
    output = args.output or args.input.with_name("color-score.json")
    output.write_text(json.dumps(result, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    print(f"{final_total:.1f}/10 -> {output}")


if __name__ == "__main__":
    main()
