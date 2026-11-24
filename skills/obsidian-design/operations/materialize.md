# Operation · Materialize

Implement or refine Black Mirror and Liquid Obsidian surfaces.

## When
Adding a dock, focal action, capsule, lens, or sheet material; fixing glass that reads grey or bright.

## Inputs
Component; effective tier; capability profile; expected backdrops.

## Load
[Materials](../references/MATERIALS.md), [Optical engine](../references/OPTICAL_ENGINE.md), [Accessibility · glass](../references/ACCESSIBILITY.md#legibility-and-affordance).

## Steps
1. Confirm the surface belongs on the control layer. If it is content, use Solid Black or none.
2. Build O0 (solid) first with label, focus, and states.
3. Add each [capability ladder](../references/OPTICAL_ENGINE.md#capability-ladder) step only if its prerequisites are verified.
4. Check the luminance transfer: over `#000000` the face stays within `#000000`–`#101010`.
5. Measure label contrast at the least favorable sample point over the brightest expected backdrop; raise tint or switch to opaque if it fails.
6. Wire preference overrides: reduced transparency → solid; increased contrast / forced colors → system or solid; reduced motion → static edge.

## Constraints
One glass group per view; glass never samples glass; refraction only at the rim and only Chromium-gated on web; no colored glow; no full-perimeter light at rest.

## Outputs
Material implementation per tier; actual-size close-ups of idle, selected, selected + focus, and opaque fallback.

## Verify
Close-ups over dark and bright backdrops; idle repaint check (no paint after 1 s at rest); frame trace with the effect on and off.
