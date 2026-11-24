# Visual identity

## Color architecture

A color role MUST tell the implementation whether the value belongs to structure, a product accent, a semantic state, or data. Define these roles independently so swapping the brand accent cannot change an error or a chart series.

| Layer | Role | Default treatment |
| --- | --- | --- |
| Foundation | Canvas, elevations, dividers, text, controls | `#000000` canvas, `#080808` recessed, `#101010` raised, `#181818` overlay, `#242424` decorative divider, `#EDEDED` text, `#A0A0A0` secondary |
| Brand accent | Product identity and occasional focal point | Single dominant accent within a view. `#FF344E` is an example product accent. Choose the contrast-tested text or icon presented over it. |
| Semantic | Success, warning, danger, information | Stable local meanings plus a word, icon, shape, or other non-color cue |
| Data and content | Chart series, categories, weather scales, artwork, product photography | Assign colors by meaning. Preserve legends, values, units, and status across variants. |

Use white or pale gray on the neutral foundation. The `#777777` muted token is limited to pairs that pass contrast, such as text on the pure black canvas. Use `text.secondary` if the backdrop may lighten. Identify controls and states with readable labels, recognizable affordances, or a necessary boundary, and validate the composite. The `color.line.controlBoundary` token is for controls that require a boundary. The `color.line.glassSelection` value may color a compact selection mark. A full-perimeter stroke using either token is outside the normal [Black Mirror recipe](MATERIALS.md). Use the dedicated on-accent foreground and test each override.

| Mode | Use | Color placement |
| --- | --- | --- |
| Stealth | Calm, premium, low-density surfaces | Keep controls monochrome. Use accent sparingly and preserve necessary semantic or data cues. |
| Functional | Default for apps, dashboards, and trackers | Use a limited product accent and color for meaningful signals, series, and selection. |
| Expressive | Products where color carries detailed content or a deliberate editorial voice | Permit broader color in data, media, and feature content. Keep the underlying structure neutral. |

### Domain examples

- **Fitness and health.** Use a distinct labeled channel for heart-rate zones, activity, recovery, and sleep. Reinforce dense zone series with shapes, line styles, or labels.
- **Finance and analytics.** Use signs, labels, and directions with positive and negative values. Give categories and line series consistent colors and a directly readable legend or data table.
- **Weather.** Permit a calibrated gradient for a physical quantity such as precipitation or temperature. Show its domain, units, scale, and discrete value when selected.
- **Music and media.** Let artwork set the color field. An extracted playback accent MAY change with the artwork after contrast checks. Keep transport and reading surfaces anchored to the neutral palette.
- **Calendars and education.** Use a small swatch or stripe adjacent to a category name. Keep the time, title, and task state readable without the swatch.
- **Commerce.** Present colorful photography, variants, and product media against black. A selected swatch also needs a name, a selection marker, and a visible focus state.
- **Watches.** Keep one glanceable focus and a limited, quantized palette where needed. Keep the label or icon for every critical category.

## Typography

| Role | Primary | Alternative | Use |
| --- | --- | --- | --- |
| Display | Fixel Display | Manrope | Architectural headings and dominant values |
| Interface | Fixel Text | Inter, then system UI | Labels, navigation, forms, and long text |
| Performance | Oswald | Roboto Condensed | Short sport headings and specialized numeric views |
| Technical | IBM Plex Mono | JetBrains Mono, then system monospace | Timers, coordinates, diagnostics, aligned measurements |
| Wearables | Roboto Flex where the actual target passes | Roboto Condensed where supported, then system font | Functional hierarchy and compact readings |

**The default voice is Fixel Display + Fixel Text + IBM Plex Mono.** Use it unless the target cannot render it or the product has an approved type override. The other families are fallbacks or extensions, in this order:

| Situation | Combination |
| --- | --- |
| Default, all capable targets | Fixel Display + Fixel Text + IBM Plex Mono |
| Fixel unavailable or unlicensed for the target | Manrope (display) + system UI (interface) + IBM Plex Mono |
| Sport and telemetry extension (`performance` preset) | Oswald for short headings and specialized numerals + Fixel Text + IBM Plex Mono |
| Wearables where the target passes font tests | Roboto Flex + IBM Plex Mono (or system monospace) |
| Constrained or unverified targets | Native system fonts, preserving size and weight steps |

Inter, Roboto Condensed, JetBrains Mono, and IBM Plex Sans remain metric-compatible fallbacks in font stacks, not first choices. Use condensed faces selectively. Default type SHOULD avoid the visual language of Orbitron, Audiowide, Nunito, and script faces such as Pacifico.

| Role | Web CSS px | Mobile logical sp/pt | Watch starting range |
| --- | ---: | ---: | ---: |
| Hero metric | 64–120 | 48–80 | 36–64 |
| Display | 40–64 | 32–48 | 28–40 |
| Heading | 24–32 | 24–32 | 20–26 |
| Body | 16–18 | 16–18 | 14–18 |
| Secondary | 14–16 | 14–16 | 12–16 |
| Metadata | 12–14 | 12–14 | 10–12 |

Treat the ranges as starting points. A deliberate size outside them MAY serve a focal metric or editorial role. Document the reason and verify the longest formatted value, narrow and compact layouts, and larger text before signing off. On watches, measure glyph height and physical legibility. Scale with system text size or native font choices. The reference desktop hierarchy uses 80/700 for hero, 48/700 for display, 28/600 for heading, 16/400 for body, and 12/500 for metadata. Use tight tracking only on large Latin display type if it also works for the actual strings. Use sentence case for ordinary UI. Short uppercase labels MAY use moderate tracking in scripts where appropriate.

- **Dominant numerals** use strong weight for the primary measurement. **Elegant numerals** use lighter display weight for calm clocks when legible. **Technical numerals** use stable-width digits for timers and telemetry.
- Live values SHOULD use tabular numerals. If the font lacks them, reserve value width or use a supported monospace face. Keep values and units aligned at the baseline. Verify longest, negative, fractional, localized, and missing values.
- On the web, use WOFF2, real script coverage, and a metric-compatible system fallback where practical. Load only needed font files or axes. Roboto Flex axes such as weight, width, and optical size are optional. Use dynamic type or system scaling where supported.
- Font bundles MUST be tested in each required language and firmware. Verify Cyrillic and Ukrainian text if supported by the product, including І, Ї, Є, Ґ and punctuation. Check the license of the actual redistributed font file. [Fixel source and license](https://github.com/MacPaw/Fixel) · [Roboto Flex source](https://github.com/googlefonts/roboto-flex) · [IBM Plex source](https://github.com/IBM/plex).

## Composition and geometry

Use the spacing scale in [Design tokens](../tokens/obsidian.tokens.json). Start with a 4-unit grid, typically 16–24 units between content groups, and larger spacing to separate major sections. Keep data baselines stable. Use measured screenshot evidence to tune compact or round layouts.

Make the first visual anchor a meaningful primary value, object, or action. Group information with alignment and space first, then a divider or solid elevation. Avoid boxing every metric. Use the supplied radii for control families and larger containers. Use pills for compact continuous groups or capsule controls whose geometry has a purpose. Preserve sufficient hit geometry independently of corner radius.

Use a coherent icon set with optical alignment, simple silhouettes, and a consistent stroke weight. Prefer labeled navigation actions and visible state marks. Use filled shapes only when they improve recognition or distinguish a selected state. For charts, preserve units, axis ranges, scale labels, distinctions beyond hue, and a text equivalent for important readings.
