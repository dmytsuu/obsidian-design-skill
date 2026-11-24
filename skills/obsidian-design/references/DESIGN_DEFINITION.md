# Design definition

Obsidian is a dark interface system for products that benefit from instrument-like clarity. Its visual foundation is **Void Black + Fixel + IBM Plex Mono**. Its interaction language is **Precision Fluidity**. Its signature materials are **Black Mirror** and **Liquid Obsidian**.

## Normative language

**MUST** and **MUST NOT** are requirements. **SHOULD** and **SHOULD NOT** are defaults with a documented reason for deviation. **MAY** marks an option. Examples show implementation patterns and require target-specific validation. Platform accessibility and safety requirements take precedence. Preserve authorized product behavior, theme, and type roles on existing screens. Where an established product rule or explicit brief overrides a design default, record the actual conflict and resulting choice in the [redesign check](DESIGN_REVIEW.md#before-redesigning-an-existing-screen).

| Principle | Requirement |
| --- | --- |
| Void Black | Start new Obsidian themes with an achromatic `#000000` canvas. Reuse the established product canvas when an existing theme governs the screen. Use near-black surface roles to distinguish functional layers. Honor system contrast or forced-color palettes where applicable. |
| Precision typography | Every view MUST make its primary information or action visually obvious. Material, motion, and brand color SHOULD reinforce that priority. |
| Functional color | Product accent, semantic state, and data/content MUST have distinct roles. Essential meaning MUST survive without hue. |
| Polished light | Black Mirror MUST read as deep polished black with thin, local edge reflections. F2 and below can express depth through static edges, shapes, spacing, and typography. |
| Precision Fluidity | Input MUST produce immediate, intelligible feedback. Spatial movement SHOULD explain a real relationship, especially between a source and its destination. |
| Adaptive fidelity | F0–F3 MUST share meaning, hierarchy, actions, and accurate state. Scale the rendering and input implementation to the platform. |
| Clear product UI | Labels and status MUST support the user's task. Remove ornament that competes with information or creates persistent visual noise. |

## Design references

Black automotive instrument panels and polished piano-black controls inform geometry, restrained light, and stable measurements. Pixel and Material 3 Expressive inform touch response, springs, and meaningful shape changes. Apple Liquid Glass and macOS inform depth and floating navigation. Telegram is a reference for movable or contextual glass controls. The ranking tracker reference supplies the closest material cue: a compact, near-black bottom dock with softly visible table content behind it and a localized outline around the selected destination. Translate these principles into original surfaces and product-specific workflows.

## Design decisions by screen type

| Screen | Hierarchy and surface | Interaction |
| --- | --- | --- |
| Data dashboard | Large primary metric, language-appropriate units, quieter comparisons, solid rows, one floating dock if appropriate | Stable numbers, anchored detail transition, restrained chart changes |
| Editorial or commerce | Hero image or statement, black gallery canvas, one visible primary action | Product tile may expand into detail while preserving source identity |
| Fitness or field tool | Current measurement or next action, correct units and freshness | Immediate values, explicit start/stop states, haptics where useful |
| Media | Artwork owns color, solid black content canvas, one transport layer | Mini-player may transform into full player, transport stays interruptible |
| Small wearable | One dominant number or action, one or two supporting facts, clear route forward/back | Use native or physical input and immediate flat-state feedback |

## Example briefs

**Ranking tracker.** Use Functional color. Place personal rank and performance on the product's dark canvas with quiet dividers and mark the user's row with a label and a thin accent. Render the floating dock in Smoked Glass with a calm edge. Give the current destination a readable label and a compact mark. Collapse to an opaque dock or a simple native list when effects are unavailable. Preserve route, focus, and history.

**StudyPal.** Keep learning content on the black canvas. Allow a selected study card to bridge into its detail route. The recorder may grow from its action button into a panel on supported targets. Keep recording, pause, and stop explicit and give elapsed time immediately in tabular figures. A direct route or dialog MUST handle the same actions on the fallback path.

**Solunar+ and Panchang.** Use functional colors for different event and data categories. Preserve the timing hierarchy on a round display with a large next-event time, named event, and a short secondary list. Carry phases or event types with text and icons so they survive monochrome or a limited palette. Prefer system fonts on a watch unless the specific target passes font and resource tests.

Use [Visual identity](VISUAL_IDENTITY.md) for the composition, [Materials](MATERIALS.md) for surface choice, and [Motion](MOTION.md) for the state changes.
