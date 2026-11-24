# Operation · Design

Create a new Obsidian interface.

## When
A new screen, flow, component, or product surface with no incumbent design to preserve.

## Inputs
Brief; `OBSIDIAN.md` (create from [template](../assets/OBSIDIAN.template.md) if missing); target platforms and capability profiles (or "unverified").

## Load
[Composition](../references/COMPOSITION.md), [Visual identity](../references/VISUAL_IDENTITY.md), [Design dials](../references/DESIGN_DIALS.md), [Layout profiles](../references/LAYOUT_PROFILES.md), the component contracts you will use, the platform reference for the stack.

## Steps
1. Establish product context. Infer from files; ask at most three material questions.
2. Resolve fidelity, dials, and material per target: `obsidian.py resolve --profile … --product OBSIDIAN.md`. The `design` block is the concept; the `runtime` and `ifProbesPass` blocks are what ships.
3. Write a compact plan: anchor (what leads and why), composition pattern, component list with states, the Black Mirror technique per control and its fallback (see [Material recipes](../references/MATERIAL_RECIPES.md)), the one live region, the one motion moment if any, accent usage. Review it against the brief and the [anti-patterns](../references/ANTI_PATTERNS.md); revise anything generic.
4. Implement F0 first: semantics, content, states, focus, fallback navigation.
5. Add the static Polished Black Mirror to every assigned control (F1+), then live sampling, tracked light, and refraction behind capability probes and preference gates up to the effective tier.
6. Run the [verification loop](../references/VERIFICATION.md).

## Constraints
Constitution layers 1–3 are fixed. One anchor, one accent, one live glass region per view by default; Black Mirror on every interactive control the presence dial assigns. Design the concept at the desired fidelity; never lower it for the implementation technology. No invented data presented as real; label illustrative values.

## Outputs
Implementation; updated `OBSIDIAN.md` (new facts, chosen preset); a short design note listing tier, dials, deviations.

## Verify
Rendered screenshots at target sizes and the weakest tier; selected + focus; reduced motion; one error and one empty state; `obsidian.py lint` on changed files.
