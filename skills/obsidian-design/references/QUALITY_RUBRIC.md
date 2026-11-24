# Quality rubric

An internal 100-point model for comparing Obsidian work. It is uncalibrated: use it to structure review and track change over time, not as an objective benchmark.

Score each implementation **relative to its effective fidelity tier and layout profile**. A well-made F0 watch screen can score 100. Unsupported effects earn nothing; an effect that breaks a budget costs points. A capable target rendered flat without evidence loses points: restraint is scored only when it is justified.

## Hard failures

Any of these sets the outcome to **Fail** regardless of score:

1. Broken essential functionality (a primary action or route does not work).
2. Critical accessibility problem (text contrast below AA on essential content, no keyboard or equivalent access to an essential action, focus invisible, no accessible name on an essential control).
3. Unreadable information at the target's real size or over its real backdrop.
4. Use of a capability the target profile marks `unsupported`, or marks `unknown` without gating it behind its runtime probe.
5. A mandatory resource budget exceeded.
6. Misleading system feedback (success shown before confirmation, stale data presented as current, wrong value during animation).
7. A claim of testing, rendering, or measurement that was not performed.

## Categories

| Category | Weight | Full marks when |
| --- | ---: | --- |
| Visual identity | 15 | Void Black or approved canvas; achromatic neutrals; color only for accent, state, data, content; no anti-patterns from [the library](ANTI_PATTERNS.md) |
| Composition and hierarchy | 15 | One anchor per view; deliberate scale steps; Invisible Containers; alignment exact; layout recomposed for the profile |
| Interaction quality | 15 | [Interaction contracts](INTERACTION.md) hold; all applicable states present; immediate feedback; single commit; correct dismissal and focus |
| Typography | 10 | Correct families or verified fallbacks; tabular live numerals; legible sizes; longest localized strings fit |
| Material identity | 15 | See [Material identity](#material-identity): recognizable Black Mirror on interactive controls at the effective tier, with evidence for every reduction |
| Accessibility | 10 | WCAG 2.2 AA (web) or platform requirements; preferences honored individually and combined; screen reader and switch paths |
| Performance | 10 | Measured within profile budgets; no layout thrash; widgets and assets within limits |
| Platform adaptation | 10 | Native navigation and gestures preserved; platform conventions respected; tier and profile chosen from evidence |

### Scoring each category

| Fraction of weight | Meaning |
| --- | --- |
| 1.0 | Meets every check with evidence |
| 0.75 | Minor issues, no user impact on essential tasks |
| 0.5 | Noticeable issues on secondary paths |
| 0.25 | Issues on primary paths, workable |
| 0 | Fails the category or not evaluated |

Unverified categories score 0 and are listed as pending, not guessed.

## Material identity

Score six criteria, 2.5 points each. Judge the rendered result at actual size over pure black and over real scrolling content. Compare with the [visual references](../assets/visual-references/README.md).

| Criterion | Full marks when | Zero when |
| --- | --- | --- |
| Recognizability | A viewer can tell the controls are Black Mirror: dark polished face, crisp asymmetric edge, depth | Controls read as flat black boxes, grey plastic, or generic frosted glass |
| Optical edge quality | 0.5–1 px rim, key peak 15–35% at the upper-left, faint counter edge, fades along the perimeter | Uniform ring, thick metallic border, bevel, or no edge |
| Static polish | Gradient face, internal reflection, and edge are present without blur or motion | Polish appears only when live blur or pointer tracking is on |
| Appropriate presence | Mirror on docks, primary actions, segmented controls, switches, toolbars, contextual controls as the `materialPresence` dial asks; never on content, rows, or cards | Controls flattened because one live region exists, or glass on content |
| Identity across fallbacks | Reduced transparency, increased contrast, F2, and F1 still show the polished mirror; only forced colors and F0 drop it | A fallback that turns a capable target flat |
| Evidence for reductions | Every removed effect names a verified capability state, a measured budget, a user preference, or a recorded product decision | Reductions justified by technology stack, framework, device category, or "performance" without measurement |

**Unjustified flatness.** If the effective tier is F1 or above, gradients or a bitmap budget are verified, and interactive controls render as solid black without a recorded reason, Material identity scores 0 and the finding is P1. The resolver output (`python <skill>/scripts/obsidian.py resolve`) is the reference for which technique each role should have.

## Report format

```markdown
| Category | Score | Evidence | Top issue |
| --- | ---: | --- | --- |
| Visual identity | 16/20 | screenshot wide + compact | Accent used on two actions |
...
| **Total** | **82/100** | | |

Hard failures: none · Tier F2 · Profile portrait · Unverified: performance trace on weakest device
```

Findings use severity **P0** (hard failure), **P1** (primary path issue), **P2** (secondary), **P3** (polish). For each finding give location, problem, and fix, as a Before / After table when proposing changes.
