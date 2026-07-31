# Research-derived iOS design language

Use these principles as a synthesis of recurring patterns across the Dribbble source set and current Apple guidance. They are not a recipe for copying any single work.

## The durable patterns

1. **One screen, one visual answer.** Make the first two seconds explain what the screen is for. Use one dominant focal area and one primary action.
2. **Content sets the mood.** Let destination photography, album art, health signals, or financial totals carry the screen. Keep chrome quiet.
3. **Color intention reads as premium.** Choose restraint or expression deliberately. A low-chroma palette is not inherently more sophisticated; expressive palettes work when every hue has a role, adequate area, and a controlled relationship to the others.
4. **Rounded geometry needs hierarchy.** Use large radii for containers, smaller radii for controls, and circles only for icons, avatars, or progress.
5. **Data must feel humane.** Lead with an answer or change, then a small chart, then supporting detail. Never lead with a dense dashboard.
6. **Empty states should begin the task.** Offer examples, suggested prompts, templates, or a first win instead of a blank canvas.
7. **Depth signals function.** Reserve Liquid Glass for controls and navigation floating above content. Use standard materials or opaque surfaces for content.
8. **The bottom half is valuable.** Place frequent actions where they are reachable; use swipe-back and list-row affordances naturally.
9. **Type creates confidence.** Use a decisive title, legible body copy, tabular numerals for metrics, and restrained weight changes.
10. **Polish comes from states.** Selection, pressed, loading, success, disabled, and error states contribute more than another gradient.

## Visual archetypes

### Editorial calm

Best for wellness, reflection, learning, reading, and premium lifestyle.

- warm or cool off-white base
- large editorial title plus quiet utility text
- one soft accent family or one deliberate complementary pair
- spacious composition and minimal separators
- rounded imagery with natural cropping

Risk: low information density can become vague. Preserve clear actions and progress.

### Instrument clarity

Best for finance, health metrics, productivity, utilities, and smart home.

- highly legible totals and status
- compact cards with explicit labels
- one strong action color plus restrained categorical hues when data benefits from them
- friendly charts with direct annotations
- consistent number formatting and realistic data

Risk: cards can fragment the page. Use a clear reading sequence and fewer containers.

### Immersive media

Best for music, travel, fitness, video, dating, and discovery.

- full-bleed or large hero media
- chrome separated into a floating functional layer
- dark or image-derived environment
- short copy and bold controls
- transitions driven by content continuity

Risk: content can overpower navigation or contrast. Test across varied imagery.

### Soft intelligence

Best for AI assistants, coaching, recommendations, and generative tools.

- calm base with one luminous anchor and optional domain-specific supporting hue
- prompt starters and explicit capabilities
- strong distinction among input, output, and sources
- progressive disclosure for advanced controls
- visible privacy, status, and provenance cues

Risk: generic purple gradients and glowing orbs quickly become interchangeable. Give the product a concrete job and domain-specific artifacts.

### Playful momentum

Best for habits, education, nutrition, communities, and onboarding.

- expressive illustration or 3D accent used selectively
- visible streak, progress, or completion feedback
- bright but controlled semantic palette
- short tasks and celebratory micro-feedback
- friendly, direct copy

Risk: gamification can trivialize serious domains. Match reward intensity to context.

## System construction

### Layout

- Start from safe areas and a 4-point grid.
- Use 16–20 pt horizontal content margins on a typical iPhone.
- Maintain a readable vertical rhythm: 8, 12, 16, 24, 32, 48.
- Prefer alignment and spacing over card borders.
- Set a container budget before rendering; default to three bounded content surfaces per screen and justify each extra one.
- Keep dense controls away from the sensor housing, home indicator, and gesture edges.

### Type

- Default to SF Pro semantics when no brand typeface is required.
- Design around Dynamic Type roles.
- Treat 17 pt as the normal body reference and 11 pt as the minimum custom reference, not a target.
- Use tabular figures for balances, durations, health readings, and comparisons.
- Define metric labels, units, ranges, and arithmetic before styling charts; totals must reconcile with legends and annotations.
- Test long English, CJK, German, and accessibility sizes before claiming resilience.

### Color and material

- Define semantic tokens: background, surface, elevated surface, primary label, secondary label, accent, success, warning, danger, separator.
- Choose a chroma mode explicitly: restrained, expressive, or immersive. Never arrive at low chroma by habit.
- In expressive mode, give 2–4 chromatic roles distinct jobs and meaningful visual area instead of confining every hue to tiny icons.
- Choreograph color across the flow: anticipation, active work, completion, and reflection may shift emphasis while sharing the same system.
- Verify normal and increased contrast in both appearances.
- Meet at least 4.5:1 for regular text up to 17 pt and 3:1 for larger or bold text.
- Never use color alone for status.
- Use Liquid Glass sparingly for navigation and active controls, not as a universal card style.

### Controls

- Aim for 44 × 44 pt default hit areas.
- Keep frequent actions in the middle or lower part of the display.
- Use familiar iOS navigation, sheets, menus, toggles, pickers, and swipe actions.
- Prefer SF Symbols with consistent weight and optical size.

## Common Dribbble-to-product failure modes

- beautiful perspective mockups that hide spacing and clipping
- three polished happy-path screens with no state model
- tiny captions that only work in a static shot
- glass on every card, erasing functional hierarchy
- several unrelated gradients and accent colors
- charts with implausible labels or no explanatory takeaway
- floating pills for every action
- a large hero on every screen, so nothing is actually primary
- Android navigation or controls inside an iPhone frame
- empty states with no first action
- generic AI orb plus generic prompt box
- presentation backgrounds more polished than the product

## Synthesis rule

Borrow the *reason* a pattern works. Rebuild its structure from the product brief, current iOS behavior, realistic content, and the chosen visual thesis. If a recognizable composition survives after removing the source’s brand and imagery, the design is too derivative.
