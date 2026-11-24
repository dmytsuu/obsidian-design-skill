# Web and PWA

For a redesign or mockup of an existing page, start from the shipped theme and shared components. Reuse the product's semantic CSS variables when they are available. Map Obsidian values to missing roles once in the theme or mockup. Check the [redesign inventory](DESIGN_REVIEW.md#before-redesigning-an-existing-screen) and [focus requirements](ACCESSIBILITY.md) before styling the states.

| Need | Preferred implementation | Fallback |
| --- | --- | --- |
| Same-document navigation or state swap | View Transition API with an actual synchronous DOM update or an awaited framework commit | Immediate semantic DOM update |
| Multi-page route change | Same-origin CSS navigation opt-in in both documents where supported | Normal link and document navigation |
| Control state, interruption | CSS transitions and Web Animations API (WAAPI) for sequences; use transforms and opacity | Native focus, press style, and immediate state |
| Context layer | Popover API for appropriate nonmodal UI, HTML dialog for modal interaction, CSS Anchor Positioning where supported | Native layout or positioned solid element, with equivalent keyboard and dismissal semantics |
| Drag and scrolling | Pointer Events, pointer capture after intent where appropriate, CSS Scroll Snap where it helps | Native scroll and labeled alternatives for drag actions |
| Glass and charts | CSS backdrop filter and masks, SVG for data or contained vector effects, variable fonts as verified | Opaque shell, simple primitives, system fonts |
| Complex choreography | Motion or GSAP when native tools would materially complicate a justified interaction | Direct state changes and a reduced-motion path |

