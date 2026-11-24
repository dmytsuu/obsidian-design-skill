# Design review

Run this review on the ordinary entry point and the weakest supported target. Every applicable MUST is a release gate. Any SHOULD deviation requires a short rationale and evidence. An unverified enhancement stays disabled.

## Acceptance checklist

| Area | Pass condition | Evidence |
| --- | --- | --- |
| Visual identity | Void Black canvas where allowed, clear primary hierarchy, correct typography and color roles, functional use of accent | Normal and compact screenshots, color mode and type profile |
| Black Mirror | Dark body, asymmetric local edge, dense content stays solid, readable controls in difficult backgrounds, meaningful role for glass | Close-up at rest, worst-case backdrop, opaque variant |
| Liquid Obsidian | F3 and budget verified, optics limited to a focal layer, clear labels and immediate fallback after effect loss | Short interaction capture and trace |
| Components | Semantics, label, focus, selection, pending guard, error, and recovery work on applicable inputs | Input/state matrix and manual results |
| Motion | Immediate feedback, reversible or cancelable when relevant, spatial continuity and accurate values, no blocked navigation | Forward/Back, rapid repeat, cancel, and reduced-motion clips or test notes |
| Fidelity | Core route reaches the same essential actions and data. Runtime overrides take effect without losing focus or state. | Validated target profiles and screenshots for delivered tiers |
| Platform | Supported SDK/engine, build type, and real target verified. Native gestures and lifecycle work. | Platform, version, model, app type, and hardware test results |
| Accessibility | Contrast, focus, screen-reader labels, text growth, and preference combinations pass on supported inputs | Contrast pairs including composite glass, keyboard/AT results, preference captures |
| Performance | Measured p95 frame/redraw time and peak assets/widgets fit the approved profile | Trace capture or hardware log with scenario and settings |
| Data | Current, stale, empty, error, and offline states are correct. Essential meaning survives independently of hue and animation. | Representative values, long translations, and error-path observations |

## Scenarios to exercise

1. Open the normal route with keyboard or native input and use it with the platform's primary alternative input. Check screen-reader or device-equivalent feedback.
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
