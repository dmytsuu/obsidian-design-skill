# Layout profiles

A layout profile describes geometry and reading distance, independently of fidelity. Recompose information for each profile. Never scale a desktop layout down to a watch.

| Profile | Geometry | Reading | Composition | Primary navigation |
| --- | --- | --- | --- | --- |
| `wide` | ≥1024 CSS px landscape | 50–70 cm, sustained | 12-column editorial grid, asymmetric hero, Open Data Rows, optional side panel | Mirror Dock or sidebar |
| `portrait` | 360–1023 px portrait | 30–40 cm, handheld | Single column, hero first, support stacked by priority | Bottom Mirror Dock or native tab bar |
| `landscape-compact` | Short landscape (phone landscape, car, small panel) | Arm's length, brief | Two zones: value left, controls right. No vertical scrolling for primary task. | Side rail |
| `compact-square` | Square or near-square ≤ 480 px | Wrist or panel, glance | One hero value, one or two supporting facts, one action | Swipe or button pages |
| `circular` | Round display | Wrist, 1–5 s glance | Centered hero on optical center, content within inscribed square, arcs for rings, labels on safe chords | Crown/rotary or swipe; never a dock |
| `narrow-band` | Tall narrow strip (band) | Wrist, 1–3 s glance | One value per screen, vertical stacking, large numerals, unit below | Tap or swipe to next screen |
| `glance` | Widget, complication, tile | Seconds | One value, one label, freshness. No controls except one tap target. | Tap opens app |
| `always-on` | Any shape in low-power mode | Ambient | Minimal static: time or one value, thin strokes, ≤10–15% lit pixels as platform guidance allows, no motion | None |
| `embedded` | Fixed panel on a device (appliance, instrument) | Fixed distance | Physical-control-led: focus moves by keys or encoder, large state text | Hardware keys or encoder |

## Recomposition rules

- **Keep the hierarchy, change the composition.** The same primary value leads on every profile. Supporting items drop to a details screen before they shrink below legible size.
- **Physical size governs type.** Use measured glyph height at reading distance on wearables and panels, not CSS px conversions.
- **Round displays.** Place text within chords that fit the longest localized string. Use arcs for progress; never clip rectangular content at the edge.
- **Bands.** One reading per screen; numerals at the largest legible size; no horizontal rows of controls.
- **Input decides layout.** Rotary and encoder layouts use a single focus path; touch layouts keep targets at platform minimums; no layout depends on hover.
- **Always-on** removes color fields, glass, and motion. Keep the reading and its freshness.

## Selecting a profile

Record `layoutProfile` per target in `OBSIDIAN.md` and in the capability profile. A single device MAY use several profiles (a watch app view is `circular`; its AOD scene is `always-on`; its complication is `glance`).
