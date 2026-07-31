---
name: design-ios-apps
description: Research-led end-to-end iOS app product design and critique. Use when Codex needs to design or redesign an iPhone app, screen, flow, UI kit, visual direction, high-fidelity mockup, design-system concept, App Store-ready experience, or when it needs to score and iteratively improve an iOS design. Produces a product brief, screen architecture, distinctive visual system, render-ready prompts or editable design instructions, iOS HIG and accessibility QA, and a complete archive of each iteration.
---

# Design iOS Apps

Create iOS experiences that are product-clear, visually distinctive, platform-native, and testable. Treat inspiration as evidence to synthesize, never as a composition to copy.

## Load the right references

- Read [style-atlas.md](references/style-atlas.md) before choosing a visual direction; select one of its 20 primary systems.
- Read [design-language.md](references/design-language.md) for cross-style iOS foundations.
- Read [color-systems.md](references/color-systems.md) before defining a palette or asking a render tool to “add color.”
- Read [color-grammar.md](references/color-grammar.md) and [color-recipes.json](references/color-recipes.json) when the user asks for expressive color, cites Dribbble-level work, or when validating the style library.
- Read [evaluation-rubric.md](references/evaluation-rubric.md) before the first render and every scoring pass.
- Read [screen-patterns.md](references/screen-patterns.md) for the relevant product category.
- Read [prompt-recipes.md](references/prompt-recipes.md) before using ImageGen, Figma, SVG, HTML, or code to render screens.
- Read [source-index.md](references/source-index.md) only when researching precedent, refreshing references, or explaining provenance.
- Read [studio-evidence.md](references/studio-evidence.md) only when studying studio practices, refreshing a style mechanism, or explaining why a style exists.

## Follow this workflow

### 1. Frame the product

Write a compact design brief containing:

- user and context
- job to be done
- primary loop and one primary action
- emotional promise in three adjectives
- 3–6 screens that prove the loop
- content/data requirements
- platform, appearance, locale, and accessibility constraints
- requested output format and archive location

If information is missing, make conservative assumptions and label them. Do not begin with colors or visual trends.

### 2. Research without copying

When current aesthetics or inspiration matter, browse current sources. For a substantial app concept, study at least 12 references across at least three relevant categories; include Apple HIG plus direct Dribbble shot URLs when Dribbble is requested.

Record for each useful reference:

- URL, creator, category, and access date
- one transferable principle
- one risk or limitation
- the specific decision it informs

When color quality matters, do not stop at verbal observations. Obtain the original shot or a clean element crop and run `scripts/extract_palette.swift`. Record perceptual clusters, OKLCH, area percentages, family totals, maximum single-field share, lightness span, chroma strategy, and adjacency. Reject blank animation frames and website chrome as color evidence.

Extract patterns across multiple works. Never copy a single shot’s composition, branding, text, illustrations, or signature asset. Do not bundle third-party images into the skill or deliverable.

### 3. Build the product skeleton

Define the primary loop before high fidelity:

1. entry or context
2. decision or main action
3. feedback or progress
4. recovery, history, or next step

For every screen, specify the user question, focal element, primary action, and the next state. Include at least one non-ideal state when relevant: empty, loading, error, permission, offline, destructive confirmation, or success.

Create a content contract before rendering. For every metric, define its label, unit, time range, arithmetic relationship, and example value. Verify totals against chart legends and supporting copy. For generated imagery, keep essential copy short enough to render reliably without changing its meaning.

Classify each screen as a persistent destination, a transient task state, or an overlay. Put only durable peer destinations in a tab bar. Present focus sessions, checkout steps, confirmations, and post-action reflections within a navigation path or modal flow; never turn progress stages into peer tabs.

Write a state-transition table for every important control. Ensure labels, values, progress, and available actions agree in each state. For example, a running timer with Pause must show elapsed progress or a reduced remaining value, while a ready timer shows Start.

### 4. Route to one style system

Select one primary style ID from [style-atlas.md](references/style-atlas.md). When the direction is not obvious, run `scripts/style_router.py` with the product category, emotional promise, density, media, motion, and chroma requirements; compare its top three recommendations and choose by product fit.

Do not prompt for a named studio’s style. Studio names are research provenance, not rendering instructions. Translate the selected style into an original product-specific system.

Write a one-sentence visual thesis and a style contract covering:

- selected style ID and why its mechanism improves the primary loop
- composition and density
- typography behavior
- color mode and roles
- geometry and container budget
- imagery or data medium
- material and depth
- signature motion or state behavior
- accessibility and reduced-motion fallback

Make the style visible on at least four of those axes. Palette-only variation does not count as a distinct style. Combine at most one compatible secondary motif from the atlas. Avoid “trend soup.”

Create a small system before rendering:

