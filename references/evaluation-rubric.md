# iOS design evaluation rubric

Score the rendered artifact, not the plan. Use 0–10 for each dimension, then apply the weight.

| Dimension | Weight | 9–10 evidence | 6–8 evidence | 0–5 evidence |
|---|---:|---|---|---|
| Product clarity | 15 | Purpose, primary loop, and next action are immediate | Mostly clear with minor ambiguity | Decorative or feature-led; task unclear |
| Hierarchy and scanability | 15 | Focal point, reading order, density, and grouping are effortless | Usable with local competition or rhythm issues | Flat, cluttered, or fragmented |
| iOS nativeness | 15 | Feels intentional on iOS and uses familiar platform behavior | Mostly plausible with a few custom or mixed patterns | Android/web conventions or impossible geometry |
| Visual coherence | 15 | One strong thesis; color roles, tokens, imagery, icons, and components agree | Attractive but some drift, timid color, or over-decoration | Generic, inconsistent, colorless by habit, or trend soup |
| Action and state affordance | 10 | Actions, selection, feedback, and state changes are obvious | Main action works; secondary states are thin | Ambiguous tap targets or missing state feedback |
| Typography and content realism | 10 | Legible, resilient, specific copy/data with excellent number handling | Mostly readable; a few generic or weak details | Gibberish, tiny type, implausible data, clipping |
| Accessibility | 10 | Contrast, hit areas, non-color cues, Dynamic Type intent, and reduced transparency are credible | No obvious blocker but incomplete evidence | Low contrast, tiny targets, color-only meaning |
| Polish and delight | 10 | Memorable details reinforce the job without slowing it | Professionally finished but familiar | Rough, noisy, ornamental, or unfinished |

## Calculation

For each dimension:

`weighted_points = score / 10 × weight`

Round the total to one decimal place. A score is incomplete without evidence and at least one improvement for every dimension below 8.

## Quality bands

- **90–100 — exceptional:** distinctive, usable, internally complete
- **85–89.9 — strong:** presentation-ready, with only bounded gaps
- **75–84.9 — promising:** solid direction that needs another focused pass
- **65–74.9 — concept:** visually or structurally useful, not yet reliable
- **below 65 — restart or reframe:** foundational issues dominate

## Hard gates

Cap the total at the stated value when any gate fails:

- illegible, clipped, or fake core copy: cap 74
- missing or ambiguous primary action: cap 74
- Android pattern in an iOS-specific brief: cap 69
- inaccessible core contrast or targets: cap 79
- inconsistent device frames or screen scale: cap 79
- a perspective-only presentation that prevents UI inspection: cap 79
- copied branding, signature composition, or third-party asset: cap 59

Record every triggered gate. Do not average it away.

## Supplementary color craft score

When the user asks for stronger color, cites visually expressive references, or validates the style library, report a separate measured 0–10 color score. Do not add it to the weighted total. Follow [color-grammar.md](color-grammar.md).

- 2 points — **palette intent:** exact roles form a recognizable product-specific model
- 2 points — **area discipline:** measured area is close to the contract and avoids accidental field dominance
- 2 points — **tone/chroma ladder:** neutrals, midtones, and signals create perceptual depth
- 2 points — **adjacency and semantics:** neighboring colors cooperate and each signal owns a stable state
- 2 points — **accessibility and adaptation:** contrast, non-color cues, increased contrast, and light/dark behavior are credible

Run `scripts/score_color.py color-score-input.json --output color-score.json`. A color score below 8/10 fails style-library validation even when the overall artifact score is high.

## Supplementary style fidelity score

When validating one of the style atlas systems, report a separate 0–10 score. Do not add it to the weighted total.

- 2 points — **mechanism:** the selected style’s signature move is visibly present
- 2 points — **differentiation:** the render cannot be mistaken for its nearest neighboring style
- 2 points — **product fit:** the style improves the primary loop rather than decorating it
- 2 points — **system depth:** at least four axes agree across composition, type, color, geometry, imagery, material, and motion
- 2 points — **platform integrity:** the style survives iOS conventions, accessibility, contrast, and reduced-motion needs

A palette-only variation scores at most 4/10. A render that borrows a recognizable studio composition or signature asset triggers the copied-source hard gate.

Store the style score as:

```json
{
  "style_id": "precision-product-grid",
  "scores": {
    "mechanism": 1.8,
    "differentiation": 1.7,
    "product_fit": 1.9,
    "system_depth": 1.8,
    "platform_integrity": 1.8
  },
  "total": 9.0,
  "nearest_neighbor": "calm-saas-instrument",
  "evidence": "Visible evidence from the rendered artifact."
}
```

## Comparison discipline

- Keep the brief, core copy, screen count, device, and rubric stable.
- Compare flat front-facing screens at the same scale.
- Change at most three major variables per round.
- Explain score movement using visible evidence.
- Preserve weaknesses in the report; do not inflate later rounds to create a pleasing progression.

## Structured input

Use this shape with `scripts/score_design.py`:

```json
{
  "round": "round-01",
  "scores": {
    "product_clarity": 7.5,
    "hierarchy_scanability": 7.0,
    "ios_nativeness": 7.5,
    "visual_coherence": 8.0,
    "action_state_affordance": 6.5,
    "typography_content_realism": 7.0,
    "accessibility": 6.5,
    "polish_delight": 7.5
  },
  "gates": [],
  "evidence": {
    "product_clarity": "The focus action is visible, but the dashboard competes with secondary metrics."
  }
}
```
