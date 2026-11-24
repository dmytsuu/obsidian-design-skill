# Composition · Precision Editorial and Invisible Containers

## Precision Editorial

Obsidian composes like an instrument panel set by an editor: one dominant reading, quiet support, exact alignment.

- **One anchor per view.** The first thing seen is the primary value, object, or action. It wins by size, weight, and position, not by a box or a color wash.
- **Scale contrast is deliberate.** The hero-to-body size ratio SHOULD be at least 3:1 on wide canvases and 2:1 on compact ones. Steps between levels SHOULD be at least 1.25×. Flat hierarchy fails.
- **Asymmetry with a grid.** Place the anchor off-center on a column grid when `compositionVariance` ≥ 5. Keep a shared left edge for reading. Negative space is a structural element, not leftover.
- **Left-aligned by default.** Centered composition is reserved for single-value glances, round displays, and short statements.
- **Numbers lead.** In data products the number is the headline. Units sit on the number's baseline at secondary size. Labels sit near the value, not above it as an eyebrow.
- **Text does one job.** No eyebrow labels above headings. No decorative section numbers unless the sequence is real. Sentence case for UI. Short uppercase is reserved for compact technical labels where the script supports it.

### Editorial grids

| Canvas | Grid | Anchor placement |
| --- | --- | --- |
| Wide (≥1024 CSS px) | 12 columns, 24 gutter, 64–96 outer margin | Hero spans 7–8 columns from the left edge. Support in the remaining columns or below. |
| Portrait (360–1023) | 4–8 columns, 16 gutter, 16–24 margin | Hero full width. Support stacks in priority order. |
| Compact square / circular | Single column on the safe chord or inscribed square | Hero centered on the optical center |
| Narrow band | Single row or single column | One value. Secondary only on next screen. |

Full profiles: [Layout profiles](LAYOUT_PROFILES.md).

## Invisible Containers

Group by proximity, alignment, and type before adding a boundary. A container must earn its edge.

| Need | Preferred | Allowed when | Avoid |
| --- | --- | --- | --- |
| Group related values | Spacing and a shared baseline | — | A card per metric |
| Separate list items | 1 px divider `color.line.divider` or spacing | — | Boxed rows |
| Separate regions | A larger gap or a tonal step (`#000` → `#080808`) | — | Borders on every side |
| Show an interactive object | The object itself is the hit target, with hover/press feedback | The object is a single clickable thing (a product, a track) | Nested interactive elements inside a card |
| Float a control layer | Black Mirror (smoked for the live region, polished otherwise) | The layer floats above scrolling content | Glass on content |

Rules:

- Containers MUST NOT nest more than one level deep. A card inside a card fails.
- One radius family per hierarchy level. Repeated identical rounded rectangles across a whole page fail ([anti-patterns](ANTI_PATTERNS.md)).
- Declare elevation once. A border plus a wide soft shadow on the same element is redundant.
- On constrained devices, invisible containers are also a resource win: fewer widgets ([Performance](PERFORMANCE.md#widget-economy)).

## Copy within composition

Write from the user's task. Buttons name the action ("Start recording", not "Submit"). The same action keeps one name through the flow, so "Publish" leads to "Published". Errors state what happened and the recovery. Empty states say what to do next. Locale-aware formats for numbers, dates, and units.
