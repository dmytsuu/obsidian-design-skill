# Accessibility

Web implementations MUST meet WCAG 2.2 AA. Native and constrained platforms MUST meet the applicable platform accessibility requirements and use the equivalent principles where the platform exposes them. Document any platform limitation and provide the best reachable workflow. [WCAG 2.2](https://www.w3.org/TR/WCAG22/).

## Legibility and affordance

| Criterion | Requirement |
| --- | --- |
| Text contrast | At least 4.5:1 for ordinary text and 3:1 for WCAG large text. Large text is at least 18 pt regular or 14 pt bold, approximately 24 or 18.67 CSS px. Use the required ratios without rounding up. |
| Non-text contrast | At least 3:1 for visual information needed to identify controls, their states, and meaningful graphics against adjacent colors, subject to WCAG exceptions. |
| Glass | Measure the actual composite at the least favorable position behind text, icons, states, and focus. Test light content, media, scrolling, and overlays at rest and during movement. Raise opacity, add an opaque underlay, or select the opaque Polished Black Mirror when a state fails. |
| Focus | Show a clear indicator on every keyboard or rotary path. Obsidian targets at least 3:1 against relevant adjacent colors. A 2 CSS px outline with a gap is one option. Use a tested underline, bar, or equivalent independent cue where full outlines conflict with the product. Ensure focused controls remain visible around fixed docks, sheets, and scrolling areas. |
| Targets | Obsidian targets 44 × 44 CSS px for interactive web controls and 44 × 44 pt on Apple mobile or 48 × 48 dp on Android. For WCAG AA, apply the 24 × 24 CSS px criterion with applicable spacing or other exceptions. For watches use the device's physical dimensions and native guidance. |
| Color and motion cues | Communicate status, selection, and live data with text, icons, shape, pattern, position, or other redundant means. |
| Reading | Support platform text scaling and web reflow, including 200% text resize and 320 CSS px equivalent reflow where applicable. Preserve text spacing overrides, RTL, wrapping, and alternate layouts for small screens. |

Disabled components have WCAG contrast exceptions. Reasons, status, and instructions adjacent to them MUST remain readable. In forced colors, use platform values such as `Canvas`, `CanvasText`, `LinkText`, and `Highlight`. Use a border or explicit mark for information otherwise conveyed only by shadow or image.

## Input and semantics

- Provide names, roles, state, and values for controls. Prefer native elements. Keep visible labels and accessible names aligned. Announce updates sparingly, in language the user can act on.
- Use logical focus order, visible focus, and a way to dismiss overlays. Modal dialogs need meaningful initial focus, scoped interaction, and focus restoration to an existing trigger or logical successor.
- Keyboard focus MUST remain visible when the same control is current, pressed, or selected. Give focus an independent CSS property or element and verify the computed combined state under the real styles. Source order alone cannot resolve a specificity conflict.
- Use a visible alternative to multipoint or path-based gestures and dragging. Honor native cancellation and use accessible equivalents for mouse, keyboard, touch, rotary, crown, and physical button input where supported.
- Distinguish busy, error, and success. Use a status region for appropriate announcements and associate field errors with their controls. A high-frequency timer or sensor MUST NOT announce every change.
- Provide a readable text summary or data view for essential chart data. Include values and units in logical reading order. Avoid using bitmap text for essential UI when an accessible native text option is available.

## Preference behavior

| Preference or situation | Required behavior |
| --- | --- |
| Reduced motion | Apply `prefers-reduced-motion` on web and platform settings on native. Bypass spatial route motion, morphs, parallax, reactive light motion, and decorative interpolation. Preserve instant state feedback. A brief opacity cue MAY be used when it remains comfortable and useful. |
| Reduced transparency | Honor supported system settings and provide an opaque (Polished Black Mirror) surface mode when platform signals are unavailable or user control is needed. Removing transparency does not remove the static edge or face gradient. On web use `prefers-reduced-transparency` where supported, plus a product-level opaque setting. |
| Higher contrast or forced colors | Higher contrast: opaque faces with a visible `color.line.controlBoundary` boundary. Forced colors: system surfaces. Disable decorative overlays in both. Preserve independent focus and current selection. |
| Touch-only or unavailable haptics | Keep all actions and status via visible controls and labels. Haptics MAY reinforce a meaningful result. |
| Auto-updating content | Keep critical data truthful. Provide pause, stop, hide, or update control where WCAG requires it and the update is not essential. Honor user control and avoid flashing content. |

Test both preference settings individually and together. Verify a prefs change during an open dialog or active gesture preserves state, focus, and recoverability. For a limited watch, test with the actual controls and physical display in normal and low power modes, including highest supported text sizes and the least favorable palette.
