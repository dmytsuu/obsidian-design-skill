# Adaptive fidelity

One system serves four rendering tiers. Design for the intended experience first. Then render the best verified version of that design on each target, and keep a defined fallback. Optimize the implementation, not the design ambition.

## Three fidelities

Keep these apart in every brief, concept, and review.

| Fidelity | Question it answers | Source | Can be lowered by |
| --- | --- | --- | --- |
| **Desired** | What should this product feel like? | `desiredFidelity` in `OBSIDIAN.md` (default F3) and the dials | The product owner only |
| **Effective** | What does this target render now? | Verified capabilities, measured budgets, user preferences, runtime conditions | Evidence |
| **Fallback** | What renders when an enhancement fails or is refused? | The tier below, down to the static mirror | Nothing; it is always defined |

Concepts, mockups, and design reviews show the desired fidelity. Missing device measurements never reduce the concept. Production code ships the effective tier, with runtime probes that can raise it to the conditional tier, and the fallback behind every enhancement.

A product MAY lower its own ceiling with `fidelityConstraint` (`tier` plus a `reason`). The reason must be a measured limitation, an accessibility requirement, or an explicit product decision. A technology stack, a framework, a rendering architecture, or an unmeasured performance worry is never a valid reason; `validate-product` rejects one.

## No speculative degradation

The name of a technology, framework, operating system, architecture, or device category is not evidence of insufficient performance. Do not reduce fidelity, material presence, optical depth, or reflectivity because an app is server-rendered, client-rendered, native, cross-platform, or uses a particular library. Only verified capability state, measured budgets, user preferences, and runtime measurements lower the effective result. The same request MUST produce the same visual identity regardless of how it is built.

## Tier matrix

| Capability | F3 Ultra | F2 Standard | F1 Lite | F0 Core |
| --- | --- | --- | --- | --- |
| Base material | Black Mirror with live sampling on one region and input-tracked specular. Liquid Obsidian on the focal control. | Smoked Black Mirror where a live region is verified; Polished Black Mirror everywhere else | Polished Black Mirror (static gradient face and edge) or a baked Black Mirror asset | Essential Contrast using native or directly drawn primitives |
| Depth | Dynamic reflections, optional rim refraction | Live blur on the budgeted region; static gradient face, internal reflection, edge, and counter edge on all other controls | Static gradient face and edge, or prebaked edges | Solid color, spacing, and typography |
| Motion | Interruptible springs, shared element morphs, and gesture-linked motion | Short transitions, local transforms, and selected shared elements | Native or very short state changes as measured | Immediate visual or native state |
| Type | Role-based families, validated variable fonts and features | Primary families or system, limited variants | System font or one verified fixed weight asset | Native fonts and layout |
| Charts and icons | Rich if they improve interpretation | Vector or native primitives | Flat geometry, limited colors, optimized icons | Essential text and basic geometric cues |
| Input | Appropriate direct gesture, touch, pointer, keys, or rotary | Native direct input, optional haptics | Native input and simple confirmation | Available controls and explicit state |

The action, semantic state, labels, values and units, locale, error recovery, and information hierarchy MUST survive degradation. A compact surface MAY send the user to a native details screen. Define the destination and preserve a route back. A well-made F0 surface can score as high as F3 in review; fidelity is not quality. A capable target rendered flat is not a well-made F0 surface, it is an identity loss.

## Six separate inputs

Do not collapse these into one "device class". Each has its own source and its own owner.

| Input | Source | Example |
| --- | --- | --- |
| Desired fidelity | `desiredFidelity`, dials | "F3 everywhere" |
| Verified capability | Capability profile, runtime probes | `backdropBlur: verified` |
| Layout profile | Screen geometry and reading distance | `circular`, `wide` ([Layout profiles](LAYOUT_PROFILES.md)) |
| Accessibility preferences | OS and product settings at runtime | Reduced motion, reduced transparency |
| Resource budget | Profile budgets from measurement | `maxDecodedBitmapBytes: 98304` |
| Runtime conditions | Live measurement | Thermal throttling, low power, missed frames |

Capability is never derived from OS version, resolution, device category, or implementation technology alone.

## Capability profiles

Validate profiles with [capability-profile.schema.json](../schemas/capability-profile.schema.json) (schema 2.1.0):

```sh
python <skill>/scripts/obsidian.py validate-profile path/to/profile.json
```

Each capability is an object with a `state`:

| State | Meaning | Runtime effect | Design effect |
| --- | --- | --- | --- |
| `verified` | Established by a named `method` (`runtime-probe`, `device-test`, `simulator`, `platform-docs`, `vendor-spec`, `inherited`) | MAY enable an enhancement if budgets and preferences allow | None |
| `unsupported` | Known to be absent | Never enables | None |
| `unknown` | Not yet established | Off until verified. With a `probe`, the runtime enables it when the probe passes. | None: the concept still shows it |

`platform-docs` and `vendor-spec` evidence is weaker than `device-test`. A release review SHOULD require `device-test` or `runtime-probe` for any capability that enables F2 or F3 rendering.

Budgets are numbers or `null`. `null` means "not established", never "unlimited". It cannot authorize an unbounded cost. For live backdrop sampling, one region is the initial budget when `backdropBlur` is verified and `maxLiveBlurRegions` is `null`; measure before adding a second. A budget of `0` is a measured decision and turns live sampling off; it never turns static polish off. Record how each budget was measured in `budgetEvidence`.

Keep profile data separate from runtime preferences. `maxFidelity` in a profile is the tier the target hardware can reach, not evidence. Example profiles (all `illustrative: true`; replace values with target evidence before use):

