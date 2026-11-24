# Operation · Extract

Analyze an existing product and derive its tokens, component patterns, and the overrides needed to bring it under Obsidian.

## When
Before a redesign; when an Obsidian product drifted; when starting `OBSIDIAN.md` for an existing codebase.

## Inputs
Source code (CSS, theme files, component library), screenshots, existing DESIGN.md or tokens.

## Load
[Product context](../references/PRODUCT_CONTEXT.md), [Overrides](../references/OVERRIDES.md), [Visual identity](../references/VISUAL_IDENTITY.md).

## Steps
1. Collect literal values: colors, font families and sizes, radii, spacing, shadows, durations, easings.
2. Cluster them; map each cluster to the nearest Obsidian token. Flag values with no Obsidian role.
3. Classify each difference: **adopt Obsidian** (default), **product override** (established identity, record reason), or **remove** (noise).
4. Inventory repeated components and map them to signature families.
5. Write or update `OBSIDIAN.md` with product facts, overrides (as `approved: false` proposals), and open questions.

## Constraints
Do not overwrite an existing `OBSIDIAN.md` or DESIGN.md without saying what changes. Proposals need user approval before they apply.

## Outputs
Token mapping table; component mapping table; `OBSIDIAN.md` draft; list of chromatic neutrals and other identity conflicts.

## Verify
`obsidian.py validate-product OBSIDIAN.md`; spot-check that mapped tokens render equivalently where the product override keeps the incumbent value.
