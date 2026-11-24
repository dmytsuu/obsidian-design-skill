# Instrument Bar

## Purpose
Linear measurement: progress, level, zone, or comparison, read like an instrument scale.

## Use
- Progress toward a goal, a level within a range, segmented zones (heart-rate, battery, storage), comparisons across rows.

## Avoid
- Decorative bars without a value. Indeterminate loading (use a progress indicator). Bars used as card decoration.

## Anatomy
Track (`#181818`) → fill or segments → optional threshold ticks → value label (always) → scale labels where meaningful.

## Layout
Thickness 4–8 px (web/mobile), 6–10 px (watch). Value label at the end of the bar or above it, never only inside the fill. Segments separated by 2 px gaps.

## Tokens
`color.surface.overlay` (track), `color.data.*` or `color.semantic.*` (fill), `color.text.primary` (label), `radius.pill` or `radius.none` (instrument style), `motion.quick`.

## Typography
IBM Plex Mono or Fixel Text with tabular digits for values and scale labels, 12–14 px.

## Material
Flat. No glass, no glow, no gradient unless it encodes a physical scale (temperature), with its legend.

## Interaction
Read-only by default. If adjustable, it becomes a slider with slider keyboard semantics.

## Inputs
Read-only; slider variant: pointer, touch, keyboard arrows, rotary.

## States
| State | Treatment |
| --- | --- |
| Default | Fill at value, label |
| Discrete | Segments fill whole; partial segment shown only if meaningful |
| Over target | Fill reaches end, overflow shown by label ("112%") and a tick, not by spilling |
| Empty | Track only, label "0%" or "No data" |
| Stale / offline | Fill kept, label secondary with freshness |
| Error | Track only, message |

## Motion
Fill change ≤`motion.quick` for non-critical values; instant for live critical values. No looping shimmer.

## Accessibility
`role="progressbar"` or `meter` with `aria-valuenow/min/max` and `aria-valuetext`. Zone meaning in text, not color only; segments also differ by position or tick.

## Localization
Percent and unit formats per locale. Fill direction mirrors in RTL.

## Performance
One element per bar on web; on wearables one filled rect updated by width.

## Fidelity
| Tier | Implementation |
| --- | --- |
| F0 | Text value plus a solid filled rect, or text only ("7 of 10") |
| F1 | Solid track and fill, discrete segments |
| F2 | Rounded or squared vector bar, threshold ticks, short fill transition |
| F3 | Same as F2; optional value interpolation for non-critical data |

## Platforms
Web: `<meter>`/`<progress>` styled, or div with ARIA. SwiftUI: `Gauge(.linearCapacity)` or `ProgressView`. Compose: `LinearProgressIndicator`. Zepp: `FILL_RECT` pair. Garmin: `fillRectangle`.

## Acceptance
- Value readable as text without the bar.
- Zones distinguishable in grayscale.
- 0, 100, and over-target values render correctly.
