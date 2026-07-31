# Design iOS Apps Skill

A research-led Codex skill for designing distinctive, product-clear iOS apps — with a
20-system style atlas, measured color craft, iteration archives, and evidence-based scoring.

[中文说明](README.zh-CN.md) · [Validation evidence](docs/validation.md)

![Playful 3D commerce example](docs/assets/playful-after.png)

## Why this exists

Many generated app concepts collapse into the same white-card interface with one accent color.
This skill makes visual direction testable:

- routes a product into one of 20 distinct style systems;
- requires a product loop, content contract, and state model before rendering;
- converts visual research into original mechanisms instead of copying compositions;
- defines color with exact values, area budgets, tonal ladders, and adjacency rules;
- extracts the rendered palette in OKLCH and scores the artifact rather than the prompt;
- archives every iteration, including failed rounds;
- validates product quality, style fidelity, and measured color craft independently.

## Included

- `SKILL.md` — the complete product-design workflow
- `references/style-atlas.md` — 20 primary visual systems
- `references/style-catalog.json` — machine-readable style routing data
- `references/color-recipes.json` — 20 measured color profiles
- `references/color-grammar.md` — area, ladder, adjacency, and accessibility rules
- `references/evaluation-rubric.md` — product, style, and color scoring gates
- `scripts/style_router.py` — style recommendations from product constraints
- `scripts/extract_palette.swift` — post-render OKLCH palette and area extraction
- `scripts/new_iteration.py` — immutable iteration scaffolding
- scoring and archive-audit scripts

## Install

Clone the repository as a Codex skill:

```bash
git clone https://github.com/xipi-111/design-ios-apps-skill.git \
  ~/.codex/skills/design-ios-apps
```

Then invoke it in Codex:

```text
Use $design-ios-apps to design a Chinese personal finance iPhone app.
Choose a fitting style, archive every round, and score the result.
```

If your Codex home is somewhere else, place the repository under its `skills/design-ios-apps`
directory.

## Quick checks

```bash
python3 scripts/validate_style_catalog.py
python3 scripts/validate_color_recipes.py
python3 scripts/style_router.py --help
```

On macOS, extract a rendered archive palette with:

```bash
swift scripts/extract_palette.swift /path/to/archive 8 palette.json
```

The palette extractor uses CoreGraphics and reports cluster HEX values, OKLCH values, area
percentages, weighted chroma, dominant-field share, and lightness span.

## Validation thresholds

A style is considered validated only when an archived render:

- scores at least 85/100 for product design;
- scores at least 8/10 for style fidelity;
- scores at least 8/10 for measured color craft;
- triggers no hard gate;
- includes the brief, contracts, prompt, render, extracted palette, scores, evaluation, delta,
  manifest, and skill snapshot.

The current 20-style library passes all three gates. The public
[validation summary](docs/validation.md) includes failed intermediate rounds so improvements
remain auditable.

## Research and originality

The skill studies transferable principles from current iOS work, Apple guidance, and public
design references. It does not include third-party shot images, prompts that imitate a named
designer, or copied compositions. Reference creators remain credited in
`references/source-index.md` and `references/studio-evidence.md`.

The example images in `docs/assets` were generated during this skill's validation process.

## Requirements

- Codex with local skill support
- Python 3.9+
- macOS and Swift for the bundled CoreGraphics palette extractor
- a rendering surface such as ImageGen, Figma, or SwiftUI for design generation

## License

[MIT](LICENSE)
