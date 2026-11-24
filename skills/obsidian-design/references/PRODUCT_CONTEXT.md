# Product context

Understand the product before choosing components, materials, density, or motion. Product context lives in one file at the user's project root: `OBSIDIAN.md`. Start it from [the template](../assets/OBSIDIAN.template.md). It holds product truth and approved configuration. It does not redefine Obsidian.

## File format

`OBSIDIAN.md` is Markdown for people plus one fenced block tagged `json obsidian-config` for tools. The block validates against [product-context.schema.json](../schemas/product-context.schema.json). Validate with:

```sh
python <skill>/scripts/obsidian.py validate-product OBSIDIAN.md
```

Keep prose and config consistent. If they disagree, the config block wins and the prose is corrected.

| Field | Content | Drives |
| --- | --- | --- |
| `product.purpose` | One sentence: what the product makes possible | Hero choice, copy |
| `product.audience` | Who, in what situation | Density, type size, tone |
| `product.workflows` | Primary jobs in priority order | Layout and navigation |
| `product.primaryActions` | The actions that must never be more than one step away | Mirror Action placement |
| `product.informationHierarchy` | Ordered list of what matters most on the main surfaces | Hero Metric, Open Data Rows |
| `product.environment` | Where it is used: desk, outdoors, in motion, dim room, sunlight | Contrast, size, AOD |
| `interactionFrequency` | Map of action → `constant`, `frequent`, `occasional`, `rare` | [Motion intelligence](MOTION.md#motion-intelligence) |
| `targets` | Platform, app type, layout profile, capability profile path | Tier resolution |
| `inputs` | Verified input methods | Interaction contracts |
| `accessibility` | Standard and any additional commitments | Gates |
| `brand` | Accent and on-accent color, color mode, type extension, established theme | Token overrides |
| `data` | Visualization needs, series count, critical live values | Data palette, update rules |
| `constraints` | Performance, resource, regulatory, offline | Budgets, fallbacks |
| `dials` | Preset plus explicit dial overrides | [Design dials](DESIGN_DIALS.md) |
| `targets[].desiredFidelity` | The design ambition for that target (default F3). Concepts use it; it is never lowered for missing measurements. | [Adaptive fidelity](ADAPTIVE_FIDELITY.md#three-fidelities) |
| `targets[].fidelityConstraint` | Optional lower ceiling with a measured, accessibility, or product reason. A technology stack is never a reason. | [Adaptive fidelity](ADAPTIVE_FIDELITY.md#three-fidelities) |
| `targets[].stack` | Informational only. Never read by the resolver and never a reason to change fidelity. | [Constitution](../CONSTITUTION.md#design-drives-implementation) |
| `overrides` | Scoped, reasoned exceptions | [Overrides](OVERRIDES.md) |

## How to collect it

1. **Look first.** Read existing `OBSIDIAN.md`, `PRODUCT.md`, `DESIGN.md`, README, package manifests, app manifests (`app.json`, `manifest.jsonc`, `Info.plist`, `AndroidManifest.xml`), theme files, routes, and copy. Treat repository evidence as a hypothesis.
2. **Infer and label.** Fill fields you can support with evidence. Mark inferred values with `"inferred": true` in the config or `(inferred)` in prose.
3. **Ask only what changes the build.** Ask at most three questions per round, and only for gaps that materially change implementation: unknown target device, unknown primary action, unknown accent, unknown critical data. Never ask about Obsidian's aesthetics. They are fixed.
4. **Record undecided facts as open.** Use `null` and an `openQuestions` entry. Never invent users, claims, metrics, or device capabilities.
5. **Do not overwrite.** If `OBSIDIAN.md` exists, update only stale or missing fields and say what changed.

When no one can answer (a non-interactive run), proceed with labeled inferences and list them in the first reply.

## What does not belong here

- Visual identity, palettes for neutrals, typefaces for the core roles, or material recipes. Those are Obsidian's.
- Invented testimonials, benchmarks, customers, or pricing.
- Device capability claims without evidence. Those go in a capability profile with evidence.
