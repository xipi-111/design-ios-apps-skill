#!/usr/bin/env python3
"""Validate the 20 measured color recipe profiles."""

from __future__ import annotations

import json
import re
from pathlib import Path


RECIPES = Path(__file__).resolve().parent.parent / "references" / "color-recipes.json"
CATALOG = Path(__file__).resolve().parent.parent / "references" / "style-catalog.json"
HEX = re.compile(r"^#[0-9A-F]{6}$")


def main() -> None:
    recipes = json.loads(RECIPES.read_text(encoding="utf-8"))
    catalog = json.loads(CATALOG.read_text(encoding="utf-8"))
    expected = [style["id"] for style in catalog["styles"]]
    profiles = recipes.get("profiles", [])
    ids = [profile.get("style_id") for profile in profiles]
    if ids != expected:
        raise SystemExit("color profile order/IDs must exactly match the style catalog")

    errors: list[str] = []
    for profile in profiles:
        style_id = profile["style_id"]
        roles = profile.get("roles", [])
        total = sum(float(role.get("area_pct", 0)) for role in roles)
        if abs(total - 100) > 0.001:
            errors.append(f"{style_id}: area_pct totals {total}, expected 100")
        if not 4 <= len(roles) <= 6:
            errors.append(f"{style_id}: expected 4–6 roles")
        if max(float(role["area_pct"]) for role in roles) > float(profile["max_single_field_pct"]):
            errors.append(f"{style_id}: a role exceeds max_single_field_pct")
        for role in roles:
            if not HEX.fullmatch(role.get("hex", "")):
                errors.append(f"{style_id}: invalid HEX {role.get('hex')}")
        if not profile.get("adjacency_rule") or not profile.get("reference_logic"):
            errors.append(f"{style_id}: missing adjacency_rule or reference_logic")

    if errors:
        raise SystemExit("\n".join(errors))
    print(f"valid: {len(profiles)} color profiles, all area budgets sum to 100%")


if __name__ == "__main__":
    main()
