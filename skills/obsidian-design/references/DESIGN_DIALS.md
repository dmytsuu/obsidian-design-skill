# Design dials

Dials describe the desired character of a surface. They are requests, not commands. The effective value is the requested value after every constraint below has lowered it. A dial can never raise a surface above its verified capability or override the [constitution](../CONSTITUTION.md).

Machine form: [dial-presets.json](../tokens/dial-presets.json). Resolve effective values with `python <skill>/scripts/obsidian.py resolve`.

## The seven dials

All dials are integers 0–10.

| Dial | Default | 0–3 Low | 4–6 Medium | 7–10 High |
| --- | ---: | --- | --- | --- |
| `compositionVariance` | 6 | Symmetric, centered, single column, predictable grid | Left-aligned editorial grid, one asymmetric anchor per view | Strong asymmetry, scale contrast ≥3:1 between hero and body, offset columns, deliberate negative space. Alignment stays exact. |
| `motionIntensity` | 7 | Instant state change, opacity or color feedback only | Short local transforms, active-marker slides, anchored entries | Shared-element and container transforms, gesture-linked springs, one choreographed transition per major context change. Never ambient loops. |
| `informationDensity` | 5 | One idea per screen region, generous spacing (24–64 units) | Standard product spacing (16–48 units) | Cockpit density (8–24 units), compact rows, tabular data. Type never below platform minimums. |
| `opticalDepth` | 7 | Flat solid layers, separation by tone and space | One floating layer with tint and static edge | Live backdrop sampling, layered tint, optional rim refraction on one focal control |
| `reflectivity` | 7 | No highlights. Solid Black. | Static asymmetric edge (Static Mirror) | Dynamic local specular that follows input. Still local, never full perimeter. |
| `colorIntensity` | 3 | Monochrome UI. Color only for essential state. | Accent on primary action and selection. Full data palette in charts. | Expressive color in content, media, and data fields. Neutral structure unchanged. |
| `typographyEmphasis` | 7 | Uniform calm hierarchy, two weights | Clear display/body contrast | Dominant display numerals and headlines, Fixel Display at hero scale, tight tracking on large Latin display type |

### What each dial must never do

- High `motionIntensity` MUST NOT add perpetual or ambient motion, repeated entrance animations, or animation on actions seen 100+ times a day.
- High `reflectivity` or `opticalDepth` MUST NOT turn content, rows, or the canvas into glass. Glass stays on the control layer. One glass group per view is the default.
- High `colorIntensity` MUST NOT tint neutral surfaces, text, or dividers. It changes how much meaningful color appears, not the foundation.
- High `informationDensity` MUST NOT shrink text below platform minimums or targets below 44×44 pt / 48×48 dp / 24×24 CSS px (AA).
- High `compositionVariance` MUST NOT break reading order, focus order, or alignment to the grid.

## Presets

| Preset | Comp | Motion | Density | Optical | Reflect | Color | Type | Use |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- |
| `default` | 6 | 7 | 5 | 7 | 7 | 3 | 7 | General product UI |
| `stealth` | 4 | 4 | 4 | 6 | 6 | 1 | 6 | Calm, premium, low-density tools |
| `premium-editorial` | 8 | 6 | 3 | 7 | 7 | 3 | 9 | Brand, editorial, launch pages |
| `performance` | 5 | 5 | 6 | 3 | 3 | 4 | 8 | Sport, telemetry, field tools |
| `functional-dashboard` | 4 | 5 | 7 | 5 | 5 | 6 | 6 | Analytics, admin, operations |
| `content-focused` | 6 | 5 | 4 | 4 | 4 | 3 | 6 | Media, commerce, galleries. Content carries the color. |
| `wearable` | 2 | 3 | 3 | 1 | 2 | 4 | 8 | Watches and bands |
| `constrained-embedded` | 1 | 1 | 3 | 0 | 0 | 3 | 7 | MCU displays, F0 targets |

### Inferring a preset

| Signal in the brief or product | Preset |
| --- | --- |
| Dashboard, admin, analytics, monitoring | `functional-dashboard` |
| Landing, launch, brand story, editorial | `premium-editorial` |
| Gallery, music, video, shop, photography | `content-focused` |
| Workout, race, telemetry, pilot, field | `performance` |
| "Quiet", "minimal", "calm", "premium tool" | `stealth` |
| Watch, band, glance, complication | `wearable` |
| Microcontroller, LVGL, e-paper, appliance | `constrained-embedded` |

Record the chosen preset and any dial overrides in `OBSIDIAN.md`. A screen MAY override dials within the product's bounds (see [Overrides](OVERRIDES.md)).

## Constraints that lower effective values

Apply in order. Each takes the minimum of the current value and its cap.

| Constraint | Caps |
| --- | --- |
| Effective tier F0 | motion 1, optical 0, reflect 0 |
| Effective tier F1 | motion 3, optical 2, reflect 3 |
| Effective tier F2 | motion 7, optical 6, reflect 7 |
| Effective tier F3 | none |
| `backdropBlur` not verified | optical 3 |
| `gradients` and `bitmaps` both not verified | reflect 0 |
| `interruptibleMotion` not verified | motion 3 |
| Reduced motion | motion 2 |
| Reduced transparency | optical 2 |
| Increased contrast or forced colors | optical 0, reflect 0 |
| Color mode `stealth` / `functional` / `expressive` | color 3 / 6 / 10 |
| Layout profile `circular`, `narrow-band`, `glance`, `always-on` | composition 3, density 4 |
| Layout profile `always-on` | motion 0, optical 0, reflect 0, color 3 |
| Measured budget miss | optical first, then reflect, then motion, one step down per remeasure |

The resolver reports every cap that applied so the result is explainable.
