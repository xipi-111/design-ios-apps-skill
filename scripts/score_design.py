#!/usr/bin/env python3
"""Calculate a comparable weighted score for an iOS design iteration."""

from __future__ import annotations

import argparse
import json
from pathlib import Path


WEIGHTS = {
    "product_clarity": 15,
    "hierarchy_scanability": 15,
    "ios_nativeness": 15,
    "visual_coherence": 15,
    "action_state_affordance": 10,
    "typography_content_realism": 10,
    "accessibility": 10,
    "polish_delight": 10,
}

GATE_CAPS = {
    "illegible_core_copy": 74,
    "missing_primary_action": 74,
    "android_pattern": 69,
    "inaccessible_core_ui": 79,
    "inconsistent_device_geometry": 79,
    "perspective_only": 79,
    "copied_source": 59,
    "generic_color_theming": 79,
    "copied_reference_palette": 59,
}


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("input", type=Path)
    parser.add_argument("--output", type=Path)
    args = parser.parse_args()

    payload = json.loads(args.input.read_text(encoding="utf-8"))
    scores = payload.get("scores", {})
    missing = [key for key in WEIGHTS if key not in scores]
    unknown = [key for key in scores if key not in WEIGHTS]
    if missing or unknown:
        raise SystemExit(f"score keys invalid; missing={missing}, unknown={unknown}")

    weighted = {}
    for key, weight in WEIGHTS.items():
        value = float(scores[key])
        if not 0 <= value <= 10:
            raise SystemExit(f"{key} must be between 0 and 10")
        weighted[key] = round(value / 10 * weight, 2)

    raw_total = round(sum(weighted.values()), 1)
    gates = payload.get("gates", [])
    unknown_gates = [gate for gate in gates if gate not in GATE_CAPS]
    if unknown_gates:
        raise SystemExit(f"unknown gates: {unknown_gates}")
    cap = min((GATE_CAPS[gate] for gate in gates), default=100)
    final_total = min(raw_total, cap)

    result = {
        "round": payload.get("round"),
        "raw_total": raw_total,
        "gate_cap": cap,
        "final_total": final_total,
        "weighted_points": weighted,
        "scores": scores,
        "gates": gates,
        "evidence": payload.get("evidence", {}),
    }
    output = args.output or args.input.with_name("score.json")
    output.write_text(json.dumps(result, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    print(f"{final_total:.1f}/100 -> {output}")


if __name__ == "__main__":
    main()