Do not intercept ordinary links solely for animation. Skip cross-origin transitions and respect browser and framework lifecycle. Enable same-document View Transitions only if the feature exists and motion is wanted. For normal same-origin multi-document navigation where appropriate, CSS can opt in using `@view-transition { navigation: auto; }` in participating documents. Named elements MUST be unique within each captured state. When both sides share a name, match the same logical object. Avoid naming every row by default. [CSS View Transitions Level 2](https://www.w3.org/TR/css-view-transitions-2/) · [CSS View Transitions Level 1](https://www.w3.org/TR/css-view-transitions-1/).

For custom transitions, resolve accessibility focus and updates in the real DOM. The snapshot layer is visual feedback. Gate effects with CSS support, user preferences, and the profile. Preserve no-JS or unsupported-browser navigation when the product has such a baseline. A service worker or offline route MUST maintain correct error and stale states.

## Same-document example · switch a panel

Let the existing router or component state own the update. Use a transition only when the update can be applied within its callback. If the router already manages View Transitions, use that integration. Read the motion preference at action time.

```js
export function renderWithTransition(update) {
  const reducedMotion = matchMedia("(prefers-reduced-motion: reduce)").matches;
  if (
    reducedMotion ||
    document.visibilityState !== "visible" ||
    typeof document.startViewTransition !== "function"
  ) {
    return Promise.resolve().then(update);
  }

  const transition = document.startViewTransition(update);
  return transition.updateCallbackDone;
}
```

Pass a callback that changes the actual DOM or resolves after the view commits. For a tab switch, the callback updates the selected state and panel together. Keep the tab trigger focused during an ordinary peer switch. The returned promise represents the update, so app state and feedback can proceed while the visual transition settles. Handle update errors through the existing flow. If a new action supersedes a pending request, discard its stale result before rendering.

## Cross-document example · shared card to details

Use a real link. Load the CSS on both same-origin documents. Apply the shared class to at most one element in each captured document, and only to the same logical item. For a targeted collection with many shared items, use distinct CSS-safe names and avoid naming large repeated lists by default.

```html
<!-- Collection page -->
<a class="featured-item" href="/items/featured">View featured item</a>

<!-- /items/featured -->
<header class="featured-item">
  <h1>Featured item</h1>
</header>
```

```css
@media (prefers-reduced-motion: no-preference) {
  @view-transition { navigation: auto; }

  .featured-item { view-transition-name: featured-item; }

  ::view-transition-old(root) {
    animation: obsidian-exit 180ms cubic-bezier(0.3, 0, 1, 1) both;
  }
  ::view-transition-new(root) {
    animation: obsidian-enter 280ms cubic-bezier(0.2, 0, 0, 1) both;
  }
  ::view-transition-group(featured-item) {
    animation-duration: 350ms;
    animation-timing-function: cubic-bezier(0.2, 0, 0, 1);
  }
}

@keyframes obsidian-exit {
  to { opacity: 0; }
}
@keyframes obsidian-enter {
  from { opacity: 0; }
}
```

Keep standard link behavior for new tabs, modifier keys, navigation errors, and unsupported browsers. Let history restore scroll on Back. If the application handles route state itself, use its verified direction and restoration signals. Test direct loading, a scrolled Back visit, focus and heading announcements, and an interrupted transition. Use the normal destination immediately if no transition is available.

## Tracker dock

Use semantic route links and derive `aria-current="page"` from the real URL or route. Compose the markup from [Components](COMPONENTS.md) with the solid-first CSS in [Materials](MATERIALS.md). Test readable text and a visible current marker over typical and bright content. Reserve layout and scroll space for a fixed dock. Use an opaque surface when user preferences, backdrop contrast, or measured rendering cost require it.

## Rails and Hotwire

Obsidian works with server-rendered HTML first. Every link and form works without JavaScript; Turbo and Stimulus enhance.

- **Persistent shell.** Mark the Mirror Dock and Morph Capsule containers with `data-turbo-permanent` and a stable `id` so they survive Turbo Drive visits without re-rendering or losing state.
- **Current destination.** Render `aria-current="page"` on the server from the request path. A Stimulus controller updates it on `turbo:load` for client-driven visits.
- **Navigation transitions.** Use same-origin cross-document View Transitions with `@view-transition { navigation: auto; }` in both documents, gated by `prefers-reduced-motion`. Give `view-transition-name` only to the one shared object per page.
- **Refreshes.** For in-place updates after form submissions, use Turbo page refreshes with morphing (`<meta name="turbo-refresh-method" content="morph">`) and scroll preservation (`<meta name="turbo-refresh-scroll" content="preserve">`). Morphing keeps focus and form state where element identity is stable.
- **Streams.** Turbo Stream updates to live values replace only the value element, keep tabular numerals, and never animate critical data.
- **Stimulus.** One controller per behavior: `press` (pressed state and cancel), `specular` (optional F3 highlight), `sheet` (drag and dismissal), `fidelity` (sets `data-glass` and `data-fidelity` on `<html>` from probes and preferences). Disconnect cleans up listeners, timers, and animation frames.
- **Forms.** Keep native validation messages associated with fields. Disable submit only while the request is in flight (`turbo:submit-start` / `turbo:submit-end`).

Verify with JavaScript disabled, with a slow network, and with Back after a morph refresh.

## Interface correctness checks

Run these on every web audit in addition to [Accessibility](ACCESSIBILITY.md). They complement visual review.

| Area | Check |
| --- | --- |
| Interaction | Every flow works by keyboard. No dead zones: anything that looks interactive is. `touch-action: manipulation` on controls. Drag disables text selection and makes the rest of the page inert while dragging. |
| Links and state | Navigation uses real links. URL holds shareable state (filters, tabs, selection). Back and Forward restore scroll. |
| Loading | Buttons keep their label while pending and add a progress cue. Menu items that open further input end with an ellipsis. Reserve space for async content to avoid layout shift. |
| Overlays | `overscroll-behavior: contain` on sheets and dialogs. Focus contained and restored. |
| Forms | Labels on every control. Submit enabled until submission starts. Errors next to fields; focus first error on submit. Inputs ≥16 CSS px on mobile. `autocomplete` and `spellcheck` set intentionally. Warn on unsaved changes. |
| Content | Accurate `<title>`. Skip link and ordered headings. `scroll-margin-top` for anchored headings below a fixed header. Locale-aware number, date, and currency formats. `translate="no"` on product names and code. |
| Theme | `<meta name="theme-color" content="#000000">` and `color-scheme: dark` so browser UI and form controls match Void Black. Native `<select>` has explicit background and text colors. Text selection, caret, scrollbars, and focus rings are themed from tokens. |
| Performance | Explicit image dimensions. Preload critical fonts. Virtualize long lists. Animate transform and opacity; avoid animating blur radius or layout. Measure with CPU and network throttling. |
| Contrast | WCAG 2.2 AA is the gate. APCA MAY be reported as advisory. |
