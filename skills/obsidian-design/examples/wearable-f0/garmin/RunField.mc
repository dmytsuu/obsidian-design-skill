// Obsidian wearable reference: F0 data field for Garmin Connect IQ (MIP or AMOLED).
// Status: not compiled. No Connect IQ SDK was available. Check against the SDK and the simulator before use.
// F0 uses the system palette and native fonts. Token colors such as 0xA0A0A0 snap to the nearest palette entry on
// MIP displays, so this field uses Graphics.COLOR_* constants that exist on every palette.
import Toybox.Activity;
import Toybox.Graphics;
import Toybox.Lang;
import Toybox.WatchUi;

class RunField extends WatchUi.DataField {
    private var _pace as String = "--:--";

    function initialize() {
        DataField.initialize();
    }

    // Compute only formats; drawing happens in onUpdate. Values update at the host's cadence.
    function compute(info as Activity.Info) as Void {
        var speed = info.currentSpeed;
        if (speed == null || speed < 0.5) {
            _pace = "--:--";
            return;
        }
        var secondsPerKm = (1000.0 / speed).toNumber();
        _pace = (secondsPerKm / 60).format("%d") + ":" + (secondsPerKm % 60).format("%02d");
    }

    // One reading, one unit. Recomposed for the host-provided bounds; no scaling of a larger layout.
    function onUpdate(dc as Graphics.Dc) as Void {
        var w = dc.getWidth();
        var h = dc.getHeight();
        dc.setColor(Graphics.COLOR_BLACK, Graphics.COLOR_BLACK);
        dc.clear();

        var valueFont = h >= 120 ? Graphics.FONT_NUMBER_HOT : Graphics.FONT_NUMBER_MEDIUM;
        var labelFont = Graphics.FONT_XTINY;
        var valueH = dc.getFontHeight(valueFont);
        var labelH = dc.getFontHeight(labelFont);
        var top = (h - valueH - labelH) / 2;

        dc.setColor(Graphics.COLOR_WHITE, Graphics.COLOR_TRANSPARENT);
        dc.drawText(w / 2, top, valueFont, _pace, Graphics.TEXT_JUSTIFY_CENTER);
        dc.setColor(Graphics.COLOR_LT_GRAY, Graphics.COLOR_TRANSPARENT);
        dc.drawText(w / 2, top + valueH, labelFont, "Pace /km", Graphics.TEXT_JUSTIFY_CENTER);
    }
}
