# Obsidian constitution

> One identity. Any platform.
> Born in darkness. Defined by light.
> Engineered for interaction. Adapted to capability. Verified by execution.

This file sets the identity that every Obsidian surface shares and the order in which conflicting instructions resolve. Product configuration, dials, platform guides, and external skills operate inside it. They MUST NOT silently replace it.

Obsidian is not a flat black UI system with optional glass. It is a premium optical material language whose implementation adapts responsibly to accessibility, capability, and verified performance limits. **Optimize the implementation, not the design ambition.**

## Design drives implementation

Obsidian defines appearance, material, interaction, motion, function, accessibility, capability, fallback, and acceptance criteria. It does not prescribe a framework, language, state management approach, DOM reconciliation strategy, or navigation library, and no implementation technology may lower fidelity or ambition.

- The same request MUST produce the same visual identity whether it is server-rendered, client-rendered, or native.
- The name of a technology, framework, operating system, or architecture is not evidence of insufficient performance. Only verified capability, measured budgets, user preferences, and runtime measurement lower what renders.
- Platform techniques (view transitions, native animation APIs, shaders, vector graphics, backdrop filters, system materials) are documented as non-exclusive ways to meet the criteria, never as requirements.
- Concepts show the desired fidelity. Production renders the verified tier and keeps a defined fallback. Missing measurements never reduce the concept.

## Normative terms

| Term | Meaning |
| --- | --- |
| **MUST** / **MUST NOT** | Requirement. A failure blocks release. |
| **SHOULD** / **SHOULD NOT** | Default. A deviation needs a recorded reason and evidence. |
| **MAY** | Option. Use only when its prerequisites pass. |
| **FALLBACK** | The defined behavior when a prerequisite fails. Every enhancement names one. |

## Ten principles

1. **Darkness defines the foundation.** New surfaces start on Void Black `#000000`. Neutral surfaces MUST stay achromatic. Near-black elevations (`#080808`–`#181818`) separate functional layers. A tinted near-black MUST NOT stand in for black.
2. **Light reveals the material.** Light is local, directional, and asymmetric. It describes the edge and thickness of an object. It MUST NOT brighten a whole surface, draw a continuous light perimeter, or become ambient glow.
3. **Color communicates meaning.** Brand accent, semantic state, and data color are separate roles. Color MUST NOT tint neutral surfaces without a documented accessibility or platform reason. Essential meaning MUST survive without hue.
4. **Typography establishes hierarchy.** Every view has one obvious primary value, object, or action, set by scale, weight, and position (Precision Editorial). Fixel Display, Fixel Text, and IBM Plex Mono are the default voice. Custom fonts MUST NOT block deployment to a target that cannot render them.
5. **Motion explains interaction.** Motion answers a cause: input, a change of place, or a change of state. It is immediate, interruptible, and never delays data or input (Precision Fluidity). Perpetual decorative motion MUST NOT appear.
6. **Capability determines rendered fidelity.** The effective F0–F3 tier is chosen from verified capability, preferences, and measured budgets, never from a platform name, OS version, or implementation technology. Unknown is off at runtime until verified, including by a runtime probe; it never lowers the desired design. Every tier carries the same meaning, actions, and data.
7. **Performance shapes the implementation, not the ambition.** An effect that misses its measured budget is replaced by its cheaper equivalent, in the [degradation order](references/ADAPTIVE_FIDELITY.md#material-degradation-order), before anything essential degrades. Static Black Mirror comes before flat black.
8. **Simplicity preserves identity.** Space and alignment group information before any container does (Invisible Containers). One live optical region, one dominant movement, and one accent per view are the defaults; static Black Mirror controls coexist freely.
9. **Accessibility and functional correctness are mandatory.** Platform accessibility requirements and WCAG 2.2 AA on the web override visual fidelity. A design that looks right and behaves wrong fails.
10. **Verification requires evidence.** A claim of rendering, interaction, accessibility, or performance quality names the check that produced it. Unexecuted checks are reported as unverified.

## Signature vocabulary

| Term | Definition | Home |
| --- | --- | --- |
| Void Black | Pure achromatic black canvas | [Visual identity](references/VISUAL_IDENTITY.md) |
| Precision Editorial | Typographic hierarchy, asymmetry, editorial composition | [Composition](references/COMPOSITION.md) |
| Color as Information | Color reserved for accent, state, data, and content | [Visual identity](references/VISUAL_IDENTITY.md) |
| Black Mirror | Signature material of interactive controls: deep polished black with local reflections | [Materials](references/MATERIALS.md), [Material recipes](references/MATERIAL_RECIPES.md) |
| Liquid Obsidian | F3 optical extension of Black Mirror | [Optical engine](references/OPTICAL_ENGINE.md) |
| Precision Fluidity | Immediate, physical, interruptible, meaningful motion | [Motion](references/MOTION.md) |
| Adaptive Fidelity | F0 Core, F1 Lite, F2 Standard, F3 Ultra | [Adaptive fidelity](references/ADAPTIVE_FIDELITY.md) |
| Invisible Containers | Grouping by space and type, not boxes | [Composition](references/COMPOSITION.md) |

Superseded: grey, matte, or frosted "Dynamic Glass" definitions. Black Mirror and Liquid Obsidian replace them.

## Instruction precedence

When instructions conflict, the higher layer wins. Capability, accessibility, and safety constraints apply at every layer and can only make a result more conservative.

| Rank | Layer | Can change | Cannot change |
| ---: | --- | --- | --- |
| 0 | User safety, platform accessibility, law | Everything below | — |
| 1 | This constitution | — | — |
| 2 | Canonical identity and tokens (`DESIGN.md`, `tokens/`) | Values within constitutional bounds | Principles |
| 3 | Product context and approved brand configuration (`OBSIDIAN.md`) | Accent, data palette, dials, type extension, approved deviations | Achromatic foundation, Black Mirror recipe, fallback duty |
| 4 | Platform guidelines | Native components, navigation, gestures, system materials | Product meaning and state |
| 5 | Device capability profile | Effective tier, budgets, available primitives | Raising anything above verified capability |
| 6 | Screen or component override | Local layout, density, dial values within product bounds | Global identity, other screens |

An override MUST be explicit, scoped to a named surface, recorded with its reason, and validated. Rules: [Overrides](references/OVERRIDES.md).

An existing product's established theme or type identity is respected during a redesign (layer 3). The conflict and the resulting choice are recorded, not silently resolved.

## Relationship to external skills

External design skills MAY inform method: auditing, critique, context gathering, motion decisions. Their aesthetic defaults MUST NOT override layers 1–3. When another skill's rule conflicts with this constitution, follow this constitution and state the conflict once.
