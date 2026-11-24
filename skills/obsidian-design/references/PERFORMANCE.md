# Performance

A visual enhancement MUST fit device limits without harming responsiveness, reading, navigation, or battery behavior. Treat the following figures as Obsidian starting budgets. Replace them with measured, tighter values when an app type, target, or SDK requires it.

## Initial budgets

| Area | Initial operating target |
| --- | --- |
| Feedback | Immediate local acknowledgement on the next available frame. Aim for p95 input-to-first-visible response within 100 ms on supported active screens. |
| Web and native motion | Aim for p95 presented frame intervals within one refresh interval during the reference animation on a supported target. Budget approximately 16.67 ms at 60 Hz or 8.33 ms at 120 Hz. Use the actual refresh rate and report missed frames. |
| Web responsiveness | For products with field telemetry, target p75 INP of 200 ms or better and review p75 LCP and CLS with the project's baseline. Report handheld cohorts separately where feasible. |
| Live glass | One live backdrop region per view is the initial budget when blur is verified. Keep its area bounded. Admit additional regions only with measurement and a documented visual need. Avoid nesting. Static Black Mirror controls (gradient face and edge, no sampling) are not live regions and are not limited by this budget. |
| Effect work | At most one scheduled optical update per presented frame. No nonessential repaint loop while idle, hidden, offscreen, or in always-on mode. |
| Constrained views | Start with one or two primary screens and up to 12 simultaneously live widgets for a simple Zepp view where applicable. Include hidden retained widgets in the count. Lower the budget whenever measured stability calls for it. |
| Constrained artwork | Start with one optional 9-slice or small size-specific asset on a focal control. An illustrative budget is 32 KiB packed and 96 KiB decoded all-at-once for optional visual assets. Measure actual compiler output and peak RAM. |
| Wearable redraw | Use event-driven refresh at the app type's permitted cadence. A 30–33 ms active redraw target is illustrative where policy allows. Use the platform's tighter deadline or power allocation for watch-face partial updates. |

For a 256 × 64 asset, a single RGBA8888 buffer is 65,536 bytes. Two buffers require 131,072 bytes before other overhead. Estimate `stride × height × simultaneous buffers`. Compiler formats, palette tables, alignment, textures, decode scratch memory, and buffering can change the result. PNG download size is only the packed cost.

## Rendering and memory rules

