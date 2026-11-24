# Motion and interaction

**Precision Fluidity** combines tactile response and springs, spatial depth and continuity, and the speed and restraint of an automotive instrument. It draws on Pixel/Material 3 Expressive for physical response and on Apple Liquid Glass for layering. Obsidian expresses those behaviors with dark, quiet surfaces.

## Behavioral contract

- **Direct manipulation.** Respond to the actual intent and available touch, pointer, keyboard, crown, rotary, or hardware input. A draggable surface SHOULD follow the gesture within usable bounds and settle from its current position.
- **Spatial continuity.** Relate transitions to an identifiable source, destination, or direction. Preserve context through movement, scroll restoration, and consistent navigation.
- **Physical response.** Press feedback begins on the next available frame. A transformed child MAY compress to 96–98% while the semantic target remains fixed. Use damped release, with minimal or zero overshoot.
- **Interruptibility.** New input MUST cancel, reverse, or rebase effects safely. Use the current visual value as a starting point. Clear provisional state on cancellation, navigation, or unmount. Keep the action's commit semantics independent.
- **Progressive feedback.** Show local pressed, checked, pending, or error feedback immediately when relevant. Commit the actual outcome only when confirmed. Keep actions usable during motion unless their underlying operation requires gating.
- **Controlled expressiveness.** Choose one dominant movement per interaction. Reserve hero transitions for major compositions. Avoid ambient loops, overshoot chains, global blur pulses, and movement that hides current data.

## Motion intelligence

Answer these in order before adding any animation. Stop at the first "no" and use the instant or subtle alternative.

1. **Purpose.** Does it improve feedback, comprehension, spatial continuity, or meaningful expression? "It looks good" alone is not a purpose.
2. **Frequency.** How often does the user trigger it? Use `interactionFrequency` from [product context](PRODUCT_CONTEXT.md).
3. **Input coupling.** Is it driven directly by the user's input (drag, press, scroll)? Coupled motion follows input; uncoupled motion must be short.
4. **Interruptibility.** Can new input cancel, reverse, or retarget it from its current value? If not, keep it under `motion.quick`.
5. **Support.** Does the verified target support the technique (`interruptibleMotion`, `sharedTransitions`, `shapeMorph`)?
6. **Cost.** Does it fit the frame or redraw budget on the weakest target?
7. **Preference.** Has the user asked for reduced motion? Then only state, opacity, or color cues remain.
8. **Instant check.** Would an immediate state change serve the user better? For data, input echo, and errors, usually yes.

| Frequency | Examples | Treatment |
| --- | --- | --- |
| Constant (100+ per day) | Typing, keyboard shortcuts, command palette, list arrowing | No animation. Instant state. |
| Frequent (tens per day) | Tab switch, hover, toggle, row selection | `motion.feedback`–`motion.quick`, local only |
| Occasional | Menus, sheets, dialogs, route changes | `motion.quick`–`motion.standard`, one primary movement |
| Rare | First run, completed goal, major mode change | MAY use `motion.morph`–`motion.hero` with one choreographed sequence |

Keyboard-initiated actions do not animate position or scale. A focus ring appears instantly. Critical data, user input echo, and essential actions are never delayed by motion.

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

Use `cubic-bezier(0.2, 0, 0, 1)` for general settling, `cubic-bezier(0, 0, 0, 1)` on entry, and `cubic-bezier(0.3, 0, 1, 1)` on exit. A 180 ms exit MAY accompany a 280 ms entry. The accelerating exit curve is for exits only, at `motion.quick` or shorter, where the element leaves the user's attention. Never use an accelerating curve for entry, feedback, or on-screen movement. Do not start an entry from `scale(0)`; start from 0.94–0.98 with opacity. Anchor `transform-origin` to the trigger for menus and popovers; centered dialogs keep a centered origin. After the first tooltip in a group opens, open neighbors instantly. Hover and color changes use effects timing (`motion.micro`) and never overshoot.

Springs: use spatial springs (light damping, ratio about 0.8–0.9, optional small overshoot) for position, size, and shape, and critically damped effects springs (ratio 1.0) for color and opacity. Match spring speed to the moving area: fast for controls, default for sheets, slow for full-screen. Color, opacity, and values MUST NOT overshoot. Use native springs for gesture-driven or interruptible motion. Tune damping, speed, and bounds per framework and target because spring units and stop thresholds differ.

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

