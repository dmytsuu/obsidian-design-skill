# Performance

A visual enhancement MUST fit device limits without harming responsiveness, reading, navigation, or battery behavior. Treat the following figures as Obsidian starting budgets. Replace them with measured, tighter values when an app type, target, or SDK requires it.

## Initial budgets

| Area | Initial operating target |
| --- | --- |
| Feedback | Immediate local acknowledgement on the next available frame. Aim for p95 input-to-first-visible response within 100 ms on supported active screens. |
| Web and native motion | Aim for p95 presented frame intervals within one refresh interval during the reference animation on a supported target. Budget approximately 16.67 ms at 60 Hz or 8.33 ms at 120 Hz. Use the actual refresh rate and report missed frames. |
| Web responsiveness | For products with field telemetry, target p75 INP of 200 ms or better and review p75 LCP and CLS with the project's baseline. Report handheld cohorts separately where feasible. |
| Glass | Default to one live blur region per screen or one native glass group. Keep blur area bounded. Admit additional regions only with measurement and a documented visual need. Avoid nesting. |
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
- In low power or always-on mode, use the platform's approved minimal update path. Eliminate reactive optics and decorative movement. Test pixel coverage and static-element guidance for the actual model and watch-face type.

## Verification procedure

1. On the weakest supported real target, capture a trace for cold first render, ten repeat activations, a fast Back or cancellation, dense scroll, and worst supported backdrop. Where relevant, exercise rapid value updates and changed preferences. Record target/browser or firmware, settings, refresh, sample size, and conditions.
2. Record p95 presented frame interval or redraw time, missed frames, peak live widget count, compressed bytes, peak decoded visual bytes, and input response where applicable. Record native memory or power-budget events and compare normal versus fallback.
3. Repeat on the optimized case and with effects disabled. Verify responsiveness under a representative slow network on web, and read the current data accurately in both cases. For wearables use simulator bounds and real hardware measurements, including cold start, repeated screen entry, ambient/outdoor legibility, and wake/sleep.
4. If the implementation misses the budget, remove or shrink optical work, simplify state visuals, reduce allocations, and remeasure. Keep a tested lower tier active while an enhancement is unproven.

Use Chrome/Edge DevTools Performance and Paint tools, Safari Web Inspector, Android Studio/Perfetto, Apple Instruments, or the target wearable tooling and real-device logs as appropriate. [Core Web Vitals thresholds](https://web.dev/articles/vitals) · [Garmin partial redraw guidance](https://developer.garmin.com/connect-iq/connect-iq-faq/how-do-i-get-my-watch-face-to-update-every-second/).
