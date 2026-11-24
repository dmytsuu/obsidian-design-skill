# Verification report — 2.1.0

Date: 2026-11-24. Environment: Windows 11, Python 3.10, Node 24, Chromium-based browser pane. No Swift, Kotlin, Java, Dart, C compiler, TypeScript compiler, Zeus CLI, Connect IQ SDK, or physical device was available.

Every status below is one of: **verified** (the check ran and passed), **implemented, not verified**, **specified, not implemented**, **deferred**, or **blocked**.

## Checks that ran

| Check | Command or method | Result |
| --- | --- | --- |
| Tokens, schemas, profiles, presets, template, generated files | `python scripts/obsidian.py validate` | 11 of 11 sections pass (110 tokens, six profiles) |
| Links, anchors, SKILL.md limits, contract structure, token paths, framework guard | `python scripts/obsidian.py check-docs` | Pass, 61 Markdown files; SKILL.md body 115 lines |
| Unit tests for the tool | `python -m unittest discover -s tests` | 45 tests pass |
| Resolver invariants across every profile × preset × 7 preference sets × degradation steps 0–7 | `test_invariants_hold_everywhere` | No violations |
| Synthetic regression scenarios | `python scripts/obsidian.py scenarios` | 17 of 17 pass; an injected wrong assertion, a stack-dependent preset, and a stack-based constraint reason were each reported as failures |
| Generated JavaScript | `node --check` on the extracted web example script | Pass |
| Heuristic lint | `obsidian.py lint` on the web example and `obsidian.css` | No findings |
| Web example material at F1 | Computed styles in Chromium | Dock and action use the polished gradient `#101010 → #030303` with the 6% reflection band; edge pseudo-element displayed; no backdrop filter |
| Web example live regions at F3 | Computed styles in Chromium | Exactly one element (`.dock`) has a backdrop filter |
| Segmented control and switch | DOM interaction in Chromium | Segmented control switches pace and split times and updates `aria-pressed`; switch toggles `aria-checked` and is named by its label |
| Visual references | Local headless Chromium at device scale factor 1, cropped to 640 × 360 | Seven PNGs; sampled polished face `#090909` mid, `#030303` bottom; smoked over black `#000000`; incorrect grey glass `#9DA3A3` |

During 2.1.0 the first visual references exposed that 68% smoke over near-white media lifts the face to grey. The recipe now raises the tint to 85% over bright content and switches to the polished face beyond that; the references were regenerated.

## Deliverables

| Deliverable | Status | Notes |
| --- | --- | --- |
| Operational skill (`SKILL.md`, operations, components) | Verified (structure) | `check-docs` enforces sections and F0–F3 rows; behavior with agents not evaluated |
| Audit summary | Verified (document) | [AUDIT.md](AUDIT.md) |
| Research and source register | Implemented, partly blocked | Apple HIG and material.io pages could not be read by the fetcher; recorded as unverified in the register |
| Adopted and rejected concepts | Verified (document) | In the source register |
| Updated specs (constitution, dials, overrides, materials, motion, fidelity, performance) | Verified (links and token paths) | Prose quality not independently reviewed |
| Component and fallback contracts | Verified (structure) | 11 contracts |
| Platform and capability guidance | Verified (schema) | Profiles are illustrative, not measured |
| DTCG tokens and configuration | Verified | Types, references, ranges, achromatic neutrals, contrast pairs, Black Mirror face range |
| Generated CSS | Verified | Rendered by the web example |
| Generated JS, Zepp JS | Verified | Node syntax check and import |
| Generated TypeScript declarations | Implemented, not verified | No TypeScript compiler available without a download |
| Generated Swift, Kotlin, Monkey C, C header | Implemented, not verified | No compilers |
| DESIGN.md | Implemented, not verified | Structure follows the alpha spec; `npx @google/design.md lint` needs a package download that was not approved |
| Dart and QML token outputs | Deferred | No toolchain to verify; add when a Flutter or Qt target exists |
| Validators and resolver | Verified | Unit tests, invariants, synthetic scenarios. The 2.0 cross-check against `jsonschema` was not rerun for 2.1.0 schemas |
| Heuristic lint | Verified on fixtures | Precision on real-world code unknown |
| Web F3 example | Verified in Chromium, partly | See its README for the unverified rows |
| Native mobile example | Implemented, not verified | Not compiled; the 2.1.0 polished-mirror code in Swift and Kotlin is unverified |
| Wearable example | Implemented, partly verified | Syntax and budget only; no simulator or device |
| Behavioral evals | Specified, not implemented | 14 tasks written; not run against an agent |
| Material recipes and visual references | Verified (rendered) | Chromium only; Fixel and IBM Plex Mono not bundled; rim refraction shown as a static approximation |
| Technology agnosticism | Verified (static) | `check-docs` framework guard; stack-variant scenarios produce identical resolver output |
| O4 rim refraction, WebGL path | Specified, not implemented | Documented in the optical engine; no reference code |
| SARIF output, CI workflow, golden screenshots | Deferred | Not needed to use the skill |
| Pattern search index (from the UI/UX Pro Max research) | Deferred | The component contracts and references cover current needs |
| Device validation | Blocked | No hardware |

## Limitations

- All five capability profiles are illustrative. None is release evidence.
- Animation timing was not measured: the browser pane was hidden, so frames were throttled and view-transition callbacks waited for frames. For the same reason, 2.1.0 screenshots of the sheet and Plan view were taken mid-transition; their behavior was checked through the DOM instead.
- Preferences were not emulated at runtime; only their rules were checked. The 2.1.0 reduced-transparency and increased-contrast rules were not rendered.
- Only Chromium was used. Safari, Firefox, VoiceOver, TalkBack, NVDA, and JAWS were not tested.
- Fixel and IBM Plex Mono are not bundled; rendered screenshots use system fallbacks.
- `lint` is heuristic. It cannot judge composition, hierarchy, or copy.

## Next steps

1. Run the behavioral evals in `evals/tasks.json` with at least two agents and record the results.
2. Replace one illustrative profile with measured values from a real device and validate it.
3. Compile the Swift, Kotlin, Monkey C, and C outputs in their toolchains and add those checks to CI.
4. Run `npx @google/design.md lint` on `DESIGN.md` once the download is approved.
5. Test the web example in Safari and Firefox, with reduced motion and reduced transparency enabled, and with a screen reader.
