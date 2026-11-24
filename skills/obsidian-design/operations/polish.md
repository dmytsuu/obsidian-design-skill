# Operation · Polish

Improve typography, composition, spacing, interaction details, and material quality of a working Obsidian surface.

## When
The surface works; it needs to feel finished.

## Inputs
Running surface; audit findings if available.

## Load
[Composition](../references/COMPOSITION.md), [Visual identity](../references/VISUAL_IDENTITY.md), [Materials](../references/MATERIALS.md), [Interaction](../references/INTERACTION.md).

## Steps
1. Look at the render at real size. List the five most visible issues.
2. Typography: scale steps ≥1.25×, tabular live numerals, balanced headings, line length 60–75 ch, no orphans in headings.
3. Spacing: tighter within groups, larger between; heading space above > below; shared baselines.
4. Details the browser or OS draws: selection color, caret, scrollbars, focus ring, `theme-color`, native select colors.
5. Material: face dark at rest and selected; edge local and asymmetric; no idle repaint.
6. Interaction: press feedback on next frame; no dead zones; tooltip skip-delay; loading labels kept.
7. Copy: verbs on buttons, consistent action names, errors with recovery.

## Constraints
No new features, no identity changes, no added motion unless the frequency table supports it.

## Outputs
Changes as a Before / After table; screenshots.

## Verify
Re-render; confirm no regression in focus, states, or contrast.
