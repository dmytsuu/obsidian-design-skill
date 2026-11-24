# Design review

Run this review on the ordinary entry point and the weakest supported target. Every applicable MUST is a release gate. Any SHOULD deviation requires a short rationale and evidence. If the task or environment limits checks, label the affected mockup or implementation unverified and state exactly which claims remain open. Keep unverified enhancements disabled in a production rollout.

## Before redesigning an existing screen

Inspect the normal entry point, current styles or tokens, and the source for controls and settings. Make a compact inventory of affected controls, routes, and relevant states. Record each as retained, moved, or removed with an explicit product decision. Include controls behind menus or editing modes and states an ordinary screenshot omits, such as sign-in, first run, empty data, and disabled processing, when present.

For actual conflicts, record the product rule, the matching Obsidian default, and the decision. Typical conflicts involve a graphite canvas, an established display face, an accent token, or a product preference for focus without a full boundary. Preserve real behavior and user preferences, meet platform accessibility, and apply the material or motion treatment within those constraints.

For configurable dashboards, preview a representative default and a changed configuration. Check that hiding or reordering a promoted item, a missing value, and long formatted values leave the layout and meaning intact. Derive hierarchy from the configuration and existing product rules.

## Acceptance checklist

| Area | Pass condition | Evidence |
| --- | --- | --- |
| Visual identity | Product canvas or Void Black default, clear primary hierarchy, correct typography and color roles, functional use of accent | Normal and compact screenshots, color mode, type profile, and any type-size exceptions |
| Black Mirror | Near-black body at rest and selected, asymmetric local edge, readable controls on difficult backdrops. Normal-mode continuous light perimeters or broad gray fill fail. | Actual-size close-ups of idle, selected, and selected + focus against the product canvas, plus the opaque variant |
| Liquid Obsidian | F3 and budget verified, optics limited to a focal layer, clear labels and immediate fallback after effect loss | Short interaction capture and trace |
| Components | Existing actions and states remain reachable, with working semantics, focus, selection, pending guard, error, and recovery | Before/after inventory, input/state matrix and manual results |
| Motion | Immediate feedback, reversible or cancelable when relevant, spatial continuity and accurate values, no blocked navigation | Forward/Back, rapid repeat, cancel, and reduced-motion clips or test notes |
| Fidelity | Core route reaches the same essential actions and data. Runtime overrides take effect without losing focus or state. | Validated target profiles and screenshots for delivered tiers |
| Platform | Supported SDK/engine, build type, and real target verified. Native gestures and lifecycle work. | Platform, version, model, app type, and hardware test results |
| Accessibility | Contrast, focus, screen-reader labels, text growth, and preference combinations pass on supported inputs | Contrast pairs including composite glass, keyboard/AT results, preference captures |
| Performance | Measured p95 frame/redraw time and peak assets/widgets fit the approved profile | Trace capture or hardware log with scenario and settings |
| Data | Current, stale, empty, error, and offline states are correct. Essential meaning survives independently of hue and animation. | Representative values, long translations, and error-path observations |

## Scenarios to exercise

1. Open the normal route with keyboard or native input and use it with the platform's primary alternative input. Move focus onto a current route or selected control and verify that selection and focus remain distinct. Check screen-reader or device-equivalent feedback.
2. Activate repeatedly, cancel when supported, and use Back while moving or while busy. Verify a single commit, correct destination, and valid scroll and focus restoration.
3. Exercise low contrast and bright or busy backgrounds underneath glass. Check the opaque fallback, reduced motion, reduced transparency, forced colors where available, and combined settings. Change settings while a control is active.
4. Exercise maximum text size, narrow/round bounds, RTL if supported, missing or stale data, and longest required localized value. Check physical legibility and the native details action.
5. Disable optional effects or use the weakest target. Confirm availability of every essential action and accurate data without the higher tier.
6. Record trace and screen captures at the same dimensions, refresh rates, and settings used for the sign-off. On a watch, run on real hardware and include sleep/wake and always-on when applicable.

## Review record

Copy this record into the review or pull request.

```markdown
- Flow and revision
- Platform, app type, device/engine/firmware and tested inputs
- Capability profile, approved ceiling, observed fidelity and fallback
- Visual and motion evidence
- Accessibility findings and tested preference combinations
- Performance limits and observed values
- Deviations, rationale, and follow-up
- Pending verification and enabled safe treatment
- Reviewer and outcome
```

Any blocking failure returns the implementation to a verified variant. Use [Performance](PERFORMANCE.md) to choose and retest the next lower treatment.
