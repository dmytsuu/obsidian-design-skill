# Morph Capsule

## Purpose
A compact control surface that changes shape with state: media playback, timers, recording, live activities, notifications, contextual actions.

## Use
- An ongoing activity that must stay reachable across screens.
- A single action that expands into a small set of related controls (record → pause/stop + elapsed).

## Avoid
- Static content. More than one capsule visible. Morphing that hides the current state or moves the hit target under the finger.

## Anatomy
Capsule shell (material) → state glyph and label → live value (elapsed, progress) → expanded controls → dismiss or collapse control.

## Layout
Collapsed: pill, min 44 px tall, anchored to a safe edge (bottom above the dock or top on phones). Expanded: panel or sheet grown from the capsule's bounds. Never overlaps the dock's targets.

## Tokens
`material.blackMirror.*`, `radius.pill` → `radius.container`, `motion.morph`, `motion.quick`, `color.semantic.danger` (recording indicator), `typography.role.metadata` (elapsed).

## Typography
Label Fixel Text 14–15 px; elapsed time IBM Plex Mono or tabular Fixel Text.

## Material
F3 Liquid Obsidian with shape morph; F2 Smoked or Polished Black Mirror with crossfade; F1 Polished capsule with instant expansion; F0 native screen or dialog.

## Interaction
State machine is authoritative: `idle → starting → active ⇄ paused → stopping → done | error`. The capsule reflects confirmed state only; provisional states show pending. Expand and collapse are reversible mid-transition.

## Inputs
Pointer, touch (tap expand, swipe collapse with button alternative), keyboard (Enter expands, Escape collapses), hardware media keys where available.

## States
| State | Treatment |
| --- | --- |
| Idle | Start action label ("Start recording") |
| Starting | Label "Starting…", busy, duplicate presses ignored |
| Active | Elapsed time, state mark, Pause and Stop available |
| Paused | "Paused" label, Resume replaces Pause, time held |
| Interrupted | System interruption (call, permission revoke): state shown, recovery action |
| Error | Message and retry; busy cleared |
| Permission denied | Explanation and settings action |
| Done | Confirmation, collapse after the user sees it or on next action |

## Motion
Expand/collapse as a container transform from capsule bounds (`motion.morph`), content crossfade at midpoint. Shape change between play/pause glyphs keeps hit area fixed. Interruptible at any frame. Reduced motion: instant swap.

## Accessibility
Announce confirmed state changes once. Timer not in a live region. Expanded panel receives focus only when opened by the user. Every gesture has a button.

## Localization
Labels grow without clipping elapsed time; elapsed formatted per locale.

## Performance
Elapsed updates once per second, only the text node. Morph uses transform/clip-path, not layout animation of the page.

## Fidelity
| Tier | Implementation |
| --- | --- |
| F0 | Native screen or dialog with Start, Pause/Resume, Stop, and time |
| F1 | Polished Black Mirror capsule, instant expand to an opaque panel with polished controls |
| F2 | Smoked capsule, crossfade expansion |
| F3 | Liquid Obsidian capsule morphing into the panel |

## Platforms
iOS: Live Activities and Dynamic Island are system surfaces with their own rules; in-app capsule follows this contract. Android: ongoing notification plus in-app capsule. Web: [recorder pattern](../references/COMPONENTS.md#worked-pattern--start-pause-stop).

## Acceptance
- State shown always matches the confirmed state.
- Collapse/expand reversible mid-motion with no stuck states.
- Fallback path reaches every action.
