# Source register

External work studied for Obsidian 2.0. Inspected 2026-11-24. Obsidian adapts principles and writes its own rules. No third-party skill text or code is copied into this skill. Facts marked **reported** come from the source itself and were not independently reproduced.

Verification levels: **read** = source files or docs read directly · **partial** = some pages unreadable (client-rendered or 404) · **unverified** = existence confirmed, content not read.

## Agent skills

| Source | Version inspected | License | Level |
| --- | --- | --- | --- |
| [Impeccable](https://github.com/pbakaus/impeccable) | `b49177d`, skill 4.10.0 | Apache-2.0 | read |
| [Taste Skill](https://github.com/Leonxlnx/taste-skill) | `6c0b5c7` (2.5.1); v2-experimental from history `f6831c5` | MIT | read |
| [UI/UX Pro Max](https://github.com/nextlevelbuilder/ui-ux-pro-max-skill) | `f2f7266` | MIT | read |
| [Emil Kowalski skills](https://github.com/emilkowalski/skills) | `64eb3de` | MIT | read |
| [animations.dev](https://animations.dev/) | page 2026-11-24 | Paid course | partial (landing page only) |
| [Mobile Design Skills](https://github.com/ivan-magda/mobile-design-skills) | `400ea3f` | MIT | read |
| [Anthropic frontend-design](https://github.com/anthropics/skills/tree/main/skills/frontend-design) | `e4bb5d9` | Apache-2.0 (skill `LICENSE.txt`) | read |
| [Vercel Web Interface Guidelines](https://github.com/vercel-labs/web-interface-guidelines) | `434b7f9` | MIT | read |
| [Polished UI Skills](https://github.com/iamaanahmad/polished-ui-skills) | `eaf9249` | MIT | read (structure) |

### Impeccable

- **Findings.** SKILL.md is a router. Each of 24 commands loads its own playbook. `init` writes durable product facts to `PRODUCT.md` and never asks about aesthetics. `document` derives `DESIGN.md` from code. A "craft floor" file loads just before any UI edit. A 62-rule deterministic detector (`slop` and `quality` categories) runs as a CLI, an edit hook, or SARIF in CI. Audit scores five dimensions 0–4 with P0–P3 findings. A degraded mode continues when its launcher fails.
- **Adopted.** Operation playbooks loaded on demand. Product context separated from visual identity. A pre-edit quality floor. Rule IDs with categories for a static linter. Severity levels. Prose-only operation when scripts are unavailable.
- **Rejected.** Its aesthetic push toward "out-of-distribution" work, font-fetch defaults, live browser overlay, and an Apply fallback that runs a CLI agent with approvals bypassed. Obsidian's identity is fixed, so the context interview is shorter.
- **Limitations.** The detector is a compiled binary. Obsidian writes its own small stdlib linter.

### Taste Skill

- **Findings.** v2-experimental defines three 1–10 dials (`DESIGN_VARIANCE`, `MOTION_INTENSITY`, `VISUAL_DENSITY`), an inference table from brief words, and use-case presets. v2.5 replaces dials with scripted "dealing" against a history file, plus a browser `gate.mjs` run from a Stop hook.
- **Adopted.** Named dials with inference and presets. Composition variance kept explicit. A browser gate becomes an optional verification step.
- **Rejected.** Mandatory hover micro-animations, card loops, pulsing diagrams, one or two "dealt moments" per page, shader scenes, and photo quotas. These create perpetual decorative motion and conflict with Precision Fluidity and Performance First.

### UI/UX Pro Max

- **Findings.** CSV knowledge bases (89 styles, 194 product types, 141 UX rules, 22 stacks). Stdlib BM25 search with domain routing and a "retry once, then admit no match" contract. `MASTER.md` plus `pages/<page>.md` overrides that are never force-overwritten without consent. DTCG and CSS token export. `validate_data.py` checks headers, keys, and JSON columns.
- **Adopted.** Layered master and override files. "No fabricated match" contract. Token export targets. Data validation in CI.
- **Rejected.** Style catalogue, palette generation, and product-to-style recommendations. These would replace the Obsidian identity. A BM25 search library is deferred until Obsidian's pattern data is large enough to need it.

### Emil Kowalski skills and animations.dev

- **Findings.** Decision order: frequency, purpose, easing, duration. Animations seen 100+ times a day get none. Keyboard-initiated actions do not animate. UI motion stays under 300 ms except modals, drawers, sheets, and toasts. No `scale(0)` starts. Origin-aware popovers. Tooltip delay is skipped after the first. CSS transitions over keyframes for interruptible UI. `@starting-style` for entry. A worst-case data catalogue (`break-ui`). A required Before/After table for reviews. animations.dev is a paid course; only its landing page was read.
- **Adopted.** Frequency gate as step one of Motion Intelligence. Keyboard-action rule. Origin-aware entry. Skip-delay. Interruptible transitions. Worst-case data catalogue as a harden input. Before/After review tables.
- **Tension recorded.** Emil rejects ease-in for UI. Obsidian keeps `cubic-bezier(0.3, 0, 1, 1)` for exits only at ≤180 ms, where acceleration away is the intended reading. Obsidian keeps `motion.hero` (450–600 ms) for rare, nonblocking transitions only.

### Mobile Design Skills

- **Findings (reported, iOS 26 / Android 16).** Glass belongs only on the control layer, never on content or on other glass. `GlassEffectContainer` groups nearby glass. `.interactive()` costs GPU. Reduce Transparency needs an opaque path. M3 Expressive uses springs, spatial versus effects specs, and size-matched speed tokens. Predictive Back and edge-to-edge are mandatory on recent Android.
- **Adopted.** Two-layer model (content opaque, controls may be glass). Spatial springs for bounds and position, critically damped effects springs for color and opacity. Speed matched to element size. Platform navigation preserved.
- **Rejected.** "Use all 48 color roles", 35-shape variety, and per-screen compound expressiveness. Obsidian stays achromatic and geometrically restrained.

### Anthropic frontend-design

- **Findings.** Ground the design in subject matter. Spend boldness in one place. Lists generated-design clusters, including near-black canvases with one acid accent, tinted near-blacks standing in for black, uppercase eyebrows, middle-dot meta strings, identical rounded cards, and monospace as costume.
- **Adopted.** One focal element per view. A plan-then-review pass against the brief. Copy rules: active voice, consistent action names, errors that state the fix.
- **Consequence for Obsidian.** Void Black is pure `#000000`, not a tinted near-black. The brand accent is supplied per product. The example accent `#FF344E` must not become a default that every product inherits.

### Vercel Web Interface Guidelines

- **Findings.** About 130 checks across interactions, animation, layout, content, forms, performance, design, and copy. Includes URL-as-state, loading buttons that keep their label, no dead zones, `touch-action: manipulation`, `overscroll-behavior: contain`, submit enabled until in flight, errors focused on submit, `theme-color` matching the background, and locale-aware formats.
- **Adopted.** Web audit checks in [Web](WEB.md#interface-correctness-checks) and the audit operation.
- **Rejected.** Preferring APCA over WCAG 2 as the gate. WCAG 2.2 AA remains the release gate. APCA MAY be reported as advisory.

### Polished UI Skills

- **Findings.** One shared `RULES.md` with thin adapters for Cursor, Kiro, and generic agents. Platform references are split by concern (iOS patterns, Android patterns, mobile navigation) under one workflow and one scorecard.
- **Adopted.** One normative core with per-platform files that map rather than restate it. Obsidian already uses this shape.

## Standards

| Source | Version | License | Level |
| --- | --- | --- | --- |
| [Agent Skills specification](https://agentskills.io/specification) | page 2026-11-24 | — | read |
| [Google DESIGN.md](https://github.com/google-labs-code/design.md) | `db977b3`, format `alpha` | Apache-2.0 | read (stitch.google.com spec page returned no content) |
| [DTCG Format Module](https://www.designtokens.org/TR/2025.10/format/) | 2025.10, stable, 2025-10-28 | W3C CG | read |
| [DTCG Color Module](https://www.designtokens.org/TR/2025.10/color/) | 2025.10 | W3C CG | read |
| [Awesome DESIGN.md](https://github.com/VoltAgent/awesome-design-md) | `fcc7028` | MIT | read (samples) |

- **Agent Skills.** `name` is 1–64 characters (`a-z`, `0-9`, `-`) and matches the folder. `description` is ≤1024 characters. SKILL.md body is under 500 lines and about 5,000 tokens. References stay one level deep. `scripts/`, `references/`, `assets/` are conventions. **Adopted** in full. `skills-ref validate` was not run (not installed).
- **DESIGN.md (alpha).** YAML frontmatter keys `version`, `name`, `description`, `colors`, `typography`, `rounded`, `spacing`, `motion`, `components`. `{path}` references. Ten ordered `##` sections. Linter `npx @google/design.md lint`. **Adopted.** Obsidian's `DESIGN.md` frontmatter is generated from the canonical tokens so there is one source of truth. Material, capability, and interaction specifications stay in references. The official linter was not run here because it requires a package download.
- **DTCG 2025.10.** Tokens have `$value` and `$type`. Groups inherit `$type`. References use `{a.b}`. Colors are objects with `colorSpace`, `components`, `alpha`, and `hex`. Dimensions are `{value, unit}` with `px` or `rem`. Durations are `{value, unit}`. `cubicBezier` is a four-number array. Vendor data lives in `$extensions` under reverse-domain keys. Files end in `.tokens.json`. **Adopted** as the canonical token format. Ranges and fidelity metadata live in `$extensions["io.obsidian"]`.
- **Awesome DESIGN.md.** Community reconstructions, not brand specifications. The Ferrari analysis uses a `#181818` canvas. The SpaceX analysis uses pure black with imagery-led austerity. The Raycast analysis uses a slightly cool `#07080A` canvas. One file contains a malformed key. **Use:** reference only. These confirm that pure black plus imagery-led editorial composition is distinct from common near-black product themes.

## Optical materials

| Source | Version | License | Level |
| --- | --- | --- | --- |
| [gentpan/liquidglass](https://github.com/gentpan/liquidglass) | `d5db099` | MIT | read |
| [jcm-developer/liquid-glass-components](https://github.com/jcm-developer/liquid-glass-components) | `344ff65` | MIT | read |
| [sohumsuthar/liquid-glass](https://github.com/sohumsuthar/liquid-glass) | `fb0e2dd` | MIT | read |
| [tomagranate/liquid-glass](https://github.com/tomagranate/liquid-glass) | `efe4892` | MIT | read |

- **Techniques found.** (1) A displacement map built from a signed distance to a rounded rectangle, a surface-height profile, and Snell refraction, encoded in R/G with a specular term in B. (2) `feDisplacementMap` in an SVG filter graph with optional per-channel dispersion. (3) `backdrop-filter: url(#filter)`, which works in Chromium only. (4) A cross-browser alternative that applies `filter: url()` to a painted copy of the backdrop. (5) A WebGL backend for video and large areas. (6) Directional rim specular with a light angle.
- **Reported limits.** WebKit caches filter output per id and loads `feImage` asynchronously. Engines convert displacement `scale` differently. WebKit caps filter input size. `<video>` does not enter the SVG filter pipeline in WebKit. Filters fail without `color-interpolation-filters="sRGB"`. jcm gates refraction to Chromium, a fine pointer, and no reduced transparency, increased contrast, or forced colors.
- **Key contrast.** sohumsuthar reports a macOS Control Center transfer of about `L_glass = 0.58 · L_backdrop + 34`. It lifts black about 4.3×, so the panel reads grey on any wallpaper. **Black Mirror rejects a positive intercept.** Its transfer is `L_out ≈ (1 − a) · L_backdrop` plus a local edge term, where `a` is black tint opacity. See [Optical engine](OPTICAL_ENGINE.md).
- **Adopted.** SDF-based rim geometry, directional asymmetric specular, Chromium-gated refraction restricted to the rim band, and capability gating.
- **Rejected.** Refraction as a default. Chromatic dispersion as an identity feature. Whole-page or large-area filters. WebGL as a requirement. Glass over video on WebKit.

## Interaction and motion libraries

| Source | Version | License | Level |
| --- | --- | --- | --- |
| [Base UI](https://base-ui.com/) | v1.9.0 | MIT | partial |
| [React Aria](https://react-aria.adobe.com/) | — | not stated on pages read | partial |
| [Motion](https://motion.dev/) | 14.14.0 | "free and open source" (no license named on pages read) | partial |
| [GSAP](https://gsap.com/) | v3.15 | "100% free" (license name not stated on pages read) | partial |
| [Rive](https://rive.app/) | — | runtimes MIT | partial |

- **Findings.** Base UI dialog: focus moves in on open, Tab loops, Esc requests close, `initialFocus` and `finalFocus` props, `data-starting-style` and `data-ending-style` for enter/exit. React Aria: `data-pressed` behaves like `:active` but clears when the pointer drags off, hover is not applied on touch, focus is contained in overlays and restored on close. Motion: springs take stiffness/damping/mass or duration/bounce. `MotionConfig reducedMotion="user"` disables transform and layout animation but keeps opacity and color. GSAP lists `gsap.matchMedia()` under accessibility. Rive runtimes offer state machines and semantics for screen readers.
- **Adopted.** Framework-independent contracts in [Interaction](INTERACTION.md): press, cancel on drag-off, no hover on touch, focus containment and restoration, enter/exit attributes, reduced-motion behavior that keeps opacity cues.
- **Not adopted as dependencies.** None is required. No library is recommended or required; these entries record where findings came from. Rive MAY drive an F3 illustrative asset only with a static F0 equivalent.

## Native and constrained platforms

| Source | Version | Level |
| --- | --- | --- |
| [Compose `MotionScheme`](https://developer.android.com/reference/kotlin/androidx/compose/material3/MotionScheme) | added in Material3 1.5.0 | read |
| [m3.material.io](https://m3.material.io/) | — | unverified (client-rendered) |
| [Apple HIG](https://developer.apple.com/design/human-interface-guidelines/) and SwiftUI glass docs | — | unverified (client-rendered) |
| [LVGL](https://lvgl.io/docs/open/) | v9.6.0, MIT | read |
| [Zepp OS](https://docs.zepp.com/) | — | carried from Obsidian 1.x references, not re-read |
| [Garmin Connect IQ](https://developer.garmin.com/connect-iq/) | — | carried from Obsidian 1.x references, not re-read |

- **Compose.** `MotionScheme.expressive()` and `standard()`. Six specs: fast, default, and slow for spatial and for effects. Spatial specs may change shape or bounds. Effects specs are for color and alpha. No numeric spring values are published on the page read. Stability annotation not confirmed.
- **Apple.** `glassEffect`, `GlassEffectContainer`, and related APIs referenced in [Native](NATIVE.md) were not re-verified in this session. Treat API names as requiring an availability check against the installed SDK.
- **LVGL.** Partial, direct, and full render modes (partial buffers ≥1/10 screen recommended). Default refresh period 33 ms. Opacity layers, blend modes, masks, transforms, and corner clipping allocate draw layers. Transform layers are full-size and not chunkable. `LV_GRADIENT_MAX_STOPS` defaults to 2. Built-in bitmap fonts at 1–8 bpp, compressed fonts render about 30% slower. Image cache `LV_CACHE_DEF_SIZE` defaults to 0. `LV_USE_PERF_MONITOR` and `LV_USE_MEM_MONITOR` report FPS, CPU, and memory. Requirements: >64 kB flash, >2 kB heap with >48 kB recommended. **Adopted** into [Performance](PERFORMANCE.md) and [Wearables](WEARABLES.md#embedded-displays-and-lvgl).

## Attribution

No third-party code or prose is included. If a future contribution reuses code from an Apache-2.0 source (Impeccable, Anthropic skills, DESIGN.md), it MUST keep that source's license notice and add a NOTICE entry.
