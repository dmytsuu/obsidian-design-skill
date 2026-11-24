# Quality rubric

An internal 100-point model for comparing Obsidian work. It is uncalibrated: use it to structure review and track change over time, not as an objective benchmark.

Score each implementation **relative to its selected fidelity tier and layout profile**. A well-made F0 watch screen can score 100. Unsupported effects earn nothing; an effect that breaks a budget costs points.

## Hard failures

Any of these sets the outcome to **Fail** regardless of score:

1. Broken essential functionality (a primary action or route does not work).
2. Critical accessibility problem (text contrast below AA on essential content, no keyboard or equivalent access to an essential action, focus invisible, no accessible name on an essential control).
3. Unreadable information at the target's real size or over its real backdrop.
4. Use of a capability the target profile marks `unknown` or `unsupported`.
5. A mandatory resource budget exceeded.
6. Misleading system feedback (success shown before confirmation, stale data presented as current, wrong value during animation).
7. A claim of testing, rendering, or measurement that was not performed.

## Categories

| Category | Weight | Full marks when |
| --- | ---: | --- |
| Visual identity | 20 | Void Black or approved canvas; achromatic neutrals; color only for accent, state, data, content; Black Mirror recipe respected; no anti-patterns from [the library](ANTI_PATTERNS.md) |
| Composition and hierarchy | 15 | One anchor per view; deliberate scale steps; Invisible Containers; alignment exact; layout recomposed for the profile |
| Interaction quality | 15 | [Interaction contracts](INTERACTION.md) hold; all applicable states present; immediate feedback; single commit; correct dismissal and focus |
| Typography | 10 | Correct families or verified fallbacks; tabular live numerals; legible sizes; longest localized strings fit |
| Material quality | 10 | Material matches tier; face stays dark; edge local and asymmetric; fallbacks clean; no idle repaint |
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
