# Anti-patterns

Common failures and their Obsidian corrections. IDs marked **lint** have a static check in `scripts/obsidian.py lint` (CSS and HTML only, heuristic). Everything else needs rendered or human review. A lint pass never proves visual quality.

Format: **Why it fails** · **Correction** · **Exception**.

## Foundation and color

### `tinted-dark-surface` · lint
A blue, purple, or warm tint on near-black canvas or surfaces (`#0B0D12`, `#07080A`).
- **Why.** Breaks Void Black. Reads as a generic dark theme. Tints compete with data color.
- **Correction.** Achromatic `#000000`, `#080808`, `#101010`, `#181818`.
- **Exception.** An established product canvas recorded as an approved override, or a platform-mandated surface.

### `grey-glass` · lint
Translucent grey or white-tinted panels (`rgba(255,255,255,0.1)` fills, light frosted blur).
- **Why.** Lifts black toward grey; looks like plastic or frosted glass, not Black Mirror.
- **Correction.** Black tint (`rgb(0 0 0 / 55–85%)`), thin local edge, see [Materials](MATERIALS.md).
- **Exception.** None in normal mode. Forced colors use system colors.

### `light-perimeter` · lint (partial)
A uniform bright 1 px border or outline around a glass or dark control at rest.
- **Why.** Fails the Black Mirror recipe; the object reads as an outlined box.
- **Correction.** Masked asymmetric edge gradient peaking at 15–35% on one corner, dim elsewhere.
- **Exception.** Keyboard focus, forced colors, or a control that needs a contrast-bearing boundary to be identified.

### `arbitrary-gradient` · lint
Decorative gradient washes, gradient text, radial "glow" blobs behind heroes.
- **Why.** Color without meaning; competes with the hierarchy and data.
- **Correction.** Solid Void Black; emphasis through type scale and weight.
- **Exception.** A calibrated gradient that encodes a physical quantity with a legend; the Black Mirror face gradient within `#030303`–`#101010`.

### `rgb-lighting` · lint
Colored glows, neon outlines, chromatic shadows.
- **Why.** Decorative light; Obsidian light is achromatic and local.
- **Correction.** Black shadow, white local highlight.
- **Exception.** None.

### `inherited-example-accent`
Shipping `#FF344E` (the documented example accent) without a product decision.
- **Why.** Every Obsidian product would look the same; a near-black canvas with one vermilion accent is also a common generated-UI cluster.
- **Correction.** Product supplies its accent in `OBSIDIAN.md`; Stealth mode uses none.
- **Exception.** The product explicitly chooses it.

## Composition

### `generic-ai-dashboard`
Sidebar + header + four KPI cards + line chart + table, all equal weight, with gradient accents.
- **Why.** No priority; template structure regardless of product.
- **Correction.** One Hero Metric chosen from the product's information hierarchy, Open Data Rows, a chart only where trend matters.
- **Exception.** None as a default; a dashboard may have these parts if hierarchy is real.

### `card-soup` · lint (heuristic)
Every piece of content in its own card; grids of identical cards.
- **Why.** Containers add noise and widget cost without information.
- **Correction.** Invisible Containers: spacing, alignment, dividers.
- **Exception.** A single interactive object (product, track) as one card.

### `nested-containers` · lint (heuristic)
Cards in cards, panels in panels.
- **Why.** Depth without meaning; confuses hierarchy and hit areas.
- **Correction.** Flatten to one level.
- **Exception.** None.

### `uniform-rounded-rectangles`
Every element the same radius and size.
- **Why.** Removes hierarchy; generic kit look.
- **Correction.** Radius by role (`control`, `container`, `pill` for compact groups), size by priority.
- **Exception.** Truly equal items in a gallery grid.

### `excessive-uppercase` · lint
Tracked uppercase eyebrows above headings, uppercase buttons and labels throughout.
- **Why.** Generated-UI tell; harder to read; adds labels the heading already carries.
- **Correction.** Sentence case; delete eyebrow labels.
- **Exception.** Short technical labels (units, axis codes) in compact instrument views.

### `excessive-density`
Cockpit density applied to a casual or glanceable product.
- **Why.** Slows reading, hides the primary value.
- **Correction.** Lower `informationDensity`; move secondary data to details.
- **Exception.** Expert tools with `functional-dashboard` preset and tested readability.

### `hidden-controls`
Essential actions only on hover, long press, or a gesture.
- **Why.** Undiscoverable on touch, keyboard, and assistive tech.
- **Correction.** Visible control or menu entry; gestures are accelerators.
- **Exception.** None for essential actions.

### `futuristic-type` · lint
Orbitron, Audiowide, or similar sci-fi faces; monospace for prose as a "tech" costume.
- **Why.** Costume, not identity; poor legibility.
- **Correction.** Fixel Display/Text; IBM Plex Mono only for data, code, and measurements.
- **Exception.** None.

