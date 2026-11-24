# Operation · Audit

Find violations, quality issues, accessibility problems, and implementation risks. Report; do not fix unless asked.

## When
"Review", "audit", "check", or before release.

## Inputs
Target files, URL, or build; `OBSIDIAN.md`; capability profiles.

## Load
[Quality rubric](../references/QUALITY_RUBRIC.md), [Anti-patterns](../references/ANTI_PATTERNS.md), [Accessibility](../references/ACCESSIBILITY.md), [Design review](../references/DESIGN_REVIEW.md), and for web the [interface correctness checks](../references/WEB.md#interface-correctness-checks).

## Steps
1. **Static (machine).** `obsidian.py lint <files>`; `obsidian.py validate-product`; `obsidian.py validate-profile`; token contrast `obsidian.py contrast`.
2. **Rendered (tool-assisted).** Screenshots at target sizes; accessibility tree; reduced motion, reduced transparency, forced colors; keyboard pass.
3. **Judgment (human-like review).** Hierarchy, composition, motion purpose against the frequency table, copy. Score [material identity](../references/QUALITY_RUBRIC.md#material-identity) against `obsidian.py resolve` and the [visual references](../assets/visual-references/README.md): flat controls on a capable target, or any reduction justified by technology rather than evidence, is a P1 finding (`flat-identity-loss`, `speculative-degradation`).
4. **Platform.** Native navigation, gestures, lifecycle; capability use versus profile.
5. Score with the rubric. Hard failures first.

## Constraints
Separate machine findings from judgment. Mark anything not run as unverified. Cite file and line or screenshot for each finding.

## Outputs
Findings table (P0–P3, location, problem, fix), rubric table, list of unverified checks.

## Verify
Every P0/P1 finding has evidence a reviewer can reproduce.
