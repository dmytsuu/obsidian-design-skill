# Materials

Obsidian is not a flat black UI with optional glass. Black Mirror is the signature material of its interactive controls. Every tier from F1 up renders it, with techniques chosen by verified capability. Recipes for each technique are in [Material recipes](MATERIAL_RECIPES.md).

## Surface roles

| Material | Character | Placement |
| --- | --- | --- |
| Void Black | Pure black, opaque | Canvas, media stage, primary content field |
| Solid Black | Near-black with optional deliberate boundary | Rows, cards, dense data, forms, secondary content surfaces |
| Essential Contrast | Opaque, native or direct-drawn primitives | All F0 content and controls, forced colors |
| Black Mirror · Polished | Opaque piano-black face, static gradient, internal reflection, asymmetric edge | Default for every interactive control role from F1 up: primary actions, segmented controls, switches, toolbars, contextual controls |
| Black Mirror · Smoked | Black-tinted live backdrop sampling with static edge | The budgeted live region: usually the floating dock or toolbar |
| Black Mirror · Dynamic | Polished or smoked face whose edge light follows pointer or gesture | Any mirror control on a target with verified `dynamicReflections` |
| Black Mirror · Baked | Polished face rendered to a bitmap asset within the decoded budget | Controls on targets without gradients but with a bitmap budget |
| Liquid Obsidian | Live sampling plus dynamic light, optional rim refraction and shape response | The focal F3 control, such as a transforming dock or recorder |

A matte finish MAY be used on quiet secondary surfaces. Matte means opaque Solid Black without highlights. Obsidian has no matte, grey, or frosted glass; Black Mirror and Liquid Obsidian supersede those earlier Dynamic Glass definitions.

