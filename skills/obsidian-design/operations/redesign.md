# Operation · Redesign

Transform an existing interface into Obsidian while preserving its behavior.

## When
An incumbent screen or product exists and the user wants Obsidian applied or a new look.

## Inputs
The running app or its source; existing theme and tokens; `OBSIDIAN.md` if present.

## Load
[Design review · before redesigning](../references/DESIGN_REVIEW.md#before-redesigning-an-existing-screen), [Overrides](../references/OVERRIDES.md), [Composition](../references/COMPOSITION.md), relevant component contracts.

## Steps
1. Inventory routes, controls, settings, and states, including those behind menus, first run, empty, and error. Mark each retained, moved, or removed with a reason.
2. Extract the incumbent's product truth (copy, data model, preferences). Run [Extract](extract.md) if tokens are unknown.
3. Record conflicts between product rules and Obsidian defaults as product overrides with reasons (established canvas, type, accent).
4. Plan the new composition; keep every action reachable.
5. Implement incrementally behind the existing routes. Keep URLs, field names, and analytics hooks.
6. Verify parity: every inventoried item works; then visual and accessibility checks.

## Constraints
Never silently drop a control, state, or setting. Do not split the difference between the old look and Obsidian; overrides are explicit.

## Outputs
Implementation; inventory table; override records; Before/After screenshots.

## Verify
Parity checklist passes; Before/After at the same sizes; [rubric](../references/QUALITY_RUBRIC.md) with no hard failures.
