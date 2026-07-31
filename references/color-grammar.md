# Measured Color Grammar

Use this reference whenever a design is expected to compete with high-end portfolio work. Color is a compositional system, not a list of adjectives or a late theme pass.

## Research boundary

- Sample pixels from a shot image or an element crop, not from the full website chrome.
- Prefer the original or Open Graph image over a browser thumbnail.
- Record the source URL, access date, crop boundary, and whether the frame is static or animated.
- An animated first frame, blank transition frame, or large unrelated presentation field is not valid evidence.
- Never copy a studio palette as a brand identity. Extract relationships—area, lightness, chroma, temperature, adjacency—and synthesize a new product-specific recipe.

## Required measurement

For each useful reference, extract 6–8 perceptual clusters in OKLab/OKLCH and record:

1. representative HEX;
2. OKLCH lightness, chroma, and hue;
3. pixel area percentage;
4. combined color-family percentages;
5. maximum single-field percentage;
6. weighted chroma and lightness span;
7. which colors touch each other;
8. which product state each color communicates.

Run:

```bash
swift scripts/extract_palette.swift <image-directory> 8 <output-json>
```

## What the measured references showed

- High-end work starts with **area design**. A color occupying 4% behaves differently from the same color occupying 24%.
- Colored neutrals matter. Sage gray, blue gray, warm paper, plum black, and olive black bridge saturated fields better than generic `#FFFFFF` and `#F5F5F5`.
- Strong palettes commonly follow one of four structures:
  - a one-hue tonal ladder across wide lightness;
  - a complementary high-chroma pair stabilized by a dark anchor;
  - a balanced earthy family with warm/cool materials;
  - a pastel cool/warm split with almost no pure black.
- A high-chroma signal often occupies only 3–18%. It earns attention because the surrounding field is authored, not because the accent is fluorescent.
- Low-chroma design is valid when it uses material, media, or a deliberate tonal ladder. Low chroma plus a large empty white field is usually unfinished.

## Color contract

Before rendering, write:

- palette model;
- exact HEX roles;
- area budget summing to 100%;
- maximum single-field percentage;
- lightness ladder;
- chroma ladder;
- warm/cool bridge;
- adjacency rule;
- semantic ownership;
- dark-mode or increased-contrast behavior;
- grayscale redundancy.

Start from `color-recipes.json`, then adapt it to the actual product. Do not keep a recipe unchanged when content imagery, risk, locale, or accessibility requires a different system.

## Gates

Trigger `generic_color_theming` when any of these is true:

- color is described only as a list of names without exact roles and area budgets;
- a chromatic, pastel, character, brand, gamified, or 3D style gives one near-white field more than 55% of the image;
- the design is mostly white cards plus one saturated button;
- three or more accents have no written semantic ownership;
- a reference palette is copied without product-specific synthesis;
- the dominant and adjacent colors collapse into indistinguishable midtones;
- color is the sole cue for selected, warning, success, or destructive state.

Monochrome, motion-led, photo, and media styles may exceed the 55% field limit only when their style contract explicitly explains why, and the result still has an authored lightness or media hierarchy.

## Color scoring — 10 points

Score each dimension from 0–2:

1. **Palette intent** — exact roles form a recognizable product-specific model.
2. **Area discipline** — measured area is close to the contract and avoids accidental field dominance.
3. **Tone/chroma ladder** — neutrals, midtones, and signals create intentional perceptual depth.
4. **Adjacency and semantics** — neighboring colors cooperate and each signal owns a stable state.
5. **Accessibility and adaptation** — text contrast, grayscale redundancy, increased contrast, and dark/light behavior are credible.

Pass color validation at `>= 8.0 / 10` with no color gate.

Archive as `color-score.json`:

```json
{
  "style_id": "soft-fintech-confidence",
  "reference_basis": ["oripio-finance"],
  "measured_palette": "palette.json",
  "scores": {
    "palette_intent": 0,
    "area_discipline": 0,
    "tone_chroma_ladder": 0,
    "adjacency_semantics": 0,
    "accessibility_adaptation": 0
  },
  "total": 0,
  "gates": [],
  "evidence": ""
}
```

