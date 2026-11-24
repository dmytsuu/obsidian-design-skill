# Operation · Optimize

Reduce rendering cost, memory, asset duplication, and unnecessary UI elements.

## When
Missed frame or redraw budgets, memory warnings, slow startup, large bundles, battery complaints.

## Inputs
A trace or log from the weakest target; capability profile budgets. A technology name or an unmeasured concern is not an input.

## Load
[Performance](../references/PERFORMANCE.md) (budgets, widget economy, asset baking), [Optical engine](../references/OPTICAL_ENGINE.md#capability-ladder).

## Steps
1. Measure first. Record p95 frame or redraw time, peak memory, widget/element count, decoded asset bytes, startup.
2. Step down the [material degradation order](../references/ADAPTIVE_FIDELITY.md#material-degradation-order) one step at a time: refraction, backdrop displacement, tracked reflections, extra live regions, live blur to Polished, Polished to Baked, and only then solid. Ornamental motion goes before the static mirror does. Check the result with `obsidian.py resolve --degrade N`.
3. Apply widget economy: flatten containers, reuse widgets, update only changed properties, stop hidden timers.
4. Shrink assets: share one baked mirror face per control size, subset fonts, palette-reduce bitmaps, drop unused sizes.
5. Remeasure after each change.

## Constraints
Never remove essential information, states, or accessibility to save cost. Never flatten Black Mirror controls before the live optics are gone and remeasured. Keep a tested lower tier active while an optimization is unproven.

## Outputs
Before/After metrics table; changes; the updated budget evidence in the capability profile.

## Verify
Same scenario, device, and settings as the baseline measurement.
