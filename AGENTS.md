# Working on this repository

This repository is the Obsidian Design System skill. The installable skill is `skills/obsidian-design/`.

- Write all documentation and code comments in English.
- `skills/obsidian-design/tokens/obsidian.tokens.json` is the single token source. Never edit `tokens/generated/` or the `DESIGN.md` frontmatter by hand; run `python scripts/obsidian.py build-tokens`.
- Keep `SKILL.md` under 500 lines. Put detail in `references/`, `operations/`, or `components/`, linked one level deep.
- Component contracts keep the 18 `##` sections in order and a Fidelity table with F0–F3 rows. Operation playbooks keep When, Inputs, Load, Steps, Constraints, Outputs, Verify.
- Scripts use the Python standard library only (3.9+).
- Do not copy third-party skills. Record any adopted idea, with its license, in `references/SOURCE_REGISTER.md`.
- Never mark a check as verified unless it ran. Update the verification tables in example READMEs and `docs/VERIFICATION_REPORT.md` when evidence changes.

Before committing, from `skills/obsidian-design/`:

```sh
python scripts/obsidian.py validate
python scripts/obsidian.py check-docs
python -m unittest discover -s tests
```
