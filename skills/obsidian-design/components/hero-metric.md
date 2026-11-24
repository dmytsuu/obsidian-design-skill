# Hero Metric

## Purpose
The dominant number or fact of a view, set in type, not in a box.

## Use
- The primary reading of a dashboard, tracker, timer, or field tool.
- One per view (a second only on `wide` with a clear subordinate scale).

## Avoid
- Decorative "big number + small label + three stats + accent" templates with no real priority.
- Values the user cannot act on or understand without context.

## Anatomy
Value → unit (baseline-aligned, secondary size) → label (what it is) → context (delta, comparison, freshness) → optional action (details).

## Layout
Left-aligned on wide/portrait, centered on circular/compact. Reserve width for the longest formatted value. Unit and label never wrap away from the value.

## Tokens
`typography.role.hero`, `typography.role.secondary`, `color.text.strong`, `color.text.secondary`, `color.semantic.*` for status, `motion.instant`.

## Typography
Fixel Display 64–120 px web, 48–80 mobile, 36–64 watch; weight 700 (dominant) or 300–400 (elegant clock). `font-variant-numeric: tabular-nums` for live values. Tracking −0.02 to −0.04 em on large Latin display only. Oswald MAY replace Fixel Display in the `performance` preset.

## Material
None. Void Black canvas. No card.

## Interaction
Static by default. If tappable, the whole metric is one link to details with a visible affordance.

## Inputs
Read-only; details link follows Mirror Action inputs.

## States
| State | Treatment |
| --- | --- |
| Default | Value, unit, label |
| Loading | Label and unit visible, value placeholder of reserved width (no shimmer loop) |
| Empty / zero | Real zero shown as `0`; no data shown as an em dash with "No data yet" |
| Partial | Value plus "partial" cue and what is missing |
| Stale | Value kept, freshness time shown, secondary color |
| Offline | Last known value with "Offline · updated 10:42" |
| Error | Last known value or dash, error message with retry |
| Permission denied | Explanation and action to grant |
| Unavailable capability | Sensor not present: explain and hide the value |

## Motion
Critical and live values update instantly. Non-critical presentation values MAY interpolate ≤`motion.quick`, rebased on each new value, with the exact value available to assistive technology.

## Accessibility
Readable as one phrase ("Heart rate 142 beats per minute, 10 seconds ago"). Do not announce every update. Status uses words or icons as well as color.

## Localization
Locale-aware digits, decimal separators, units, and negative signs. Test longest values: negative, fractional, thousands separators, and the widest digits.

## Performance
Update only when the formatted value changes. On wearables update one text widget, never recreate.

## Fidelity
| Tier | Implementation |
| --- | --- |
| F0 | System font at the largest legible size, unit below or beside |
| F1 | System or one verified fixed-weight font, tabular digits if available |
| F2 | Fixel Display, tabular numerals, optional short interpolation |
| F3 | Same as F2; motion only for non-critical values |

## Platforms
Web: CSS `font-variant-numeric`. SwiftUI: `.monospacedDigit()`. Compose: `fontFeatureSettings = "tnum"`. Zepp: one `TEXT`, `setProperty` on change. Garmin: `FONT_NUMBER_*` with measured dimensions.

## Acceptance
- Longest localized value fits without clipping at every supported size.
- Value is the first thing read and first in reading order.
- No delay between data arrival and display for critical values.
