# Operation · Simplify

Adapt an interface to a lower tier or a constrained layout profile while keeping it intentionally designed.

## When
Porting to a watch, band, widget, embedded panel, older device, or providing the F0/F1 path.

## Inputs
Source surface; target capability profile; layout profile.

## Load
[Adaptive fidelity](../references/ADAPTIVE_FIDELITY.md), [Layout profiles](../references/LAYOUT_PROFILES.md), [Glance Surface](../components/glance-surface.md), [Wearables](../references/WEARABLES.md), and [Zepp OS](../references/ZEPP_OS.md) or [Garmin](../references/GARMIN_CONNECT_IQ.md) if relevant.

## Steps
1. List the source's information hierarchy and actions. Keep the top reading and the essential actions; move the rest to a details route.
2. Recompose for the layout profile. Do not scale.
3. Map each component to its F0/F1 row in its contract.
4. Replace live effects with their static equivalents: Polished Black Mirror where gradients exist, Baked Black Mirror within the bitmap budget, native primitives at F0. Keep text live; use the platform's fonts unless a custom font passes glyph and memory tests.
5. Count widgets and decoded assets against budgets.

## Constraints
Meaning, values, units, state, and error recovery survive. Material identity survives wherever the target can draw it. No baked screens. Unknown capabilities stay off at runtime unless a probe enables them.

## Outputs
Simplified implementation; mapping table (source element → constrained element or details route); budget usage.

## Verify
Simulator render at each supported resolution; real hardware when available; `obsidian.py check-budget`.
