---
name: obsidian-design
description: Apply the Obsidian Design System to design, redesign, audit, polish, animate, materialize, simplify, optimize, or extract interfaces on web, native mobile and desktop, wearables, and embedded displays. Use when a project has an OBSIDIAN.md or uses Obsidian tokens, or when the user asks for Void Black, Black Mirror, Liquid Obsidian, Precision Fluidity, Precision Editorial, or F0-F3 adaptive fidelity.
---

# Obsidian Design System

Obsidian is a dark, editorial, capability-adaptive design system with a premium optical material, Black Mirror, on its interactive controls. Identity is fixed; verified capability decides how each target renders it. Optimize the implementation, not the design ambition. Obsidian never prescribes or penalizes an implementation technology: the same request yields the same identity whether server-rendered, client-rendered, or native.

Work within the user's requested scope and the product's existing conventions. Preserve working routes, data, states, and controls unless the task changes them.

## Start every task

1. **Product context.** Read the project's `OBSIDIAN.md` if it exists and validate it: `python <skill>/scripts/obsidian.py validate-product OBSIDIAN.md`. If it does not exist and the task is larger than a single component, draft one from [assets/OBSIDIAN.template.md](assets/OBSIDIAN.template.md) using [Product context](references/PRODUCT_CONTEXT.md). Ask at most three questions; infer and record the rest.
2. **Target.** For each target, find or write a capability profile ([schema](schemas/capability-profile.schema.json), [examples](profiles/)). Resolve desired, effective, and fallback fidelity, dials, and a material technique per control: `python <skill>/scripts/obsidian.py resolve --profile P [--product OBSIDIAN.md] [--prefs reduced-motion]`. Design the concept at the desired fidelity. Missing measurements never lower the concept; start from a documented profile such as [web-unmeasured](profiles/web-unmeasured.json) and gate unknown capabilities behind runtime probes.
3. **Operation.** Pick the operation below and follow its playbook.
4. **Verify.** Run the [verification loop](references/VERIFICATION.md) and report each result as verified, unverified, or blocked.

`<skill>` is the folder that contains this file. The script needs Python 3.9+ and no packages.

## Constitution in brief

Full text, normative terms, and precedence: [CONSTITUTION.md](CONSTITUTION.md).

1. Darkness defines the foundation: Void Black `#000000`; neutral surfaces stay achromatic.
2. Light reveals the material: local, directional, asymmetric light; no light perimeter, no glow.
3. Color communicates meaning: accent, semantic, and data color are separate; meaning survives without hue.
4. Typography establishes hierarchy: one obvious primary per view; Fixel Display, Fixel Text, IBM Plex Mono.
5. Motion explains interaction: immediate, interruptible, never delays data; no perpetual decoration.
6. Capability determines rendered fidelity: from verified capability, never from a platform or technology name; unknown is off at runtime until verified or probed, and never lowers the design.
7. Performance shapes the implementation, not the ambition: degrade live optics in order; static Black Mirror before flat black.
8. Simplicity preserves identity: space groups before containers do; one live optical region, any number of static mirror controls.
9. Accessibility and functional correctness are mandatory.
10. Verification requires evidence.

Precedence: safety and accessibility > constitution > canonical identity and tokens > product (`OBSIDIAN.md`) > platform guideline > capability profile > screen or component. Lower layers override only what [Overrides](references/OVERRIDES.md) allows.

## Operations

| Operation | Use when | Playbook |
| --- | --- | --- |
| Design | New screen, flow, or product | [design](operations/design.md) |
| Redesign | Existing interface moves to Obsidian | [redesign](operations/redesign.md) |
| Audit | Review against Obsidian, a11y, capability | [audit](operations/audit.md) |
| Polish | Near-final work needs precision | [polish](operations/polish.md) |
| Animate | Add or fix motion | [animate](operations/animate.md) |
| Materialize | Black Mirror or Liquid Obsidian surfaces | [materialize](operations/materialize.md) |
| Simplify | Lower tier or constrained layout | [simplify](operations/simplify.md) |
| Optimize | Missed frame, memory, or asset budgets | [optimize](operations/optimize.md) |
| Extract | Derive tokens and overrides from a product | [extract](operations/extract.md) |

If the request spans several, run them in this order: Extract → Design or Redesign → Materialize → Animate → Simplify → Optimize → Polish → Audit.

## Signature components

Contracts with anatomy, tokens, states, motion, accessibility, and an F0–F3 table. Index and state completeness: [Components](references/COMPONENTS.md).