- On the web, prefer transform and opacity. Profile paint and composition too. A transform does not guarantee cheap rendering. Keep backdrop regions small and avoid animating blur radius, full-screen filters, or layout of long lists. Use `will-change` only for measured cases and release it promptly.
- Reuse geometry and native controls. Virtualize or recycle long lists when they need it. Coalesce high-frequency updates and avoid allocation or synchronous layout reads in input/animation loops.
- Keep one source of truth. Stop animations, event listeners, sensor sampling, scheduled updates, and expensive graphic work when the platform hides or destroys the relevant screen. Cancel and release GPU/bitmap resources on exit or context loss.
- On constrained wearables, use primitive fills and built-in text. Batch changes to widgets that need them. Avoid creating controls or decoding assets on each tick. Use native cadence and partial redraw only if the app type and target support it. Keep fonts and bitmaps out of the core if their memory or legibility is uncertain.
- Under measured pressure, follow the [material degradation order](ADAPTIVE_FIDELITY.md#material-degradation-order). Remove live optics before static polish. Never pre-emptively remove effects because of the implementation technology or an unmeasured concern.
- In low power or always-on mode, use the platform's approved minimal update path. Eliminate reactive optics and decorative movement. Test pixel coverage and static-element guidance for the actual model and watch-face type.

## Resource budgets

Budgets are device-specific and live in the target's [capability profile](ADAPTIVE_FIDELITY.md#capability-profiles). Obsidian does not define universal hardware limits. A missing budget (`null`) means it has not been established, not that the resource is unlimited.

| Budget | Profile field | Why it matters |
| --- | --- | --- |
| Native widget count | `maxNativeWidgets` | Each widget costs memory and layout on constrained OSes |
| Active UI elements | `maxActiveElements` | DOM or view-tree size drives layout and style cost |
| Asset storage | `maxAssetStorageBytes` | Package size limits on watch stores and firmware |
| Decoded bitmap memory | `maxDecodedBitmapBytes` | `stride × height × buffers`; compressed size is not the cost |
| Font storage | `maxFontStorageBytes` | Custom fonts compete with assets |
| Glyph cache | `maxGlyphCacheBytes` | Large sizes and many scripts multiply cache use |
| Runtime and peak memory | `maxRuntimeMemoryBytes`, `maxPeakMemoryBytes` | Peaks during transitions and cold start cause crashes |
| Render operations | `maxRenderOpsPerFrame` | Draw calls, layers, masks on immediate-mode renderers |
| Concurrent animations | `maxConcurrentAnimations` | Each running tween schedules work |
| Frame and redraw time | `maxFrameTimeMs`, `maxRedrawTimeMs` | Responsiveness |
| Startup time | `maxStartupMs` | Glance tasks fail if launch is slow |
| Background activity | `backgroundActivity` | Battery and platform policy |

`python <skill>/scripts/obsidian.py check-budget --profile p.json --usage usage.json` compares measured or estimated usage against a profile and fails on any exceeded or unestablished budget that an enabled enhancement depends on.

## Widget economy

Treat UI element count as an engineering resource, most of all on constrained devices.

- Prefer open composition (Invisible Containers) over decorative card hierarchies. A card is often three widgets: background, border, shadow.
- Create widgets once per screen. Update only changed properties (text, color, value), and only when the formatted value changes.
- Reuse widgets across states; hide or retarget rather than destroy and recreate on every tick.
- Avoid duplication (a separate widget for each decorative stroke) and nesting deeper than needed.
- Group static rendering into one draw pass or one prebaked layer when the platform makes that cheaper, and measure it.
- Release widgets, timers, sensors, and bitmaps when a screen is destroyed. Suspend timers and animations when hidden or in always-on mode.
- Minimize off-screen rendering. Virtualize long lists.
- Prefer native rendering primitives (system text, fills, arcs) over images of them.
- Canvas or immediate-mode drawing MAY replace widgets when cheaper, but it MUST keep hit testing, focus, and accessible names where the platform supports them.

## Asset baking and font fallbacks

When a target cannot render an effect live, a small static substitute MAY stand in. Interaction and dynamic text stay live.

| Substitute | Replaces | Rule |
| --- | --- | --- |
| Static mirror edge (9-slice or size-specific) | Live specular | One shared asset per control family; normal and pressed pair only if budgeted |
| Pre-rendered gradient strip | Runtime gradients | Smallest repeatable strip, stretched |
| Optimized bitmap icons | Vector icons | Native resolution, palette-aware on MIP; one set per size |
| Shared button background | Per-button images | One asset, tinted or 9-sliced |
| Native solid-color controls | Any of the above | Always the fallback |
| Bitmap digits | Custom numerals on specialized displays | Only digits and required symbols; verify memory |

- Never bake an entire interactive screen into an image.
- Count decoded memory, not compressed size: a 256 × 64 RGBA8888 asset is 65,536 bytes per buffer.
- On LVGL-class renderers, opacity layers, blend modes, masks, transforms, and rounded clipping allocate draw layers; transform layers are full-size. Prefer solid fills and pre-rendered edges.
- **Fonts.** Use platform-native fonts when custom typography is unreliable or unsupported. Subset any shipped font to required glyphs. Verify every required script, including Ukrainian `І Ї Є Ґ` and the apostrophe, on the actual firmware. Compressed bitmap fonts render slower; compress only the largest sizes. Hierarchy must survive the fallback: keep the size and weight steps even when the family changes.

## Verification procedure

1. On the weakest supported real target, capture a trace for cold first render, ten repeat activations, a fast Back or cancellation, dense scroll, and worst supported backdrop. Where relevant, exercise rapid value updates and changed preferences. Record target/browser or firmware, settings, refresh, sample size, and conditions.
2. Record p95 presented frame interval or redraw time, missed frames, peak live widget count, compressed bytes, peak decoded visual bytes, and input response where applicable. Record native memory or power-budget events and compare normal versus fallback.
3. Repeat on the optimized case and with effects disabled. Verify responsiveness under a representative slow network on web, and read the current data accurately in both cases. For wearables use simulator bounds and real hardware measurements, including cold start, repeated screen entry, ambient/outdoor legibility, and wake/sleep.
4. If the implementation misses the budget, remove or shrink optical work, simplify state visuals, reduce allocations, and remeasure. Keep a tested lower tier active while an enhancement is unproven.

Use Chrome/Edge DevTools Performance and Paint tools, Safari Web Inspector, Android Studio/Perfetto, Apple Instruments, or the target wearable tooling and real-device logs as appropriate. [Core Web Vitals thresholds](https://web.dev/articles/vitals) · [Garmin partial redraw guidance](https://developer.garmin.com/connect-iq/connect-iq-faq/how-do-i-get-my-watch-face-to-update-every-second/).