## Choreography

When several things move for one event, they form one sentence with one subject.

| Element | Rule |
| --- | --- |
| Primary motion | The object the user acted on or the object that changed place. It moves first and furthest. |
| Secondary motion | Context that responds: neighbors yield, a scrim fades, a marker slides. Shorter, smaller, starts with or up to 40 ms after the primary. |
| Shared element | Only for the same logical object in both states. Move the container; crossfade inner detail. |
| Container transform | Source bounds become destination bounds. Content inside crossfades at the midpoint. Hit area of the destination is active as soon as it is visible. |
| Enter and exit | Exit faster than entry (about 0.65×). Exit and entry MAY overlap; the outgoing view never blocks input to the incoming one. |
| Direction | Forward moves content toward the leading edge, Back reverses it. Use the platform's mirroring in RTL. |
| Gesture progress | While a finger or pointer drives a transition, progress maps to position. On release, settle by velocity and distance from the current value. |
| Interruption | A new event retargets from the current presentation value. Never jump to the start or wait for completion. |
| Overshoot | At most one visible overshoot on spatial properties, ≤4% of the travel. None on rest-state controls, color, opacity, or numbers. |
| Stagger | Only for the arrival of a small set (≤6) of new items, 20–40 ms apart, total ≤150 ms extra. Never on every page load or on scroll for every section. |
| State-dependent motion | The same component moves differently when busy (stable), in error (no movement, immediate message), or disabled (none). |
| Optical response | Material light follows the interaction and settles within `motion.quick` after input stops. |

Repetitive entrance animations, excessive bounce, arbitrary movement, and infinite loops fail review. A progress indicator for real, ongoing work is not decorative and MAY loop while the work runs.

## Platform-native motion

| Platform | Preferred | Notes |
| --- | --- | --- |
| Web | CSS transitions and `@starting-style` for state and entry; Web Animations API for cancelable sequences; View Transition API for navigation and shared elements; Pointer Events with capture for drag; native scrolling and scroll snap | Motion or GSAP only when native tools would materially complicate a justified interaction. Gate on `prefers-reduced-motion`. |
| Rails + Hotwire | Turbo Drive with same-origin cross-document View Transitions (`@view-transition { navigation: auto; }`); `data-turbo-permanent` for persistent shells such as the Mirror Dock; Turbo morphing page refreshes (`<meta name="turbo-refresh-method" content="morph">`) with `<meta name="turbo-refresh-scroll" content="preserve">`; Stimulus controllers own pointer and keyboard behavior | Progressive enhancement: every link and form works without JavaScript. See [Web](WEB.md#rails-and-hotwire). |
| Android | Compose `MotionScheme` spatial and effects specs, `Animatable` for gesture rebasing, `AnimatedContent`, `SharedTransitionLayout`, Predictive Back, `HapticFeedback` | Verify library versions; Expressive APIs may need newer Material3 releases. |
| Apple | SwiftUI springs, `matchedGeometryEffect` within one hierarchy, navigation zoom transitions where available, system glass on controls, `sensoryFeedback` | Availability-check every API against the deployment target. |
| Wearables | Native scrolling with rotary or crown, short system transitions, contextual haptics for meaningful results | One focal motion per screen. None in always-on. |
| Constrained | Native pressed state, discrete state changes, bounded `lv_anim`-style tweens if the redraw budget allows, otherwise immediate updates | No animation loops. Stop timers when hidden. |

Do not assume a named API exists on every supported OS or device. Verify against current platform documentation and the actual target.

On web, prefer CSS transforms and opacity for common effects, Web Animations for cancelable or reversible sequences, View Transitions for navigation or shared visuals, and native dialog/popover behavior for interaction semantics. Use [Web](WEB.md), [Native](NATIVE.md), and [Wearables](WEARABLES.md) for platform mappings. Follow [Accessibility](ACCESSIBILITY.md) for reduced motion, and [Performance](PERFORMANCE.md) for frame and redraw limits.
