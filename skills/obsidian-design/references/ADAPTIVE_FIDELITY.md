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

The action, semantic state, labels, values and units, locale, error recovery, and information hierarchy MUST survive degradation. A compact surface MAY send the user to a native details screen. Define the destination and preserve a route back.

## Capability profiles

Use [CAPABILITIES.schema.json](CAPABILITIES.schema.json) for one target, device family with equivalent measured behavior, or constrained deployment configuration. Keep profile data separate from runtime preferences and feature probes. `maxFidelity` is a product-approved ceiling. Support flags describe verified availability, even if an available feature sits above that ceiling. Record the actual model/engine, OS/firmware, app type, display, and inputs. Unknown support MUST be recorded as `false` until verified. Use `null` for an unknown or unbounded quantity, and distinguish the two in the evidence. A null budget cannot authorize a cost-bearing enhancement.

| Field | Meaning |
| --- | --- |
| `display` | Physical pixel dimensions where fixed, display shape and technology, color depth where known |
| `inputs` | Verified input channels for this app type. Use `none` alone for an inputless surface. |
| `features` | Available primitives and effects, including separate custom and variable font flags |
| `budgets` | Target ceilings for simultaneous live blur, view/widget count, compressed and decoded visual assets, and measured frame or redraw time |
| `evidence` | How support was established and any limits on confidence |

These examples are illustrative configurations, not claims about a shipped browser, Garmin model, or Zepp firmware. Replace target identifiers, capabilities, evidence, and measured budgets before deployment.

```json
{
  "schemaVersion": "1.0.0",
  "targetId": "tracker-web-example",
  "platform": "web",
  "appType": "webApp",
  "model": "Example desktop browser cohort",
  "osVersion": "Example supported browser versions",
  "maxFidelity": "F3",
  "display": {
    "shape": "rectangular", "technology": "unknown",
    "widthPx": null, "heightPx": null, "colorDepthBits": 24
  },
  "inputs": ["pointer", "keyboard", "touch"],
  "features": {
    "solidFills": true, "nativeText": true, "bitmaps": true,
    "customFonts": true, "variableFonts": true, "vectorDrawing": true,
    "gradients": true, "transparency": true, "backdropBlur": true,
    "dynamicReflections": true, "refraction": false, "shapeMorph": true,
    "sharedTransitions": true, "interruptibleMotion": true, "haptics": false
  },
  "budgets": {
    "maxLiveBlurRegions": 1, "maxLiveWidgets": null,
    "maxVisualAssetBytes": 262144, "maxDecodedAssetBytes": 4194304,
    "maxFrameTimeMs": 16.67, "maxRedrawTimeMs": null
  },
  "evidence": "Illustrative only. Replace with browser capability probes and a reference trace."
}
```

```json
{
  "schemaVersion": "1.0.0",
  "targetId": "zepp-lite-example",
  "platform": "zepp-os",
  "appType": "deviceApp",
  "model": "Example Zepp round display",
  "osVersion": "Example firmware",
  "apiLevel": "3.0",
  "maxFidelity": "F1",
  "display": {
    "shape": "round", "technology": "amoled",
    "widthPx": 480, "heightPx": 480, "colorDepthBits": null
  },
  "inputs": ["touch", "hardwareButtons"],
  "features": {
    "solidFills": true, "nativeText": true, "bitmaps": true,
    "customFonts": false, "variableFonts": false, "vectorDrawing": false,
    "gradients": false, "transparency": false, "backdropBlur": false,
    "dynamicReflections": false, "refraction": false, "shapeMorph": false,
    "sharedTransitions": false, "interruptibleMotion": false, "haptics": false
  },
  "budgets": {
    "maxLiveBlurRegions": 0, "maxLiveWidgets": 12,
    "maxVisualAssetBytes": 32768, "maxDecodedAssetBytes": 98304,
    "maxFrameTimeMs": null, "maxRedrawTimeMs": 33.33
  },
  "evidence": "Illustrative only. Replace with device and firmware measurements."
}
```

```json
{
  "schemaVersion": "1.0.0",
  "targetId": "garmin-core-example",
  "platform": "garmin-connect-iq",
  "appType": "dataField",
  "model": "Example Garmin MIP device",
  "osVersion": "Example firmware",
  "maxFidelity": "F0",
  "display": {
    "shape": "round", "technology": "mip",
    "widthPx": 240, "heightPx": 240, "colorDepthBits": null
  },
  "inputs": ["none"],
  "features": {
    "solidFills": true, "nativeText": true, "bitmaps": false,
    "customFonts": false, "variableFonts": false, "vectorDrawing": false,
    "gradients": false, "transparency": false, "backdropBlur": false,
    "dynamicReflections": false, "refraction": false, "shapeMorph": false,
    "sharedTransitions": false, "interruptibleMotion": false, "haptics": false
  },
  "budgets": {
    "maxLiveBlurRegions": 0, "maxLiveWidgets": null,
    "maxVisualAssetBytes": 0, "maxDecodedAssetBytes": 0,
    "maxFrameTimeMs": null, "maxRedrawTimeMs": 30
  },
  "evidence": "Illustrative only. Replace with device, app type, and redraw measurements."
}
```

## Resolution contract

1. Validate the profile and pair it with the actual environment. Apply the schema and integration checks. An unmatched or invalid profile MUST use the verified Core primitives available on that platform.
2. Apply the strictest ceiling from product, target, app type, and current resource conditions. Use F0 for unsupported enhanced rendering, an unverified target, or a low-power/always-on scene whose policy requires a minimal view.
3. Choose the highest implementation of each component at or below the ceiling whose own prerequisites pass. A feature flag, runtime support when detectable, and the applicable budget MUST all permit the enhancement. F3 does not require every advanced effect across every component.
4. Apply independent overrides. Reduced motion removes spatial, pointer-driven, and continuous nonessential motion. Reduced transparency or forced colors disables optical sampling and translucency. For strong contrast or crowded backgrounds, choose opaque materials or system colors. Keep features such as a static position marker that remain useful.
5. On measured pressure, remove refraction and reactive lighting first, then extra optical layers, then blur, then ornamental motion and art. If the active display still exceeds native limits, simplify to Core. Preserve essentials and retain the safer treatment through the interaction. Upgrade after conditions stabilize at a safe boundary, such as the next visit.

Black Mirror smokes only if `transparency` and `backdropBlur` are true, `maxLiveBlurRegions` is positive, the scene fits the measured frame budget, and accessibility or contrast does not require an opaque surface. Otherwise use Static Mirror where supported or Solid Black. A contrasting `F3 recorder transform` using native geometry may still work with a solid surface when reduced transparency is active.

### Integration checks beyond schema

- Confirm `apiLevel` against the actual firmware and app SDK when it applies. Legacy Zepp OS 1.x targets use their separate API and omit it.
- A nonzero live blur budget authorizes no blur when the feature is unavailable. If the renderer exposes blur and the budget is zero or unknown, blur remains off.
- Verify any used advanced effect against the target feature probe and the matching measured budget. `refraction` and `dynamicReflections` are evaluated independently and implementations may have additional requirements.
- Use the same value formatting, content model, action IDs, and view state across variants. Test changes to settings while a sheet or gesture is active and ensure focus or selection remains correct.

Use [Performance](PERFORMANCE.md) to measure ceilings and [Web](WEB.md), [Native](NATIVE.md), and [Wearables](WEARABLES.md) for implementation examples.
