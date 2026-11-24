# Material recipes

Five reference recipes for Black Mirror. Each is defined by layers and values first, so any renderer can realize it. The CSS snippets are one realization, not a requirement. Token paths are under `material.blackMirror` in [the canonical tokens](../tokens/obsidian.tokens.json). Visual references at actual size are in [assets/visual-references](../assets/visual-references/README.md).

Every recipe must stay visibly polished over pure black: a dark face, a crisp asymmetric edge, a faint counter edge, and a soft internal reflection. Every recipe fails if it looks like grey plastic, is too bright, has a thick metallic border, or reads as generic frosted glass.

| Recipe | Fidelity | Live cost | Needs |
| --- | --- | --- | --- |
| [Polished](#1-polished-black-mirror-without-blur) | F1+ | None | `gradients` |
| [Smoked](#2-smoked-black-mirror-with-blur) | F2+ | One live region | `transparency`, `backdropBlur`, live slot |
| [Dynamic](#3-dynamic-black-mirror-with-responsive-edge-lighting) | F3 | Pointer-driven repaint of the edge only | `dynamicReflections` |
| [Liquid Obsidian](#4-liquid-obsidian-with-optional-refraction) | F3 | One live region, optional displacement | Smoked + Dynamic; `refraction` optional |
| [Baked](#5-baked-black-mirror) | F1+ | Decoded bitmap memory | `bitmaps`, `maxDecodedBitmapBytes` |

## Shared layers

From back to front. Every recipe uses all of them; only how each layer is produced changes.

| Layer | Value | Token |
| --- | --- | --- |
| Shadow | `0 9 32` black at 60%, local, no glow | `shadow` |
| Face | Vertical gradient `#101010` → `#030303` (opaque), or black at 68% over a blurred backdrop (smoked) | `polishedFaceTop`, `polishedFaceBottom`, `smokedOpacity` |
| Internal reflection | White 6% at the top fading to 0 by 40–45% of the height | `internalReflection` |
| Key edge | 1 px rim, white 30% at the upper-left (−120°), falling to 4% by 36% of the perimeter | `edgePeak`, `lightAngle`, `edgeThickness` |
| Counter edge | White 6% at the lower-right, never brighter than 40% of the key | `edgeCounterPeak` |
| Content | Labels and icons at full contrast, never distorted | — |

Over `#000000` the face stays within `#000000`–`#101010` before highlights. The edge is thin and local: no continuous bright ring, no bevel, no glow.

## 1. Polished Black Mirror without blur

The default for every interactive control from F1 up. Costs one gradient and one masked stroke, the same order as a solid fill. Use it for primary actions, segmented controls, switches, toolbars, sheet controls, and as the static partner of a live region.

```css
.mirror-polished {
  position: relative;
  background:
    linear-gradient(180deg, rgb(255 255 255 / 6%), transparent 42%),
    linear-gradient(180deg, #101010, #030303);
  box-shadow: 0 9px 32px rgb(0 0 0 / 60%);
}
.mirror-polished::before {           /* key edge + counter edge */
  content: ""; position: absolute; inset: 0; border-radius: inherit; padding: 1px;
  background: linear-gradient(128deg, rgb(255 255 255 / 30%), rgb(255 255 255 / 4%) 36%,
    rgb(255 255 255 / 2.5%) 65%, rgb(255 255 255 / 6%));
  mask: linear-gradient(#fff 0 0) content-box, linear-gradient(#fff 0 0);
  mask-composite: exclude; pointer-events: none;
}
```

Native: a two-stop vertical gradient brush on a rounded shape, a second top-weighted gradient for the internal reflection, and a 1 px angular or linear gradient stroke. Increased contrast adds a 1 px `color.line.controlBoundary` stroke and keeps the face.

## 2. Smoked Black Mirror with blur

The live region. Samples and blurs what scrolls beneath, then darkens it. Use it on one control per view, usually the dock or floating toolbar.

| Parameter | Value |
| --- | --- |
| Backdrop blur | 16 px (12–24) |
| Black tint | 68% (55–85%). Raise toward 85% over bright content. |
| Internal reflection | 4% at 150°, gone by 32% |
| Edge | Same key and counter edge as Polished |

```css
.mirror-smoked {
  background: linear-gradient(150deg, rgb(255 255 255 / 4%), transparent 32%), rgb(0 0 0 / 68%);
  backdrop-filter: blur(16px);
}
```

Luminance transfer is `L_face = (1 − a) · L` with no constant term, so it stays black over black. Over brighter content raise `a` toward 0.85. If even 0.85 lifts the face above `#101010` (near-white backdrops: `0.15 · L > 0.063` when `L > 0.42`), render that region with the Polished face instead. Fallback: the Polished recipe with the same geometry. Never a flat fill.

## 3. Dynamic Black Mirror with responsive edge lighting

Polished or Smoked, plus an edge highlight that follows the pointer or touch point and settles back to the −120° rest position when input stops. Only the edge layer moves; the face never brightens.

- Requires verified `dynamicReflections` (for example a fine pointer, or direct touch with a platform API), F3, `reflectivity` ≥ 6, and no reduced motion.
- Coalesce updates to one per frame. Stop on leave, cancel, hidden document, and reduced motion. Implementation: `attachSpecular` in [Optical engine](OPTICAL_ENGINE.md#o2o3-baseline-all-modern-engines).
- The tracked hotspot is a radial gradient of white 35% at most, 60–90 px radius, masked to the 1 px rim.
- Hover raises the local peak by about +0.05; press by +0.08. Selection never brightens the face.

Fallback: the static key edge of recipe 1 or 2.

## 4. Liquid Obsidian with optional refraction

The focal F3 control: Smoked face plus Dynamic edge plus shape response (capsule ↔ panel morph), with optional rim refraction.

| State | Rendering |
| --- | --- |
| Idle | Smoked face, static key edge at rest, calm. No idle animation. |
| Interactive | Edge tracks input; on morph, the shape interpolates with an interruptible spring and the edge follows the new outline. |
| Refraction (optional) | Displace the sampled backdrop within an 8–16 px rim band only. Needs verified `refraction` and `opticalDepth` ≥ 8. Chromatic dispersion stays 0. |

Labels, icons, and counters are above the optical plane and never refracted. Degrade in this order: refraction, then backdrop displacement, then tracked reflection, leaving Smoked; then Polished. See [Optical engine](OPTICAL_ENGINE.md).

## 5. Baked Black Mirror

For targets that draw bitmaps but not gradients, or where a measured budget favors a decoded asset over runtime gradients. Render recipe 1 offline at each control size and state (rest, pressed), at the target's pixel density, and draw it under live labels.

- Count every decoded variant against `maxDecodedBitmapBytes`. Prefer one nine-slice or one capsule image per size.
- Keep labels, values, and focus as live drawing; never bake text.
- Match the target's color format: dither the face gradient on RGB565 and similar displays so the `#101010` → `#030303` ramp does not band.
- On memory-in-pixel or 8-color displays the ramp cannot survive; use F0 Essential Contrast instead.

Fallback: Solid Black with the same geometry, only when no bitmap budget exists.

## Correct and incorrect

| Check | Correct | Incorrect |
| --- | --- | --- |
| Face over `#000000` | Max channel ≤ 16 (`#101010`) | Grey face (`#2a2a2a` and up): "grey plastic" |
| Edge | 1 px, 30% peak at upper-left, fades by a third of the perimeter | 2–4 px uniform white ring, or metallic bevel |
| Brightness | Highlights cover < 10% of the face | Large sheen, bright top half |
| Blur | Dark smoke: content shapes visible, values crushed | Light frosted panel (white tint over blur) |
| Without blur | Polished gradient, edge, reflection all present | Flat `#101010` rectangle on a capable target |

Run `python <skill>/scripts/obsidian.py lint` on CSS to catch grey glass and light perimeters automatically.
