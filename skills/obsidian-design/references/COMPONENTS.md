# Components

## Shared requirements

A component MUST have a semantic name, role, value or state where relevant, visible feedback, an input model, and an executable fallback. Use native controls where possible. The hit area MUST remain stable during visual compression, hover, and morphing. A disabled action MUST guard execution. A busy action MUST communicate pending state and prevent duplicate mutations. An error MUST preserve context, explain what failed, and allow recovery when available.

| State | Required visible behavior | Required semantic behavior |
| --- | --- | --- |
| Idle | Readable affordance and label | Correct role and name |
| Hover | Local cue on supported pointer input | Existing actions remain reachable via other input |
| Pressed | Immediate local response without input target movement | Honor activation, release, and cancellation semantics |
| Focused | Visible, unclipped indication independent of hover and selection | Predictable focus order, native navigation where possible |
| Selected, current, or checked | Mark plus a label, changed geometry, or region | Use the platform's current, selected, or checked state |
| Disabled | Static unavailable style. Provide a nearby reason if it matters. | Prevent activation. Preserve access to explanatory content. |
| Busy | Stable local feedback, with success or error when resolved | Expose busy or progress appropriately and guard duplicate work |
| Error | Visible message adjacent to the problem and recovery action where possible | Associate message with the relevant control and announce selectively |

## Signature families

Each family has a full contract (purpose, anatomy, tokens, states, motion, accessibility, localization, performance, F0–F3, platforms, acceptance):

| Family | Role |
| --- | --- |
| [Mirror Dock](../components/mirror-dock.md) | Floating primary navigation |
| [Mirror Action](../components/mirror-action.md) | Primary and secondary actions |
| [Hero Metric](../components/hero-metric.md) | Dominant typographic reading |
| [Instrument Bar](../components/instrument-bar.md) | Linear measurement |
| [Instrument Ring](../components/instrument-ring.md) | Radial measurement |
| [Open Data Row](../components/open-data-row.md) | Container-free records |
| [Morph Capsule](../components/morph-capsule.md) | State-shaped compact control |
| [Context Lens](../components/context-lens.md) | Anchored menus and popovers |
| [Floating Sheet](../components/floating-sheet.md) | Modal and non-modal panels |
| [Editorial Canvas](../components/editorial-canvas.md) | Page-scale composition |
| [Glance Surface](../components/glance-surface.md) | Wearable, widget, constrained |

Check contracts with `python <skill>/scripts/obsidian.py check-docs`, which fails if a contract misses a required section or an F0–F3 row.

## State completeness

Design and implement every state that applies. Screenshots of the happy path are not evidence.

| State | Ask |
| --- | --- |
| Default, hover, pressed, focused, selected, disabled | Covered in the contract table above |
| Loading | Is the layout reserved? Is the label kept? Is the cue static or real progress? |
| Empty | Does it say what to do next? Is a real zero distinguished from no data? |
| Partial data | Is the missing part named? |
| Stale data | Is the freshness time visible? |
| Offline | Is the last known state kept with a note? Are queued actions marked? |
| Error | Does it say what failed and how to recover, next to the cause? |
| Retry | Is retry safe (idempotent) and does it show progress? |
| Success | Is success confirmed once, then out of the way? |
| Permission denied | Does it explain why and link to the right setting? |
| Unavailable capability | Does the feature hide or explain itself when the device lacks it? |
| Interrupted operation | Is the interruption shown with a resume or cancel path? |

