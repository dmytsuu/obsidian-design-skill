# Native mobile reference

The Stride session control as native code: a Mirror Action that becomes a Morph Capsule.

| File | Platform | Material |
| --- | --- | --- |
| [SessionCapsule.swift](SessionCapsule.swift) | SwiftUI, iOS 17+ | Smoked: system blur darkened with a 0.68 black layer. Polished Black Mirror (gradient face, internal reflection, asymmetric edge) under reduced transparency; plus a visible boundary under increased contrast |
| [SessionCapsule.kt](SessionCapsule.kt) | Jetpack Compose | Polished Black Mirror via `Modifier.polishedMirror` (the illustrative [Android profile](../../profiles/android-phone-f2.json) has no verified backdrop blur, so no live sampling) |

Both use [generated tokens](../../tokens/generated/) and follow the [Morph Capsule](../../components/morph-capsule.md) contract:

- Start and End animate the shared shape with the `motion.morph` duration; Pause/Resume changes in place.
- Reduced motion makes changes instant.
- Elapsed time uses monospaced digits; paused time drops to secondary text.
- Targets are at least 44 pt / 48 dp.

## Verification status

| Check | Status |
| --- | --- |
| Token names used by both files exist in the generated outputs | Verified by search |
| Swift compile, preview, or device | Not verified: no Swift toolchain (including the 2.1 polished face and edge code) |
| Kotlin compile, preview, or device | Not verified: no Kotlin or Android toolchain (including `Modifier.polishedMirror`) |
| VoiceOver and TalkBack | Not verified |
