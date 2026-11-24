# Audit of Obsidian 1.x

Baseline: `main` at `17859f8` (3 commits, 19 files). This records what existed before 2.0.0 and how each finding was handled. External research is in the [source register](../skills/obsidian-design/references/SOURCE_REGISTER.md).

## What 1.x already did well (kept)

| Area | Where |
| --- | --- |
| Void Black canvas and the `#000 / #080808 / #101010 / #181818` elevation ladder | Visual identity, tokens |
| Color as Information: independent foundation, brand, semantic, and data layers; three color modes | Visual identity |
| Black Mirror (Smoked Glass, Polished Black) with numeric parameters, states, and named failure modes | Materials |
| Liquid Obsidian as the F3 Black Mirror variant, superseding grey or matte Dynamic Glass | Materials |
| Precision Fluidity: interruptibility, state committed independently of motion | Motion |
| F0–F3 tier matrix, resolution contract, degradation order | Adaptive fidelity |
| Component state contract, preference handling, focus independent of selection | Components, Accessibility |
| Measured performance budgets | Performance |
| Platform guides with real API names | Web, Native, Wearables, Zepp OS, Garmin |

## Gaps and how 2.0.0 addressed them

| Finding | 1.x state | 2.0.0 |
| --- | --- | --- |
| Precision Editorial | One sentence on precise typography | [Composition](../skills/obsidian-design/references/COMPOSITION.md): anchor, scale ratio, asymmetric grids |
| Invisible Containers | Implied; metric "Solid cards" recipe contradicted it | Named principle; metric recipe changed to an unboxed group |
| Liquid Obsidian implementation | Prose only | [Optical engine](../skills/obsidian-design/references/OPTICAL_ENGINE.md) O0–O5 ladder, working web specular in the [web example](../skills/obsidian-design/examples/web-f3/index.html) |
| Token distribution | Custom JSON only | DTCG source plus nine generated outputs |
| Capability schema | Booleans; no refresh, memory, or always-on fields; no validator | v2 schema with verified/unsupported/unknown states, evidence methods, budgets; validator and resolver |
| Bands and embedded displays | One paragraph | Fitness band and LVGL sections, `narrow-band` and `embedded` layout profiles |
| Design review | Manual checklist only | 100-point rubric, hard failures, anti-pattern library, heuristic lint |
| Operations, product context, overrides, dials | Missing | Nine playbooks, `OBSIDIAN.md` with schema, six-layer override model, seven dials with caps |
| Worst-case data | Missing | Worst-case data section in Anti-patterns |
| Examples | README promised them; none existed | Web, native, and wearable examples with verification tables |
| Evals | Missing | Behavioral tasks and trigger phrases in `evals/`; unit tests for the tool |

## Conflicts resolved

| # | Conflict | Resolution |
| --- | --- | --- |
| C1 | `selectedSurface #181818` versus Black Mirror faces kept within `#030303`–`#101010` | `color.interaction.selectedSurface` is now `#101010`; `material.blackMirror.faceMax` added; the validator enforces both |
| C2 | `pressed #303030` read as a lifted grey face | Renamed `color.surface.pressedSolid`, restricted to F0/F1 solid controls |
| C3 | `#777777` fails AA off-canvas (4.25:1 on raised, 3.97:1 on overlay) | `onlyOn: color.surface.canvas` metadata; the validator checks it on canvas |
| C4 | `#666666` boundary is 3.09:1 on overlay and 2.30:1 on pressed | Kept; validator checks ≥3:1 on canvas, raised, overlay; pressed is a fill, not a boundary background |
| C5 | Metric "Solid cards" versus Invisible Containers | Changed to "Content or metric group", unboxed by default |
| C6 | README claimed examples that did not exist | Examples added; README rewritten |
| C7 | "Matte finish" wording near glass | Clarified as opaque Solid Black, never matte glass |

## Refinements

- Typography: Fixel Display, Fixel Text, and IBM Plex Mono are the default voice; other faces are explicit fallbacks or extensions.
- Motion: a frequency gate runs before duration choice; keyboard-initiated actions are not animated; the accelerating curve is documented as exit-only.
- SKILL.md: rewritten as an operation and component router with load rules.