Stress every component with long and translated text (+40%), large and negative numbers, missing values, maximum system text size, RTL where supported, and each supported input method. Use the [worst-case data](ANTI_PATTERNS.md#worst-case-data) list.

## Control recipes

| Component | Intent and behavior | F3 / F2 | F1 / F0 |
| --- | --- | --- | --- |
| Primary button | Action verb. Use destructive labels and safeguards for consequential actions. Keep label stable while pending. | Polished Black or solid high-contrast fill. Press response and local edge light. | Native filled/outlined control or flat shape with a text label. |
| Icon button | Familiar glyph plus accessible name. Add a visible label when ambiguous. | Optional quiet reflective rim for a focal control. | Native icon-and-label or text action. |
| Toggle | Persistent on/off value. Keep label stable and show position/mark as well as hue. | Moving thumb and controlled spring, optional shape response. | Static checked/unchecked mark or native switch. |
| Segmented selector | One choice in a peer group. Use radio, tabs, or route links according to the actual behavior. | Moving inset selection with a short crossfade if content swaps. | Flat outline, bar, dot, or leading check plus native state. |
| Field and search | Real label, input, error or help text, and keyboard focus. | Search trigger may expand into the field. Focus and input timing must remain correct. | Always-visible native field, or dedicated search view. |
| Floating dock | Primary destinations, safe insets, current destination, no overlap with readable or focusable content. | Smoked Glass outer shell, inset current marker, optional F3 transition. | Opaque nav, compact native menu, or flat destination switch. |
| Menu | Anchor to source when practical. Dismiss predictably. Restore focus. | Smoked Glass, quiet expansion from source. | Native menu, solid popover, or dedicated list. |
| Dialog and sheet | Modal only when the workflow requires it. Use name, focus containment for modal UI, dismissal, and focus return. | Show a distinct layer. Drag sheet interactively with explicit close alternative. | Native dialog, fixed solid sheet, or separate screen. |
| Content or metric group | One clear heading or metric. Unboxed by default ([Invisible Containers](COMPOSITION.md#invisible-containers)). A card is used only when the whole object is one interactive thing; then it is an actual link/button with no nested controls. | Open composition, or a Solid Black card for a single interactive object. Shared element for meaningful object-to-detail transition. | Flat row or native tile with an explicit action. |
| Metric and chart | Localized value, unit, freshness, and status. Provide accessible values and a non-color distinction. | Quiet chart interpolation for noncritical values. Tabular numerals. | Fixed text and simple lines/bars, or key figures and trend label. |
| Mini-player or recorder | State, controls, and status remain available from each relevant surface. | One continuous transform into full controls where viable. | Dedicated native view with play/record, pause, stop, and explicit time. |
| Progress, status, toast | Distinguish pending, success, empty, stale, error, and offline states. | Short status transition, quiet determinate indicators. | Native busy/progress or static status message. No endless decorative redraw. |

Use a button for an action and a link for a destination. Use ARIA tab semantics only for an actual tab interface with its matching keyboard behavior. Design a simple list or menu when the dock cannot fit without crowding. An icon's rendered size can be smaller than its hit area. Allow enough gap to distinguish neighboring targets reliably.

For a user-configurable metric panel, use the product's saved visibility and ordering rules to find eligible metrics. Honor explicit promotion if the product supports it. If the promoted metric becomes hidden or unavailable, follow the product's fallback order or use a neutral layout. Preserve the valid formatted value, units, suffixes, and empty states from the existing data model.

## Worked pattern · Ranking dock

```html
<nav class="obsidian-dock" aria-label="Tracker" data-glass="smoked">
  <a href="/overview">Overview</a>
  <a href="/games">Games</a>
  <a href="/stats">Stats</a>
  <a href="/rankings" aria-current="page">Ranking</a>
</nav>
```

Set the current attribute from the actual route. Use [the dock CSS](MATERIALS.md) with appropriately dark content under the dock and place the shell inside a responsive safe area. Reserve scroll padding and bottom space if fixed. Use a brighter label and a compact mark for the current destination. Keep keyboard focus independently discernible. Use the opaque polished shell for bright data or reduced transparency, and system colors for forced colors. On a narrow or constrained renderer, show destinations in a native list with a current mark. Back returns to the originating view with scroll, selection, and focus restored when feasible.

## Worked pattern · Start, pause, stop

The idle label is “Start recording.” On activation, show “Starting…” until the recorder confirms, then show elapsed time and separate “Pause” and “Stop” actions. Pause changes its action label to “Resume” and keeps elapsed time accurate. Stop closes or commits according to product behavior and confirms the outcome. If the recorder fails to start, clear busy, report the issue, and permit retry. Preserve an explicit cancel or close path where safe.

A capable implementation can morph the start button into the recorder, carrying its visual anchor. Announce the confirmed state once, keep the timer out of a constantly announcing live region, and place focus in the new panel only when the interaction calls for it. F1 can expand instantly into an opaque panel with polished controls; F0 can open a native screen or dialog with the same recorder state and commands.
