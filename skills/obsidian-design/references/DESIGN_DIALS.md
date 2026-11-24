# Design dials

Dials describe the desired character of a surface. A preset sets design ambition only. Resource limits come from the verified capability profile, measured budgets, and user preferences, never from the preset name. The effective value is the requested value after every constraint below has lowered it. A dial can never raise a surface above its verified capability or override the [constitution](../CONSTITUTION.md).

Machine form: [dial-presets.json](../tokens/dial-presets.json). Resolve effective values with `python <skill>/scripts/obsidian.py resolve`.

## The eight dials

All dials are integers 0–10. The three material dials are independent: lowering one never lowers another.

| Dial | Default | 0–3 Low | 4–6 Medium | 7–10 High |
| --- | ---: | --- | --- | --- |
| `compositionVariance` | 6 | Symmetric, centered, single column, predictable grid | Left-aligned editorial grid, one asymmetric anchor per view | Strong asymmetry, scale contrast ≥3:1 between hero and body, offset columns, deliberate negative space. Alignment stays exact. |
| `motionIntensity` | 7 | Instant state change, opacity or color feedback only | Short local transforms, active-marker slides, anchored entries | Shared-element and container transforms, gesture-linked springs, one choreographed transition per major context change. Never ambient loops. |
| `informationDensity` | 5 | One idea per screen region, generous spacing (24–64 units) | Standard product spacing (16–48 units) | Cockpit density (8–24 units), compact rows, tabular data. Type never below platform minimums. |
| `materialPresence` | 7 | 3: dock and primary action only | 5: adds floating toolbars, morph capsules, contextual controls | 7: adds segmented controls and switches. 9: adds secondary actions and sheet controls. |
| `opticalDepth` | 7 | Shallow face, little internal gradient | Polished face with internal reflection band | ≥5 allows live backdrop sampling on one region; ≥8 allows optional rim refraction on a live region |
| `reflectivity` | 7 | Faint static edge | Static asymmetric edge and counter edge | ≥6 allows input-tracked specular where `dynamicReflections` is verified. Still local, never full perimeter. |
| `colorIntensity` | 3 | Monochrome UI. Color only for essential state. | Accent on primary action and selection. Full data palette in charts. | Expressive color in content, media, and data fields. Neutral structure unchanged. |
| `typographyEmphasis` | 7 | Uniform calm hierarchy, two weights | Clear display/body contrast | Dominant display numerals and headlines, Fixel Display at hero scale, tight tracking on large Latin display type |

`materialPresence` decides which interactive roles carry Black Mirror. The thresholds live in the `presenceRoles` list of the preset file. `opticalDepth` and `reflectivity` describe how deep and how reflective that material is. Whether a role samples the backdrop or tracks input is decided by the resolver from verified capability, never by the dial alone (see [Materials](MATERIALS.md#material-properties)).

### What each dial must never do

- High `motionIntensity` MUST NOT add perpetual or ambient motion, repeated entrance animations, or animation on actions seen 100+ times a day.
- High `materialPresence`, `reflectivity`, or `opticalDepth` MUST NOT turn content, rows, cards, or the canvas into glass. Black Mirror stays on interactive controls.
- Low `opticalDepth` or `reflectivity` MUST NOT be used to save resources. Capability and measured budgets do that. A low value is a design decision and is recorded as one.
- High `colorIntensity` MUST NOT tint neutral surfaces, text, or dividers. It changes how much meaningful color appears, not the foundation.
- High `informationDensity` MUST NOT shrink text below platform minimums or targets below 44×44 pt / 48×48 dp / 24×24 CSS px (AA).
- High `compositionVariance` MUST NOT break reading order, focus order, or alignment to the grid.

## Presets

| Preset | Comp | Motion | Density | Presence | Optical | Reflect | Color | Type | Use |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- |
| `default` | 6 | 7 | 5 | 7 | 7 | 7 | 3 | 7 | General product UI |
| `stealth` | 4 | 4 | 4 | 6 | 6 | 6 | 1 | 6 | Calm, premium, low-density tools |
| `premium-editorial` | 8 | 6 | 3 | 7 | 8 | 8 | 3 | 9 | Brand, editorial, launch pages |
| `performance` | 5 | 5 | 6 | 7 | 7 | 7 | 4 | 8 | Sport, telemetry, field tools. Precise and fast, fully polished. |
| `functional-dashboard` | 4 | 5 | 7 | 6 | 6 | 6 | 6 | 6 | Analytics, admin, operations. Controls stay polished; data stays unboxed. |
| `content-focused` | 6 | 5 | 4 | 5 | 6 | 6 | 3 | 6 | Media, commerce, galleries. Content carries the color. |
| `wearable` | 2 | 3 | 3 | 6 | 4 | 5 | 4 | 8 | Watches and bands. Baked or static mirror within the bitmap budget. |
| `constrained-embedded` | 1 | 1 | 3 | 4 | 2 | 3 | 3 | 7 | MCU displays. Static edge assets where budgeted; solid at F0. |

"Performance" names a product category (sport, telemetry, field work), not a performance budget. It keeps the same optical ambition as `default`. If a target cannot afford live sampling, the resolver removes live sampling and keeps the static mirror.

### Inferring a preset

| Signal in the brief or product | Preset |
| --- | --- |
| Dashboard, admin, analytics, monitoring | `functional-dashboard` |
| Landing, launch, brand story, editorial | `premium-editorial` |
| Gallery, music, video, shop, photography | `content-focused` |
| Workout, race, telemetry, pilot, field | `performance` |
| "Quiet", "minimal", "calm", "premium tool" | `stealth` |
| Watch, band, glance, complication | `wearable` |
| Microcontroller, LVGL, e-paper, appliance | `constrained-embedded` |

Never infer a preset, or lower a dial, from the implementation technology. A framework, language, rendering architecture, or navigation library is not a signal. Record the chosen preset and any dial overrides in `OBSIDIAN.md`. A screen MAY override dials within the product's bounds (see [Overrides](OVERRIDES.md)).

## Constraints that lower effective values

Apply in order. Each takes the minimum of the current value and its cap. None of them lowers `materialPresence` except forced colors' system rendering and the always-on layout, because removing a live effect never removes the static mirror.

| Constraint | Caps |
| --- | --- |
| Effective tier F0 | motion 1, optical 0, reflect 0 |
| Effective tier F1 | motion 3 |
| Effective tier F2, F3 | none |
| `interruptibleMotion` not verified | motion 3 |
| `gradients` and `bitmaps` both not verified | optical 2, reflect 0 |
| Reduced motion | motion 2 (tracked reflections and displacement off; static edge stays) |
| Reduced transparency | none (live sampling off; static polished face stays) |
| Increased contrast | reflect 4 (opaque face, boundary required) |
| Forced colors | optical 0, reflect 0 (system colors) |
| Color mode `stealth` / `functional` / `expressive` | color 3 / 6 / 10 |
| Layout profile `circular`, `narrow-band`, `glance` | composition 3, density 4 |
| Layout profile `always-on` | composition 3, density 4, motion 0, presence 0, optical 0, reflect 0, color 3 |
| Measured budget miss | the [degradation order](ADAPTIVE_FIDELITY.md#material-degradation-order), one step per remeasure |

Missing backdrop blur, missing dynamic reflections, or an unknown budget do not cap any dial. They change the technique, not the design value: a polished static mirror at reflectivity 7 is still reflectivity 7.

The resolver reports every cap that applied so the result is explainable.