- a deliberate restrained or expressive color mode from [color-systems.md](references/color-systems.md)
- semantic color roles with light/dark and increased-contrast intent
- type roles, not isolated font sizes
- 4-point spacing scale
- 2–3 radii
- one shadow/material strategy
- SF Symbols or a consistent icon family
- component states for primary controls

Set a container budget for each screen. Default to no more than three visually bounded content surfaces; require a product reason for each additional surface. Use alignment, spacing, background shifts, and typography before adding another card.

Show selection with at least two cues such as label, shape, checkmark, border, or position; do not rely on accent color alone.

Write a measured color contract before rendering. Start from the selected profile in [color-recipes.json](references/color-recipes.json), then adapt it to the product. Name each chromatic token, exact value, UI role, area budget that sums to 100%, maximum single-field share, lightness/chroma ladder, warm/cool bridge, allowed adjacency, and screen-level purpose. Make color carry hierarchy, emotion, navigation, or data meaning; do not scatter color as decoration. When the brief calls for energy, personality, or Dribbble-level visual impact, do not default to a neutral shell with one muted accent.

Use the user’s target device. Otherwise use a flat 393 × 852 pt reference canvas and preserve safe areas. Keep presentation decoration outside the screen subordinate to the interface.

### 5. Render with the right surface

- Use Figma when the user needs editable design files, components, variables, or prototype connections.
- Use ImageGen for rapid visual exploration or polished raster concept boards.
- Use SwiftUI or a coded prototype when implementation fidelity is the deliverable.
- Use SVG/HTML only when it materially improves editability or deterministic layout.

Keep one source of truth for the brief, screen copy, tokens, and state map. Render flat, front-facing screens for evaluation; optionally create a separate presentation board afterward.

After rendering, measure the artifact with `scripts/extract_palette.swift`. Compare the resulting `palette.json` with the written area budget. A polished color contract is not evidence if the rendered frame collapses back to a dominant white field or loses its midtone bridge.

Make accessibility visible in the artifact. Require regular text to target at least 4.5:1 contrast, large/bold text at least 3:1, and essential labels to remain clearly readable at the full-board review size. Do not use low-opacity accent text for instructions, values, or navigation.

### 6. Score before presenting

Use [evaluation-rubric.md](references/evaluation-rubric.md). Inspect the actual output at full size. Score evidence, not intent.

For style-library validation, also report the 10-point style fidelity score and the measured 10-point color score from [color-grammar.md](references/color-grammar.md). Reject palette-only variations, generic white-plus-accent theming, and any render that cannot be distinguished from its nearest atlas neighbor.

Reject or revise a render before delivery if it has:

- clipped or illegible text
- fake words where real product copy is required
- Android patterns in an iOS brief
- inconsistent device geometry or component styles
- missing primary actions
- decorative glass that obscures content
- inaccessible contrast or color-only status
- a chromatic style dominated by unplanned near-white space
- color roles without area budgets, adjacency, or semantic ownership
- a perspective mockup that prevents screen-level review

Run `scripts/score_design.py` when a structured score JSON exists.

### 7. Archive every iteration

For any iterative task, create one immutable folder per round with `scripts/new_iteration.py`. Store:

- `brief.md`
- `style-contract.md`
- `color-contract.md`
- `source-notes.md`
- `prompt.md`
- the rendered design
- `palette.json`
- `score-input.json` and `score.json`
- `style-score.json` when validating an atlas style
- `color-score-input.json` and `color-score.json` when validating color craft
- `evaluation.md`
- `delta.md`
- a snapshot of the skill instructions used

Do not overwrite earlier rounds. Keep the same validation brief across rounds so scores remain comparable. Change no more than three major variables per round and state the hypothesis in `delta.md`.

### 8. Iterate from the weakest evidence

Rank issues by user impact, then visual impact. Fix the lowest-scoring rubric dimensions and any hard-gate failure first. Preserve what already works.

For each new round:

1. name the failure precisely
2. identify its likely cause in the skill or prompt
3. update the smallest reusable instruction
4. state the expected score movement
5. render the same brief
6. score blind against the same rubric
7. record the delta and remaining weaknesses

Stop when the latest round clears all hard gates, reaches the agreed threshold, and no high-impact issue remains. If no threshold was given, target 85/100 with every dimension at 7/10 or better.

For a style-coverage program, a style is validated only when its archived render scores at least 85/100 overall, at least 8/10 for style fidelity, at least 8/10 for measured color craft, triggers no hard gate, and includes the required style and color contracts. Keep failed attempts as immutable rounds.

## Deliver the design

Lead with the outcome. Show the latest design, then provide:

- final score and score change by round
- strongest decisions
- remaining limitations
- links to every archived round
- editable source or implementation notes when applicable

Do not describe a concept as production-ready unless interaction states, accessibility, localization resilience, and realistic content have been checked.
