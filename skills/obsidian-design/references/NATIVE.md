# Native and cross-platform UI

Check the installed versions, input modes, accessibility settings, and measured performance. Preserve native navigation, focus, and platform gestures.

The techniques below are non-exclusive examples. Obsidian does not prescribe a UI toolkit, language, or state architecture, and no toolkit choice lowers the material or tier: every runtime that can draw a gradient renders Polished Black Mirror controls, and live sampling depends only on verified capability and measured budgets.

## Android and Apple mobile

- **Android.** With Jetpack Compose, Material 3 Expressive motion is available where the installed libraries support it; the view system offers equivalent animators and transitions. Keep the Obsidian palette in the app theme. Use `spring()`, `Animatable` for rebasing on gestures, `AnimatedContent` for state changes, and `SharedTransitionLayout` for supported shared destinations. Adopt the framework's Predictive Back when available. Use native haptics selectively and lazy layouts for dense lists. Fall back to native navigation, polished static controls, and immediate states when the libraries, devices, or preferences require it. [Compose animations](https://developer.android.com/develop/ui/compose/animation/quick-guide) · [Shared elements](https://developer.android.com/develop/ui/compose/animation/shared-elements) · [Predictive Back](https://developer.android.com/guide/navigation/custom-back/support-animations).
- **iOS/iPadOS.** With SwiftUI, `NavigationStack` and native gestures handle navigation; UIKit offers the same through its navigation controllers. Choose `glassEffect` and `GlassEffectContainer` behind availability checks where the result meets Black Mirror contrast and composition requirements. Use `matchedGeometryEffect` where suitable for geometry within the same hierarchy and native supported transitions for route navigation. Use `spring` or `interactiveSpring` for tactile motion, `PhaseAnimator` or `KeyframeAnimator` for an intentionally staged sequence, and `sensoryFeedback` where useful and supported. On older systems, use a native material darkened to the Black Mirror range or the polished static face. Read Reduce Motion and Reduce Transparency from the platform environment and choose compliant render paths. [Apple glass adoption](https://developer.apple.com/documentation/technologyoverviews/adopting-liquid-glass) · [SwiftUI glass customization](https://developer.apple.com/documentation/swiftui/applying-liquid-glass-to-custom-views).

**Example.** For a mini-player shared into full playback, keep the playback session above the destination views. Transition stable artwork identity and bounds if available, then reveal controls in the destination. On the fallback route, present the full player directly with identical playback time, track, and actions.

## Desktop and cross-platform applications

| Runtime class | Example techniques | Fallback |
| --- | --- | --- |
| Web view in a native shell | Web APIs of the actual shipped engine (system WebView or bundled browser engine); verify capabilities there, not in a development browser | CSS state feedback, polished static controls, normal navigation |
| Windows native | Composition APIs; a system backdrop such as Mica or Acrylic only where it stays near-black | Polished static controls, platform contrast and focus |
| macOS native | Core Animation and system materials darkened to the Black Mirror range | Polished static controls |
| Cross-platform runtime with its own renderer | Its implicit and explicit animation APIs, shared-element transitions, gradient and shader support | Direct routes, polished static controls, platform accessibility behavior |
| Cross-platform runtime with native views | Native navigation and the platform's animation and gesture layers | Native transitions, polished static controls, direct updates |
| Declarative scene graphs (for example QML) | States and transitions scoped to useful property changes | Native or polished static states |

Give desktop input first-class keyboard traversal, visible shortcuts where relevant, fast menus, hover without required information hidden in it, and usable resizing and drag/drop. Watch cancellation when dragging between panels. Prefer native menu semantics for system commands, and keep old and new window sizes readable during resize. Match capabilities to the shipped runtime, not a development browser.
