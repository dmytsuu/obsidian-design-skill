# Wearable and constrained targets

Choose the platform and app type before selecting visual treatments. Record model, firmware, display, input, and the weakest target in [Adaptive fidelity](ADAPTIVE_FIDELITY.md). Use native controls and direct rendering as the baseline. Preserve the reading, units, status, and essential actions across tiers.

## Wear OS and watchOS

Use Compose for Wear OS with Material 3 components, `TransformingLazyColumn` where beneficial, rotary input, native edge-aware actions, and supported haptics. In watchOS use native SwiftUI navigation, watch controls, Digital Crown scrolling, and restrained system transitions. Preserve the platform's Back/dismiss gesture and test it around custom drags. A compact menu or dedicated details view SHOULD replace a wide dock. One focal effect is enough on an active watch screen. In low power or always-on, use the platform's minimal supported representation. [Wear OS Material 3 migration](https://developer.android.com/training/wearables/compose/migrate-to-material3) · [Apple platform glass adoption](https://developer.apple.com/documentation/technologyoverviews/adopting-liquid-glass).

For constrained device APIs, see [Zepp OS](ZEPP_OS.md) or [Garmin Connect IQ](GARMIN_CONNECT_IQ.md). Keep capabilities and resource evidence specific to each model and application type.

## Other constrained targets

For embedded displays, older wearables, limited game/device overlays, and portable tools, choose Core until the profile supports enhancements. Keep labels and current values stable, prioritize button or key navigation, choose assets at native resolution, and limit redraw to changed information where supported. Preserve the same task and semantic states with the local primitives. Never infer support from a visually similar product or another device in the series.
