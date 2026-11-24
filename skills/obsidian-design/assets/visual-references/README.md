# Black Mirror visual references

Actual-size references for the [material recipes](../../references/MATERIAL_RECIPES.md). Every image is 640 × 360 px at a device pixel ratio of 1, so one image pixel is one CSS pixel. View at 100% zoom; do not scale them up when comparing.

| Reference | Image | Shows |
| --- | --- | --- |
| Black Mirror on pure black | [on-black.png](png/on-black.png) | Polished, Smoked, and Dynamic faces over `#000000`, plus a round button, pill, segmented control, and switch |
| Black Mirror over scrolling content | [over-content.png](png/over-content.png) | The live Smoked dock over media and dense rows |
| Polished controls without blur | [without-blur.png](png/without-blur.png) | F1 and reduced-transparency rendering: every control static, gradients only |
| Liquid Obsidian, idle and interactive | [liquid.png](png/liquid.png) | Rest-angle light versus a tracked edge highlight and rim band |
| Correct versus incorrect | [correct-incorrect.png](png/correct-incorrect.png) | Polished and Smoked versus grey frosted glass, grey plastic, and flat black |
| F3, F2, F1, F0 | [degradation.png](png/degradation.png) | One action at each tier over the same backdrop |
| Multiple static controls with one live region | [one-live-many-static.png](png/one-live-many-static.png) | One Smoked dock with static Polished toolbar, segmented control, switch, and action |

The source is [index.html](index.html). Open it served from the skill folder (for example `python -m http.server` in `<skill>`) to see all panels on one page; `?ref=<id>` shows one panel alone. It uses only [generated tokens](../../tokens/generated/obsidian.css) and the recipes.

## Measured values

Sampled from the PNGs (sRGB, 8-bit):

| Sample | Value | Expected |
| --- | --- | --- |
| Polished face, top (internal reflection band) | `#1A1A1A` | Highlight above the face; fades by 42% of the height |
| Polished face, middle | `#090909` | Within `#000000`–`#101010` |
| Polished face, bottom | `#030303` | `polishedFaceBottom` |
| Smoked face over `#000000` | `#000000` | No constant term in the luminance transfer |
| Smoked face at 85% over bright media | `#111314` | Near the `#101010` limit; brighter backdrops switch that region to Polished |
| Grey glass (incorrect) | `#9DA3A3` | Fails: far above `#101010` |
| Grey plastic (incorrect) | `#2B2B2B` | Fails: grey face and thick light border |

## How they were made

Rendered with a locally installed Chromium-based browser in headless mode at device scale factor 1, then cropped to the 640 × 360 viewport. Fixel and IBM Plex Mono are not bundled, so labels use system fallback fonts. The rim refraction in the Liquid reference is a static approximation (an inset rim glow), not a live displacement filter. The baked recipe is described in the recipes but not shown here, because a baked face is a target-specific asset.

Regenerate after changing material tokens or recipes, and compare the new images against these before accepting the change.