## Material and motion

### `glass-everywhere`
Glass on content, rows, cards, or the canvas; glass on glass.
- **Why.** Destroys the content/control layer distinction; costs blur budget.
- **Correction.** Black Mirror on interactive controls only; one live region by default; content opaque.
- **Exception.** None.

### `flat-identity-loss`
Interactive controls rendered as flat black boxes on a target that can draw gradients or a budgeted bitmap; or controls flattened because one live glass region already exists.
- **Why.** Removes the signature material without evidence. Obsidian becomes a generic dark theme.
- **Correction.** [Polished Black Mirror](MATERIAL_RECIPES.md#1-polished-black-mirror-without-blur) on every control role the `materialPresence` dial assigns. Static mirror controls coexist with the live region.
- **Exception.** F0, forced colors, an always-on scene, or the last step of the measured [degradation order](ADAPTIVE_FIDELITY.md#material-degradation-order), each recorded.

### `indiscriminate-animation` · lint (partial)
Entrance animation on every section, hover lift on every card, stagger on every list, infinite loops, bounce easing.
- **Why.** Motion without cause; slows frequent tasks; perpetual repaint.
- **Correction.** [Motion intelligence](MOTION.md#motion-intelligence): animate only with purpose and appropriate frequency.
- **Exception.** Real ongoing progress; one authored anchor entrance on first load.

### `animated-critical-data`
Tweening live critical values (heart rate, timers, alerts).
- **Why.** Shows wrong values during the tween; delays information.
- **Correction.** Instant update; interpolate only non-critical presentation.
- **Exception.** None.

## Platforms and fidelity

### `scaled-desktop-on-wearable`
A desktop layout shrunk to a watch or band.
- **Why.** Illegible, too many targets, wastes widgets.
- **Correction.** Recompose with [Layout profiles](LAYOUT_PROFILES.md) and Glance Surface.
- **Exception.** None.

### `unsupported-effect`
Blur, gradients, custom fonts, or animation on a target where the capability is unsupported, or unknown and not gated by a runtime probe.
- **Why.** Breaks rendering or performance on real devices.
- **Correction.** Resolve the tier from the capability profile; gate unknown capabilities behind their probe; keep the fallback.
- **Exception.** None.

### `speculative-degradation`
Lowering fidelity, material presence, optical depth, or reflectivity because of the implementation technology (a framework, language, rendering architecture, navigation library, or operating system name) or an unmeasured performance worry.
- **Why.** A technology name is not evidence. The same product would look different depending on how it was built, and the concept loses its identity before anything was measured.
- **Correction.** Design at the desired fidelity. Lower the runtime only from verified capability state, measured budgets, user preferences, or runtime measurement. Record a real limit as `fidelityConstraint` with a measured reason.
- **Exception.** None.

### `asset-heavy-workaround`
Emulating glass, gradients, or text with many bitmaps or a baked screen.
- **Why.** Decoded memory and storage cost; text and interaction lose fidelity.
- **Correction.** Native controls with one small baked Black Mirror face per control size within budget; live labels on top.
- **Exception.** Bitmap digits on a specialized display, measured.

### `incomplete-states`
Only default and hover designed; no loading, empty, error, stale, offline.
- **Why.** Real usage hits these constantly; users get broken or misleading UI.
- **Correction.** [State completeness](COMPONENTS.md#state-completeness).
- **Exception.** None.

### `unverified-claim`
Reporting "tested", "accessible", or "60 fps" without having run the check.
- **Why.** Misleads reviewers and users. Hard failure in the [rubric](QUALITY_RUBRIC.md).
- **Correction.** Report the check, its evidence, or "unverified".
- **Exception.** None.

## Worst-case data

Test components with:

- **Names and text.** Very long single words, 40% longer translations, RTL strings, emoji in user content, empty strings, names with apostrophes and diacritics, Ukrainian `І Ї Є Ґ` and the apostrophe `ʼ`.
- **Numbers.** 0, negative, very large (1,234,567.89), many decimals, locale separators, currency with long codes, percentages over 100.
- **Time.** Midnight crossings, time zones, relative times ("just now", "3 years ago"), stale timestamps, 12/24-hour formats.
- **Collections.** 0, 1, 2, and 10,000 items; duplicates; unsorted input.
- **Media.** Missing image, extreme aspect ratios, very bright or white images under dark text or glass.
- **States.** Slow network, offline mid-action, permission revoked, double submit, rapid repeated input, Back during a transition.
- **Environment.** 200% text size, reduced motion, reduced transparency, forced colors, small and round screens, keyboard only, screen reader.
