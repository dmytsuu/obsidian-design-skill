# Verification loop

Obsidian work is finished when it has been seen and used, not when the code looks right.

## The loop

1. **Inspect.** Read the existing surface, tokens, components, routes, and `OBSIDIAN.md`.
2. **Understand context.** Confirm product purpose, primary action, information hierarchy, targets ([Product context](PRODUCT_CONTEXT.md)).
3. **Select profiles.** Layout profile per target; resolve the effective tier and dials (`obsidian.py resolve`).
4. **Compose.** Choose the anchor and composition pattern; list components and their states.
5. **Implement.** Build the F0 path first, then enhancements behind capability and preference gates.
6. **Render.** View the real output at the shipped sizes.
7. **Interact.** Use it with each supported input; exercise states and Back.
8. **Audit.** Run static checks, then the [rubric](QUALITY_RUBRIC.md) and [design review](DESIGN_REVIEW.md).
9. **Refine.** Fix the highest-severity findings first, in batches.
10. **Verify.** Re-render and re-test what changed. Record evidence.

## Tools by target

| Target | Render | Interact | Accessibility | Performance |
| --- | --- | --- | --- | --- |
| Web | Browser at 390, 768, 1280, 1920 px; Playwright or the agent's browser screenshots; Storybook if present | Keyboard, pointer, touch emulation | Axe or browser accessibility tree; forced colors and reduced motion emulation | DevTools Performance and Rendering panels with CPU throttling |
| Android | Emulator and a real low-end device | TalkBack, keyboard, Switch Access | Accessibility Scanner | Perfetto, frame timing |
| Apple | Simulator and device | VoiceOver, Full Keyboard Access | Accessibility Inspector | Instruments |
| Zepp / Garmin | Simulator plus real hardware | Physical buttons, touch, rotary | Platform settings available | Memory and redraw logs |
| LVGL / embedded | Simulator (SDL) plus hardware | Encoder/keys | — | `LV_USE_PERF_MONITOR`, `LV_USE_MEM_MONITOR` |

## Minimum evidence per change

- Screenshots of the normal entry point at the target sizes, plus the weakest tier.
- Selected + focused state on one control.
- Reduced motion and reduced transparency (or the platform equivalents).
- One error or empty state.
- Static checks: `obsidian.py validate`, `obsidian.py lint` on changed files.

## Honest reporting

Report each check as **passed (evidence)**, **failed (finding)**, or **not run (reason)**. Never infer a pass from code alone. A simulator pass is not a device pass. An illustrative capability profile is not device evidence.
