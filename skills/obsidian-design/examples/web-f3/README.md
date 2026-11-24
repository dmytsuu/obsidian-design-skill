# Web F3 reference

A single HTML file for a fictional running journal, "Stride". It covers three reference cases in one place:

- **Web F3.** Smoked Black Mirror dock, Polished Black action, responsive edge specular, View Transitions for navigation, and a Morph Capsule.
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

Add `?tier=F0`, `F1`, `F2`, or `F3` to force a tier. `Auto` uses a runtime probe: `backdrop-filter` and `document.startViewTransition` give F3, blur alone gives F2, and anything else stays at F1. Without JavaScript the page stays at F1.

## How each tier renders

| Element | F3 | F2 | F1 | F0 |
| --- | --- | --- | --- | --- |
| Mirror Dock | Smoked glass, static edge, pointer specular | Smoked glass, static edge | Solid `#101010` | Solid with `#666666` boundary |
| Mirror Action | Polished `#101010 → #030303`, edge, specular | Polished, static edge | Solid, `#303030` pressed | Solid, `#303030` pressed |
| Morph Capsule | Shared-element morph (350 ms) | Crossfade | Instant | Instant |
| Navigation | View transition, 8 px entry offset | Same | Instant | Instant |

Preferences override the tier: reduced motion keeps only opacity and color transitions and removes specular and morphs; reduced transparency makes glass solid; increased contrast and forced colors remove edges and use solid or system colors. Keyboard-triggered navigation and Start/End are never animated, and Pause/Resume never changes shape.

## Rails and Hotwire

The same markup works as a Rails layout. The parts that matter:

```erb
<%# app/views/layouts/application.html.erb %>
<head>
  <meta name="view-transition" content="same-origin">
  <meta name="turbo-refresh-method" content="morph">
  <meta name="turbo-refresh-scroll" content="preserve">
  <%= stylesheet_link_tag "obsidian", "data-turbo-track": "reload" %>
</head>
<body>
  <main id="main"><%= yield %></main>
  <div class="control-layer" id="control-layer" data-turbo-permanent>
    <nav class="dock mirror smoked" aria-label="Primary" data-controller="specular">
      <%= link_to "Today", today_path, class: "dock-item", "aria-current": (current_page?(today_path) ? "page" : nil) %>
      <%# … %>
    </nav>
  </div>
</body>
```

- `data-turbo-permanent` keeps the dock element, its listeners, and the specular state across Turbo Drive visits. Update `aria-current` in a `turbo:load` listener, because permanent elements are not replaced.
- The `view-transition` meta tag lets Turbo Drive wrap visits in a view transition. The `::view-transition-old(main)` and `::view-transition-new(main)` rules from `index.html` then apply unchanged.
- Morph refreshes keep scroll and focus on broadcast updates; live values in Open Data Rows update in place without a transition.
- Wrap the specular helper in a Stimulus controller so it attaches on `connect` and cleans up on `disconnect`:

```js
// app/javascript/controllers/specular_controller.js
import { Controller } from "@hotwired/stimulus";
import { attachSpecular } from "../obsidian/specular";

export default class extends Controller {
  connect() {
    const tier = document.documentElement.dataset.tier;
    if (tier === "F3") this.detach = attachSpecular(this.element);
  }
  disconnect() {
    this.detach?.();
  }
}
```

## Verification status

| Check | Status |
| --- | --- |
| `obsidian.py lint` on this file | Verified: no findings |
| Script syntax (`node --check` on the extracted script) | Verified |
| Render at 1280 × 860 (Today, Journal) and 375 × 812 (Today) in Chromium | Verified by screenshot; no horizontal overflow at 375 px |
| F0 forced render | Verified by screenshot |
| Computed material at F3 (blur 16 px, smoked alpha 0.68, edge pseudo-element present) | Verified in Chromium |
| Specular attaches on pointer hover and sets `--spec-x` | Verified in Chromium |
| Start → capsule → Pause/Resume → End, timer frozen while paused, focus moves to Pause then back to Start | Verified in Chromium |
| Sheet opens with focus inside, Escape closes, focus returns to the opener | Verified in Chromium |
| Keyboard focus on the selected dock item shows a 2 px white ring with the selection mark | Verified by screenshot |
| Animation timing and smoothness | Not verified: the browser pane was hidden, so frames were throttled |
| Reduced motion, reduced transparency, increased contrast, forced colors at runtime | Not verified: rules parse in CSSOM; the preferences were not emulated |
| Safari, Firefox, screen readers | Not verified |
| Rails/Hotwire integration | Not verified: no Rails application was run |
| Fixel and IBM Plex Mono rendering | Not verified: fonts are not bundled; the page falls back to system fonts |
