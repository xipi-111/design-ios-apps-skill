# Render prompt recipes

Keep the product brief and copy in separate files. Treat these recipes as constraint blocks, not complete prompts.

## ImageGen concept board

Use a prompt with this order:

1. deliverable and device
2. product and users
3. exact screens, left to right
4. visual thesis and token cues
5. hierarchy and component behavior
6. exact essential copy and data
7. iOS constraints and accessibility
8. presentation constraints
9. exclusions

Example constraint block:

> Create one high-resolution product design board with four flat, front-facing iPhone screens at identical scale. Show the full screens with no perspective distortion and enough margin to inspect every edge. Use native iOS status bars, safe areas, SF-style typography, consistent SF Symbols, 44 pt tap targets, and a deliberate semantic palette matched to the brief. Keep every essential label real and legible. The background is a quiet presentation surface; the UI, not decoration, dominates.

Before the constraint block, include a compact content contract:

- exact metric name and unit
- exact total and component values
- arithmetic check
- chart time range and axis meaning
- labels that must render verbatim

Include a container budget per screen. Prefer at most three bounded content surfaces and build the remaining hierarchy with spacing, alignment, typography, and background shifts.

Include a color contract:

- chroma mode: restrained, expressive, or immersive
- exact palette tokens and contrast-safe foreground pairings
- area budget for base, anchor, active, supporting, and danger colors
- one screen-level purpose for every chromatic field
- stable category/data legend and non-color backup cues
- transitions in color emphasis across the product loop

Do not prompt vaguely for “more color.” Specify where color occupies meaningful area and what it communicates.

Include a style contract from `style-atlas.md`:

- selected style ID and product-fit reason
- signature move that must be visible
- at least four concrete axes: composition, type, color, geometry, imagery, material, motion
- nearest neighboring style and the visible feature that distinguishes this render
- platform/accessibility constraints that the style must not override

Never include a studio or living designer name in a render prompt. Use research to extract mechanisms, then describe the original product-specific system directly.

For accessibility-critical boards, require essential labels to remain readable at the full-board scale, regular text to target 4.5:1 contrast, large or bold text to target 3:1, and instructions/navigation never to use low-opacity accent text.

Add a navigation and state contract:

- classify each screen as destination, transient task state, or overlay
- list persistent tab destinations separately
- ensure transient states do not appear as tabs
- define the current state of each major control
- require timers, progress, button labels, and selected values to agree
- require selected controls to use a non-color cue

Exclusions:

> No Android navigation, no device perspective, no hands, no cropped screens, no illegible microtext, no lorem ipsum, no fake logos, no glass on content cards, no excessive glow, no unrelated gradients, no repeated hero treatment on every screen.

When exact typography matters more than mood, render a deterministic Figma/SVG/HTML layout instead of relying on generated text.

## Figma execution brief

Define:

- target device frame and appearance
- pages: `00 Brief`, `01 Foundations`, `02 Components`, `03 Screens`, `04 Prototype`, `05 QA`
- local variables for semantic color, spacing, radius, and type roles
- component variants for stateful controls
- Auto Layout and constraints
- screen names and prototype connections
- accessibility annotations and content-resilience examples

Require flat screen review frames separate from any portfolio presentation.

## SwiftUI implementation brief

Require:

- semantic system colors and Dynamic Type
- safe-area-aware structure
- native navigation and presentation patterns
- accessibility labels, values, hints, and sort priorities
- reduced motion/transparency behavior
- previews for light, dark, extra-extra-large text, and narrow devices
- realistic loading, empty, error, and success states

## Critique prompt

> Inspect the actual artifact at full size. Use the fixed eight-dimension rubric. Quote visible evidence by screen and region. Trigger hard gates explicitly. Score without reference to the previous score, then compare results only after the new total is calculated. Recommend at most three high-leverage changes for the next round.

## Iteration prompt

State:

- unchanged brief
- previous top strengths to preserve
- three issues to fix
- exact reusable instruction changed in the skill
- expected visual evidence
- unchanged screen order, copy, device, and evaluation rubric

Avoid vague requests such as “make it more premium.” Translate them into observable changes: fewer competing surfaces, stronger type contrast, better control reachability, more realistic states, or tighter token consistency.
