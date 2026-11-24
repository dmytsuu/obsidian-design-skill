# Web F3 reference

A single HTML file for a fictional running journal, "Stride". It covers three reference cases in one place:

- **Web F3.** One live region (the Smoked Black Mirror dock) next to several static Black Mirror controls: the Polished action, the Morph Capsule, a segmented control in the splits sheet, and a switch in Plan. Responsive edge specular and View Transitions for navigation.
- **Data-rich.** Hero Metric, Instrument Bar, Open Data Rows, a single-series chart with a text alternative, and a Floating Sheet.
- **Content-rich.** The Journal view uses Editorial Canvas: asymmetric grid, display headline, lede, pull figure, and a 64ch measure.

Every value comes from [`tokens/generated/obsidian.css`](../../tokens/generated/obsidian.css).

## Run

Serve the skill folder so the token stylesheet resolves:

```sh
cd <skill>
python -m http.server 8765 --bind 127.0.0.1
# open http://127.0.0.1:8765/examples/web-f3/index.html
```

Add `?tier=F0`, `F1`, `F2`, or `F3` to force a tier. `Auto` uses a runtime probe: `backdrop-filter` and `document.startViewTransition` give F3, blur alone gives F2, and anything else stays at F1. Without JavaScript the page stays at F1, which is already the Polished Black Mirror.

## How each tier renders

| Element | F3 | F2 | F1 | F0 |
| --- | --- | --- | --- | --- |
| Mirror Dock (live region) | Smoked, static edge, pointer specular | Smoked, static edge | Polished `#101010 → #030303`, internal reflection, edge | Solid with `#666666` boundary |
| Mirror Action, Morph Capsule, segmented control, switch | Polished, edge, pointer specular on hover | Polished, static edge | Polished, static edge; pressed adds a top highlight | Solid, `#303030` pressed |
| Morph Capsule transition | Shared-element morph (350 ms) | Crossfade | Instant | Instant |
| Navigation | View transition, 8 px entry offset | Same | Instant | Instant |

Only the dock samples the backdrop. Every other mirror control is static and does not count against the live region budget.

Preferences override the tier without flattening the material: reduced motion keeps only opacity and color transitions and removes specular and morphs; reduced transparency turns the smoked dock into the polished face and keeps every edge; increased contrast keeps the opaque polished face, adds a `#666666` boundary, and removes tracked light; forced colors use system colors. Keyboard-triggered navigation and Start/End are never animated, and Pause/Resume never changes shape.

## Integrating in any architecture

The page is plain HTML, CSS, and one script. The same identity must result whether it is served as static files, rendered on a server, rendered on the client, or embedded in a native shell. What carries over:

- **Persistent control layer.** Keep `.control-layer` (dock and session) as a stable element across navigations and partial updates so its focus, live region, and specular listeners survive. Update `aria-current` from the real route after each navigation.
- **Transitions.** The `@view-transition { navigation: auto; }` rule and the `::view-transition-old(main)` / `::view-transition-new(main)` rules work for cross-document navigation; `document.startViewTransition` covers same-document updates. Either is optional; without them, changes are instant.
- **Live values.** Update only the value elements in Open Data Rows; never animate them.
- **Behaviors.** `attachSpecular` returns a cleanup function. Call it whenever the element leaves the document, whatever mounts and unmounts it.
- **Material.** The polished mirror is pure CSS and needs no script. The tier probe only adds live sampling and specular.

## Verification status

| Check | Status |
| --- | --- |
| `obsidian.py lint` on this file | Verified: no findings |
| Script syntax (`node --check` on the extracted script) | Verified |
| Render at 1280 × 860 (Today, Journal) and 375 × 812 (Today) in Chromium | Verified by screenshot; no horizontal overflow at 375 px |
| F0 forced render | Verified by screenshot |
| Computed material at F3 (blur 16 px, smoked alpha 0.68, edge pseudo-element present) | Verified in Chromium (2.0) |
| F1 renders Polished Black Mirror (gradient face, reflection band, edge) with no backdrop filter | Verified in Chromium (2.1) |
| Exactly one live region (the dock) at F3 | Verified in Chromium (2.1) |
| Segmented control (pace / split time) and switch behavior and names | Verified in Chromium by DOM interaction (2.1) |
| Specular attaches on pointer hover and sets `--spec-x` | Verified in Chromium |
| Start → capsule → Pause/Resume → End, timer frozen while paused, focus moves to Pause then back to Start | Verified in Chromium |
| Sheet opens with focus inside, Escape closes, focus returns to the opener | Verified in Chromium |
| Keyboard focus on the selected dock item shows a 2 px white ring with the selection mark | Verified by screenshot |
| Animation timing and smoothness | Not verified: the browser pane was hidden, so frames were throttled |
| Reduced motion, reduced transparency, increased contrast, forced colors at runtime | Not verified: the preferences were not emulated; the 2.1 polished-preserving rules were not rendered |
| Safari, Firefox, screen readers | Not verified |
| Fixel and IBM Plex Mono rendering | Not verified: fonts are not bundled; the page falls back to system fonts |
