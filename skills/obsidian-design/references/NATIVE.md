# Native and cross-platform UI

Check the installed versions, input modes, accessibility settings, and measured performance. Preserve native navigation, focus, and platform gestures.

## Android and Apple mobile

- **Android.** Use Jetpack Compose and Material 3 Expressive motion where supported by the installed libraries. Keep the Obsidian palette in the app theme. Use `spring()`, `Animatable` for rebasing on gestures, `AnimatedContent` for state changes, and `SharedTransitionLayout` for supported shared destinations. Adopt the framework's Predictive Back when available. Use native haptics selectively and lazy layouts for dense lists. Fall back to native navigation, solid controls, and immediate states when the libraries, devices, or preferences require it. [Compose animations](https://developer.android.com/develop/ui/compose/animation/quick-guide) · [Shared elements](https://developer.android.com/develop/ui/compose/animation/shared-elements) · [Predictive Back](https://developer.android.com/guide/navigation/custom-back/support-animations).
- **iOS/iPadOS.** Use SwiftUI with `NavigationStack` and native gestures for navigation. Choose `glassEffect` and `GlassEffectContainer` behind availability checks where the result meets Black Mirror contrast and composition requirements. Use `matchedGeometryEffect` where suitable for geometry within the same hierarchy and native supported transitions for route navigation. Use `spring` or `interactiveSpring` for tactile motion, `PhaseAnimator` or `KeyframeAnimator` for an intentionally staged sequence, and `sensoryFeedback` where useful and supported. Use native Materials or the solid case on older systems. Read Reduce Motion and Reduce Transparency from the platform environment and choose compliant render paths. [Apple glass adoption](https://developer.apple.com/documentation/technologyoverviews/adopting-liquid-glass) · [SwiftUI glass customization](https://developer.apple.com/documentation/swiftui/applying-liquid-glass-to-custom-views).

**Example.** For a mini-player shared into full playback, keep the playback session above the destination views. Transition stable artwork identity and bounds if available, then reveal controls in the destination. On the fallback route, present the full player directly with identical playback time, track, and actions.

## Desktop and cross-platform applications

| Runtime | Suggested approach | Fallback |
| --- | --- | --- |
| Tauri | Native web APIs based on the actual OS WebView | CSS state feedback and normal navigation |
| Electron | CSS, WAAPI, and verified View Transitions in the packaged Chromium | Local state changes, native menus |
| Windows Native | WinUI/Composition. Use a system backdrop such as Mica or Acrylic only where appropriate and compatible with a dark surface. | Solid material, platform contrast and focus |
| macOS Native | SwiftUI or AppKit with Core Animation and appropriate system materials | Solid SwiftUI/AppKit controls |
| Qt | Qt Quick/QML States and Transitions, scoped to useful property changes | Native or solid states |
| Flutter | Implicit/explicit animations, Hero for shared identity, physics for gestures | Direct routes and platform accessibility behavior |
| React Native | Native navigation, Gesture Handler and Reanimated where supported and justified | Native transitions, a solid theme, direct updates |

Give desktop input first-class keyboard traversal, visible shortcuts where relevant, fast menus, hover without required information hidden in it, and usable resizing and drag/drop. Watch cancellation when dragging between panels. Prefer native menu semantics for system commands, and keep old and new window sizes readable during resize. Match capabilities to the shipped runtime, not a development browser.