| Component | Role |
| --- | --- |
| [Mirror Dock](components/mirror-dock.md) | Primary navigation on a Smoked Black Mirror surface |
| [Mirror Action](components/mirror-action.md) | One focal Polished Black action |
| [Hero Metric](components/hero-metric.md) | The dominant reading of a view |
| [Instrument Bar](components/instrument-bar.md) | Linear progress or level |
| [Instrument Ring](components/instrument-ring.md) | Radial progress, mainly round displays |
| [Open Data Row](components/open-data-row.md) | Label-value rows without cards |
| [Morph Capsule](components/morph-capsule.md) | One object that changes state in place |
| [Context Lens](components/context-lens.md) | Anchored detail without leaving context |
| [Floating Sheet](components/floating-sheet.md) | Modal or detent sheet |
| [Editorial Canvas](components/editorial-canvas.md) | Page-level editorial composition |
| [Glance Surface](components/glance-surface.md) | Watch, band, widget, always-on |

## Load only what the task needs

| Task | Read |
| --- | --- |
| Hierarchy, color, type, geometry | [Visual identity](references/VISUAL_IDENTITY.md), [Composition](references/COMPOSITION.md), [Design definition](references/DESIGN_DEFINITION.md), [tokens](tokens/obsidian.tokens.json) |
| Dials and presets | [Design dials](references/DESIGN_DIALS.md), [dial-presets.json](tokens/dial-presets.json) |
| Black Mirror, glass, reflection, refraction | [Materials](references/MATERIALS.md), [Material recipes](references/MATERIAL_RECIPES.md), [Optical engine](references/OPTICAL_ENGINE.md), [visual references](assets/visual-references/README.md) |
| Motion | [Motion](references/MOTION.md), [Interaction](references/INTERACTION.md) |
| Tiers, budgets, layout | [Adaptive fidelity](references/ADAPTIVE_FIDELITY.md), [Performance](references/PERFORMANCE.md), [Layout profiles](references/LAYOUT_PROFILES.md) |
| Web, PWA | [Web](references/WEB.md) |
| iOS, Android, desktop, cross-platform | [Native](references/NATIVE.md) |
| Watch, band, embedded, LVGL | [Wearables](references/WEARABLES.md), [Zepp OS](references/ZEPP_OS.md), [Garmin Connect IQ](references/GARMIN_CONNECT_IQ.md) |
| Review and scoring | [Anti-patterns](references/ANTI_PATTERNS.md), [Quality rubric](references/QUALITY_RUBRIC.md), [Accessibility](references/ACCESSIBILITY.md), [Design review](references/DESIGN_REVIEW.md) |
| Where a rule came from | [Source register](references/SOURCE_REGISTER.md) |

## Dials

Eight dials, 0–10: composition variance, motion intensity, information density, material presence, optical depth, reflectivity, color intensity, typography emphasis. Default preset: 6, 7, 5, 7, 7, 7, 3, 7. Presets set ambition only; resource limits come from capability and measured budgets. Material presence decides which controls carry Black Mirror; missing blur or dynamic reflection changes the technique, not the dial. `resolve` reports every cap it applied.

## Tokens

[tokens/obsidian.tokens.json](tokens/obsidian.tokens.json) (DTCG 2025.10) is the single source. Generated outputs in [tokens/generated](tokens/generated/) cover CSS, JS/TS, SwiftUI, Compose, Zepp OS, Monkey C, a C header for LVGL, and the frontmatter of [DESIGN.md](DESIGN.md). Edit the source, then run `build-tokens`. Never hand-edit generated files.

## Tools

```sh
python <skill>/scripts/obsidian.py validate                 # tokens, schemas, profiles, presets, generated files
python <skill>/scripts/obsidian.py validate-product OBSIDIAN.md
python <skill>/scripts/obsidian.py validate-profile profile.json
python <skill>/scripts/obsidian.py resolve --profile profile.json [--product OBSIDIAN.md] [--prefs a,b] [--degrade N] [--json]
python <skill>/scripts/obsidian.py scenarios                # synthetic regression scenarios and resolver invariants
python <skill>/scripts/obsidian.py check-budget --profile profile.json --usage usage.json
python <skill>/scripts/obsidian.py lint page.html styles.css  # heuristic anti-pattern checks
python <skill>/scripts/obsidian.py contrast color.text.secondary color.surface.raised
python <skill>/scripts/obsidian.py build-tokens [--check]
python <skill>/scripts/obsidian.py check-docs
```

`lint` is heuristic. A clean result is not a design review; read [Anti-patterns](references/ANTI_PATTERNS.md) for what it cannot detect.

## Examples

[examples/](examples/README.md): a web F3 reference with data-rich and content-rich views and every tier switchable, native SwiftUI and Compose snippets, and a constrained wearable F0/F1 implementation. Each states what was and was not verified.

## Honest reporting

Never state that a render, interaction, device, accessibility, or performance check passed unless it ran in this session. Name each check and its result. List pending checks and the weakest target that was not exercised.
