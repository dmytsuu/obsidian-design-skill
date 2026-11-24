"""Tests for scripts/obsidian.py. Run: python -m unittest discover -s tests (from the skill root)."""
import contextlib
import copy
import io
import json
import sys
import tempfile
import unittest
from pathlib import Path

SKILL = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(SKILL / "scripts"))
import obsidian as O  # noqa: E402


def run(*argv):
    buf = io.StringIO()
    with contextlib.redirect_stdout(buf):
        code = O.main(list(argv))
    return code, buf.getvalue()


def product_md(cfg):
    return "# Product\n\n```json obsidian-config\n" + json.dumps(cfg, indent=2) + "\n```\n"


class Base(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.dir = Path(self.tmp.name)
        self.cfg = O.read_product(SKILL / "assets" / "OBSIDIAN.template.md")

    def tearDown(self):
        self.tmp.cleanup()

    def write(self, name, text):
        p = self.dir / name
        p.write_text(text, encoding="utf-8")
        return str(p)

    def product_errors(self, cfg):
        rep = O.Report("t")
        O.product_checks(cfg, self.dir, rep)
        return rep.errors


class RepositoryState(Base):
    def test_validate_passes(self):
        code, out = run("validate")
        self.assertEqual(code, 0, out)

    def test_generated_outputs_current(self):
        code, out = run("build-tokens", "--check")
        self.assertEqual(code, 0, out)


class Tokens(Base):
    def test_neutral_tokens_are_achromatic(self):
        toks = O.load_tokens()
        for path in toks.by_path:
            if path.startswith(("color.surface.", "color.text.", "color.line.")):
                self.assertEqual(O.chroma(toks.rgba(path)), 0, path)

    def test_selected_face_within_black_mirror_range(self):
        toks = O.load_tokens()
        self.assertLessEqual(max(toks.rgba("color.interaction.selectedSurface")[:3]), 16)

    def test_muted_text_restricted_to_canvas(self):
        toks = O.load_tokens()
        tok = toks.by_path["color.text.mutedOnCanvas"][0]
        self.assertEqual(tok["$extensions"]["io.obsidian"]["onlyOn"], ["color.surface.canvas"])
        self.assertLess(O.contrast_ratio(toks.rgba("color.text.mutedOnCanvas"), toks.rgba("color.surface.raised")), 4.5)

    def test_tinted_neutral_is_rejected(self):
        data = json.loads(O.TOKENS.read_text(encoding="utf-8"))
        data["color"]["surface"]["raised"]["$value"] = {"colorSpace": "srgb", "components": [0.06, 0.07, 0.1], "hex": "#0F121A"}
        original = O.TOKENS
        p = self.dir / "t.tokens.json"
        p.write_text(json.dumps(data), encoding="utf-8")
        try:
            O.TOKENS = p
            rep = O.Report("t")
            O.validate_tokens(rep)
        finally:
            O.TOKENS = original
        self.assertTrue(any("achromatic" in e for e in rep.errors), rep.errors)

    def test_contrast_reference_values(self):
        self.assertAlmostEqual(O.contrast_ratio(O.parse_hex("#FFFFFF"), O.parse_hex("#000000")), 21.0, places=2)
        self.assertAlmostEqual(O.contrast_ratio(O.parse_hex("#777777"), O.parse_hex("#000000")), 4.69, places=2)


class Product(Base):
    def override(self, **kw):
        o = {"id": "o-1", "scope": "product", "target": "color.brand.accent", "value": "#3366FF",
             "reason": "Product brand accent.", "layer": "product", "approved": True}
        o.update(kw)
        return o

    def test_template_valid(self):
        self.assertEqual(self.product_errors(self.cfg), [])

    def test_brand_override_allowed(self):
        cfg = copy.deepcopy(self.cfg)
        cfg["overrides"] = [self.override()]
        self.assertEqual(self.product_errors(cfg), [])

    def test_chromatic_neutral_rejected(self):
        cfg = copy.deepcopy(self.cfg)
        cfg["brand"]["establishedTheme"] = True
        cfg["overrides"] = [self.override(target="color.surface.canvas", value="#0B1020")]
        self.assertTrue(any("achromatic" in e for e in self.product_errors(cfg)))

    def test_established_achromatic_canvas_allowed(self):
        cfg = copy.deepcopy(self.cfg)
        cfg["brand"]["establishedTheme"] = True
        cfg["overrides"] = [self.override(target="color.surface.canvas", value="#121212")]
        self.assertEqual(self.product_errors(cfg), [])

    def test_surface_override_needs_established_theme(self):
        cfg = copy.deepcopy(self.cfg)
        cfg["overrides"] = [self.override(target="color.surface.canvas", value="#121212")]
        self.assertTrue(self.product_errors(cfg))

    def test_focus_never_overridable(self):
        cfg = copy.deepcopy(self.cfg)
        cfg["overrides"] = [self.override(target="color.interaction.focus", value="#FFFFFF")]
        self.assertTrue(any("not overridable" in e for e in self.product_errors(cfg)))

    def test_screen_layer_cannot_touch_global_tokens(self):
        cfg = copy.deepcopy(self.cfg)
        cfg["overrides"] = [self.override(scope="surface:home", layer="screen")]
        self.assertTrue(self.product_errors(cfg))

    def test_duplicate_override_conflict(self):
        cfg = copy.deepcopy(self.cfg)
        cfg["overrides"] = [self.override(), self.override(id="o-2")]
        self.assertTrue(any("conflicts" in e for e in self.product_errors(cfg)))

    def test_bad_dial_value(self):
        cfg = copy.deepcopy(self.cfg)
        cfg["overrides"] = [self.override(target="dial.motionIntensity", value=12, scope="surface:a", layer="screen")]
        self.assertTrue(self.product_errors(cfg))

    def test_missing_profile_file(self):
        cfg = copy.deepcopy(self.cfg)
        cfg["targets"][0]["profile"] = "nope.json"
        self.assertTrue(any("not found" in e for e in self.product_errors(cfg)))

    def test_cli_rejects_missing_block(self):
        code, _ = run("validate-product", self.write("OBSIDIAN.md", "# No config\n"))
        self.assertEqual(code, 1)


class Resolve(Base):
    def profile(self, name):
        return O.load_json(O.PROFILES / name)

    def test_web_f3(self):
        r = O.resolve(self.profile("web-desktop-f3.json"), None, None, [])
        self.assertEqual((r["tier"], r["material"]), ("F3", "smoked-black-mirror"))
        self.assertEqual(r["caps"], [])

    def test_reduced_motion_and_transparency(self):
        r = O.resolve(self.profile("web-desktop-f3.json"), None, None, ["reduced-motion", "reduced-transparency"])
        self.assertEqual(r["material"], "solid-black")
        self.assertFalse(r["enhancements"]["specular"])
        self.assertFalse(r["enhancements"]["shapeMorph"])
        self.assertLessEqual(r["dials"]["motionIntensity"], 2)

    def test_unknown_capability_is_unsupported(self):
        p = self.profile("web-desktop-f3.json")
        p["capabilities"]["interruptibleMotion"] = {"state": "unknown"}
        r = O.resolve(p, None, None, [])
        self.assertEqual(r["tier"], "F2")
        self.assertTrue(any(c["reason"] == "interruptibleMotion not verified" for c in r["caps"]))

    def test_product_ceiling(self):
        cfg = copy.deepcopy(self.cfg)
        cfg["targets"][0].update(targetId="web-desktop-f3", maxFidelity="F1")
        r = O.resolve(self.profile("web-desktop-f3.json"), cfg, None, [])
        self.assertEqual(r["tier"], "F1")

    def test_always_on(self):
        r = O.resolve(self.profile("zepp-round-f1.json"), None, None, ["always-on"])
        self.assertEqual(r["tier"], "F0")
        self.assertEqual(r["dials"]["motionIntensity"], 0)

    def test_wearable_caps(self):
        r = O.resolve(self.profile("zepp-round-f1.json"), None, None, [])
        self.assertEqual(r["tier"], "F1")
        self.assertLessEqual(r["dials"]["compositionVariance"], 3)


class Budget(Base):
    def test_exceeded_and_unestablished(self):
        rep = O.Report("b")
        O.check_budget(self.profile(), {"nativeWidgets": 20, "peakMemoryBytes": 1000, "decodedBitmapBytes": 1000}, rep)
        self.assertEqual(len(rep.errors), 2, rep.errors)

    def test_within(self):
        rep = O.Report("b")
        O.check_budget(self.profile(), {"nativeWidgets": 12}, rep)
        self.assertEqual(rep.errors, [])

    def profile(self):
        return O.load_json(O.PROFILES / "zepp-round-f1.json")


class Lint(Base):
    BAD = """<html><head><style>
    .panel { background: #0f172a; }
    .glass { backdrop-filter: blur(20px); background: rgba(255,255,255,0.12); border: 1px solid rgba(255,255,255,0.4); }
    .hero { background: linear-gradient(90deg, #7c3aed, #06b6d4); font-family: Orbitron, sans-serif; }
    .btn { box-shadow: 0 0 24px rgba(168, 85, 247, 0.6); transition: all 300ms; }
    .pulse { animation: pulse 2s infinite; }
    </style></head><body><div class="card"><div class="card">x</div></div></body></html>"""

    GOOD = """<html><head><style>
    :root { --canvas: #000000; --raised: #0d0d0d; }
    body { background: var(--canvas); color: #f2f2f2; font-family: "Fixel Text", system-ui, sans-serif; }
    .dock { backdrop-filter: blur(24px); background: rgb(0 0 0 / 0.72); transition: transform 200ms, opacity 200ms; }
    .row { border-bottom: 1px solid #1a1a1a; background: var(--raised); }
    .spinner { animation: spin 1s linear infinite; }
    </style></head><body><main><section class="metrics"></section></main></body></html>"""

    def lint(self, text):
        rep = O.Report("l")
        O.lint_file(Path(self.write("x.html", text)), rep)
        return rep

    def test_bad_patterns_found(self):
        rep = self.lint(self.BAD)
        text = " ".join(rep.errors + rep.warnings)
        for rule in ("tinted-dark-surface", "grey-glass", "light-perimeter", "arbitrary-gradient", "rgb-lighting",
                     "futuristic-type", "indiscriminate-animation", "nested-containers"):
            self.assertIn(rule, text)

    def test_obsidian_css_clean(self):
        rep = self.lint(self.GOOD)
        self.assertEqual((rep.errors, rep.warnings), ([], []))


class Docs(Base):
    def test_slug(self):
        self.assertEqual(O.slug("Worked pattern — start, pause, stop"), "worked-pattern--start-pause-stop")
        self.assertEqual(O.slug("Rails and Hotwire"), "rails-and-hotwire")

    def test_schema_rejects_unknown_keyword(self):
        with self.assertRaises(ValueError):
            O.Schema({"type": "object", "patternProperties": {}})


if __name__ == "__main__":
    unittest.main()
