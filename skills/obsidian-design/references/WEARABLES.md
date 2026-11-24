# Wearable and constrained targets

Choose the platform and app type before selecting visual treatments. Record model, firmware, display, input, and the weakest target in [Adaptive fidelity](ADAPTIVE_FIDELITY.md). Use native controls and direct rendering as the baseline. Preserve the reading, units, status, and essential actions across tiers.

## Wear OS and watchOS

On Wear OS, use the platform's Material 3 components (for example `TransformingLazyColumn` where beneficial), rotary input, native edge-aware actions, and supported haptics. On watchOS, use native navigation, watch controls, Digital Crown scrolling, and restrained system transitions. Preserve the platform's Back/dismiss gesture and test it around custom drags. A compact menu or dedicated details view SHOULD replace a wide dock. One live optical effect is enough on an active watch screen; controls keep the polished or baked mirror within budget. In low power or always-on, use the platform's minimal supported representation. [Wear OS Material 3 migration](https://developer.android.com/training/wearables/compose/migrate-to-material3) · [Apple platform glass adoption](https://developer.apple.com/documentation/technologyoverviews/adopting-liquid-glass).

For constrained device APIs, see [Zepp OS](ZEPP_OS.md) or [Garmin Connect IQ](GARMIN_CONNECT_IQ.md). Keep capabilities and resource evidence specific to each model and application type.

## Fitness bands

Bands use the `narrow-band` [layout profile](LAYOUT_PROFILES.md). Show one reading per screen with its unit below and a freshness cue. Use the largest legible system numerals. Move secondary facts to the next screen instead of shrinking them. Expect less memory and storage than watches; start from the [band example profile](../profiles/band-narrow-f0.json) and measure. F0 is the default.

## Other constrained targets

For embedded displays, older wearables, limited game/device overlays, and portable tools, choose Core until the profile supports enhancements. Keep labels and current values stable, prioritize button or key navigation, choose assets at native resolution, and limit redraw to changed information where supported. Preserve the same task and semantic states with the local primitives. Never infer support from a visually similar product or another device in the series.

## Embedded displays and LVGL

LVGL (v9.x, MIT) is a common renderer for MCU displays. Facts below come from its documentation; verify against the version in use.

- **Render mode.** Partial rendering with draw buffers of at least 1/10 of the screen is the documented recommendation for memory-limited devices. Direct and full modes need full-size buffers.
- **Refresh.** The default refresh period is 33 ms (`LV_DEF_REFR_PERIOD`). Invalidate only changed widgets.
- **Expensive styles.** Opacity layers (`opa_layered`), blend modes, bitmap masks, transforms, and rounded clipping allocate draw layers; transform layers are full-size and not chunked. Gradients default to two stops (`LV_GRADIENT_MAX_STOPS`). Shadows use blur. Obsidian F0/F1 on LVGL uses solid fills, a 1 px divider, and system text.
- **Fonts.** Built-in bitmap fonts at 1–8 bpp, subset by glyph range with the font converter. Compressed fonts render about 30% slower. Tiny TTF and FreeType render vector fonts at runtime at a memory cost.
- **Images.** The image cache (`LV_CACHE_DEF_SIZE`) defaults to 0; cached images keep decoded RAM. Budget decoded size.
- **Input.** Pointer, keypad, encoder, and button input devices with focus groups. Encoder and keypad layouts need a visible focus state on every control.
- **Measurement.** `LV_USE_PERF_MONITOR` (FPS, CPU, render time) and `LV_USE_MEM_MONITOR` (used, peak, fragmentation). Record both in the review.

Obsidian mapping: Void Black screen background, `#101010` control fill with `#303030` pressed fill (F0/F1 solid controls only), white primary text, `#A0A0A0` secondary, accent only for the one primary action or critical state. Generated C constants: `tokens/generated/obsidian_tokens.h`.
