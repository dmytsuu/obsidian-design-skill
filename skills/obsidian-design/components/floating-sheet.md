# Floating Sheet

## Purpose
Modal or non-modal overlay panels for focused tasks, details, and multi-step input.

## Use
- Details of a selected object, filters, short forms, confirmation of consequential actions.

## Avoid
- Tasks that need neither interruption nor protected focus (keep them inline). Stacking sheets more than one deep.

## Anatomy
Scrim (modal only) → sheet surface → grabber (touch, optional) → header (title, close) → scrollable body → footer actions.

## Layout
Portrait: bottom sheet inset 8 px from edges where the platform allows, detents (medium, large). Wide: side sheet (400–480 px) or centered dialog (max 560 px). Body scrolls; header and footer stay. Respects safe areas and the on-screen keyboard.

## Tokens
`material.blackMirror.smoked*` or `color.surface.overlay`, `radius.container`, `color.overlay.scrim`, `motion.standard`, `motion.quick`.

## Typography
Title Fixel Display 20–24 px weight 600; body Fixel Text 16 px.

## Material
Large sheets SHOULD be an opaque Solid Black overlay; their controls (close, segmented controls, primary action) carry Polished Black Mirror. Smoked Black Mirror only when the sheet is small, content behind is dark, and it holds the live region. Scrim: black at 48–64%.

## Interaction
Drag to resize or dismiss with velocity and distance; close button always present; Escape and Back close; unsaved changes prompt before dismissal. `overscroll-behavior: contain`.

## Inputs
Touch (drag), pointer, keyboard, switch, platform Back.

## States
| State | Treatment |
| --- | --- |
| Opening | Focus moves to title or first field after the sheet is visible |
| Open (detent) | Content interactive; background inert when modal |
| Dragging | Follows finger 1:1, resistance past bounds |
| Busy | Footer action pending, sheet not dismissible by outside press |
| Error | Message in body near the cause |
| Unsaved changes | Confirmation on dismiss |
| Closed | Focus returned to trigger |

## Motion
Enter from the source edge or source element (`motion.standard`), exit faster. Drag-driven when touched. Reduced motion: fade.

## Accessibility
Dialog semantics with name; focus containment for modal; return focus; close button labeled; content readable at 200% text.

## Localization
Header title wraps to two lines; actions stack vertically when labels are long.

## Performance
No blur on large sheets. Background content not re-rendered during drag.

## Fidelity
| Tier | Implementation |
| --- | --- |
| F0 | Native dialog or a separate screen |
| F1 | Solid sheet, instant open, close button |
| F2 | Solid or Smoked sheet, enter transition, drag to dismiss |
| F3 | Same as F2, optional container transform from source element |

## Platforms
Web: `<dialog>` for modal, Popover for non-modal. iOS: `.sheet` with detents. Android: `ModalBottomSheet`. Wear/embedded: separate screen.

## Acceptance
- Dismissable by button, Escape/Back, and (non-busy) outside press or drag.
- Focus contained (modal) and returned.
- Nothing behind a modal sheet is reachable by keyboard.
