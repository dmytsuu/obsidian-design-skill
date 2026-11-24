# Verification report — 2.0.0

Date: 2026-11-24. Environment: Windows 11, Python 3.10, Node 24, Chromium-based browser pane. No Swift, Kotlin, Java, Dart, C compiler, TypeScript compiler, Zeus CLI, Connect IQ SDK, or physical device was available.

Every status below is one of: **verified** (the check ran and passed), **implemented, not verified**, **specified, not implemented**, **deferred**, or **blocked**.

## Checks that ran

| Check | Command or method | Result |
| --- | --- | --- |
| Tokens, schemas, profiles, presets, template, generated files | `python scripts/obsidian.py validate` | 10 of 10 sections pass |
| Links, anchors, SKILL.md limits, contract structure, token paths in docs | `python scripts/obsidian.py check-docs` | Pass, 59 Markdown files; SKILL.md body 114 lines |
| Unit tests for the tool | `python -m unittest discover -s tests` | 30 tests pass |
| Stdlib schema validator agrees with a reference implementation | 4,014 mutated profile and product documents checked by the repo validator and `jsonschema` 4.26 (Draft 2020-12) | 0 disagreements |
| Generated JavaScript | `node --check` and a dynamic `import()` of `obsidian.tokens.js` and `obsidian.zepp.js` | Pass; values read back correctly |
| Wearable page syntax | `node --check examples/wearable-f0/zepp/page.js` | Pass |
| Heuristic lint | `obsidian.py lint` on both example pages and `obsidian.css` | No findings |
| Wearable budget | `obsidian.py check-budget` with the illustrative Zepp profile | 4 of 12 widgets, 0 bitmap bytes |
| Tier resolution | `obsidian.py resolve` on all five profiles, and on the web profile with reduced motion and reduced transparency | F3, F2, F1, F0, F0 as expected; caps reported |
| Web example render | Screenshots at 1280 × 860 (Today, Journal, F0 forced, sheet open) and 375 × 812 (Today) | Layout as designed; no horizontal overflow at 375 px |
| Web example material | Computed styles at F3 | Blur 16 px, smoked alpha 0.68, static edge present, polished gradient `#101010 → #030303` |
| Web example interaction | Pointer hover, Start/Pause/Resume/End, dock navigation, sheet with Escape | Specular attaches; timer freezes while paused; focus moves to Pause then back to Start; sheet traps focus and returns it to the opener |
| Selected + keyboard focus | Tab to the current dock item; screenshot | 2 px white ring plus the compact selection mark; face stays black |
| Preference rules parse | CSSOM inspection | Reduced motion, reduced transparency, increased contrast, and forced colors blocks parse |

The validator also caught a real defect during development: two material tokens without `$type`. It was fixed in the source.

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
| Validators and resolver | Verified | Unit tests and cross-check |
| Heuristic lint | Verified on fixtures | Precision on real-world code unknown |
| Web F3 example | Verified in Chromium, partly | See its README for the unverified rows |
| Native mobile example | Implemented, not verified | Not compiled |
| Wearable example | Implemented, partly verified | Syntax and budget only; no simulator or device |
| Behavioral evals | Specified, not implemented | Tasks written; not run against an agent |
| O4 rim refraction, WebGL path | Specified, not implemented | Documented in the optical engine; no reference code |
| SARIF output, CI workflow, golden screenshots | Deferred | Not needed to use the skill |
| Pattern search index (from the UI/UX Pro Max research) | Deferred | The component contracts and references cover current needs |
| Device validation | Blocked | No hardware |

## Limitations

- All five capability profiles are illustrative. None is release evidence.
- Animation timing was not measured: the browser pane was hidden, so frames were throttled and view-transition callbacks waited for frames.
- Preferences were not emulated at runtime; only their rules were checked.
- Only Chromium was used. Safari, Firefox, VoiceOver, TalkBack, NVDA, and JAWS were not tested.
- Fixel and IBM Plex Mono are not bundled; rendered screenshots use system fallbacks.
- `lint` is heuristic. It cannot judge composition, hierarchy, or copy.

## Next steps

1. Run the behavioral evals in `evals/tasks.json` with at least two agents and record the results.
2. Replace one illustrative profile with measured values from a real device and validate it.
3. Compile the Swift, Kotlin, Monkey C, and C outputs in their toolchains and add those checks to CI.
4. Run `npx @google/design.md lint` on `DESIGN.md` once the download is approved.
5. Test the web example in Safari and Firefox, with reduced motion and reduced transparency enabled, and with a screen reader.
