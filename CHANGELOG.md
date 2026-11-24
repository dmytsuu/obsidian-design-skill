# Changelog

## 2.1.0 — 2026-11-24

Material identity correction and technology agnosticism. Obsidian is not a flat black UI with optional glass: Black Mirror is the signature material of interactive controls, and implementations optimize how it renders, not whether it appears.

### Breaking

- Product context schema 2.1.0: a target's `maxFidelity` becomes `desiredFidelity` (design ambition, default F3). A real limit moves to the optional `fidelityConstraint` with a reason; a technology stack is rejected as a reason. `stack` is informational and never read.
- Eight dials: `materialPresence` is added. The default preset is 6, 7, 5, 7, 7, 7, 3, 7.
- `resolve` output is restructured into `fidelity` (desired, effective, conditional, fallback), `design`, `runtime`, and `ifProbesPass` blocks, each with a technique per interactive role and separated material properties.

### Changed

- Presets set ambition only. `performance`, `functional-dashboard`, `content-focused`, `wearable`, and `constrained-embedded` keep polished material (optical depth and reflectivity raised; `performance` now matches `default` optically).
- Caps no longer lower optical depth or reflectivity for missing blur, F1/F2, or reduced transparency. Those change the technique, not the design value.
- F1 renders Polished Black Mirror (gradient face, internal reflection, asymmetric edge) instead of solid black. Reduced transparency keeps the polished face; increased contrast keeps it and adds a boundary; only F0 and forced colors drop the mirror.
- One live backdrop region per view is the initial budget when blur is verified; static Black Mirror controls coexist without counting against it.
- Measured pressure follows a seven-step degradation order: refraction, displacement, tracked reflections, extra live regions, live blur to Polished, Polished to Baked, then solid or native.
- Responsive specular requires verified `dynamicReflections`; unknown capabilities with a `probe` are enabled at runtime only when the probe passes and never lower the concept.
- Quality rubric: Material identity (15 points) with six criteria; unjustified flatness on a capable target scores 0 and is a P1 finding.
- Web example: F1 is polished; the capsule is static so the dock is the only live region; a segmented control and a switch show static mirror controls.
- Native examples: Swift keeps the polished face under reduced transparency and increased contrast; Compose uses a `polishedMirror` modifier instead of a flat fill.

### Added

- `references/MATERIAL_RECIPES.md`: Polished, Smoked, Dynamic, Liquid Obsidian, and Baked recipes with correct/incorrect checks.
- `assets/visual-references/`: seven actual-size (640 × 360, 1x) PNG references and their source page.
- Tokens `material.blackMirror.polishedFaceTop`, `polishedFaceBottom`, `internalReflection`, `edgeCounterPeak`.
- Profile `web-unmeasured` with runtime probes; capability `probe` field.
- `obsidian.py scenarios` and `evals/regression/scenarios.json`: 17 synthetic, product-neutral scenarios across categories and device classes; resolver invariants checked on every result.
- `resolve --degrade N`; resolver invariants (`check_invariants`) tested across every profile, preset, preference set, and degradation step.
- Anti-patterns `flat-identity-loss` and `speculative-degradation`; constitution section "Design drives implementation".
- Six behavioral eval tasks for material identity and stack agnosticism.

### Removed

- Framework-specific guidance: the web framework integration section, its example layout and controller, the framework row in platform motion, and named cross-platform frameworks in native guidance. Replaced by architecture-neutral criteria and non-exclusive platform techniques. `check-docs` now fails on framework-specific guidance in skill files.
- `lint` no longer keys on template file extensions; any non-CSS file is treated as markup.

## 2.0.0 — 2026-11-24

Obsidian becomes a capability-adaptive design engineering framework. Identity is unchanged: Void Black, Precision Editorial, Color as Information, Black Mirror, Liquid Obsidian, Precision Fluidity, F0–F3, Invisible Containers, Performance First.

### Breaking

- `references/DESIGN_TOKENS.json` is replaced by DTCG 2025.10 tokens in `tokens/obsidian.tokens.json`. Paths are camelCase groups (`color.surface.canvas`, `motion.quick`); ranges and tier metadata live in `$extensions["io.obsidian"]`.
- `references/CAPABILITIES.schema.json` is replaced by `schemas/capability-profile.schema.json` 2.0.0. Capabilities are `{state: verified | unsupported | unknown, method, evidence}` objects instead of booleans; `unknown` is treated as unsupported. See the migration note in Adaptive fidelity.
- `color.surface.pressed` is renamed `color.surface.pressedSolid` and limited to F0/F1 solid controls.
- `color.interaction.selectedSurface` changes from `#181818` to `#101010` so selected Black Mirror faces stay in range.

### Added

- `CONSTITUTION.md`: ten principles, MUST/SHOULD/MAY/FALLBACK terms, signature vocabulary, six-layer precedence.
- Product context: `OBSIDIAN.md` convention, template, and schema.
- Seven design dials, eight presets, and caps from tier, capability, preferences, color mode, and layout profile.
- Override model with forbidden targets per layer.
- Nine operation playbooks: design, redesign, audit, polish, animate, materialize, simplify, optimize, extract.
- Eleven signature component contracts with F0–F3 tables.
- Optical engine (O0–O5), material model, luminance transfer, and material fallback contract.
- Motion intelligence (frequency gate), choreography, and platform-native motion, including one web framework integration that 2.1.0 removed.
- Capability profile schema 2.0.0, five illustrative profiles, nine layout profiles, resource budgets, widget economy, asset baking and font fallbacks.
- Fitness band and LVGL guidance.
- Anti-pattern library, 100-point quality rubric with hard failures, verification loop.
- `scripts/obsidian.py` (stdlib only): `validate`, `validate-product`, `validate-profile`, `resolve`, `check-budget`, `lint`, `contrast`, `check-docs`, `build-tokens`.
- Generated tokens: CSS, JS with TypeScript declarations, SwiftUI, Compose, Zepp OS, Monkey C, C header, DESIGN.md frontmatter.
- `DESIGN.md` in the DESIGN.md alpha format.
- Examples: web F3 (data-rich and content-rich), native mobile, constrained wearable.
- Unit tests (30) and behavioral eval tasks.
- Source register for external research, `docs/AUDIT.md`, `docs/VERIFICATION_REPORT.md`, `AGENTS.md`.

### Changed

- `SKILL.md` is an operation and component router with load rules.
- Default typography is Fixel Display, Fixel Text, and IBM Plex Mono; other faces are fallbacks or extensions.
- The metric "card" recipe is an unboxed group by default.
- Matte is defined as opaque Solid Black, never matte glass.
- The accelerating easing curve is documented as exit-only.

### Fixed

- README no longer promises examples that did not exist.
- Off-canvas use of `#777777` is flagged by metadata and contrast checks.

## 1.0.0

Initial Obsidian Design System skill.
