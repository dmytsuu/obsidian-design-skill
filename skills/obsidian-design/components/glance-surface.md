# Glance Surface

## Purpose
A compact information surface for wearables, widgets, complications, tiles, and constrained displays. Readable in one to three seconds.

## Use
- Watch app main screens, tiles, complications, home-screen widgets, band screens, embedded status panels, always-on scenes.

## Avoid
- Desktop layouts scaled down. More than one primary value. Controls that need precision.

## Anatomy
Primary value (Hero Metric) → unit → one label → one or two supporting facts → freshness → optional single action.

## Layout
Per [layout profile](../references/LAYOUT_PROFILES.md): circular centers within the inscribed square; narrow-band stacks vertically; glance shows one value and label only. Edge clearance per the display's safe area.

## Tokens
`typography.role.hero` (watch range), `color.text.strong`, `color.text.secondary`, `color.semantic.*`, `color.data.*`, `spacing.xs`–`spacing.md`.

## Typography
System or Roboto Flex where verified; largest legible numerals; labels 12–16 logical px; no tracking changes on small text.

## Material
Void Black. No glass. Solid controls. AMOLED: keep lit pixel area small; MIP: high-contrast palette colors only.

## Interaction
Tap or button opens details or the app. One action at most on the surface itself.

## Inputs
Touch, hardware buttons, rotary/crown; none for complications and data fields.

## States
| State | Treatment |
| --- | --- |
| Default | Value, unit, label |
| Stale | Freshness time, secondary color |
| No data | Dash and short reason |
| Syncing | Static "Syncing" label (no spinner loop on AOD) |
| Error | Short message; details on tap |
| Permission denied | "Allow access" action opening the right setting |
| Unavailable capability | Sensor missing: hide value, explain once |
| Always-on | Minimal static version, no color fields, no seconds unless permitted |

## Motion
None or a single discrete change. Haptic only for meaningful thresholds.

## Accessibility
Native text where possible (screen readers); value and unit read together; respect system text size; colors also differ by label or shape.

## Localization
Test the longest localized label and value on the smallest display; prefer abbreviations defined by the platform.

## Performance
Widget count within `maxNativeWidgets`. Create once; update changed text only. Stop timers when hidden. Partial redraw where permitted.

## Fidelity
| Tier | Implementation |
| --- | --- |
| F0 | System text and solid primitives only |
| F1 | Native arc or bar, one optional small asset within budget |
| F2 | Vector instruments, short transitions |
| F3 | Rarely appropriate; same as F2 |

## Platforms
Zepp: [Zepp OS](../references/ZEPP_OS.md). Garmin: [Connect IQ](../references/GARMIN_CONNECT_IQ.md). Wear OS: Tiles, complications. watchOS: WidgetKit complications. LVGL: [embedded](../references/WEARABLES.md#embedded-displays-and-lvgl). Reference: [examples/wearable-f0](../examples/wearable-f0/README.md).

## Acceptance
- Primary value readable at arm's length on the real display.
- Within widget and memory budgets.
- Feels intentionally composed, not a degraded desktop view.
