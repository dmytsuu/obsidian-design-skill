# Obsidian Design System skill

One English Agent Skill for Codex and Claude Code. Obsidian is a dark, editorial, capability-adaptive design framework: Void Black, Precision Editorial, Color as Information, Black Mirror, Liquid Obsidian, Precision Fluidity, and adaptive fidelity from F0 to F3.

The skill folder contains:

- a [constitution](skills/obsidian-design/CONSTITUTION.md) and nine [operation playbooks](skills/obsidian-design/operations/) (design, redesign, audit, polish, animate, materialize, simplify, optimize, extract);
- eleven [signature component contracts](skills/obsidian-design/components/) with F0–F3 fallbacks;
- canonical [DTCG tokens](skills/obsidian-design/tokens/obsidian.tokens.json) with generated CSS, JS/TS, SwiftUI, Compose, Zepp OS, Monkey C, and C/LVGL outputs, plus a [DESIGN.md](skills/obsidian-design/DESIGN.md);
- JSON schemas for [product context](skills/obsidian-design/schemas/product-context.schema.json) and [capability profiles](skills/obsidian-design/schemas/capability-profile.schema.json), with [illustrative profiles](skills/obsidian-design/profiles/);
- a stdlib-only [tool](skills/obsidian-design/scripts/obsidian.py) for validation, tier and dial resolution, budgets, contrast, lint, and token builds;
- [examples](skills/obsidian-design/examples/README.md) for web F3, native mobile, and constrained wearables, each with its verification status.

See the [changelog](CHANGELOG.md), the [audit](docs/AUDIT.md), and the [verification report](docs/VERIFICATION_REPORT.md).

## Use one checkout for both agents

Clone the private repository using a GitHub account with access. The folder to install is [`skills/obsidian-design`](skills/obsidian-design/SKILL.md), including its references.

For a personal installation, link the skill directory into `~/.agents/skills/obsidian-design` for Codex and `~/.claude/skills/obsidian-design` for Claude Code. For a project-only installation, use the equivalent `.agents/skills/` and `.claude/skills/` directories inside the project. Keep a single installation per agent and scope. [Codex skill locations](https://learn.chatgpt.com/docs/build-skills#where-codex-loads-local-skills) · [Claude Code skill locations](https://code.claude.com/docs/en/skills#choose-where-skills-load).

### Windows PowerShell

From a directory where you keep your repositories, clone once. The two directory junctions point at the same skill. If an installation path already exists, inspect it before deciding how to migrate it.

```powershell
gh repo clone dmytsuu/obsidian-design-skill
if ($LASTEXITCODE -ne 0) { throw "Could not clone the private repository." }
$obsidianRepo = (Resolve-Path '.\obsidian-design-skill').Path
$obsidianSkill = Join-Path $obsidianRepo 'skills\obsidian-design'
$obsidianDestinations = @(
    (Join-Path $HOME '.agents\skills'),
    (Join-Path $HOME '.claude\skills')
)

foreach ($obsidianDestination in $obsidianDestinations) {
    $obsidianLink = Join-Path $obsidianDestination 'obsidian-design'
    if (Test-Path -LiteralPath $obsidianLink) {
        Write-Output "Existing installation left in place at $obsidianLink"
        continue
    }
    New-Item -ItemType Directory -Path $obsidianDestination -Force | Out-Null
    New-Item -ItemType Junction -Path $obsidianLink -Target $obsidianSkill | Out-Null
}
```

For an existing checkout, skip the two clone lines and run the rest from its parent directory. On macOS and Linux, create the same parent directories and use directory symlinks to the checkout. Copying the whole skill folder to the corresponding path is also supported if your environment restricts links. [GitHub CLI clone](https://cli.github.com/manual/gh_repo_clone).

## Invoke and update

- In Codex, select the skill or mention `$obsidian-design` with the task. [Using Codex skills](https://learn.chatgpt.com/docs/build-skills).
- In Claude Code, use `/obsidian-design` or describe an Obsidian task. [Using Claude Code skills](https://code.claude.com/docs/en/skills).
- Run `git pull` in the one checkout to update both linked installations. Start a new session if the updated skill does not appear.

Example request

> Apply Obsidian to the tracker’s web navigation. Use Smoked Glass where supported, keep the current route and keyboard behavior clear, and verify the solid and reduced-motion variants.

For a target-specific capability profile, copy one of the [illustrative profiles](skills/obsidian-design/profiles/), replace its values with target evidence, and validate it:

```sh
python skills/obsidian-design/scripts/obsidian.py validate-profile my-profile.json
python skills/obsidian-design/scripts/obsidian.py resolve --profile my-profile.json --product OBSIDIAN.md
```

Use [Verification](skills/obsidian-design/references/VERIFICATION.md) and [Design review](skills/obsidian-design/references/DESIGN_REVIEW.md) for implementation evidence.

## Develop

```sh
cd skills/obsidian-design
python scripts/obsidian.py validate        # tokens, schemas, profiles, presets, generated files
python scripts/obsidian.py check-docs      # links, anchors, SKILL.md limits, contract structure
python -m unittest discover -s tests
```

Edit `tokens/obsidian.tokens.json`, then run `python scripts/obsidian.py build-tokens`. Python 3.9+ only; no packages.
