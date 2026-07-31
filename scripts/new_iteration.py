#!/usr/bin/env python3
"""Create an immutable iOS design iteration folder and snapshot the active skill."""

from __future__ import annotations

import argparse
import json
import shutil
from datetime import datetime, timezone
from pathlib import Path


PLACEHOLDERS = {
    "brief.md": "# Validation brief\n\n",
    "style-contract.md": "# Style contract\n\n",
    "color-contract.md": "# Color contract\n\n",
    "source-notes.md": "# Source notes\n\n",
    "prompt.md": "# Render prompt\n\n",
    "evaluation.md": "# Evaluation\n\n",
    "delta.md": "# Iteration delta\n\n",
}


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("archive_root", type=Path)
    parser.add_argument("round_name")
    parser.add_argument("--skill-dir", required=True, type=Path)
    parser.add_argument("--concept", required=True)
    parser.add_argument("--style-id")
    args = parser.parse_args()

    target = args.archive_root / args.round_name
    if target.exists():
        raise SystemExit(f"refusing to overwrite existing iteration: {target}")
    target.mkdir(parents=True)

    for filename, text in PLACEHOLDERS.items():
        (target / filename).write_text(text, encoding="utf-8")

    snapshot = target / "skill-snapshot"
    snapshot.mkdir()
    shutil.copy2(args.skill_dir / "SKILL.md", snapshot / "SKILL.md")
    for subdir in ("references", "scripts", "agents"):
        source = args.skill_dir / subdir
        if source.exists():
            shutil.copytree(source, snapshot / subdir)

    manifest = {
        "round": args.round_name,
        "concept": args.concept,
        "created_at": datetime.now(timezone.utc).isoformat(),
        "skill_dir": str(args.skill_dir.resolve()),
        "style_id": args.style_id,
        "expected_artifacts": [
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
            "color-score-input.json",
            "color-score.json",
            "evaluation.md",
            "delta.md",
            "skill-snapshot/",
        ],
    }
    (target / "manifest.json").write_text(
        json.dumps(manifest, indent=2, ensure_ascii=False) + "\n",
        encoding="utf-8",
    )
    print(target.resolve())


if __name__ == "__main__":
    main()
