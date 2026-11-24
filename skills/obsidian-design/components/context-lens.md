# Context Lens

## Purpose
Anchored contextual surfaces: menus, popovers, selects, tooltips, and small inline editors that open from a trigger.

## Use
- Secondary actions for an object. Choosing from a short list. Brief contextual help that cannot be inline.

## Avoid
- Primary actions (keep them visible). Long forms (use Floating Sheet). Tooltips as the only source of essential information.

## Anatomy
Trigger → lens surface (material) → items (label, optional icon, shortcut, check) → separators → optional arrow omitted by default.

## Layout
Anchored to the trigger with 4–8 px offset; flips and shifts to stay in the viewport; max height with internal scroll; min item height 36 px pointer / 44 px touch. Width fits content within 200–320 px.

## Tokens
`material.blackMirror.smoked*` (F2+), `color.surface.overlay` (solid), `radius.lg`, `spacing.xxs`, `motion.quick`, `motion.micro`.

## Typography
Fixel Text 14–15 px. Shortcuts IBM Plex Mono 12 px secondary. Items that open further input end with an ellipsis.

## Material
Smoked Black Mirror at F2/F3 when it holds the view's live region, otherwise Polished Black Mirror; Polished at F1; native menu at F0. Only one lens open at a time; it MUST NOT sample another glass layer.

## Interaction
Opens on press of the trigger (not hover alone). Dismissal per [Interaction](../references/INTERACTION.md#dismissal). Focus moves into the lens; returns to the trigger on close. Tooltips: delay on first, instant for neighbors.

## Inputs
Pointer, touch, keyboard (menu keys), switch. Long-press on touch is an accelerator only.

## States
| State | Treatment |
| --- | --- |
| Closed | Trigger with `aria-expanded="false"` |
| Open | Lens visible, `aria-expanded="true"` |
| Item hover/focus | Tonal step `#242424` on overlay, independent focus outline for keyboard |
| Item checked | Check mark plus `aria-checked` |
| Item disabled | Dimmed, reason in a description if helpful |
| Loading items | Inline progress row |
| Empty | "No options" with a way forward |
| Error | Inline message, retry |

## Motion
Scale from 0.96 + opacity, origin at the trigger, `motion.quick`; exit faster. Keyboard-opened lenses appear without scale. Reduced motion: opacity only.

## Accessibility
Menu or listbox semantics per WAI-ARIA patterns; type-ahead; Escape closes; focus visible; lens contrast checked over the brightest backdrop.

## Localization
Items grow; lens widens up to max then wraps. Placement flips in RTL.

## Performance
One live blur region at most; lens content not blurred. Close on scroll if anchor leaves the viewport.

## Fidelity
| Tier | Implementation |
| --- | --- |
| F0 | Native menu or a separate list screen |
| F1 | Solid overlay `#181818`, instant open |
| F2 | Smoked Glass, origin-aware scale |
| F3 | Same as F2 with optional morph from the trigger shape |

## Platforms
Web: Popover API + CSS anchor positioning where supported, else positioned element; `<select>` for simple choice. SwiftUI: `Menu`, `contextMenu`. Compose: `DropdownMenu`. Desktop: native menus for system commands.

## Acceptance
- Opens from and returns focus to its trigger.
- Never clipped by the viewport.
- All items reachable by keyboard and screen reader.
