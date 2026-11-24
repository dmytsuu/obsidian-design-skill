# Mirror Dock

## Purpose
Floating primary navigation on the control layer. Shows where the user is and moves them between top-level destinations.

## Use
- 2–5 peer top-level destinations on `wide`, `portrait`, or `landscape-compact` layouts.
- Products whose content scrolls under a persistent control layer.

## Avoid
- More than 5 destinations (use a sidebar or menu). Actions instead of destinations (use Mirror Action).
- `circular`, `narrow-band`, `glance`, and `always-on` profiles: use native navigation (crown list, swipe pages).

## Anatomy
Shell (material surface) → destination items (link, label, optional icon) → current mark (compact dot or bar) → focus indicator (independent).

## Layout
- Bottom-center on portrait, bottom-center or left rail on wide. Inside safe-area insets with ≥8 px clearance.
- `inline-size: fit-content`, never wider than the viewport minus margins. Items wrap or overflow to a "More" menu before shrinking below targets.
- Reserve scroll padding equal to dock height + clearance so content and focused elements are never hidden.

## Tokens
`material.blackMirror.*`, `radius.container` (shell), `radius.control` (items), `spacing.xxs` (shell padding and gap), `color.text.secondary` (idle), `color.text.strong` (current), `color.interaction.focus`, `motion.quick`.

## Typography
Fixel Text 14–16 px, weight 500 idle, 650 current. Sentence case. Labels always visible on wide and portrait; icon-only only on landscape-compact with accessible names.

## Material
F3: Liquid Obsidian shell with responsive specular. F2: Smoked Black Mirror when it holds the live region, otherwise Polished. F1: Polished or Baked Black Mirror. F0: native tab bar or solid list. Current item face stays near-black (`#101010` max).

## Interaction
Links, not buttons. Current destination set from the real route. Activation navigates; Back returns with scroll and focus restored. The dock never captures gestures meant for content scrolling.

## Inputs
Pointer, touch, keyboard (Tab to each link), switch access. Rotary: not applicable; use native list.

## States
| State | Treatment |
| --- | --- |
| Idle | Secondary label color |
| Hover (pointer) | Label to primary, local edge response |
| Pressed | Item face 0.97 scale (visual child), hit area fixed |
| Focused | 2 px outline or underline independent of current mark |
| Current | Strong label, weight 650, compact dot or bar, `aria-current="page"` |
| Disabled destination | Omit unless the reason is useful; then static with explanation |
| Loading route | Current mark moves immediately; content shows pending |
| Offline | Destinations stay; offline status shown in content, not the dock |

## Motion
Current mark slides between items in `motion.quick` (spatial spring, no overshoot). Shell does not animate on route change. Optional F3 morph into a compact capsule on scroll-down, reversed on scroll-up, never during keyboard navigation.

## Accessibility
`<nav aria-label>`; `aria-current="page"`; labels match accessible names; focus visible over any backdrop; label contrast ≥4.5:1 measured over the brightest content that can scroll beneath; forced colors use system colors.

## Localization
Allow labels to grow 40%; overflow to "More" before truncation. Mirror order in RTL. Icons do not carry meaning alone.

## Performance
One live blur region. No idle repaint. Specular updates ≤1 per frame and stop on leave.

## Fidelity
| Tier | Implementation |
| --- | --- |
| F0 | Native tab bar or a solid list of links with a check mark for current |
| F1 | Polished Black Mirror shell (gradient face, static edge), static current mark, no blur |
| F2 | Smoked Glass shell, static asymmetric edge, sliding mark |
| F3 | Liquid Obsidian shell, responsive specular, optional scroll-linked compaction |

## Platforms
Web: [dock CSS](../references/MATERIALS.md#web-reference--smoked-glass-dock). iOS: system tab bar with glass on the control layer where it stays dark; otherwise solid. Android: Navigation Bar with Obsidian theme or floating toolbar. Keep the shell persistent across page or view changes so its state and focus survive navigation, whatever the rendering architecture.

## Acceptance
- Current destination identifiable without color and announced as current.
- Focus and current are distinguishable on the same item.
- No content or focused control hidden behind the dock at any scroll position.
- Label contrast passes over bright content or the shell turns opaque.
