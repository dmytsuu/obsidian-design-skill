---
name: obsidian-design
description: Apply the Obsidian Design System when a project uses it or the user asks for Void Black, Black Mirror, Liquid Obsidian, or Precision Fluidity. Use for designing, implementing, or reviewing Obsidian web, native, and wearable interfaces.
---

# Obsidian Design System

Use the user's requested scope, product constraints, and existing conventions. Apply Obsidian to the requested surface. Preserve working routes, data, and controls unless the task changes them.

## Rules that apply across platforms

- Keep the default canvas Void Black (#000000) with near-black structural surfaces. Use spacing, alignment, and type to give one value, object, or action clear priority. Use Fixel Display and Fixel Text where appropriate, IBM Plex Mono for technical data, and tested system fallbacks.
- Keep foundation, product accent, semantic state, and data color independent. Functional is the default color expression. Convey essential states and data through text, shape, position, or pattern as well as color.
- Use Black Mirror for selected controls and floating layers. Keep its face deep black and concentrate thin, asymmetric highlights on the edge. Smoked Glass suits a dock, Polished Black suits a focal control, and Liquid Obsidian is an optional F3 optical treatment. Keep repeated rows and reading surfaces solid.
- Use Precision Fluidity. Acknowledge input immediately, keep the hit target stable, and let a newer action interrupt or cancel the previous effect. Use a shared transform only when it connects the same object across states. Commit real state and display critical data independently of motion.
- Define a usable F0 path, then enable enhancements by target capability, preferences, and measured cost. Preserve the meaning, actions, data, focus, and recovery path on every tier. Reduced motion removes nonessential spatial effects. Reduced transparency, forced colors, and unsuitable backgrounds need a readable solid or system surface.

The references use MUST for requirements, SHOULD for defaults with a reasoned exception, and MAY for options. Platform accessibility requirements take precedence over visual fidelity.

## Read the references for the task

| Task | Reference |
| --- | --- |
| Define hierarchy, color, typography, and geometry | [Design definition](references/DESIGN_DEFINITION.md), [Visual identity](references/VISUAL_IDENTITY.md), [Design tokens](references/DESIGN_TOKENS.json) |
| Build controls, a dock, glass, or movement | [Components](references/COMPONENTS.md), [Materials](references/MATERIALS.md), [Motion](references/MOTION.md) |
| Choose tiers, budgets, or a target profile | [Adaptive fidelity](references/ADAPTIVE_FIDELITY.md), [Capability schema](references/CAPABILITIES.schema.json), [Performance](references/PERFORMANCE.md) |
| Implement in a browser | [Web and PWA](references/WEB.md) |
| Implement mobile, desktop, or cross-platform UI | [Native and cross-platform](references/NATIVE.md) |
| Implement a watch or embedded UI | [Wearable and constrained targets](references/WEARABLES.md), then [Zepp OS](references/ZEPP_OS.md) or [Garmin Connect IQ](references/GARMIN_CONNECT_IQ.md) if applicable |
| Check usability or review a result | [Accessibility](references/ACCESSIBILITY.md), [Design review](references/DESIGN_REVIEW.md) |

For a constrained device, resolve the actual model, firmware, display, app type, and inputs. Start with native text and solid geometry. Treat unknown capabilities as unavailable and distinguish measured limits from example budgets.

For implementation or review, exercise the normal entry point and the weakest relevant path. Verify selected, focus, pending, and failure states where applicable. For effects, check reduced preferences, fast repeat, cancellation, and measured cost on supported targets. Report the active fallback and any target that still needs verification.
