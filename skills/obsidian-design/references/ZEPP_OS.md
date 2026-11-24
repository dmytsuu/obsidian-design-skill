# Zepp OS · F1 Lite and F0 Core

**Target contract.** Distinguish mini program pages, watch faces, and other app types. Record device model, OS and firmware, API_LEVEL where it applies, logical drawing area, physical size and geometry, active and always-on behavior, supported controls and inputs, fonts, image decode, live widgets, and memory. A v3+ documentation label or an SDK setting alone cannot establish reliable custom font or effects support. Zepp OS 1.x firmware uses the legacy API path. Use the APIs for the actual support floor and target configuration. [Zepp device list](https://docs.zepp.com/docs/reference/related-resources/device-list/) · [API_LEVEL compatibility](https://docs.zepp.com/docs/guides/framework/device/compatibility/) · [Screen adaptation](https://docs.zepp.com/docs/guides/framework/device/screen-adaption/).

**Default build.** Use a black page, native `TEXT` for your reading, and a native `BUTTON` for details on mini programs supporting that API. Use no live blur, shaders, or runtime button gradients in the constrained baseline. Use controls supported by the target and avoid layering separate widgets for every decorative stroke. For responsive layout use bounds of the actual drawing area. If deriving values from the actual device pixel dimensions, avoid applying design-width scaling again. For a round screen, check the top and bottom text and target edges against the safe chord, including long labels and maximum glyph sizes.

**Font and asset policy.** Start with system text, including sign, punctuation, unit, and all required locales. Try one static custom font only if the target API, firmware, package size, clipping, and glyph tests pass. Button font support can have a different API floor from text widgets. Do not ship a bespoke variable font on an unverified device. For an F1 Baked Black Mirror control, bake the polished face and its asymmetric highlight into a small dark bitmap. Add a validated normal and pressed pair to a native button where supported and keep its text live. On Zepp's button widget, supplying native fill colors as well as background image properties gives precedence to the colors. If either asset variant is unsupported or over budget, ship the solid pair. [Zepp TEXT](https://docs.zepp.com/docs/reference/device-app-api/newAPI/ui/widget/TEXT/) · [Zepp BUTTON](https://docs.zepp.com/docs/reference/device-app-api/newAPI/ui/widget/BUTTON/).

## Worked mini-program page view

The view module below assumes an API_LEVEL 2.0+ mini program, an existing page lifecycle, a black layout root, localized strings, and product-defined safe geometry in drawing pixels. Where the page must set its background explicitly, add one solid background primitive. Create the widgets once during the page build. Call `updateMetric` only when the formatted value changes, from the existing data lifecycle. Use the property API available on the supported baseline. [Zepp widget property access](https://docs.zepp.com/docs/reference/device-app-api/newAPI/ui/gettersetter/).

```js
import { align, createWidget, prop, text_style, widget } from "@zos/ui";

export function buildMetricView(layout, strings, openDetails) {
  const reading = createWidget(widget.TEXT, {
    ...layout.reading,
    text: strings.reading,
    text_size: layout.readingSize,
    color: 0xffffff,
    align_h: align.CENTER_H,
    align_v: align.CENTER_V,
    text_style: text_style.ELLIPSIS
  });

  createWidget(widget.BUTTON, {
    ...layout.details,
    text: strings.details,
    text_size: layout.detailsSize,
    color: 0xffffff,
    normal_color: 0x181818,
    press_color: 0x303030,
    radius: layout.buttonRadius,
    click_func: openDetails
  });

  let lastReading = strings.reading;
  return function updateMetric(nextReading) {
    if (nextReading === lastReading) return;
    reading.setProperty(prop.TEXT, nextReading);
    lastReading = nextReading;
  };
}
```

Pass `x`, `y`, `w`, and `h` in each layout box. Size the value box to fit required localized readings so ellipsis stays a defensive measure. Put a separate unit or freshness label on the page when it improves readability. Wire Details to the valid route and retain native Back. For F0 use the same text and action with the default native fill and feedback or a plain native list. For an inputless watch face use the permitted native representation and omit the application-only Details control. If the target supports a separate details surface, preserve access through its native entry point. Test cold launch, repeated entry and exit, actual widget count, font fallback, physical controls, and pause/wake on hardware.
