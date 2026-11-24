---
version: alpha
name: Obsidian
description: Void Black canvas, precision editorial typography, color as information, Black Mirror controls.
colors:
  primary: "#ededed"
  on-primary: "#000000"
  canvas: "#000000"
  recessed: "#080808"
  raised: "#101010"
  overlay: "#181818"
  text-strong: "#ffffff"
  text-secondary: "#a0a0a0"
  divider: "#242424"
  control-boundary: "#666666"
  focus: "#ffffff"
  selected-face: "#101010"
  accent: "#ff344e"
  on-accent: "#000000"
  semantic-success: "#8ee660"
  semantic-warning: "#ffcd66"
  semantic-danger: "#ff586e"
  semantic-info: "#71b7ff"
  semantic-o-tatus: "#000000"
  data-series01: "#71b7ff"
  data-series02: "#ffcd66"
  data-series03: "#bba3ff"
  data-series04: "#6ee7c1"
  data-series05: "#ff8095"
  data-series06: "#c8df78"
typography:
  hero:
    fontFamily: Fixel Display
    fontSize: 80px
    fontWeight: 700
    lineHeight: 1.02
    letterSpacing: -4.0px
  display:
    fontFamily: Fixel Display
    fontSize: 48px
    fontWeight: 700
    lineHeight: 1.06
    letterSpacing: -1.92px
  heading:
    fontFamily: Fixel Display
    fontSize: 28px
    fontWeight: 600
    lineHeight: 1.15
    letterSpacing: -0.56px
  body:
    fontFamily: Fixel Text
    fontSize: 16px
    fontWeight: 400
    lineHeight: 1.5
    letterSpacing: 0px
  secondary:
    fontFamily: Fixel Text
    fontSize: 14px
    fontWeight: 400
    lineHeight: 1.45
    letterSpacing: 0px
  metadata:
    fontFamily: Fixel Text
    fontSize: 12px
    fontWeight: 500
    lineHeight: 1.4
    letterSpacing: 0.24px
rounded:
  none: 0px
  sm: 8px
  md: 12px
  lg: 16px
  control: 20px
  container: 24px
  pill: 9999px
spacing:
  none: 0px
  xxs: 4px
  xs: 8px
  sm: 12px
  md: 16px
  lg: 24px
  xl: 32px
  xxl: 48px
  section: 64px
motion:
  feedback: 80ms
  micro: 140ms
  quick: 200ms
  standard: 280ms
  morph: 350ms
  hero: 520ms
  easing-standard: "cubic-bezier(0.2, 0, 0, 1)"
  easing-enter: "cubic-bezier(0, 0, 0, 1)"
  easing-exit: "cubic-bezier(0.3, 0, 1, 1)"
components:
  mirror-action:
    backgroundColor: "{colors.raised}"
    textColor: "{colors.text-strong}"
    rounded: "{rounded.control}"
  open-data-row:
    textColor: "{colors.primary}"
    padding: "{spacing.md}"
  floating-sheet:
    backgroundColor: "{colors.overlay}"
    rounded: "{rounded.container}"
---

# Obsidian

This file follows the DESIGN.md alpha format so that tools and agents that read DESIGN.md get Obsidian's values. The frontmatter is generated from [tokens/obsidian.tokens.json](tokens/obsidian.tokens.json) by `scripts/obsidian.py build-tokens`; do not edit it by hand. The prose summarizes; the linked references are normative.

## Overview

Obsidian is a dark, editorial, capability-adaptive system. Content sits directly on Void Black. One value, object, or action leads each view through scale and position. Interactive controls use Black Mirror, a deep polished black material lit by thin local reflections; it is the system's signature, not an optional effect. Motion is immediate and interruptible. Every live effect has a cheaper fallback, F3 down to F0, chosen from verified capability; static Black Mirror comes before flat black, and the implementation technology never lowers the design. See [SKILL.md](SKILL.md) and [CONSTITUTION.md](CONSTITUTION.md).

## Colors

- Foundation: canvas `#000000`, recessed `#080808`, raised `#101010`, overlay `#181818`. All neutrals are achromatic.
- Text: strong `#FFFFFF`, primary `#EDEDED`, secondary `#A0A0A0`. `#777777` is allowed only on the canvas.
- Accent, semantic, and data colors are separate roles. The accent in the frontmatter is an example; each product sets its own in `OBSIDIAN.md`.
- Essential meaning never depends on hue alone.

Details: [Visual identity](references/VISUAL_IDENTITY.md#color-architecture).

## Typography

Fixel Display for hero and display roles, Fixel Text for interface text, IBM Plex Mono for technical values. Oswald is an optional performance extension. Wearables use Roboto Flex or native fonts. Large type is tight and heavy; live values use tabular numerals. Details: [Visual identity](references/VISUAL_IDENTITY.md#typography).

## Layout

Precision Editorial: one anchor per view, a scale ratio of at least 3:1 between the hero and body on wide layouts, asymmetric editorial grids, and space before containers. Constrained targets recompose for their layout profile instead of scaling. Details: [Composition](references/COMPOSITION.md), [Layout profiles](references/LAYOUT_PROFILES.md).

## Elevation & Depth

Depth comes from near-black steps and, on interactive controls only, Black Mirror: Polished Black Mirror (gradient face, internal reflection, asymmetric edge) on every control from F1 up, Smoked Black Mirror on the one live region, and optional Liquid Obsidian with tracked light and rim refraction at F3. Over black, a mirror face stays within `#000000`–`#101010`. No outer glow; one soft black shadow. Details: [Materials](references/MATERIALS.md), [Optical engine](references/OPTICAL_ENGINE.md).

## Shapes

Radii: `sm` 8, `md` 12, `lg` 16 for nested elements, `control` 20 for buttons, `container` 24 for sheets and docks, and `pill` for capsules. Concentric radii inside nested shapes. No uniform rounded rectangles for every element. Values are in the frontmatter `rounded` group.

## Motion & Micro-interaction

Precision Fluidity: press feedback within 80 ms, a stable hit target, interruptible transitions, and shared transforms only for the same object. Frequent and keyboard-driven actions are not animated. Critical values update instantly. Reduced motion removes spatial and pointer-driven motion. Details: [Motion](references/MOTION.md), [Interaction](references/INTERACTION.md).

## Voice & Content Strategy

Short, precise, and literal. Labels name the object or action; values carry units; errors say what happened and how to recover. No eyebrow labels, no marketing copy inside tools, no decorative uppercase. Details: [Composition](references/COMPOSITION.md).

## Components

Eleven signature contracts, each with an F0–F3 table: Mirror Dock, Mirror Action, Hero Metric, Instrument Bar, Instrument Ring, Open Data Row, Morph Capsule, Context Lens, Floating Sheet, Editorial Canvas, Glance Surface. Index: [Components](references/COMPONENTS.md#signature-families).

## Do's and Don'ts

- Do start on Void Black and keep neutrals achromatic.
- Do give every view one obvious primary.
- Do build F0 first and enable enhancements by verified capability.
- Do report each verification check and whether it ran.
- Don't use grey or milky glass, a light perimeter, colored glow, or decorative gradients.
- Don't wrap every group in a card or nest containers.
- Don't animate critical data or frequent keyboard actions.
- Don't scale a desktop layout down to a watch.

Full list with corrections and exceptions: [Anti-patterns](references/ANTI_PATTERNS.md).
