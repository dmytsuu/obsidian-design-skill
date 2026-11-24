# Instrument Ring

## Purpose
Radial measurement for readiness, timing, progress, or a cyclical quantity, native to round displays.

## Use
- Circular displays, timers, readiness or goal completion, compass-like or clock-like data.

## Avoid
- Rectangular dashboards where a bar reads faster. Decorative rings with no scale. Several concentric rings without labels.

## Anatomy
Track arc → value arc (from a defined start angle) → optional ticks → center value (Hero Metric) → label → optional scale end labels.

## Layout
On round displays, ring sits inside the bezel safe area; center value inside the inscribed square. Start angle 12 o'clock clockwise by default; gauges MAY use a 240–270° sweep with a gap at the bottom. Stroke 6–12% of the diameter.

## Tokens
`color.surface.overlay` (track), `color.data.*` / `color.semantic.*` (value), `typography.role.hero` (center), `motion.quick`.

## Typography
Center value per Hero Metric. Scale labels 10–12 px (watch logical), tabular.

## Material
Flat arcs. No glow, no gradient sweep unless encoding a physical scale with a legend.

## Interaction
Read-only; tap opens details. Rotary MAY scrub history in a details view, not on the ring itself.

## Inputs
Read-only; details via touch, button, or rotary per platform.

## States
| State | Treatment |
| --- | --- |
| Default | Arc at value, center value |
| Complete / over | Full ring plus label ("Goal met", "112%"), optional single haptic on reaching goal |
| Empty | Track only, center "—" and explanation |
| Stale | Arc kept, freshness label |
| Error / unavailable | Track only, message |

## Motion
Arc change ≤`motion.quick` or instant for live critical data. No continuous rotation. AOD: static.

## Accessibility
Exposed as a value with min/max and text ("Readiness 78 of 100"). Not color-only: center text carries the meaning.

## Localization
Center text fits the longest localized value; arc direction stays clockwise (time convention) unless the product decides otherwise for RTL and documents it.

## Performance
One arc widget or one draw call per ring; redraw only on value change.

## Fidelity
| Tier | Implementation |
| --- | --- |
| F0 | Center value and label only, or a single static arc via native primitive |
| F1 | Native arc widget (track + value) |
| F2 | Vector arc with ticks and short transition |
| F3 | Same as F2 with optional interpolation for non-critical values |

## Platforms
Web: SVG `circle` with `stroke-dasharray`. SwiftUI: `Gauge(.accessoryCircular)` or `Circle().trim`. Compose: `CircularProgressIndicator` or Canvas arc. Zepp: `ARC` widget. Garmin: `drawArc`.

## Acceptance
- Readable without the ring.
- Fits safe area on the smallest supported round display.
- No redraw at rest.
