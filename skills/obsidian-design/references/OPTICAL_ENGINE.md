# Optical engine · Liquid Obsidian

Liquid Obsidian is the F3 optical extension of [Black Mirror](MATERIALS.md#black-mirror). Every live capability here is optional. The component MUST be complete and correct with all of them disabled, and with them disabled it still renders the static Polished Black Mirror wherever gradients or a baked asset are available. Recipes: [Material recipes](MATERIAL_RECIPES.md).

## Reference layer model

A conceptual stack from back to front. Implementations MAY merge layers. They MUST keep the order of effects.

| # | Layer | Role | Owner |
| ---: | --- | --- | --- |
| 1 | Underlying content | Whatever scrolls beneath | Product |
| 2 | Backdrop sampling and optics | Blur, optional rim refraction | Renderer |
| 3 | Achromatic tint | Black at the material's opacity. Sets the dark face. | Material |
| 4 | Optical edge geometry | Rim mask from the shape's signed distance field | Material |
| 5 | Specular reflections | Directional key highlight plus dim opposite rim | Material |
| 6 | Interactive content | Labels, icons, values, focus ring. Never distorted. | Component |

Layer 6 always sits above the optical plane in hit testing and in paint order. Refraction, if present, applies only to layer 2 within the rim band.

## Capability ladder

Each step requires the previous one, its own verified capability flags, budget, and preference checks. Stop at the first failure and use the fallback. O1 is the identity floor for every interactive control from F1 up; only O2 and above are budgeted as live work.

| Step | Effect | Requires | Fallback |
| --- | --- | --- | --- |
| O0 | Solid Black face, label, focus | `solidFills` | — |
| O1 | Polished Black Mirror: gradient face, internal reflection, asymmetric key and counter edge | `gradients` or a budgeted baked asset | O0 |
| O2 | Smoked tint + backdrop blur on the live region | `transparency`, `backdropBlur`, a live region slot (initial budget 1), no reduced transparency or increased contrast | O1 |
| O3 | Responsive specular: highlight follows pointer or gesture, settles at rest | `dynamicReflections`, fine pointer or direct touch, no reduced motion | O2 with static edge |
| O4 | Rim refraction in a band of 8–16 px at the edge | `refraction`, measured frame budget, small surface area | O3 |
| O5 | Shape morph between states (capsule ↔ panel) | `shapeMorph`, `interruptibleMotion` | Crossfade or instant swap |

O2 applies to the live region only (one per view by default). O3 MAY apply to every mirror control, because only the hovered or touched control repaints its edge. O4 and O5 are reserved for one focal control per view, such as a Mirror Dock or a Morph Capsule.

Under measured pressure, step down in the [material degradation order](ADAPTIVE_FIDELITY.md#material-degradation-order): O4 off, displacement off, O3 off, fewer O2 regions, O2 to O1, O1 to a baked O1 asset, and only then O0.

## Web implementation

### O2–O3 baseline (all modern engines)

Use the Smoked Glass recipe in [Materials](MATERIALS.md#web-reference--smoked-glass-dock). Add responsive specular by moving a gradient origin through CSS custom properties. Coalesce updates to one per frame. Stop on leave, cancel, hidden document, and reduced motion.

```js
export function attachSpecular(surface) {
  const motion = matchMedia("(prefers-reduced-motion: reduce)");
  const fine = matchMedia("(pointer: fine)");
  let frame = 0, x = 0, y = 0;

  function paint() {
    frame = 0;
    surface.style.setProperty("--spec-x", `${x}px`);
    surface.style.setProperty("--spec-y", `${y}px`);
  }
  function onMove(event) {
    if (motion.matches || !fine.matches) return;
    const box = surface.getBoundingClientRect();
    x = event.clientX - box.left;
    y = event.clientY - box.top;
    if (!frame) frame = requestAnimationFrame(paint);
  }
  function reset() {
    if (frame) cancelAnimationFrame(frame);
    frame = 0;
    surface.style.removeProperty("--spec-x");
    surface.style.removeProperty("--spec-y");
  }
  surface.addEventListener("pointermove", onMove);
  surface.addEventListener("pointerleave", reset);
  surface.addEventListener("pointercancel", reset);
  document.addEventListener("visibilitychange", () => document.hidden && reset());
  return () => {
    reset();
    surface.removeEventListener("pointermove", onMove);
    surface.removeEventListener("pointerleave", reset);
    surface.removeEventListener("pointercancel", reset);
  };
}
```

The CSS reads `--spec-x` and `--spec-y` in a radial gradient on the masked edge pseudo-element only, with a default position at the upper-left key light. The face never brightens. Working example: [examples/web-f3](../examples/web-f3/index.html).

### O4 rim refraction (Chromium only, optional)

Refraction on the web uses an SVG filter graph: a displacement map generated from the shape's signed distance field, a surface-height profile, and a refraction index, fed to `feDisplacementMap`.

- `backdrop-filter: url(#filter)` currently works only in Chromium-based engines. Gate on a feature probe and a product allowlist, not on the user agent alone.
- The cross-browser alternative refracts a painted copy of the backdrop. It doubles paint work and needs synchronization with scrolling. Obsidian does not recommend it for production.
- Reported engine issues: WebKit caches filter output per filter id; `feImage` maps load asynchronously; displacement `scale` converts differently per engine; very large filtered areas tile or disappear; video does not enter the SVG filter pipeline in WebKit. Set `color-interpolation-filters="sRGB"`.
- Keep the refracted band at the rim (8–16 px). Never refract labels, icons, counters, or the page.
- Chromatic dispersion is not part of the Obsidian look. Keep it at 0.
- Disable under reduced transparency, increased contrast, forced colors, coarse-pointer-only devices, or a missed frame budget.

### WebGL

A WebGL backend MAY render glass over video or large media at F3 when profiling supports it. It MUST NOT be required by any component, and it MUST release its context on hide and handle context loss by falling back to O2.

## Native implementation

| Platform | Approach | Check |
| --- | --- | --- |
| Apple (iOS/iPadOS/macOS with system glass APIs) | Use the system glass effect on the control layer with a black tint and grouped containers. Verify that the result keeps the Black Mirror face dark over light content; increase tint or use a solid surface if it greys. | Availability check against the installed SDK. Reduce Transparency and Increase Contrast paths. |
| Android | No system backdrop material. Default to Polished Black Mirror (O1) on every control. Live blur needs verified `RenderEffect` blur on a captured layer or an equivalent; measure on the weakest device before assigning a live region. | Frame time trace, API level. |
| Windows | Mica or Acrylic only where the dark result stays near-black; otherwise solid. | Contrast and focus under high contrast mode. |
| Wearables and embedded | O1 where gradients or a baked asset fit the budget; O0 otherwise. | Decoded memory, redraw time. |

## Acceptance

- Over `#000000`, the face of any Black Mirror tier stays within `#000000`–`#101010` before highlights.
- Over the brightest expected content, label contrast passes 4.5:1 at the least favorable sample point, or the surface switches to opaque.
- At rest for 1 s, no optical property changes (no idle repaint).
- With all optical steps disabled, the component behaves identically.
- With live steps (O2 and above) disabled on an F1+ target, the control still shows the O1 polished face, key edge, and counter edge.
