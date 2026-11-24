# Adaptive fidelity

One system serves four rendering tiers. Start with a working Core experience. Add fidelity as a bounded enhancement. Feature availability, user preferences, current operating conditions, and measured budgets determine the effective tier for each surface.

## Tier matrix

| Capability | F3 Ultra | F2 Standard | F1 Lite | F0 Core |
| --- | --- | --- | --- | --- |
| Base material | Black Mirror. Liquid Obsidian on an approved focal control. | Static Mirror or Smoked Glass | Solid Black. An approved static asset is optional. | Essential Contrast using native or directly drawn primitives |
| Depth | Local dynamic reflections and optional refraction | At most one shallow blur region by default. Static gradients and edge light. | Flat fills, borders, or small prebaked edges | Solid color, spacing, and typography |
| Motion | Interruptible springs, shared element morphs, and gesture-linked motion | Short transitions, local transforms, and selected shared elements | Native or very short state changes as measured | Immediate visual or native state |
| Type | Role-based families, validated variable fonts and features | Primary families or system, limited variants | System font or one verified fixed weight asset | Native fonts and layout |
| Charts and icons | Rich if they improve interpretation | Vector or native primitives | Flat geometry, limited colors, optimized icons | Essential text and basic geometric cues |
| Input | Appropriate direct gesture, touch, pointer, keys, or rotary | Native direct input, optional haptics | Native input and simple confirmation | Available controls and explicit state |

The action, semantic state, labels, values and units, locale, error recovery, and information hierarchy MUST survive degradation. A compact surface MAY send the user to a native details screen. Define the destination and preserve a route back. A well-made F0 surface can score as high as F3 in review; fidelity is not quality.

## Six separate dimensions

Do not collapse these into one "device class". Each has its own source and its own owner.

| Dimension | Source | Example |
| --- | --- | --- |
| Desired fidelity | Product ceiling (`maxFidelity`) and dials | "F3 on desktop web" |
| Verified capability | Capability profile, runtime probes | `backdropBlur: verified` |
| Layout profile | Screen geometry and reading distance | `circular`, `wide` ([Layout profiles](LAYOUT_PROFILES.md)) |
| Accessibility preferences | OS and product settings at runtime | Reduced motion, reduced transparency |
| Resource budget | Profile budgets from measurement | `maxDecodedBitmapBytes: 98304` |
| Runtime conditions | Live measurement | Thermal throttling, low power, missed frames |

Capability is never derived from OS version, resolution, or device category alone.

## Capability profiles

Validate profiles with [capability-profile.schema.json](../schemas/capability-profile.schema.json) (schema 2.0.0):

```sh
python <skill>/scripts/obsidian.py validate-profile path/to/profile.json
```

Each capability is an object with a `state`:

| State | Meaning | Effect |
| --- | --- | --- |
| `verified` | Established by a named `method` (`runtime-probe`, `device-test`, `simulator`, `platform-docs`, `vendor-spec`, `inherited`) | MAY enable an enhancement if budgets and preferences allow |
| `unsupported` | Known to be absent | Never enables |
| `unknown` | Not yet established | Treated exactly like `unsupported` |

`platform-docs` and `vendor-spec` evidence is weaker than `device-test`. A release review SHOULD require `device-test` or `runtime-probe` for any capability that enables F2 or F3 rendering.

Budgets are numbers or `null`. `null` means "not established", never "unlimited", and cannot authorize a cost-bearing enhancement. Record how each budget was measured in `budgetEvidence`.

Keep profile data separate from runtime preferences and feature probes. `maxFidelity` is a product-approved ceiling, not evidence. Example profiles (all marked `illustrative: true`; replace values with target evidence before use):

| Profile | Target | Ceiling |
| --- | --- | --- |
| [web-desktop-f3](../profiles/web-desktop-f3.json) | Desktop browser cohort | F3 |
| [android-phone-f2](../profiles/android-phone-f2.json) | Compose phone app | F2 |
| [zepp-round-f1](../profiles/zepp-round-f1.json) | Zepp OS round watch app | F1 |
| [band-narrow-f0](../profiles/band-narrow-f0.json) | Narrow fitness band | F0 |
| [garmin-mip-datafield-f0](../profiles/garmin-mip-datafield-f0.json) | Garmin data field | F0 |

Migrating a 1.x profile: boolean `true` becomes `{ "state": "verified", "method": "…" }` with the original evidence; `false` becomes `{ "state": "unknown" }` unless absence was established. `features` becomes `capabilities`, `inputs` becomes an object of capability states, and `display.colorFormat` and `display.refreshHz` are new required fields.

## Resolution contract

```sh
python <skill>/scripts/obsidian.py resolve --profile profile.json [--product OBSIDIAN.md] [--prefs reduced-motion,reduced-transparency]
```

1. Validate the profile and pair it with the actual environment. Apply the schema and integration checks. An unmatched or invalid profile MUST use the verified Core primitives available on that platform.
2. Apply the strictest ceiling from product, target, app type, and current resource conditions. Use F0 for unsupported enhanced rendering, an unverified target, or a low-power/always-on scene whose policy requires a minimal view.
3. The effective tier is the highest tier at or below the ceiling whose prerequisites are all `verified` and budgeted:
   - **F1** needs `solidFills`, `nativeText`, and (`gradients` or `bitmaps`).
   - **F2** needs F1 plus `gradients`, `transparency`, `animation`.
   - **F3** needs F2 plus `interruptibleMotion` and (`backdropBlur` with `maxLiveBlurRegions ≥ 1` or `dynamicReflections`).
   Choose the highest implementation of each component at or below that tier whose own prerequisites pass. F3 does not require every advanced effect across every component.
4. Apply independent overrides. Reduced motion removes spatial, pointer-driven, and continuous nonessential motion. Reduced transparency or forced colors disables optical sampling and translucency. For strong contrast or crowded backgrounds, choose opaque materials or system colors. Keep features such as a static position marker that remain useful.
5. On measured pressure, remove refraction and reactive lighting first, then extra optical layers, then blur, then ornamental motion and art. If the active display still exceeds native limits, simplify to Core. Preserve essentials and retain the safer treatment through the interaction. Upgrade after conditions stabilize at a safe boundary, such as the next visit.
6. Apply [dial caps](DESIGN_DIALS.md#constraints-that-lower-effective-values) and report every cap.

Black Mirror smokes only if `transparency` and `backdropBlur` are verified, `maxLiveBlurRegions` is positive, the scene fits the measured frame budget, and accessibility or contrast does not require an opaque surface. Otherwise use Static Mirror where supported or Solid Black. A contrasting F3 recorder transform using native geometry may still work with a solid surface when reduced transparency is active.

### Integration checks beyond schema

- Confirm `apiLevel` against the actual firmware and app SDK when it applies. Legacy Zepp OS 1.x targets use their separate API and omit it.
- A nonzero live blur budget authorizes no blur when the capability is not verified. If the renderer exposes blur and the budget is zero or null, blur remains off.
- Verify any used advanced effect against the target feature probe and the matching measured budget. `refraction` and `dynamicReflections` are evaluated independently and implementations may have additional requirements.
- Use the same value formatting, content model, action IDs, and view state across variants. Test changes to settings while a sheet or gesture is active and ensure focus or selection remains correct.
- `illustrative: true` profiles are never release evidence.

Use [Performance](PERFORMANCE.md) to measure ceilings and [Web](WEB.md), [Native](NATIVE.md), and [Wearables](WEARABLES.md) for implementation examples.