**Where Black Mirror belongs.** Docks, primary actions, segmented controls, switches, floating toolbars, contextual controls, sheet controls, and morphing capsules. It does not belong on content, repeated rows, cards, data grids, long text, or the canvas. Do not flatten controls because one live glass region already exists: static mirror controls cost about as much as solid ones and coexist freely (see [Live and static regions](#live-and-static-regions)). Glass MUST NOT sample another live glass layer.

## Black Mirror

Black Mirror borrows the depth of smoked glass and the finish of polished automotive piano black. The center MUST remain deep and achromatic at rest and while selected. On an already dark backdrop, start with central fills between `#030303` and `#101010`. Directional, asymmetric, thin reflections SHOULD describe curvature and thickness. Keep white highlights local. A continuous light perimeter, a grey face, frosted appearance, large specular sweep, excessive bevel, pervasive glow, or decorative RGB lighting fails the normal-mode material.

| Parameter | Reference |
| --- | --- |
| Tint and opaque fallback | `#000000` tint. `#101010` default solid fallback or `#181818` overlay where necessary. |
| Black opacity | 55–85% for translucent Black Mirror. Start at 68% for a dark ranking dock. Increase tint or switch to solid over light content. |
| Polished Black face | 92–100% black tint. Vertical gradient `#101010` → `#030303` (`material.blackMirror.polishedFaceTop` / `polishedFaceBottom`) establishes thickness. |
| Surface highlight | 2–6% white, applied sparingly near a boundary |
| Internal reflection | A soft band across the upper face at 3–8% white (`internalReflection`, start 6%), fading before the middle |
| Specular edge | Local peaks 15–35% white, fading to a dim baseline. Start at 30% peak for a dark dock. |
| Counter edge | 3–10% white on the side opposite the key light (`edgeCounterPeak`, start 6%) |
| Edge thickness | 0.5–1 CSS px where the renderer resolves it. Use the nearest crisp physical stroke or native equivalent. |
| Backdrop blur | 12–24 CSS px starting range where measured. Start at 16 px for the dock. |
| Saturation | Neutral or inherited with optional restrained desaturation |
| Shadow | Soft, local black separation. Minimal inner glow. No default outer glow. |

### Material model

The model below defines Black Mirror independently of any renderer. Token paths are under `material.blackMirror` in [the canonical tokens](../tokens/obsidian.tokens.json).

| Property | Definition | Black Mirror value | Never |
| --- | --- | --- | --- |
| Base tint | Color mixed over the sampled backdrop | Achromatic `#000000` | Grey, blue, or brand-tinted base |
| Transmission | Share of backdrop luminance that passes through, `1 − opacity` | 0.15–0.45 (Smoked), 0–0.08 (Polished) | A positive luminance floor that lifts black toward grey |
| Surface opacity | Black tint alpha | 0.55–0.85 Smoked, 0.92–1 Polished | Below 0.55 over unknown content |
| Reflectivity | Peak specular added at the edge, as white alpha | 0.15–0.35 local peak, 0.02–0.06 surface sheen | A uniform bright ring |
| Roughness | Spread of the highlight | Low: highlights are thin and crisp (0.5–1 px core, ≤6 px falloff) | Broad soft glow that reads as frosted |
| Edge thickness | Visible rim width | 0.5–1 CSS px, nearest crisp physical stroke | Thick bevels |
| Specular direction | Light angle | Upper-left key at about −120° (0° = right, −90° = top), with a dimmer opposite rim at ≤40% of the key | Symmetric or centered light |
| Highlight intensity by state | Change in peak at interaction | Hover +0.05, pressed +0.08 local, selected unchanged face | Brightening the whole face when selected |
| Optical depth | Perceived thickness from blur, tint, and shadow | Blur 12–24 CSS px, shadow `0 9 32 / 60% black` | Stacked translucent layers |
| Shadow | Separation from canvas | Soft local black, no colored glow, no inner glow | Outer glow, colored halo |
| Backdrop interaction | Behavior over bright content | Increase tint or switch to opaque | Letting a bright backdrop make the face grey |
| State lighting | Light response to input | Local edge only, settles when input stops | Continuous animation at rest |

**Luminance transfer.** Over a backdrop of luminance `L`, Smoked Black Mirror produces approximately `L_face = (1 − a) · L` with no constant term, where `a` is the tint opacity. A material whose transfer has a positive intercept (some system glasses lift black by a constant) is grey glass and fails this recipe. Check by placing the surface over `#000000`: its face must remain within `#000000`–`#101010` before highlights.

The optical edge is decorative. A readable label or symbol and a compact selection mark can supply contrast without brightening the entire border. Give keyboard focus its own visible indicator. If a particular control needs a contrast-bearing full boundary to be identified, prioritize that requirement or use an accessible solid treatment. A full outline MAY appear specifically for keyboard focus or forced colors. Check the actual composite across the label region and expected backgrounds. Use the opaque treatment where a bright backdrop compromises readability or the black face.

### State direction

| State | Treatment |
| --- | --- |
| Idle | Near-black body and subdued edge |
| Hover | Small local edge response on hover-capable input. Retain dark center. |
| Pressed | Short 0.96–0.98 visual scale or state-fill response. Strengthen a local highlight without changing the hit area. |
| Released | Return with controlled damping. Reconcile the visual position with the authoritative state. |
| Selected | Near-black fill, high-contrast label, compact mark, and programmatic selected/current state |
| Focused | Separate visible keyboard or rotary focus geometry, including while selected |
| Disabled | Static toned-down treatment, with reasons readable when provided |
| Busy | Keep label or provide a stable progress label and block duplicate commits |

## Material properties

Seven properties describe a Black Mirror surface. They are independent. Turning one off never turns another off; in particular, disabling dynamic reflection or live blur MUST NOT remove static depth or polish.

| Property | Meaning | Set by | Off means |
| --- | --- | --- | --- |
| Material presence | Which interactive roles carry Black Mirror | `materialPresence` dial ([thresholds](DESIGN_DIALS.md#the-eight-dials)) | Only at forced colors (system colors) or an always-on scene |
| Static reflectivity | Edge, counter edge, internal reflection, gradient face | `reflectivity` dial | Never off from F1 up unless no gradients and no bitmaps exist |
| Dynamic reflectivity | Edge light that tracks pointer or gesture and settles at rest | Verified `dynamicReflections`, F3, `reflectivity` ≥ 6, no reduced motion | Static edge stays at its rest position |
| Optical depth | Perceived thickness from gradient face, shadow, and (if live) blur | `opticalDepth` dial | Never off from F1 up |
| Backdrop sampling | Live blur of the content behind the control | Verified `backdropBlur` and `transparency`, F2+, `opticalDepth` ≥ 5, a live region slot | Polished face replaces the smoked face |
| Refraction | Rim displacement of the sampled backdrop in an 8–16 px band | Verified `refraction`, F3, `opticalDepth` ≥ 8, a live region | Smoked or Liquid face without displacement |
| Material darkness | Face luminance before highlights | Identity: always `#000000`–`#101010` over black | Not adjustable |

`python <skill>/scripts/obsidian.py resolve` reports these properties and a technique per role, for the concept, the runtime, and the result if probes pass.

## Live and static regions

A **live region** samples the backdrop every frame. A **static region** paints a fixed gradient, edge, and shadow, or draws a baked asset. They have very different costs and are budgeted separately.

- One live backdrop region per view is a reasonable initial budget when `backdropBlur` is verified. Measure before adding a second; record it as `maxLiveBlurRegions`.
- Static Black Mirror controls MAY coexist in any number. They do not count against the live region budget.
- Give the live slot to the control with the most content scrolling beneath it: dock, floating toolbar, morph capsule, then contextual control.
- A static control next to a live one keeps the same edge geometry, light angle, and darkness, so the group reads as one material.

## Material fallback contract

Each role keeps the Black Mirror identity as long as the target can draw a gradient or a budgeted bitmap. A fallback keeps the component's purpose, geometry, hit area, labels, and hierarchy. Only the technique changes.

| Tier | Live-slot control (dock, toolbar) | Other interactive controls | Content and rows |
| --- | --- | --- | --- |
| F3 | Liquid Obsidian, or Smoked with dynamic edge | Dynamic Black Mirror (polished face, tracked edge) | Void Black / Solid Black |
| F2 | Smoked Black Mirror with static edge | Polished Black Mirror | Void Black / Solid Black |
| F1 | Polished Black Mirror, or Baked Black Mirror within budget | Polished or Baked Black Mirror | Void Black |
| F0 | Native high-contrast surface (Essential Contrast) | Native control or solid fill with text label | Void Black, system text |
| Forced colors | System colors | System colors | System colors |

- Static Black Mirror always comes before flat black. Solid black controls at F1 or above need a recorded reason: no gradients and no bitmap budget, or the last step of the [degradation order](ADAPTIVE_FIDELITY.md#material-degradation-order).
- Reduced transparency removes live sampling, not polish. Increased contrast makes the face opaque and adds a visible boundary (`color.line.controlBoundary`), and keeps the polished face.
- A fallback MUST NOT substitute a grey surface where deep neutral black is sufficient. `#303030` is a pressed-state fill for F0/F1 solid native controls only.
- A fallback MUST NOT emulate an F3 effect with a stack of bitmaps or a full-screen baked image ([asset baking](PERFORMANCE.md#asset-baking-and-font-fallbacks)). One small baked face per control size is the baked recipe.
- Switching tiers at runtime keeps focus, selection, and scroll position.

## Liquid Obsidian

Liquid Obsidian is the F3 variant of Black Mirror. Its rendering model, layer order, and web techniques are in [Optical engine](OPTICAL_ENGINE.md). It MAY combine optically responsive light, subtle edge refraction, dark backdrop sampling, and shape morphing. Keep the body calm at rest. Tie motion to a pointer, gesture, transform, or explicit state. Make the effect settle when the input stops. Refraction MUST NOT distort live labels, counters, or icons. A native glass surface MAY supply the optics if it preserves the intended dark appearance, state legibility, and system preferences. Apple Liquid Glass is a platform material an implementation can use to realize the Obsidian design. [Apple’s custom glass guidance](https://developer.apple.com/documentation/swiftui/applying-liquid-glass-to-custom-views).

For a web track switch or morphing dock, keep interactive DOM content above the optical plane. Use CSS backdrop treatment and a masked static specular edge as the default implementation. Optional enhancements include gradient light tracking, an SVG filter restricted to a decorative layer, a bounded shader/WebGL treatment, or a native effect. Quantize and coalesce pointer updates to one per frame. Stop updates on leave, cancel, reduced motion, invisibility, and context loss. Keep an opaque effect-free control ready if the compositing surface fails.

## Web reference · Smoked Glass dock

Combine with the navigation markup in [Components](COMPONENTS.md). The base rule is the Polished Black Mirror: it renders wherever gradients work, with no blur. `data-glass="smoked"` upgrades the dock to the live region when the resolver assigns it one. Without blur support, with reduced transparency, or with increased contrast, the dock stays polished; it never drops to a flat fill.

```css
.obsidian-dock {
  position: relative;
  isolation: isolate;
  display: flex;
  flex-wrap: wrap;
  gap: 4px;
  inline-size: fit-content;
  max-inline-size: 100%;
  padding: 4px;
  color: #ededed;
  /* Polished Black Mirror: internal reflection band over a #101010 -> #030303 face */
  background:
    linear-gradient(180deg, rgb(255 255 255 / 6%), transparent 42%),
    linear-gradient(180deg, #101010, #030303);
  border: 1px solid transparent;
  border-radius: 24px;
  box-shadow: 0 9px 32px rgb(0 0 0 / 60%);
}

/* Asymmetric edge: key light upper-left, faint counter edge lower-right */
@supports (mask-composite: exclude) {
  .obsidian-dock::before {
    content: "";
    position: absolute;
    inset: 0;
    border-radius: inherit;
    padding: 1px;
    background: linear-gradient(128deg,
      rgb(255 255 255 / 30%), rgb(255 255 255 / 4%) 36%,
      rgb(255 255 255 / 2.5%) 65%, rgb(255 255 255 / 6%));
    mask: linear-gradient(#fff 0 0) content-box, linear-gradient(#fff 0 0);
    mask-composite: exclude;
    pointer-events: none;
  }
}

/* Live region: smoked face over sampled backdrop; edge unchanged */
@supports (backdrop-filter: blur(16px)) or (-webkit-backdrop-filter: blur(16px)) {
  .obsidian-dock[data-glass="smoked"] {
    background:
      linear-gradient(150deg, rgb(255 255 255 / 4%), transparent 32%),
      rgb(0 0 0 / 68%);
    -webkit-backdrop-filter: blur(16px);
    backdrop-filter: blur(16px);
  }
}

.obsidian-dock a {
  position: relative;
  display: inline-grid;
  align-items: center;
  min-inline-size: 44px;
  min-block-size: 44px;
  padding-inline: 12px;
  border-radius: 20px;
  color: #a0a0a0;
  text-decoration: none;
}
.obsidian-dock a[aria-current="page"] {
  color: #fff;
  background: #101010;
  font-weight: 650;
}
.obsidian-dock a[aria-current="page"]::after {
  content: "";
  position: absolute;
  inset-inline: 0;
  inset-block-end: 4px;
  margin-inline: auto;
  inline-size: 4px;
  block-size: 4px;
  border-radius: 50%;
  background: currentColor;
  pointer-events: none;
}
.obsidian-dock[data-focus-indicator="underline"] {
  --obsidian-focus-outline-style: none;
  --obsidian-focus-decoration: underline;
}
.obsidian-dock a:focus-visible {
  outline: 2px var(--obsidian-focus-outline-style, solid) #fff;
  outline-offset: 2px;
  text-decoration-line: var(--obsidian-focus-decoration, none);
  text-decoration-thickness: 2px;
  text-underline-offset: 2px;
}

/* Live sampling off; polished face and edge stay */
@media (prefers-reduced-transparency: reduce), (prefers-contrast: more) {
  .obsidian-dock[data-glass="smoked"] {
    background:
      linear-gradient(180deg, rgb(255 255 255 / 6%), transparent 42%),
      linear-gradient(180deg, #101010, #030303);
    -webkit-backdrop-filter: none;
    backdrop-filter: none;
  }
}
@media (prefers-contrast: more) {
  .obsidian-dock { border-color: #666666; }
}

@media (forced-colors: active) {
  .obsidian-dock,
  .obsidian-dock[data-glass="smoked"] {
    color: CanvasText;
    background: Canvas;
    border-color: CanvasText;
    -webkit-backdrop-filter: none;
    backdrop-filter: none;
    box-shadow: none;
  }
  .obsidian-dock[data-glass]::before { content: none; }
  .obsidian-dock a { color: LinkText; }
  .obsidian-dock a[aria-current="page"] {
    color: HighlightText;
    background: Highlight;
  }
  .obsidian-dock a[aria-current="page"]::after {
    forced-color-adjust: none;
    background: HighlightText;
  }
  .obsidian-dock a:focus-visible { outline: 2px solid CanvasText; }
}
```

A product-level opaque setting SHOULD remove the `data-glass` attribute so it works independent of media query support; the dock then stays polished. Use `data-focus-indicator="underline"` when it matches the product and passes focus checks. That cue remains separate from the current destination's dot. Add positioning to the enclosing layout, reserve space for the dock, and verify focus visibility. The `68%` tint is an example for a dark backdrop. Test and increase it before using the dock over brighter content.

## Web reference · Polished Black action

Keep the button's input rectangle genuine and move only its visual child. This face uses a dark center, a small inset reflection, and separate focus styling. A bounded F3 effect may move the highlight while this static recipe remains the default.

```html
<button class="polished-action" type="button">
  <span class="polished-action__face">Start recording</span>
</button>
```

```css
.polished-action {
  padding: 0;
  border: 0;
  background: transparent;
  color: #fff;
  border-radius: 24px;
  font: inherit;
}
.polished-action__face {
  position: relative;
  display: grid;
  place-items: center;
  min-block-size: 44px;
  min-inline-size: 44px;
  padding-inline: 20px;
  border-radius: inherit;
  background: #090909;
  background-image: linear-gradient(168deg, #101010, #030303 28%, #080808 82%, #0D0D0D);
  transition: transform 200ms cubic-bezier(0.2, 0, 0, 1);
}
@supports (mask-composite: exclude) {
  .polished-action__face::before {
    content: "";
    position: absolute;
    inset: 0;
    padding: 1px;
    border-radius: inherit;
    background: linear-gradient(132deg,
      rgb(255 255 255 / 25%), rgb(255 255 255 / 4%) 32%,
      transparent 65%, rgb(255 255 255 / 11%));
    mask: linear-gradient(#fff 0 0) content-box, linear-gradient(#fff 0 0);
    mask-composite: exclude;
    pointer-events: none;
  }
}
.polished-action:active:not(:disabled) .polished-action__face {
  background-color: #101010;
  background-image: none;
  transform: scale(0.97);
  transition-duration: 80ms;
}
.polished-action:focus-visible {
  outline: 2px solid #fff;
  outline-offset: 2px;
}
.polished-action:disabled { color: #a0a0a0; }

@media (prefers-reduced-motion: reduce) {
  .polished-action__face { transition: none; }
  .polished-action:active:not(:disabled) .polished-action__face { transform: none; }
}
@media (prefers-contrast: more) {
  .polished-action__face { box-shadow: inset 0 0 0 1px #666666; }
}
@media (forced-colors: active) {
  .polished-action__face { background-image: none; border: 1px solid ButtonText; }
  .polished-action__face::before { content: none; }
  .polished-action:focus-visible { outline-color: CanvasText; }
}
```

Wire the button to a single confirmed recorder action. Use the pending, error, and retry contract in [Components](COMPONENTS.md). This recipe is the default for every interactive control from F1 up; it needs gradients only. Under forced colors the system colors replace it. Solid Black (gradient and edge removed) is used only where the target has neither gradients nor a bitmap budget, or at the last degradation step. For the watch analogue, use one native control with normal and pressed treatments.
