# Constrained wearable reference (F0/F1)

The Stride run view recomposed for watches. It is a [Glance Surface](../../components/glance-surface.md) with one Hero Metric and one action, not a scaled copy of the web page.

| File | Target | Tier |
| --- | --- | --- |
| [zepp/page.js](zepp/page.js) | Zepp OS device app, round 480 × 480 AMOLED ([profile](../../profiles/zepp-round-f1.json)) | F1 ceiling; uses only F0 primitives |
| [garmin/RunField.mc](garmin/RunField.mc) | Garmin Connect IQ data field, MIP or AMOLED ([profile](../../profiles/garmin-mip-datafield-f0.json)) | F0 |
| [preview.html](preview.html) | Browser layout preview of the Zepp page | Approximation |
| [usage.json](usage.json) | Resource usage of the Zepp page for `check-budget` | — |

## Recomposition

| Web element | Watch | Garmin data field |
| --- | --- | --- |
| Hero Metric "42.6 km this week" | Replaced by the live reading that matters while running: elapsed time | Pace, the one value a data field shows |
| Last-run rows | One detail line: pace and distance | Label under the value |
| Chart, records, Journal | Details route on the phone | Not shown |
| Mirror Action and Morph Capsule | Solid `#101010` button, `#303030` pressed, label Pause/Resume | Host controls the activity |
| Mirror Dock | Not shown; system navigation | Not shown |

## Rules applied

- Live text with system fonts. No bitmaps, no baked screens, no custom fonts.
- Four widgets: reading, label, detail, button. Widgets are created once; the reading updates only when its formatted value changes.
- Elapsed time comes from the clock, not from timer ticks, so a throttled interval cannot drift.
- Garmin F0 uses `Graphics.COLOR_*` palette colors because token greys snap to the nearest MIP palette entry.
- The timer is cleared in `onDestroy`.

```sh
python <skill>/scripts/obsidian.py check-budget --profile profiles/zepp-round-f1.json --usage examples/wearable-f0/usage.json
```

## Verification status

| Check | Status |
| --- | --- |
| `zepp/page.js` syntax (`node --check`) | Verified |
| `check-budget` against the illustrative Zepp profile | Verified: 4 of 12 widgets, 0 bitmap bytes |
| `preview.html` lint and browser render | Verified; it is a layout approximation |
| Zepp OS build, simulator, or device | Not verified: no Zeus CLI or device |
| `RunField.mc` compile, simulator, or device | Not verified: no Connect IQ SDK |
| Glyph coverage, sunlight readability, battery | Not verified |

The profiles are illustrative. Replace them with measured values for a real device before treating any result as release evidence.
