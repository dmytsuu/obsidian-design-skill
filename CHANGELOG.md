# Changelog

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
- Motion intelligence (frequency gate), choreography, and platform-native motion including Rails and Hotwire.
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
