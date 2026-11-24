# Overrides

Obsidian resolves design decisions through six layers. The order is in the [constitution](../CONSTITUTION.md#instruction-precedence). This file defines how a lower layer may change a value and how that change is recorded.

```
1 Constitution ──► 2 Canonical identity + tokens ──► 3 Product (OBSIDIAN.md)
        ──► 4 Platform guideline ──► 5 Capability profile ──► 6 Screen / component
Capability, accessibility, and safety constraints apply at every step and only lower fidelity.
```

## What each layer may override

| Layer | Allowed | Forbidden |
| --- | --- | --- |
| Product (3) | `color.brand.*`, `color.data.*` order and values, color mode, dial preset and dial values, type extension (Oswald, product display face), established canvas for an existing product, density | Neutral surface hues, text neutrals, Black Mirror face range, removing fallbacks, focus visibility |
| Platform (4) | Native component choice, system materials, navigation pattern, gestures, system fonts, target sizes per platform | Product meaning, state model, data formatting |
| Capability (5) | Effective tier, budgets, available primitives | Anything upward |
| Screen/component (6) | Dial values within product bounds, local layout, local density, a named component variant | Global tokens, other screens, the product accent |

## Override record

Every override is an entry in the `overrides` array of the `OBSIDIAN.md` config block:

```json
{
  "id": "ranking-graphite-canvas",
  "scope": "surface:rankings",
  "target": "color.surface.canvas",
  "value": "#121212",
  "reason": "Established product canvas, kept during redesign.",
  "layer": "product",
  "approved": true
}
```

- `scope` is `product`, `surface:<name>`, `component:<name>`, or `target:<targetId>`.
- `target` is a token path, a dial name (`dial.motionIntensity`), or a component variant (`component.mirrorDock.variant`).
- An override whose `target` is in the forbidden column for its layer is invalid. `validate-product` rejects it.
- An override of a neutral color that is not achromatic is invalid unless `reason` begins with `accessibility:` or `platform:`.
- `approved: false` records a proposal. Agents MUST NOT apply unapproved overrides.

## Resolution

1. Start from canonical tokens and the product's dial preset.
2. Apply approved product overrides.
3. Apply platform mappings for the target.
4. Resolve the effective tier from the capability profile and runtime preferences ([Adaptive fidelity](ADAPTIVE_FIDELITY.md#resolution-contract)).
5. Apply screen and component overrides for the requested scope.
6. Apply the dial caps in [Design dials](DESIGN_DIALS.md#constraints-that-lower-effective-values).
7. Report the result with every override and cap that applied.

A page-specific override never changes the result for another page. If two overrides at the same layer and scope target the same value, validation fails. Resolve the conflict in `OBSIDIAN.md`.

## Redesigning an existing product

An established theme, type identity, or accent is product truth. Record it as a product override with its reason rather than replacing it silently. The Obsidian default it displaces goes in the override `reason`. See the [redesign check](DESIGN_REVIEW.md#before-redesigning-an-existing-screen).
