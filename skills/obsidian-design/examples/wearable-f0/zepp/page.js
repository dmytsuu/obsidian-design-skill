// Obsidian wearable reference: run glance for a round 480 x 480 Zepp OS device app (F1 ceiling, F0-safe).
// Status: syntax-checked with `node --check` only. Not built with Zeus CLI, not run in the simulator or on hardware.
// Copy tokens/generated/obsidian.zepp.js into the app and adjust the import path.
import { align, createWidget, prop, text_style, widget } from "@zos/ui";
import { px } from "@zos/utils";
import { OBSIDIAN as T } from "../../../tokens/generated/obsidian.zepp.js";

// Layout for the 480 px design width. Recomposed for a circle: one centered column inside the safe chord.
const LAYOUT = {
  reading: { y: 132, h: 128, size: 96 },
  label: { y: 260, h: 40, size: 28 },
  detail: { y: 304, h: 44, size: 30 },
  action: { y: 372, w: 208, h: 72 },
};

const formatElapsed = (ms) => {
  const s = Math.floor(ms / 1000);
  const m = Math.floor(s / 60);
  return `${String(m).padStart(2, "0")}:${String(s % 60).padStart(2, "0")}`;
};

Page({
  state: { running: true, accumulated: 0, startedAt: Date.now(), shown: "" },

  build() {
    const full = { x: 0, w: px(480), align_h: align.CENTER_H, align_v: align.CENTER_V, text_style: text_style.NONE };

    // Hero Metric: the one reading that leads the view. Live text, system font, no bitmap.
    this.reading = createWidget(widget.TEXT, {
      ...full, y: px(LAYOUT.reading.y), h: px(LAYOUT.reading.h),
      text_size: px(LAYOUT.reading.size), color: T.colorTextStrong, text: "00:00",
    });
    createWidget(widget.TEXT, {
      ...full, y: px(LAYOUT.label.y), h: px(LAYOUT.label.h),
      text_size: px(LAYOUT.label.size), color: T.colorTextSecondary, text: "Elapsed",
    });
    this.detail = createWidget(widget.TEXT, {
      ...full, y: px(LAYOUT.detail.y), h: px(LAYOUT.detail.h),
      text_size: px(LAYOUT.detail.size), color: T.colorTextPrimary, text: "4:52 /km  ·  3.2 km",
    });

    // Mirror Action at F1/F0: Solid Black face, native pressed fill, text label.
    this.action = createWidget(widget.BUTTON, {
      x: px((480 - LAYOUT.action.w) / 2), y: px(LAYOUT.action.y),
      w: px(LAYOUT.action.w), h: px(LAYOUT.action.h), radius: px(LAYOUT.action.h / 2),
      normal_color: T.colorSurfaceRaised, press_color: T.colorSurfacePressedSolid,
      color: T.colorTextStrong, text_size: px(32), text: "Pause",
      click_func: () => this.toggle(),
    });

    this.render();
    this.timer = setInterval(() => this.render(), 250);
  },

  elapsed() {
    const { running, accumulated, startedAt } = this.state;
    return accumulated + (running ? Date.now() - startedAt : 0);
  },

  // Widget economy: touch a widget only when its formatted value changes.
  render() {
    const next = formatElapsed(this.elapsed());
    if (next !== this.state.shown) {
      this.state.shown = next;
      this.reading.setProperty(prop.TEXT, next);
    }
  },

  toggle() {
    const s = this.state;
    if (s.running) {
      s.accumulated += Date.now() - s.startedAt;
      s.running = false;
    } else {
      s.startedAt = Date.now();
      s.running = true;
    }
    this.action.setProperty(prop.TEXT, s.running ? "Pause" : "Resume");
    this.reading.setProperty(prop.COLOR, s.running ? T.colorTextStrong : T.colorTextSecondary);
    this.render();
  },

  onDestroy() {
    clearInterval(this.timer);
  },
});
