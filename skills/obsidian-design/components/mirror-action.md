# Mirror Action

## Purpose
Primary and secondary action controls with a polished black face. The one most important action in a view.

## Use
- The primary action of a view (one per view by default).
- Secondary actions beside it in a quieter variant.

## Avoid
- Navigation (use links). Long lists of equal actions (use a menu). Glass on every button.

## Anatomy
Native button element (hit area) → visual face (material, transforms) → label (verb + object) → optional leading icon → optional progress cue.

## Layout
Min 44×44 CSS px / 44 pt / 48 dp. Horizontal padding 20 px. Label never truncates on primary; wraps or the layout gives way. Destructive actions are separated from safe ones by space or position.

## Tokens
`material.blackMirror.polished*`, `radius.control`, `color.text.strong`, `color.brand.accent` (accent variant only), `color.semantic.danger`, `motion.feedback`, `motion.pressScale`.

## Typography
Fixel Text 15–16 px, weight 600. Sentence case. Same verb through the flow ("Publish" → "Publishing…" → "Published").

## Material
Variants: **Polished** (default primary: near-black face, local edge), **Accent** (product accent fill with `onAccent` text, used once per view at most), **Quiet** (text button, secondary), **Destructive** (danger label and confirm step, face stays black).

## Interaction
Press contract from [Interaction](../references/INTERACTION.md#press). Commit once. Busy guards duplicates. Destructive actions require confirmation or undo.

## Inputs
Pointer, touch, keyboard (Enter/Space), switch, rotary focus + press on wearables, hardware button mapping where the platform allows.

## States
| State | Treatment |
| --- | --- |
| Default | Polished face, label |
| Hover | Edge peak +0.05 |
| Pressed | Face scale 0.97, `#101010` fill, edge +0.08 |
| Focused | 2 px outline, 2 px offset, independent of other states |
| Selected (toggle actions) | Label + mark, `aria-pressed` |
| Disabled | Static, `#A0A0A0` label, reason nearby if useful |
| Loading | Label kept, progress cue added, `aria-busy`, duplicate press ignored |
| Success | Brief confirmation label or adjacent status, then return to default |
| Error | Return to default, message adjacent, retry available |
| Destructive | Danger-colored label or icon plus explicit wording |

## Motion
Press-in `motion.feedback`, release with damped return. No idle animation. Loading cue is a real progress indicator, stopped on completion.

## Accessibility
Native button semantics; name equals visible label; icon-only requires `aria-label`; focus visible; busy announced once; error associated with the action.

## Localization
Labels expand 40%; button grows rather than truncates. Mirrored icon direction in RTL.

## Performance
No layout-affecting animation. Optional F3 specular coalesced per frame.

## Fidelity
| Tier | Implementation |
| --- | --- |
| F0 | Native button with text label and system pressed state |
| F1 | Polished face gradient `#101010 → #030303` with static asymmetric edge where gradients are verified; otherwise a baked face within the bitmap budget; solid `#101010` only when neither exists |
| F2 | Polished face gradient `#101010 → #030303`, static asymmetric masked edge |
| F3 | Polished face with pointer-responsive specular on the edge only |

## Platforms
Web: [Polished Black action](../references/MATERIALS.md#web-reference--polished-black-action). SwiftUI: `Button` with custom `ButtonStyle`. Compose: `Button` with Obsidian colors and `interactionSource` for pressed state. Zepp: `BUTTON` with `normal_color`/`press_color`. Garmin: native `Button` or drawn rect with input delegate.

## Acceptance
- Single commit under rapid repeated activation.
- Label readable and stable in every state.
- Focus visible while pressed and while loading.
- Hit area unchanged during compression.
