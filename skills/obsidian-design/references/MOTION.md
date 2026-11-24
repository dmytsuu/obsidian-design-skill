# Motion and interaction

**Precision Fluidity** combines tactile response and springs, spatial depth and continuity, and the speed and restraint of an automotive instrument. It draws on Pixel/Material 3 Expressive for physical response and on Apple Liquid Glass for layering. Obsidian expresses those behaviors with dark, quiet surfaces.

## Behavioral contract

- **Direct manipulation.** Respond to the actual intent and available touch, pointer, keyboard, crown, rotary, or hardware input. A draggable surface SHOULD follow the gesture within usable bounds and settle from its current position.
- **Spatial continuity.** Relate transitions to an identifiable source, destination, or direction. Preserve context through movement, scroll restoration, and consistent navigation.
- **Physical response.** Press feedback begins on the next available frame. A transformed child MAY compress to 96–98% while the semantic target remains fixed. Use damped release, with minimal or zero overshoot.
- **Interruptibility.** New input MUST cancel, reverse, or rebase effects safely. Use the current visual value as a starting point. Clear provisional state on cancellation, navigation, or unmount. Keep the action's commit semantics independent.
- **Progressive feedback.** Show local pressed, checked, pending, or error feedback immediately when relevant. Commit the actual outcome only when confirmed. Keep actions usable during motion unless their underlying operation requires gating.
- **Controlled expressiveness.** Choose one dominant movement per interaction. Reserve hero transitions for major compositions. Avoid ambient loops, overshoot chains, global blur pulses, and movement that hides current data.

## Tokens

Durations describe the visual response after it begins. They are never timers for committing state or enabling input. The ranges describe high-fidelity starting values. Shorten or remove motion under load, user preferences, or constrained redraw budgets.

| Token | Default | Range | Use |
| --- | ---: | ---: | --- |
| `motion.instant` | 0 ms | 0 | Critical values and immediate state |
| `motion.feedback` | 80 ms | 60–100 | Press-in, immediate visual acknowledgement |
| `motion.micro` | 140 ms | 120–160 | Hover cue, icon or small state |
| `motion.quick` | 200 ms | 180–220 | Toggle, anchored menu, active indicator |
| `motion.standard` | 280 ms | 240–300 | Navigation and modal enter |
| `motion.morph` | 350 ms | 300–400 | Shared container transform |
| `motion.hero` | 520 ms | 450–600 | Rare, large, nonblocking transition |

Use `cubic-bezier(0.2, 0, 0, 1)` for general settling, `cubic-bezier(0, 0, 0, 1)` on entry, and `cubic-bezier(0.3, 0, 1, 1)` on exit. A 180 ms exit MAY accompany a 280 ms entry. Use native springs for gesture-driven or interruptible motion. Tune damping, speed, and bounds per framework and target because spring units and stop thresholds differ.

## Patterns

| Interaction | Full treatment | Reduced or constrained treatment |
| --- | --- | --- |
| Press and release | Local highlight, 0.96–0.98 visual compression, damped return. Optional short haptic for meaningful confirmation. | Solid fill, visible icon or state, native highlight. Instant state if required. |
| Forward and Back | Small forward offset for a child, inverse on Back. Reuse actual route direction and restore context. | Native transition or immediate navigation and equivalent context restoration. |
| Peer tabs | Slide the active marker and briefly crossfade content. Keep active selection evident. | Immediate marker and content swap. |
| Modal | Distinct layer and scrim. Short entry from source when useful. | Direct presentation with correct focus and dismissal. |
| Bottom sheet | Surface tracks drag, then settles according to distance and velocity. | Native fixed sheet or dedicated view. Close button remains available. |
| Context menu | Expand from its trigger. Rebase on collision or available placement. | Native menu or solid list. |
| Shared container | Match an existing object between views. Move the container and crossfade inner detail when necessary. | Immediate route change or a restrained local fade. |
| Shape change | Play/pause/stop can change outline with the action label and symbol. Hit area remains stable. | Discrete glyph, label, and state change. |
| Live data | Tabular width, short interpolation for noncritical presentation while the latest value remains available. | Immediate numbers and simple redraws. |

Use container transforms for a product card into product details, a mini-player into a player, a search button into a field, an avatar into a profile, a recorder button into its panel, or a metric tile into statistics. The source and destination MUST refer to the same object. Avoid a morph when row order, focus, or identity has changed underneath it. Back and gesture cancellation MUST converge on the correct route and state. Base layout and focus MUST work when the transition is skipped.

For noncritical statistics, a chart fill or numeral MAY interpolate briefly. Cancel stale tweens and rebase from the displayed value when a new value arrives. Report the authoritative value to accessibility APIs and provide the exact number in detail. Timers, user actions, threshold alerts, and safety-sensitive or live critical measurements MUST update without interpolation delay. Stale readings MUST carry a freshness cue.

## Implementation pattern

In a gesture, read geometry at gesture start or when it changes. Update a bounded visual offset with a compositor-friendly transform. On release, commit one action if accepted and animate the view to the resulting state. On cancel or lost capture, return to the current confirmed state. Keep a keyboard or visible button equivalent for gestures such as swipe-to-dismiss and drag-to-reorder. Honor platform haptic preferences and avoid haptic feedback on every list tick, hover, or value update.

On web, prefer CSS transforms and opacity for common effects, Web Animations for cancelable or reversible sequences, View Transitions for navigation or shared visuals, and native dialog/popover behavior for interaction semantics. Use [Web](WEB.md), [Native](NATIVE.md), and [Wearables](WEARABLES.md) for platform mappings. Follow [Accessibility](ACCESSIBILITY.md) for reduced motion, and [Performance](PERFORMANCE.md) for frame and redraw limits.
