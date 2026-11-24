# Open Data Row

## Purpose
Present a labeled value or a record without a card: label, value, metadata, and optional action on one aligned line.

## Use
- Lists, tables, settings, leaderboards, stats breakdowns, transaction histories.

## Avoid
- Wrapping each row in a card. Hiding the action in hover only. Icon-only rows with no text.

## Anatomy
Leading (optional icon, rank, or swatch) → label/title → secondary metadata → value (end-aligned, tabular) → trailing action or chevron → separator.

## Layout
Row height 44–56 px (comfortable) or 36–40 px (dense, `informationDensity` ≥7, pointer-only contexts). Values end-aligned on a shared column. Separator 1 px `color.line.divider` inset to the text start, or spacing only. On narrow widths metadata moves under the label; the value stays on the first line.

## Tokens
`color.line.divider`, `color.text.primary`, `color.text.secondary`, `color.surface.raised` (hover/selected), `spacing.sm`–`spacing.md`.

## Typography
Label Fixel Text 15–16 px; metadata 13–14 px secondary; value tabular, Fixel Text or IBM Plex Mono for technical data.

## Material
None at rest. Hover and selection use a tonal step (`#101010`) and a mark. No glass.

## Interaction
A whole-row link or button when the row opens something; otherwise explicit trailing actions. No nested interactive elements inside a row link.

## Inputs
Pointer, touch, keyboard (list or grid navigation per [Interaction](../references/INTERACTION.md#keyboard)), rotary list scrolling on wearables.

## States
| State | Treatment |
| --- | --- |
| Default | Text on Void Black |
| Hover | Tonal step `#080808`–`#101010` |
| Pressed | Tonal step `#101010` |
| Focused | Outline inset 2 px |
| Selected / current user | Mark (leading bar is not used; use a label like "You" or a check) plus `aria-selected`/`aria-current` |
| Loading | Skeleton rows of real height, static |
| Empty | One sentence and the next action |
| Partial / stale | Inline cue on the affected value |
| Error | Row-level message with retry if the row loads independently |

## Motion
Instant for selection; reorder animation only when the user reordered. No stagger on load for long lists.

## Accessibility
Use real list or table semantics. Column headers for tables. Values have units in text. Selection not color-only.

## Localization
Long names wrap to two lines then truncate with full text available. Numbers locale-formatted and end-aligned (start-aligned in RTL becomes mirrored end).

## Performance
Virtualize beyond a few hundred rows. On wearables reuse row widgets while scrolling.

## Fidelity
| Tier | Implementation |
| --- | --- |
| F0 | Native list row with text |
| F1 | Same with divider and value column |
| F2 | Hover/selected tonal steps, short selection transition |
| F3 | Same as F2; optional shared-element transition from row to detail |

## Platforms
Web: `<ul>`/`<table>`. SwiftUI: `List` with custom row. Compose: `LazyColumn` items. Wear: `TransformingLazyColumn`. Zepp: `SCROLL_LIST` or text pairs within widget budget.

## Acceptance
- No card containers; grouping by space or divider.
- Values align on one column at every width.
- Row action reachable by keyboard and screen reader.
