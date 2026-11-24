---
name: obsidian-design
description: Apply the Obsidian Design System when a project uses it or the user asks for Void Black, Black Mirror, Liquid Obsidian, or Precision Fluidity. Use for designing, implementing, or reviewing Obsidian web, native, and wearable interfaces.
---

# Obsidian Design System

Use the user's requested scope, product constraints, and existing conventions. Apply Obsidian to the requested surface. Preserve working routes, data, and controls unless the task changes them.

For a redesign, inspect the existing screen, shared controls, theme, and configurable states before proposing a layout. A screenshot records visible design. Check the implementation or product notes for behavior and states it cannot show. Document any actual collisions between product rules and Obsidian defaults, and identify the requirement that wins. Use the [redesign check](references/DESIGN_REVIEW.md#before-redesigning-an-existing-screen).

## Rules that apply across platforms

- Use Void Black (#000000) as the default canvas for new Obsidian surfaces. Honor an established product theme or type identity when redesigning an existing screen. Use spacing, alignment, and type to give one value, object, or action clear priority.
- Keep foundation, product accent, semantic state, and data color independent. Functional is the default color expression. Convey essential states and data through text, shape, position, or pattern as well as color.
- Use Black Mirror for selected controls and floating layers. Keep its face deep black at rest and while selected. Use thin, local, asymmetric reflections. A continuous light perimeter or a lifted gray face fails normal-mode Black Mirror. Show selection with a compact mark, readable label, or comparable cue. Give keyboard focus its own visible cue, including while selected. Smoked Glass suits a dock, Polished Black suits a focal control, and Liquid Obsidian is an optional F3 optical treatment.
- Use Precision Fluidity. Acknowledge input immediately, keep the hit target stable, and let a newer action interrupt or cancel the previous effect. Use a shared transform only when it connects the same object across states. Commit real state and display critical data independently of motion.
- Define a usable F0 path, then enable enhancements by target capability, preferences, and measured cost. Preserve the meaning, actions, data, focus, and recovery path on every tier. Reduced motion removes nonessential spatial effects. Reduced transparency, forced colors, and unsuitable backgrounds need a readable solid or system surface.

The references use MUST for requirements, SHOULD for defaults with a reasoned exception, and MAY for options. Platform accessibility requirements take precedence over visual fidelity.

## Read the references for the task

| Task | Reference |
| --- | --- |
| Define hierarchy, color, typography, and geometry | [Design definition](references/DESIGN_DEFINITION.md), [Visual identity](references/VISUAL_IDENTITY.md), [Design tokens](references/DESIGN_TOKENS.json) |
| Build controls, a dock, glass, or movement | [Components](references/COMPONENTS.md), [Materials](references/MATERIALS.md), [Motion](references/MOTION.md) |
| Choose tiers, budgets, or a target profile | [Adaptive fidelity](references/ADAPTIVE_FIDELITY.md), [Capability schema](references/CAPABILITIES.schema.json), [Performance](references/PERFORMANCE.md) |
| Create or implement a web mockup, including a static design artifact | [Web and PWA](references/WEB.md), [Accessibility](references/ACCESSIBILITY.md), [Design review](references/DESIGN_REVIEW.md), and [Materials](references/MATERIALS.md) if showing glass |
| Implement mobile, desktop, or cross-platform UI | [Native and cross-platform](references/NATIVE.md) |
| Implement a watch or embedded UI | [Wearable and constrained targets](references/WEARABLES.md), then [Zepp OS](references/ZEPP_OS.md) or [Garmin Connect IQ](references/GARMIN_CONNECT_IQ.md) if applicable |
| Check usability or review a result | [Accessibility](references/ACCESSIBILITY.md), [Design review](references/DESIGN_REVIEW.md) |

For a constrained device, resolve the actual model, firmware, display, app type, and inputs. Start with native text and solid geometry. Treat unknown capabilities as unavailable and distinguish measured limits from example budgets.

Exercise the normal entry point and the weakest relevant path when the task and tools allow. For mockups, verify rendered appearance and selected + keyboard focus when rendering and input checks are permitted. When checks are unavailable or outside the allowed workflow, mark the affected results unverified and name the checks still pending.