| Profile | Target | Ceiling |
| --- | --- | --- |
| [web-desktop-f3](../profiles/web-desktop-f3.json) | Desktop browser cohort with verified features | F3 |
| [web-unmeasured](../profiles/web-unmeasured.json) | Any browser before measurement; optical features probed at runtime | F3 |
| [android-phone-f2](../profiles/android-phone-f2.json) | Native phone app | F2 |
| [zepp-round-f1](../profiles/zepp-round-f1.json) | Zepp OS round watch app | F1 |
| [band-narrow-f0](../profiles/band-narrow-f0.json) | Narrow fitness band | F0 |
| [garmin-mip-datafield-f0](../profiles/garmin-mip-datafield-f0.json) | Garmin data field | F0 |

Migrating a 1.x profile: boolean `true` becomes `{ "state": "verified", "method": "…" }` with the original evidence; `false` becomes `{ "state": "unknown" }` unless absence was established. `features` becomes `capabilities`, `inputs` becomes an object of capability states, and `display.colorFormat` and `display.refreshHz` are new required fields. Migrating a 2.0 product context: rename the target's `maxFidelity` to `desiredFidelity` and move any real limit into `fidelityConstraint`.

## Resolution contract

```sh
python <skill>/scripts/obsidian.py resolve --profile profile.json [--product OBSIDIAN.md] [--prefs reduced-motion,reduced-transparency] [--degrade N]
```

The output has three blocks: `design` (the concept at the desired tier), `runtime` (what renders with verified capabilities), and `ifProbesPass` (what renders when the profile's probes succeed). Each block gives dials, caps, and a technique per interactive role with separated [material properties](MATERIALS.md#material-properties). The implementation `stack` is never read.

1. Validate the profile and pair it with the actual environment. An unmatched or invalid profile MUST use the verified Core primitives available on that platform.
2. The ceiling is the lowest of `desiredFidelity`, the profile's `maxFidelity`, and any `fidelityConstraint`. A low-power or always-on scene whose policy requires a minimal view uses F0.
3. The effective tier is the highest tier at or below the ceiling whose prerequisites are all `verified`:
   - **F1** needs `solidFills`, `nativeText`, and (`gradients` or `bitmaps`).
   - **F2** needs F1 plus `gradients`, `transparency`, `animation`.
   - **F3** needs F2 plus `interruptibleMotion` and (`backdropBlur` with a live region budget ≥ 1, or `dynamicReflections`).
   The conditional tier applies the same rule while counting probeable `unknown` capabilities as present. The fallback is F1 when F1 prerequisites are verified, otherwise F0.
4. Assign material per role (see [Materials](MATERIALS.md#material-fallback-contract)):
   - Live sampling needs F2+, verified `transparency` and `backdropBlur`, `opticalDepth` ≥ 5, a free slot in the live region budget, and no reduced transparency, increased contrast, or forced colors. Slots go to the dock, floating toolbar, morph capsule, and contextual control in that order.
   - Tracked specular needs F3, verified `dynamicReflections`, `reflectivity` ≥ 6, and no reduced motion.
   - Refraction needs F3, verified `refraction`, `opticalDepth` ≥ 8, and a live region.
   - Every other role gets the static polished mirror when `gradients` are verified, a baked mirror when `bitmaps` and a decoded-bitmap budget exist, and solid black only when neither is available.
5. Apply independent preferences. Reduced motion removes spatial, pointer-driven, and continuous nonessential motion, including tracked reflections. Reduced transparency removes live sampling and keeps the polished face. Increased contrast makes faces opaque and requires a visible boundary. Forced colors hands every control to system colors.
6. Apply [dial caps](DESIGN_DIALS.md#constraints-that-lower-effective-values) and report every cap.
7. On measured pressure, follow the [material degradation order](#material-degradation-order) one step at a time.

### Material degradation order

Under measured pressure, remove the most expensive optical behavior first and keep identity longest. Each step is applied only when the previous step did not restore the budget.

1. Refraction off.
2. Dynamic backdrop displacement off.
3. Pointer- or gesture-tracked reflections off.
4. Reduce the number of live blur regions.
5. Replace live blur with Polished Black Mirror.
6. Replace static rendering with baked Black Mirror assets where the bitmap budget allows.
7. Solid black or native controls, only when the target still exceeds native limits.

Static Black Mirror always comes before flat black. Retain the safer treatment through the interaction and upgrade after conditions stabilize at a safe boundary, such as the next visit. `resolve --degrade N` shows the result after the first N steps.

### Integration checks beyond schema

- Confirm `apiLevel` against the actual firmware and app SDK when it applies. Legacy Zepp OS 1.x targets use their separate API and omit it.
- A nonzero live blur budget authorizes no blur when the capability is not verified. A budget of zero leaves live blur off and static polish on.
- Verify any used advanced effect against the target feature probe and the matching measured budget. `refraction` and `dynamicReflections` are evaluated independently.
- Use the same value formatting, content model, action IDs, and view state across variants. Test changes to settings while a sheet or gesture is active and ensure focus or selection remains correct.
- `illustrative: true` profiles are never release evidence.
- Run `python <skill>/scripts/obsidian.py scenarios` after changing presets, caps, or the resolver. The [synthetic scenarios](../evals/regression/scenarios.json) cover unrelated product categories and device classes.

Use [Performance](PERFORMANCE.md) to measure ceilings and [Web](WEB.md), [Native](NATIVE.md), and [Wearables](WEARABLES.md) for platform techniques.
