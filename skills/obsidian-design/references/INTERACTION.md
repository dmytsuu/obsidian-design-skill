# Interaction contracts

Framework-independent behavior that every implementation of an Obsidian component keeps. Use the platform's native control when it already satisfies the contract.

## Press

| Event | Behavior |
| --- | --- |
| Press start (pointer down, touch start, Enter/Space keydown on a button) | Visual pressed state on the next frame. Hit area unchanged. No commit yet. |
| Drag off while pressed | Pressed state clears. Releasing outside does not commit. |
| Press end inside | Commit once. Show pending if the result is asynchronous. |
| Cancel (pointer cancel, scroll takeover, Escape, focus loss) | Clear pressed state. No commit. |
| Repeat while pending | Ignore or queue according to the action. Never double-commit a mutation. |

Hover never applies on touch-only input. Information available on hover is also available through focus or a visible control. Long press needs a visible alternative.

## Focus

- Focus is visible on every keyboard, rotary, and switch path, at least 3:1 against adjacent colors, and independent of hover, pressed, and selected styling.
- Focus order follows reading order. Composition variance never reorders focus.
- Overlays: on open, move focus to the first meaningful element or the element named by the design. Modal overlays contain Tab and Shift+Tab. On close, return focus to the trigger or its logical successor if the trigger is gone.
- Programmatic focus moves only in response to user action or a route change.

## Dismissal

| Surface | Escape | Outside press | Back gesture or button | Scroll |
| --- | --- | --- | --- | --- |
| Context Lens (menu, popover) | Close | Close | Close | Close or follow anchor |
| Floating Sheet, non-modal | Close | No | Close | Scrolls its own content (`overscroll-behavior: contain`) |
| Floating Sheet, modal | Close unless unsaved changes need confirmation | Close unless unsaved | Close | Background inert |
| Dialog with destructive confirm | Cancel | No | Cancel | Background inert |

## Navigation

- Destinations are links; actions are buttons. Links keep open-in-new-tab, copy, and middle-click behavior.
- The current destination is exposed with the platform's current or selected state and a visible mark beyond color.
- Back returns to the previous context with scroll, selection, and focus restored where feasible. URL or route reflects state that a user would share or refresh.
- Platform back gestures (Android Predictive Back, iOS edge swipe, watch swipe-to-dismiss) are never blocked by custom drags.

## Keyboard

| Pattern | Keys |
| --- | --- |
| Button, link | Enter; Space for buttons |
| Menu | Arrow keys move, Home/End jump, type-ahead, Enter selects, Escape closes |
| Tabs | Arrow keys move between tabs; activation automatic or manual by product choice, consistent |
| Segmented selector (radio) | Arrow keys change selection |
| Slider | Arrows step, Page Up/Down large step, Home/End bounds |
| Listbox / grid | Arrow keys, Home/End, Page Up/Down; selection follows the documented model |

Use WAI-ARIA Authoring Practices for custom widgets on the web. Prefer native elements.

## Gestures

- A drag starts after intent (a small threshold) so taps and scrolls are not stolen.
- Capture the pointer after intent. Release capture on end or cancel.
- Content follows the finger 1:1 within bounds. Beyond bounds, apply resistance (rubber banding) rather than a hard stop.
- On release, decide by both distance and velocity. Settle from the current position.
- Multi-touch: ignore additional pointers during a single-pointer drag.
- Every gesture has a visible, accessible alternative: a button, a menu item, or a keyboard command.

## State transitions

- Commit real state independently of animation. Motion visualizes; it never decides.
- Optimistic UI shows the provisional state with a pending cue and reverts with an explanation on failure.
- Live values update immediately. Interpolate only non-critical presentation and keep the latest exact value available to assistive technology.
- Enter and exit attributes (such as `data-starting-style` / `data-ending-style` or `@starting-style`) drive entry and exit visuals; the element is interactive as soon as it is visible.

## Forms

- Every control has a visible label. Placeholders show examples, not labels.
- Submit stays enabled until submission starts, then shows pending and blocks duplicates. Validation errors appear next to their fields; on submit, focus moves to the first error.
- Enter submits single-field forms. Unsaved changes warn before navigation.
- Disable spellcheck and autocorrect for codes, emails, and identifiers. Mobile inputs use at least 16 CSS px text on the web.

## Status

- Distinguish pending, success, empty, partial, stale, offline, error, permission denied, and unavailable capability ([state completeness](COMPONENTS.md#state-completeness)).
- Announce outcomes once, politely. Never announce every tick of a timer or sensor.
