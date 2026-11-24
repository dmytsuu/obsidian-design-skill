# Garmin Connect IQ · F1 Lite and F0 Core

**Target contract.** Identify app type (watch face, device app, glance, or data field), device profile, API floor, MIP versus AMOLED, palette, input, draw cadence, and memory limits. App type and device determine available behavior. Use a native layout or `Toybox.Graphics.Dc` for text and primitives. Connect IQ projects can use model-specific assets via the platform's resource mechanisms. Use the native bitmap fonts by default. Choose a verified resource font or device-supported scalable font only when it improves the reading and passes coverage and memory checks. A narrow palette or sunlight mode may require flat black, white, and shape-based emphasis. [Compatible devices](https://developer.garmin.com/connect-iq/compatible-devices/) · [App types](https://developer.garmin.com/connect-iq/connect-iq-basics/app-types/) · [Graphics and fonts](https://developer.garmin.com/connect-iq/core-topics/graphics/).

## Worked active device-app drawing pattern

Use an existing `WatchUi.View` and call this helper from `onUpdate(dc)` for a single primary reading. Provide formatted `value` and `caption`, preflight both at target widths, and adapt the bands to the actual safe area. This full redraw is for an active device-app view.

```monkeyc
using Toybox.Graphics;

function drawMetric(dc, value, caption) {
    var centerX = dc.getWidth() / 2;
    var height = dc.getHeight();
    var valueFont = Graphics.FONT_LARGE;
    var captionFont = Graphics.FONT_SMALL;
    var valueHeight = dc.getTextDimensions(value, valueFont)[1];
    var captionHeight = dc.getTextDimensions(caption, captionFont)[1];

    dc.setColor(Graphics.COLOR_WHITE, Graphics.COLOR_BLACK);
    dc.clear();
    dc.drawText(centerX, (height - valueHeight) / 2,
        valueFont, value, Graphics.TEXT_JUSTIFY_CENTER);
    dc.drawText(centerX, (height + valueHeight) / 2 + captionHeight / 3,
        captionFont, caption, Graphics.TEXT_JUSTIFY_CENTER);
}
```

In a device app, add target-appropriate native navigation using the app's `BehaviorDelegate` or controls and call `WatchUi.requestUpdate()` from the supported lifecycle when content changes. Data fields MUST fit host bounds and obey the host's update and interaction model. For an optional F1 static highlight, use a cropped or palette-aware resource only if packed size, peak memory, and real display quality are acceptable. F0 draws the same value and unit using solid colors and system fonts. [Graphics.Dc](https://developer.garmin.com/connect-iq/api-docs/Toybox/Graphics/Dc.html) · [Input handling](https://developer.garmin.com/connect-iq/articles/core-topics/Input_Handling.html).

**Watch faces and always-on.** Implement full drawing in the normal update path according to the watch-face lifecycle. Only use `onPartialUpdate` on compatible targets. When permitted, clip to the smallest changed area and restore only the required pixels. A cached `BufferedBitmap` can help if its storage and allocation behavior fit. Prepare it during ordinary update, not inside a strict partial-draw window. Handle budget-exceeded behavior with the app type's mechanisms and retain readable normal updates. Use the approved always-on treatment for each model, keep static brightness and redraw bounded, and profile the actual watch. [Garmin partial updates](https://developer.garmin.com/connect-iq/connect-iq-faq/how-do-i-get-my-watch-face-to-update-every-second/) · [Watch-face guidance](https://developer.garmin.com/connect-iq/articles/user-experience-guidelines/Watch_Faces.html).
