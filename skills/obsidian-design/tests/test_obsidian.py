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


PREF_SETS = [[], ["reduced-motion"], ["reduced-transparency"], ["increased-contrast"], ["forced-colors"],
             ["reduced-motion", "reduced-transparency"], ["always-on"]]


class Resolve(Base):
    def profile(self, name):
        return O.load_json(O.PROFILES / name)

    def roles(self, r, block="runtime"):
        return {k: v["technique"] for k, v in r[block]["material"]["roles"].items()}

    def target(self, cfg, profile, **kw):
        cfg = copy.deepcopy(cfg)
        cfg["targets"][0].update(targetId=profile["targetId"], platform=profile["platform"], **kw)
        return cfg

    def test_web_f3(self):
        r = O.resolve(self.profile("web-desktop-f3.json"), None, None, [])
        self.assertEqual(r["fidelity"]["effective"], "F3")
        self.assertEqual(r["runtime"]["caps"], [])
        roles = self.roles(r)
        self.assertEqual(roles["navigationDock"], "liquid-obsidian")
        self.assertEqual(r["runtime"]["material"]["properties"]["backdropSampling"]["regions"], 1)
        self.assertNotIn("solid-black", roles.values())

    def test_multiple_static_controls_with_one_live_region(self):
        r = O.resolve(self.profile("web-desktop-f3.json"), None, None, [])
        live = [k for k, v in r["runtime"]["material"]["roles"].items() if v["liveSampling"]]
        static = [k for k, v in self.roles(r).items() if v in ("dynamic-mirror", "polished-mirror")]
        self.assertEqual(len(live), 1)
        self.assertGreaterEqual(len(static), 4)

    def test_reduced_transparency_keeps_static_polish(self):
        r = O.resolve(self.profile("web-desktop-f3.json"), None, None, ["reduced-motion", "reduced-transparency"])
        self.assertEqual(set(self.roles(r).values()), {"polished-mirror"})
        props = r["runtime"]["material"]["properties"]
        self.assertFalse(props["dynamicReflectivity"])
        self.assertEqual(props["backdropSampling"]["regions"], 0)
        self.assertGreaterEqual(props["staticReflectivity"], 6)
        self.assertLessEqual(r["runtime"]["dials"]["motionIntensity"], 2)

    def test_disabling_dynamic_reflection_keeps_depth(self):
        p = self.profile("web-desktop-f3.json")
        p["capabilities"]["dynamicReflections"] = {"state": "unsupported", "method": "platform-docs"}
        r = O.resolve(p, None, None, [])
        props = r["runtime"]["material"]["properties"]
        self.assertFalse(props["dynamicReflectivity"])
        self.assertEqual(props["opticalDepth"], 7)
        self.assertEqual(props["staticReflectivity"], 7)
        self.assertEqual(self.roles(r)["navigationDock"], "smoked-mirror")
        self.assertEqual(self.roles(r)["primaryAction"], "polished-mirror")

    def test_specular_requires_verified_dynamic_reflections(self):
        p = self.profile("web-desktop-f3.json")
        p["capabilities"]["dynamicReflections"] = {"state": "unknown"}
        r = O.resolve(p, None, None, [])
        for role in r["runtime"]["material"]["roles"].values():
            self.assertFalse(role["dynamicReflection"])

    def test_unknown_capability_is_unsupported_at_runtime_only(self):
        p = self.profile("web-desktop-f3.json")
        p["capabilities"]["interruptibleMotion"] = {"state": "unknown"}
        r = O.resolve(p, None, None, [])
        self.assertEqual(r["fidelity"]["effective"], "F2")
        self.assertEqual(r["fidelity"]["desired"], "F3")
        self.assertEqual(r["design"]["tier"], "F3")
        self.assertTrue(any(c["reason"] == "interruptibleMotion not verified" for c in r["runtime"]["caps"]))
        self.assertNotIn("solid-black", self.roles(r).values())

    def test_unmeasured_device_keeps_concept_and_probes(self):
        r = O.resolve(self.profile("web-unmeasured.json"), None, None, [])
        self.assertEqual(r["fidelity"], {"desired": "F3", "effective": "F2", "conditional": "F3", "fallback": "F1"})
        self.assertEqual(self.roles(r, "design")["navigationDock"], "liquid-obsidian")
        self.assertEqual(set(self.roles(r).values()), {"polished-mirror"})
        self.assertIn("backdropBlur", r["ifProbesPass"]["probes"])
        self.assertEqual(self.roles(r, "ifProbesPass")["navigationDock"], "liquid-obsidian")

    def test_product_constraint(self):
        p = self.profile("web-desktop-f3.json")
        cfg = self.target(self.cfg, p, fidelityConstraint={"tier": "F1", "reason": "Measured: kiosk GPU drops frames."})
        r = O.resolve(p, cfg, None, [])
        self.assertEqual(r["fidelity"]["effective"], "F1")
        self.assertEqual(set(self.roles(r).values()), {"polished-mirror"})

    def test_stack_reason_rejected(self):
        p = self.profile("web-desktop-f3.json")
        cfg = self.target(self.cfg, p, fidelityConstraint={"tier": "F1", "reason": "Server-rendered framework app."})
        cfg["targets"][0].pop("profile", None)
        self.assertTrue(any("technology stack" in e for e in self.product_errors(cfg)))

    def test_stack_never_changes_output(self):
        p = self.profile("web-desktop-f3.json")
        a = O.resolve(p, self.target(self.cfg, p, stack="server-rendered HTML"), None, [])
        b = O.resolve(p, self.target(self.cfg, p, stack="client-side single-page app"), None, [])
        c = O.resolve(p, self.target(self.cfg, p, stack=None), None, [])
        self.assertEqual(a, b)
        self.assertEqual(a, c)

    def test_degradation_order(self):
        p = self.profile("web-desktop-f3.json")
        p["capabilities"]["refraction"] = {"state": "verified", "method": "runtime-probe"}
        p["budgets"]["maxLiveBlurRegions"] = 2
        cfg = self.target(self.cfg, p)
        cfg["dials"]["values"] = {"opticalDepth": 9, "materialPresence": 9}
        seen = []
        for step in range(8):
            r = O.resolve(p, cfg, None, [], step)
            self.assertEqual(O.check_invariants(r, p, [], step), [])
            props = r["runtime"]["material"]["properties"]
            seen.append((props["refraction"], props["dynamicReflectivity"], props["backdropSampling"]["regions"],
                         sorted(set(self.roles(r).values()))))
        self.assertTrue(seen[0][0])
        self.assertFalse(seen[1][0])
        self.assertTrue(seen[2][1])
        self.assertFalse(seen[3][1])
        self.assertEqual(seen[3][2], 2)
        self.assertEqual(seen[4][2], 1)
        self.assertEqual(seen[5][2], 0)
        self.assertEqual(seen[5][3], ["polished-mirror"])
        self.assertEqual(seen[7][3], ["solid-black"])

    def test_forced_colors_uses_system(self):
        r = O.resolve(self.profile("web-desktop-f3.json"), None, None, ["forced-colors"])
        self.assertEqual(set(self.roles(r).values()), {"system-colors"})
        self.assertEqual(r["runtime"]["material"]["properties"]["boundary"], "required")

    def test_conflicting_dials_cannot_produce_contradictions(self):
        p = self.profile("web-desktop-f3.json")
        cfg = self.target(self.cfg, p)
        cfg["dials"]["values"] = {"materialPresence": 10, "opticalDepth": 2, "reflectivity": 10}
        r = O.resolve(p, cfg, None, [])
        self.assertEqual(O.check_invariants(r, p, []), [])
        self.assertEqual(r["runtime"]["material"]["properties"]["backdropSampling"]["regions"], 0)
        cfg["dials"]["values"] = {"materialPresence": 10, "opticalDepth": 10, "reflectivity": 1}
        r = O.resolve(p, cfg, None, [])
        self.assertEqual(O.check_invariants(r, p, []), [])
        self.assertFalse(r["runtime"]["material"]["properties"]["dynamicReflectivity"])

    def test_invariants_hold_everywhere(self):
        for path in sorted(O.PROFILES.glob("*.json")):
            p = O.load_json(path)
            for preset in O.load_json(O.PRESETS)["presets"]:
                cfg = self.target(self.cfg, p)
                cfg["dials"]["preset"] = preset
                for prefs in PREF_SETS:
                    for step in range(8):
                        r = O.resolve(p, cfg, None, prefs, step)
                        self.assertEqual(O.check_invariants(r, p, prefs, step), [], (path.name, preset, prefs, step))

    def test_every_preset_keeps_identity_on_capable_targets(self):
        p = self.profile("web-desktop-f3.json")
        for preset in O.load_json(O.PRESETS)["presets"]:
            cfg = self.target(self.cfg, p)
            cfg["dials"]["preset"] = preset
            roles = self.roles(O.resolve(p, cfg, None, []))
            self.assertIn("navigationDock", roles, preset)
            self.assertNotIn("solid-black", roles.values(), preset)

    def test_always_on(self):
        r = O.resolve(self.profile("zepp-round-f1.json"), None, None, ["always-on"])
        self.assertEqual(r["fidelity"]["effective"], "F0")
        self.assertEqual(r["runtime"]["dials"]["motionIntensity"], 0)

    def test_wearable_caps_and_baked_mirror(self):
        r = O.resolve(self.profile("zepp-round-f1.json"), None, None, [])
        self.assertEqual(r["fidelity"]["effective"], "F1")
        self.assertLessEqual(r["runtime"]["dials"]["compositionVariance"], 3)
        self.assertIn(self.roles(r)["primaryAction"], ("polished-mirror", "baked-mirror"))

    def test_scenarios_pass(self):
        code, out = run("scenarios")
        self.assertEqual(code, 0, out)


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
        self.assertEqual(O.slug("Server and client rendering"), "server-and-client-rendering")

    def test_framework_guard(self):
        self.assertEqual(O.framework_mentions("an angular or linear gradient stroke"), [])
        self.assertTrue(O.framework_mentions("Mark the shell permanent with Turbo Drive and a Stimulus controller"))
        self.assertTrue(O.framework_mentions("Build it with React Native"))

    def test_check_docs_passes(self):
        code, out = run("check-docs")
        self.assertEqual(code, 0, out)

    def test_lint_accepts_any_markup_suffix(self):
        rep = O.Report("l")
        O.lint_file(Path(self.write("view.template", Lint.BAD)), rep)
        self.assertIn("grey-glass", " ".join(rep.errors + rep.warnings))

    def test_schema_rejects_unknown_keyword(self):
        with self.assertRaises(ValueError):
            O.Schema({"type": "object", "patternProperties": {}})


if __name__ == "__main__":
    unittest.main()
