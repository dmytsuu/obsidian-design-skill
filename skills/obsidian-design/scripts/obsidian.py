#!/usr/bin/env python3
"""Obsidian Design System tooling. Python 3.9+ standard library only.

Commands
  validate                         Tokens, schemas, profiles, presets, template, generated outputs
  validate-product OBSIDIAN.md     Product context block and overrides
  validate-profile PROFILE.json    Capability profile schema and integration checks
  resolve --profile P [--product OBSIDIAN.md] [--target ID] [--prefs a,b] [--json]
  check-budget --profile P --usage U.json
  lint FILE...                     Heuristic CSS/HTML anti-pattern checks
  contrast FG BG [--min N]         WCAG 2.x contrast; FG/BG are hex or token paths
  check-docs                       Links, anchors, SKILL.md limits, contract headings, token paths
  build-tokens [--check]           Generate platform outputs into tokens/generated

Exit status: 0 success, 1 validation failure, 2 usage error.
"""
from __future__ import annotations

import argparse
import html.parser
import json
import re
import sys
from pathlib import Path

SKILL = Path(__file__).resolve().parent.parent
TOKENS = SKILL / "tokens" / "obsidian.tokens.json"
PRESETS = SKILL / "tokens" / "dial-presets.json"
GENERATED = SKILL / "tokens" / "generated"
SCHEMAS = SKILL / "schemas"
PROFILES = SKILL / "profiles"
NS = "io.obsidian"
TIERS = ["F0", "F1", "F2", "F3"]
DIALS = ["compositionVariance", "motionIntensity", "informationDensity", "materialPresence", "opticalDepth",
         "reflectivity", "colorIntensity", "typographyEmphasis"]


class Report:
    def __init__(self, title: str):
        self.title, self.errors, self.warnings, self.notes = title, [], [], []

    def error(self, msg): self.errors.append(msg)
    def warn(self, msg): self.warnings.append(msg)
    def note(self, msg): self.notes.append(msg)

    def print(self) -> bool:
        status = "FAIL" if self.errors else "ok"
        print(f"[{status}] {self.title}")
        for m in self.errors:
            print(f"  error: {m}")
        for m in self.warnings:
            print(f"  warn:  {m}")
        for m in self.notes:
            print(f"  note:  {m}")
        return not self.errors


def load_json(path: Path):
    with open(path, encoding="utf-8") as f:
        return json.load(f)


# --------------------------------------------------------------------------- JSON Schema subset
class Schema:
    """Draft 2020-12 subset: $ref (local), type, enum, const, required, properties,
    additionalProperties, items, minItems, uniqueItems, minimum, maximum, exclusiveMinimum,
    minLength, pattern, oneOf, anyOf, allOf, if/then/else. Unknown keywords are rejected so
    schema authors cannot rely on unchecked rules."""

    KNOWN = {"$schema", "$id", "$defs", "$ref", "$comment", "title", "description", "default", "examples",
             "type", "enum", "const", "required", "properties", "additionalProperties", "items", "minItems",
             "maxItems", "uniqueItems", "minimum", "maximum", "exclusiveMinimum", "minLength", "maxLength",
             "pattern", "oneOf", "anyOf", "allOf", "if", "then", "else"}

    def __init__(self, root: dict):
        self.root = root
        self._check_keywords(root, "#")

    def _check_keywords(self, node, where):
        if isinstance(node, dict):
            for k, v in node.items():
                if k not in self.KNOWN:
                    raise ValueError(f"unsupported schema keyword {k!r} at {where}")
                if k in ("properties", "$defs"):
                    for name, sub in v.items():
                        self._check_keywords(sub, f"{where}/{k}/{name}")
                elif k in ("items", "additionalProperties", "if", "then", "else") and isinstance(v, dict):
                    self._check_keywords(v, f"{where}/{k}")
                elif k in ("oneOf", "anyOf", "allOf"):
                    for i, sub in enumerate(v):
                        self._check_keywords(sub, f"{where}/{k}/{i}")

    def errors(self, inst) -> list[str]:
        out: list[str] = []
        self._v(inst, self.root, "$", out)
        return out

    def _resolve(self, ref: str):
        if not ref.startswith("#/"):
            raise ValueError(f"only local $ref supported: {ref}")
        node = self.root
        for part in ref[2:].split("/"):
            node = node[part]
        return node

    @staticmethod
    def _type_ok(inst, t):
        return {
            "object": lambda: isinstance(inst, dict),
            "array": lambda: isinstance(inst, list),
            "string": lambda: isinstance(inst, str),
            "integer": lambda: isinstance(inst, int) and not isinstance(inst, bool),
            "number": lambda: isinstance(inst, (int, float)) and not isinstance(inst, bool),
            "boolean": lambda: isinstance(inst, bool),
            "null": lambda: inst is None,
        }[t]()

    def _v(self, inst, s, path, out):
        if s is True or s == {}:
            return
        if s is False:
            out.append(f"{path}: not allowed")
            return
        if "$ref" in s:
            self._v(inst, self._resolve(s["$ref"]), path, out)
        if "type" in s:
            types = s["type"] if isinstance(s["type"], list) else [s["type"]]
            if not any(self._type_ok(inst, t) for t in types):
                out.append(f"{path}: expected {'/'.join(types)}, got {type(inst).__name__}")
                return
        if "enum" in s and inst not in s["enum"]:
            out.append(f"{path}: {inst!r} not in {s['enum']}")
        if "const" in s and inst != s["const"]:
            out.append(f"{path}: must be {s['const']!r}")
        if isinstance(inst, (int, float)) and not isinstance(inst, bool):
            if "minimum" in s and inst < s["minimum"]:
                out.append(f"{path}: {inst} < minimum {s['minimum']}")
            if "maximum" in s and inst > s["maximum"]:
                out.append(f"{path}: {inst} > maximum {s['maximum']}")
            if "exclusiveMinimum" in s and inst <= s["exclusiveMinimum"]:
                out.append(f"{path}: {inst} <= exclusiveMinimum {s['exclusiveMinimum']}")
        if isinstance(inst, str):
            if "minLength" in s and len(inst) < s["minLength"]:
                out.append(f"{path}: shorter than {s['minLength']}")
            if "maxLength" in s and len(inst) > s["maxLength"]:
                out.append(f"{path}: longer than {s['maxLength']}")
            if "pattern" in s and not re.search(s["pattern"], inst):
                out.append(f"{path}: {inst!r} does not match {s['pattern']}")
        if isinstance(inst, list):
            if "minItems" in s and len(inst) < s["minItems"]:
                out.append(f"{path}: fewer than {s['minItems']} items")
            if "maxItems" in s and len(inst) > s["maxItems"]:
                out.append(f"{path}: more than {s['maxItems']} items")
            if s.get("uniqueItems"):
                seen = [json.dumps(x, sort_keys=True) for x in inst]
                if len(seen) != len(set(seen)):
                    out.append(f"{path}: items not unique")
            if isinstance(s.get("items"), dict):
                for i, x in enumerate(inst):
                    self._v(x, s["items"], f"{path}[{i}]", out)
        if isinstance(inst, dict):
            for r in s.get("required", []):
                if r not in inst:
                    out.append(f"{path}: missing required {r!r}")
            props = s.get("properties", {})
            for k, x in inst.items():
                if k in props:
                    self._v(x, props[k], f"{path}.{k}", out)
                elif "additionalProperties" in s:
                    ap = s["additionalProperties"]
                    if ap is False:
                        out.append(f"{path}: unexpected property {k!r}")
                    elif isinstance(ap, dict):
                        self._v(x, ap, f"{path}.{k}", out)
        for sub in s.get("allOf", []):
            self._v(inst, sub, path, out)
        if "anyOf" in s:
            if not any(not self._sub(inst, sub, path) for sub in s["anyOf"]):
                out.append(f"{path}: matches none of anyOf")
        if "oneOf" in s:
            n = sum(1 for sub in s["oneOf"] if not self._sub(inst, sub, path))
            if n != 1:
                out.append(f"{path}: matches {n} of oneOf (need exactly 1)")
        if "if" in s:
            if not self._sub(inst, s["if"], path):
                if "then" in s:
                    self._v(inst, s["then"], path, out)
            elif "else" in s:
                self._v(inst, s["else"], path, out)

    def _sub(self, inst, s, path):
        o: list[str] = []
        self._v(inst, s, path, o)
        return o


def schema(name: str) -> Schema:
    return Schema(load_json(SCHEMAS / name))


# --------------------------------------------------------------------------- colors
HEX_RE = re.compile(r"^#([0-9a-fA-F]{3,4}|[0-9a-fA-F]{6}|[0-9a-fA-F]{8})$")


def parse_hex(h: str):
    h = h.strip().lstrip("#")
    if len(h) in (3, 4):
        h = "".join(c * 2 for c in h)
    r, g, b = (int(h[i:i + 2], 16) for i in (0, 2, 4))
    a = int(h[6:8], 16) / 255 if len(h) == 8 else 1.0
    return r, g, b, a


def to_hex(r, g, b):
    return "#%02X%02X%02X" % (round(r), round(g), round(b))


def rel_lum(rgb):
    def ch(c):
        c = c / 255
        return c / 12.92 if c <= 0.04045 else ((c + 0.055) / 1.055) ** 2.4
    r, g, b = rgb[:3]
    return 0.2126 * ch(r) + 0.7152 * ch(g) + 0.0722 * ch(b)


def composite(fg, bg):
    a = fg[3] if len(fg) > 3 else 1.0
    return tuple(fg[i] * a + bg[i] * (1 - a) for i in range(3)) + (1.0,)


def contrast_ratio(fg, bg):
    fg = composite(fg, bg)
    l1, l2 = sorted((rel_lum(fg), rel_lum(bg)), reverse=True)
    return (l1 + 0.05) / (l2 + 0.05)


def chroma(rgb):
    return max(rgb[:3]) - min(rgb[:3])


# --------------------------------------------------------------------------- token model
TOKEN_TYPES = {"color", "dimension", "duration", "number", "fontFamily", "fontWeight", "cubicBezier",
               "typography", "shadow", "strokeStyle", "border", "transition", "gradient"}
REF_RE = re.compile(r"^\{([^{}]+)\}$")


def iter_tokens(node, path=(), inherited=None, inherited_ext=None):
    """Yield (path, token, type, group_extensions) for every token in a DTCG tree."""
    t = node.get("$type", inherited) if isinstance(node, dict) else inherited
    ext = dict(inherited_ext or {})
    if isinstance(node, dict) and NS in node.get("$extensions", {}) and "$value" not in node:
        ext.update(node["$extensions"][NS])
    if isinstance(node, dict) and "$value" in node:
        yield path, node, t, ext
        return
    if isinstance(node, dict):
        for k, v in node.items():
            if not k.startswith("$"):
                yield from iter_tokens(v, path + (k,), t, ext)


class Tokens:
    def __init__(self, data: dict):
        self.data = data
        self.by_path = {".".join(p): (tok, t, ext) for p, tok, t, ext in iter_tokens(data)}

    def has_path(self, path: str) -> bool:
        if path in self.by_path:
            return True
        prefix = path + "."
        return any(k.startswith(prefix) for k in self.by_path)

    def resolve(self, path: str, seen=()):
        if path in seen:
            raise ValueError(f"reference cycle: {' -> '.join(seen + (path,))}")
        tok, t, _ = self.by_path[path]
        return self._deref(tok["$value"], seen + (path,)), t

    def _deref(self, v, seen):
        if isinstance(v, str):
            m = REF_RE.match(v)
            if m:
                return self.resolve(m.group(1), seen)[0]
            return v
        if isinstance(v, dict):
            return {k: self._deref(x, seen) for k, x in v.items()}
        if isinstance(v, list):
            return [self._deref(x, seen) for x in v]
        return v

    def rgba(self, path: str):
        v, _ = self.resolve(path)
        r, g, b = (round(c * 255) for c in v["components"])
        return (r, g, b, v.get("alpha", 1.0))


def load_tokens() -> Tokens:
    return Tokens(load_json(TOKENS))


def color_arg(s: str, toks: Tokens | None):
    if HEX_RE.match(s):
        return parse_hex(s)
    if toks is None:
        toks = load_tokens()
    return toks.rgba(s)


def check_value(t, v, path, rep: Report):
    def dim(x, units):
        return isinstance(x, dict) and isinstance(x.get("value"), (int, float)) and x.get("unit") in units
    if isinstance(v, str) and REF_RE.match(v):
        return
    if t == "color":
        ok = isinstance(v, dict) and v.get("colorSpace") == "srgb" and isinstance(v.get("components"), list) \
            and len(v["components"]) == 3 and all(isinstance(c, (int, float)) and 0 <= c <= 1 for c in v["components"])
        if not ok:
            rep.error(f"{path}: invalid DTCG color")
            return
        if "alpha" in v and not (0 <= v["alpha"] <= 1):
            rep.error(f"{path}: alpha out of range")
        if "hex" in v:
            if not re.match(r"^#[0-9A-Fa-f]{6}$", v["hex"]):
                rep.error(f"{path}: hex must be #RRGGBB")
            else:
                exp = parse_hex(v["hex"])[:3]
                got = tuple(round(c * 255) for c in v["components"])
                if exp != got:
                    rep.error(f"{path}: hex {v['hex']} disagrees with components {got}")
    elif t == "dimension" and not dim(v, ("px", "rem")):
        rep.error(f"{path}: dimension must be {{value, unit: px|rem}}")
    elif t == "duration" and not dim(v, ("ms", "s")):
        rep.error(f"{path}: duration must be {{value, unit: ms|s}}")
    elif t == "number" and not (isinstance(v, (int, float)) and not isinstance(v, bool)):
        rep.error(f"{path}: number expected")
    elif t == "fontFamily" and not (isinstance(v, str) or (isinstance(v, list) and v and all(isinstance(x, str) for x in v))):
        rep.error(f"{path}: fontFamily must be a string or list of strings")
    elif t == "cubicBezier":
        if not (isinstance(v, list) and len(v) == 4 and all(isinstance(x, (int, float)) for x in v) and 0 <= v[0] <= 1 and 0 <= v[2] <= 1):
            rep.error(f"{path}: cubicBezier must be [x1,y1,x2,y2] with x in [0,1]")
    elif t == "typography":
        need = {"fontFamily", "fontSize", "fontWeight", "letterSpacing", "lineHeight"}
        if not isinstance(v, dict) or need - set(v):
            rep.error(f"{path}: typography needs {sorted(need)}")
    elif t == "shadow":
        if not isinstance(v, dict) or {"color", "offsetX", "offsetY", "blur", "spread"} - set(v):
            rep.error(f"{path}: shadow needs color, offsetX, offsetY, blur, spread")


def scalar(v):
    """Numeric magnitude of a number, dimension, or duration value."""
    if isinstance(v, dict) and "value" in v:
        return v["value"]
    return v if isinstance(v, (int, float)) else None


def validate_tokens(rep: Report) -> Tokens | None:
    try:
        data = load_json(TOKENS)
    except Exception as e:  # noqa: BLE001
        rep.error(f"cannot read {TOKENS.name}: {e}")
        return None
    toks = Tokens(data)
    for path, (tok, t, ext) in toks.by_path.items():
        name = path.split(".")[-1]
        if any(c in name for c in "{}.") or name.startswith("$"):
            rep.error(f"{path}: invalid token name")
        if t not in TOKEN_TYPES:
            rep.error(f"{path}: missing or unknown $type {t!r}")
            continue
        check_value(t, tok["$value"], path, rep)
        try:
            val, _ = toks.resolve(path)
        except KeyError as e:
            rep.error(f"{path}: unresolved reference {e}")
            continue
        except ValueError as e:
            rep.error(f"{path}: {e}")
            continue
        ref = REF_RE.match(tok["$value"]) if isinstance(tok["$value"], str) else None
        if ref and toks.by_path[ref.group(1)][1] != t:
            rep.error(f"{path}: references {ref.group(1)} of a different type")
        own = tok.get("$extensions", {}).get(NS, {})
        rng = own.get("range")
        if rng and scalar(val) is not None and not (rng[0] <= scalar(val) <= rng[1]):
            rep.error(f"{path}: value {scalar(val)} outside range {rng}")
        if rng and t == "color" and "alpha" in val and not (rng[0] <= val["alpha"] <= rng[1]):
            rep.error(f"{path}: alpha {val['alpha']} outside range {rng}")
        for target in own.get("onlyOn", []):
            if target not in toks.by_path:
                rep.error(f"{path}: onlyOn target {target} does not exist")
        if t == "color" and ext.get("achromatic") and chroma(toks.rgba(path)) != 0:
            rep.error(f"{path}: neutral role must be achromatic, got {val.get('hex')}")

    def need(fg, bg, minimum):
        try:
            r = contrast_ratio(toks.rgba(fg), toks.rgba(bg))
        except KeyError as e:
            rep.error(f"contrast check needs token {e}")
            return
        if r + 1e-9 < minimum:
            rep.error(f"contrast {fg} on {bg} = {r:.2f}:1 < {minimum}:1")

    surfaces = ["color.surface.canvas", "color.surface.raised", "color.surface.overlay"]
    for bg in surfaces:
        for fg in ("color.text.primary", "color.text.strong", "color.text.secondary"):
            need(fg, bg, 4.5)
        need("color.line.controlBoundary", bg, 3)
        need("color.interaction.focus", bg, 3)
    need("color.text.mutedOnCanvas", "color.surface.canvas", 4.5)
    need("color.brand.onAccent", "color.brand.accent", 4.5)
    face_max = rel_lum(toks.rgba("material.blackMirror.faceMax"))
    if toks.rgba("material.blackMirror.faceMax")[:3] > (16, 16, 16):
        rep.error("material.blackMirror.faceMax must not exceed #101010")
    if rel_lum(toks.rgba("color.interaction.selectedSurface")) > face_max:
        rep.error("color.interaction.selectedSurface is brighter than the Black Mirror face maximum")
    rep.note(f"{len(toks.by_path)} tokens")
    return toks


# --------------------------------------------------------------------------- profiles
def cap_state(caps: dict, name: str) -> str:
    return caps.get(name, {}).get("state", "unknown")


def is_verified(caps: dict, name: str) -> bool:
    return cap_state(caps, name) == "verified"


def is_probeable(caps: dict, name: str) -> bool:
    c = caps.get(name, {})
    return c.get("state") == "unknown" and bool(c.get("probe"))


def live_region_budget(budgets: dict, blur_ok: bool) -> tuple[int, str]:
    """Live backdrop regions allowed. A null budget with verified blur gets the initial budget of one region."""
    b = budgets.get("maxLiveBlurRegions")
    if b is None:
        if blur_ok:
            return load_json(PRESETS)["material"]["defaultLiveRegionsWhenBlurVerified"], "initial"
        return 0, "none"
    return int(b), "profile"


def tier_for(profile: dict, ceiling: int, ok) -> tuple[str, list[str]]:
    """Highest tier at or below ceiling whose prerequisites pass the predicate ok(name)."""
    budgets = profile["budgets"]
    reasons = []
    f1 = ok("solidFills") and ok("nativeText") and (ok("gradients") or ok("bitmaps"))
    f2 = f1 and ok("gradients") and ok("transparency") and ok("animation")
    blur_ok = ok("backdropBlur") and live_region_budget(budgets, True)[0] >= 1
    f3 = f2 and ok("interruptibleMotion") and (blur_ok or ok("dynamicReflections"))
    reach = 3 if f3 else 2 if f2 else 1 if f1 else 0
    if not f1:
        reasons.append("F1 needs solidFills, nativeText, and gradients or bitmaps")
    elif not f2:
        reasons.append("F2 needs gradients, transparency, and animation")
    elif not f3:
        reasons.append("F3 needs interruptibleMotion plus backdropBlur with a live region, or dynamicReflections")
    if ceiling < reach:
        reasons.append(f"ceiling {TIERS[ceiling]} applied")
    return TIERS[min(reach, ceiling)], reasons


def resolve_tier(p: dict, ceiling: int):
    return tier_for(p, ceiling, lambda n: is_verified(p["capabilities"], n))


def profile_checks(p: dict, rep: Report):
    errs = schema("capability-profile.schema.json").errors(p)
    for e in errs:
        rep.error(e)
    if errs:
        return
    caps, budgets = p["capabilities"], p["budgets"]
    if is_verified(caps, "backdropBlur") and budgets.get("maxLiveBlurRegions") == 0:
        rep.warn("backdropBlur verified but maxLiveBlurRegions is 0: live sampling stays off; static polished material remains")
    if (budgets.get("maxLiveBlurRegions") or 0) > 0 and not is_verified(caps, "backdropBlur"):
        rep.warn("live blur budget set but backdropBlur is not verified: the budget authorizes nothing")
    if is_verified(caps, "refraction") and not is_verified(caps, "backdropBlur"):
        rep.warn("refraction verified without backdropBlur: refraction needs a sampled backdrop")
    for name, c in caps.items():
        if c.get("probe") and c["state"] != "unknown":
            rep.warn(f"{name}: probe is only used while the state is unknown")
    tier = resolve_tier(p, TIERS.index(p["maxFidelity"]))[0]
    if tier != p["maxFidelity"]:
        cond = tier_for(p, TIERS.index(p["maxFidelity"]),
                        lambda n: is_verified(caps, n) or is_probeable(caps, n))[0]
        extra = f"; {cond} when runtime probes pass" if cond != tier else ""
        rep.warn(f"maxFidelity {p['maxFidelity']} but verified prerequisites reach {tier}{extra}")
    if p.get("illustrative"):
        rep.note("illustrative profile: never release evidence")


# --------------------------------------------------------------------------- product context
CONFIG_RE = re.compile(r"```json obsidian-config\s*\n(.*?)\n```", re.S)
NEUTRAL_PREFIXES = ("color.surface.", "color.text.", "color.line.", "color.interaction.", "color.overlay.")
ALWAYS_FORBIDDEN = ("material.blackMirror.faceMax", "material.blackMirror.tint", "material.blackMirror.opaqueFallback",
                    "color.interaction.selectedSurface", "color.interaction.focus", "accessibility.")
PLATFORM_FORBIDDEN = ("color.brand.", "color.semantic.", "color.data.", "typography.numeric")
LOCAL_ALLOWED = ("dial.", "component.", "layout.", "density.")
STACK_REASON = re.compile(r"\b(framework|stack|library|server[- ]rendered|single[- ]page|spa|client[- ]side|"
                          r"rails|hotwire|turbo|stimulus|react|vue|angular|svelte|flutter)\b", re.I)


def read_product(path: Path):
    text = path.read_text(encoding="utf-8")
    blocks = CONFIG_RE.findall(text)
    if len(blocks) != 1:
        raise ValueError(f"expected exactly one ```json obsidian-config block, found {len(blocks)}")
    return json.loads(blocks[0])


def product_checks(cfg: dict, base: Path, rep: Report):
    errs = schema("product-context.schema.json").errors(cfg)
    for e in errs:
        rep.error(e)
    if errs:
        return
    established = cfg["brand"].get("establishedTheme", False)
    seen = {}
    for o in cfg.get("overrides", []):
        oid, tgt, layer, val = o["id"], o["target"], o["layer"], o["value"]
        key = (layer, o["scope"], tgt)
        if key in seen:
            rep.error(f"override {oid}: conflicts with {seen[key]} (same layer, scope, target)")
        seen[key] = oid
        if any(tgt == f or (f.endswith(".") and tgt.startswith(f)) for f in ALWAYS_FORBIDDEN):
            rep.error(f"override {oid}: {tgt} is not overridable at any layer")
        if layer == "platform" and tgt.startswith(PLATFORM_FORBIDDEN):
            rep.error(f"override {oid}: platform layer may not change product meaning ({tgt})")
        if layer in ("screen", "component"):
            if not tgt.startswith(LOCAL_ALLOWED):
                rep.error(f"override {oid}: {layer} layer may only change dial., component., layout., density. targets")
            if o["scope"] == "product":
                rep.error(f"override {oid}: {layer} layer cannot use product scope")
        if tgt.startswith("color.surface.") and layer == "product" and not established \
                and not o["reason"].startswith(("accessibility:", "platform:")):
            rep.error(f"override {oid}: surface override needs brand.establishedTheme or an accessibility:/platform: reason")
        if tgt.startswith(NEUTRAL_PREFIXES):
            if not (isinstance(val, str) and HEX_RE.match(val)):
                rep.error(f"override {oid}: neutral color value must be hex")
            elif chroma(parse_hex(val)) != 0 and not o["reason"].startswith(("accessibility:", "platform:")):
                rep.error(f"override {oid}: neutral {tgt} must stay achromatic ({val})")
        if tgt.startswith("dial."):
            if tgt[5:] not in DIALS:
                rep.error(f"override {oid}: unknown dial {tgt[5:]}")
            if not (isinstance(val, int) and 0 <= val <= 10):
                rep.error(f"override {oid}: dial value must be an integer 0-10")
            if tgt[5:] in MATERIAL_DIALS and STACK_REASON.search(o["reason"]):
                rep.error(f"override {oid}: a technology stack is not a reason to lower material ambition")
        if not o["approved"]:
            rep.note(f"override {oid} is a proposal (approved: false) and is not applied")
    for t in cfg["targets"]:
        fc = t.get("fidelityConstraint")
        if fc and STACK_REASON.search(fc["reason"]):
            rep.error(f"target {t['targetId']}: fidelityConstraint cites a technology stack; "
                      "use a measured limitation, accessibility requirement, or explicit product decision")
        if fc and TIERS.index(fc["tier"]) >= TIERS.index(t["desiredFidelity"]):
            rep.warn(f"target {t['targetId']}: fidelityConstraint {fc['tier']} does not lower desiredFidelity")
        if t.get("profile"):
            pp = (base / t["profile"]).resolve()
            if not pp.exists():
                rep.error(f"target {t['targetId']}: profile {t['profile']} not found")
                continue
            sub = Report(f"profile {t['profile']}")
            prof = load_json(pp)
            profile_checks(prof, sub)
            for e in sub.errors:
                rep.error(f"target {t['targetId']}: {e}")
            if not sub.errors:
                if prof["targetId"] != t["targetId"]:
                    rep.warn(f"target {t['targetId']}: profile targetId is {prof['targetId']}")
                if prof["platform"] != t["platform"]:
                    rep.error(f"target {t['targetId']}: profile platform {prof['platform']} != {t['platform']}")
        else:
            rep.note(f"target {t['targetId']}: no capability profile; the design concept still targets "
                     f"{t['desiredFidelity']}; runtime renders the verified or probed tier")
    if cfg["brand"].get("accent") is None:
        rep.note("brand.accent is null: use achromatic actions until a product accent is chosen")
    elif cfg["brand"].get("onAccent"):
        r = contrast_ratio(parse_hex(cfg["brand"]["onAccent"]), parse_hex(cfg["brand"]["accent"]))
        if r < 4.5:
            rep.error(f"brand.onAccent on brand.accent = {r:.2f}:1 < 4.5:1")
    for q in cfg.get("openQuestions", []):
        rep.note(f"open question: {q}")


# --------------------------------------------------------------------------- resolve
PREF_MAP = {"reduced-motion": "reducedMotion", "reduced-transparency": "reducedTransparency",
            "increased-contrast": "increasedContrast", "forced-colors": "forcedColors"}
MATERIAL_DIALS = ("materialPresence", "opticalDepth", "reflectivity")
MIRROR = ("liquid-obsidian", "smoked-mirror", "dynamic-mirror", "polished-mirror", "baked-mirror")


def _dials(presets, product, target_id, tier, ok, pref_keys, layout, out_caps):
    preset_name = (product or {}).get("dials", {}).get("preset", "default")
    dials = dict(presets["presets"][preset_name])
    for d, x in ((product or {}).get("dials", {}).get("values") or {}).items():
        dials[d] = x
    for o in (product or {}).get("overrides", []):
        if o["approved"] and o["target"].startswith("dial.") and o["scope"] in ("product", f"target:{target_id}"):
            dials[o["target"][5:]] = o["value"]
    caps_cfg = presets["caps"]

    def cap(limits: dict, why: str):
        for d, mx in limits.items():
            if dials[d] > mx:
                out_caps.append({"dial": d, "from": dials[d], "to": mx, "reason": why})
                dials[d] = mx

    cap(caps_cfg["tier"][tier], f"tier {tier}")
    for capname, limits in caps_cfg["capabilityMissing"].items():
        if not ok(capname):
            cap(limits, f"{capname} not verified")
    for rule in caps_cfg["capabilityMissingAll"]:
        if not any(ok(n) for n in rule["capabilities"]):
            cap(rule["caps"], f"none of {', '.join(rule['capabilities'])} verified")
    for k in pref_keys:
        cap(caps_cfg["preference"][k], f"preference {k}")
    mode = (product or {}).get("brand", {}).get("colorMode")
    if mode:
        cap(caps_cfg["colorMode"][mode], f"colorMode {mode}")
    if layout in caps_cfg["layoutProfile"]:
        cap(caps_cfg["layoutProfile"][layout], f"layout {layout}")
    return dials, preset_name


def plan_material(tier: str, ok, dials: dict, pref_keys: list[str], budgets: dict, degrade: int = 0):
    """Assign one technique per interactive role and report each material property separately."""
    mcfg = load_json(PRESETS)["material"]
    th = mcfg["thresholds"]
    t = TIERS.index(tier)
    forced = "forcedColors" in pref_keys
    opaque_pref = any(k in pref_keys for k in ("reducedTransparency", "increasedContrast", "forcedColors"))
    reduced_motion = "reducedMotion" in pref_keys
    presence = dials["materialPresence"]
    roles = [r for g in mcfg["presenceRoles"] if presence >= g["min"] for r in g["roles"]]
    steps = mcfg["degradationOrder"][:max(0, min(degrade, 7))]

    gradients = ok("gradients")
    baked_ok = ok("bitmaps") and (budgets.get("maxDecodedBitmapBytes") or 0) > 0
    if t >= 1 and gradients and dials["reflectivity"] + dials["opticalDepth"] > 0:
        static = "polished-mirror"
    elif t >= 1 and baked_ok and dials["reflectivity"] + dials["opticalDepth"] > 0:
        static = "baked-mirror"
    else:
        static = "solid-black"
    blur_ok = ok("transparency") and ok("backdropBlur")
    budget, budget_source = live_region_budget(budgets, blur_ok)
    sampling = t >= 2 and blur_ok and dials["opticalDepth"] >= th["liveSamplingMinOpticalDepth"] and not opaque_pref
    slots = budget if sampling else 0
    dynamic = (t >= 3 and ok("dynamicReflections") and dials["reflectivity"] >= th["dynamicReflectionMinReflectivity"]
               and not reduced_motion and not forced)
    refraction = (t >= 3 and ok("refraction") and dials["opticalDepth"] >= th["refractionMinOpticalDepth"]
                  and not opaque_pref)
    displacement = refraction and not reduced_motion

    if "refraction" in steps:
        refraction = False
    if "dynamicBackdropDisplacement" in steps:
        displacement = False
    if "trackedReflections" in steps:
        dynamic = False
    if "reduceLiveRegions" in steps and slots > 1:
        slots = 1
    if "liveBlurToStaticPolished" in steps:
        slots = 0
    if "staticToBaked" in steps and static == "polished-mirror" and baked_ok:
        static = "baked-mirror"
    if "solidOrNative" in steps:
        static, slots, dynamic, refraction, displacement = "solid-black", 0, False, False, False

    order = [r for r in mcfg["liveSamplingPriority"] if r in roles] + \
            [r for r in roles if r not in mcfg["liveSamplingPriority"]]
    assigned, used = {}, 0
    for role in order:
        if forced:
            assigned[role] = {"technique": "system-colors", "liveSampling": False, "dynamicReflection": False,
                              "refraction": False}
            continue
        live = role in mcfg["liveSamplingPriority"] and used < slots
        if live:
            used += 1
            tech = "liquid-obsidian" if (dynamic or refraction) else "smoked-mirror"
        elif static == "polished-mirror" and dynamic:
            tech = "dynamic-mirror"
        else:
            tech = static
        assigned[role] = {
            "technique": tech,
            "liveSampling": live,
            "dynamicReflection": dynamic and tech in ("liquid-obsidian", "dynamic-mirror"),
            "refraction": live and refraction,
        }
    any_mirror = any(a["technique"] in MIRROR for a in assigned.values())
    return {
        "roles": assigned,
        "techniques": sorted({a["technique"] for a in assigned.values()}),
        "properties": {
            "presence": roles,
            "darkness": "face #000000-#101010 over black (fixed by identity)",
            "staticReflectivity": dials["reflectivity"] if any_mirror else 0,
            "opticalDepth": dials["opticalDepth"] if any_mirror else 0,
            "dynamicReflectivity": any(a["dynamicReflection"] for a in assigned.values()),
            "backdropSampling": {"regions": used, "budget": budget, "budgetSource": budget_source},
            "refraction": any(a["refraction"] for a in assigned.values()),
            "displacement": displacement and any(a["refraction"] for a in assigned.values()),
            "boundary": "required" if ("increasedContrast" in pref_keys or forced or t == 0) else "optional",
        },
        "degradation": steps,
    }


def _motion(tier, pref_keys):
    motion = "none" if tier == "F0" else "native-minimal" if tier == "F1" else "full"
    if "reducedMotion" in pref_keys and motion == "full":
        motion = "reduced"
    return motion


def resolve(profile: dict, product: dict | None, target_id: str | None, prefs: list[str], degrade: int = 0):
    """Resolve desired, effective, conditional, and fallback fidelity plus dials and materials.
    The product's implementation stack is never read."""
    presets = load_json(PRESETS)
    caps = profile["capabilities"]
    out = {"targetId": profile["targetId"], "notes": []}
    target = None
    if product:
        targets = product["targets"]
        tid = target_id or profile["targetId"]
        target = next((t for t in targets if t["targetId"] == tid), None)
        if target is None and len(targets) == 1:
            target = targets[0]
        if target is None:
            raise ValueError(f"no target {tid!r} in product context")
    desired = (target or {}).get("desiredFidelity", "F3")
    ceiling = min(TIERS.index(desired), TIERS.index(profile["maxFidelity"]))
    fc = (target or {}).get("fidelityConstraint")
    if fc:
        ceiling = min(ceiling, TIERS.index(fc["tier"]))
        out["notes"].append(f"product constraint {fc['tier']}: {fc['reason']}")
    if "always-on" in prefs or "low-power" in prefs:
        ceiling = 0
        out["notes"].append("always-on/low-power scene: minimal F0 view")
    verified = lambda n: is_verified(caps, n)  # noqa: E731
    with_probes = lambda n: is_verified(caps, n) or is_probeable(caps, n)  # noqa: E731
    effective, reasons = tier_for(profile, ceiling, verified)
    conditional, _ = tier_for(profile, ceiling, with_probes)
    f1_ok = TIERS.index(effective) >= 1
    fallback = "F1" if f1_ok else "F0"
    out["fidelity"] = {"desired": desired, "effective": effective, "conditional": conditional, "fallback": fallback}
    out["tierReasons"] = reasons
    if profile.get("illustrative"):
        out["notes"].append("illustrative profile: not release evidence")

    pref_keys = [PREF_MAP[p] for p in prefs if p in PREF_MAP]
    layout = (target or {}).get("layoutProfile") or profile.get("layoutProfile")
    if "always-on" in prefs:
        layout = "always-on"

    # Design concept: the intended experience at the desired tier, before runtime limits.
    concept_caps: list = []
    concept_dials, preset_name = _dials(presets, product, profile["targetId"], desired, lambda n: True, [],
                                        layout if layout in ("always-on",) else None, concept_caps)
    out["preset"] = preset_name
    out["design"] = {"tier": desired, "dials": concept_dials,
                     "material": plan_material(desired, lambda n: True, concept_dials, [], {})}

    runtime_caps: list = []
    dials, _ = _dials(presets, product, profile["targetId"], effective, verified, pref_keys, layout, runtime_caps)
    out["runtime"] = {"tier": effective, "dials": dials, "caps": runtime_caps, "motion": _motion(effective, pref_keys),
                      "material": plan_material(effective, verified, dials, pref_keys, profile["budgets"], degrade)}
    probes = sorted(n for n in caps if is_probeable(caps, n))
    if probes:
        cond_caps: list = []
        cdials, _ = _dials(presets, product, profile["targetId"], conditional, with_probes, pref_keys, layout, cond_caps)
        out["ifProbesPass"] = {"probes": probes, "tier": conditional, "dials": cdials, "caps": cond_caps,
                               "motion": _motion(conditional, pref_keys),
                               "material": plan_material(conditional, with_probes, cdials, pref_keys,
                                                         profile["budgets"], degrade)}
    else:
        out["ifProbesPass"] = None
    return out


def check_invariants(r: dict, profile: dict, prefs: list[str], degrade: int = 0) -> list[str]:
    """Contradictions the resolver must never produce."""
    bad = []
    caps = profile["capabilities"]
    pref_keys = [PREF_MAP[p] for p in prefs if p in PREF_MAP]
    th = load_json(PRESETS)["material"]["thresholds"]
    blocks = [("runtime", r["runtime"], lambda n: is_verified(caps, n))]
    if r.get("ifProbesPass"):
        blocks.append(("ifProbesPass", r["ifProbesPass"],
                       lambda n: is_verified(caps, n) or is_probeable(caps, n)))
    order = TIERS.index
    if not (order(r["fidelity"]["effective"]) <= order(r["fidelity"]["conditional"]) <= order(r["fidelity"]["desired"])):
        bad.append("fidelity order must be effective <= conditional <= desired")
    if order(r["fidelity"]["fallback"]) > order(r["fidelity"]["effective"]):
        bad.append("fallback above effective")
    for name, b, ok in blocks:
        m, d, t = b["material"], b["dials"], order(b["tier"])
        props = m["properties"]
        for role, a in m["roles"].items():
            tech = a["technique"]
            if a["liveSampling"]:
                if t < 2 or not (ok("backdropBlur") and ok("transparency")):
                    bad.append(f"{name}.{role}: live sampling without verified blur at F2+")
                if any(k in pref_keys for k in ("reducedTransparency", "increasedContrast", "forcedColors")):
                    bad.append(f"{name}.{role}: live sampling despite an opacity preference")
                if d["opticalDepth"] < th["liveSamplingMinOpticalDepth"]:
                    bad.append(f"{name}.{role}: live sampling below the optical depth threshold")
            if a["dynamicReflection"]:
                if not ok("dynamicReflections") or t < 3 or "reducedMotion" in pref_keys:
                    bad.append(f"{name}.{role}: dynamic reflection without verified dynamicReflections at F3")
                if d["reflectivity"] < th["dynamicReflectionMinReflectivity"]:
                    bad.append(f"{name}.{role}: dynamic reflection below the reflectivity threshold")
            if a["refraction"] and not (a["liveSampling"] and ok("refraction")):
                bad.append(f"{name}.{role}: refraction without live sampling and verified refraction")
            if tech in MIRROR and t == 0:
                bad.append(f"{name}.{role}: mirror technique at F0")
            if tech == "solid-black" and t >= 1 and degrade < 7 and "forcedColors" not in pref_keys \
                    and (ok("gradients") or (ok("bitmaps") and (profile["budgets"].get("maxDecodedBitmapBytes") or 0) > 0)) \
                    and d["reflectivity"] + d["opticalDepth"] > 0:
                bad.append(f"{name}.{role}: flat solid black although static Black Mirror is available")
        if props["backdropSampling"]["regions"] > props["backdropSampling"]["budget"]:
            bad.append(f"{name}: live regions exceed budget")
        if any(a["technique"] in MIRROR for a in m["roles"].values()) and props["staticReflectivity"] == 0 \
                and props["opticalDepth"] == 0:
            bad.append(f"{name}: mirror technique with no static reflectivity or depth")
        if "forcedColors" in pref_keys and any(a["technique"] != "system-colors" for a in m["roles"].values()):
            bad.append(f"{name}: forced colors must use system colors")
    return bad


# --------------------------------------------------------------------------- scenarios
SCENARIOS = SKILL / "evals" / "regression" / "scenarios.json"


def product_from_shorthand(s: dict, profile: dict) -> dict:
    cfg = read_product(SKILL / "assets" / "OBSIDIAN.template.md")
    cfg["product"]["name"] = s.get("name", "Synthetic product")
    t = cfg["targets"][0]
    t.update(targetId=profile["targetId"], platform=profile["platform"], appType=profile["appType"],
             layoutProfile=s.get("layoutProfile", profile["layoutProfile"]),
             desiredFidelity=s.get("desiredFidelity", "F3"), stack=s.get("stack"))
    if "fidelityConstraint" in s:
        t["fidelityConstraint"] = s["fidelityConstraint"]
    cfg["brand"]["colorMode"] = s.get("colorMode", "functional")
    cfg["dials"] = {"preset": s.get("preset", "default"), "values": s.get("dials", {})}
    return cfg


def get_path(obj, path: str):
    for part in path.split("."):
        if isinstance(obj, dict):
            obj = obj[part]
        elif isinstance(obj, list):
            obj = obj[int(part)]
        else:
            raise KeyError(path)
    return obj


OPS = {
    "eq": lambda a, b: a == b, "ne": lambda a, b: a != b,
    "gte": lambda a, b: a >= b, "lte": lambda a, b: a <= b,
    "in": lambda a, b: a in b, "notIn": lambda a, b: a not in b,
    "contains": lambda a, b: b in a, "notContains": lambda a, b: b not in a,
    "noneEq": lambda a, b: all(v != b for v in a),
    "allIn": lambda a, b: all(v in b for v in a),
}


def run_scenarios(path: Path, rep: Report):
    data = load_json(path)
    results = {}
    for s in data["scenarios"]:
        sid = s["id"]
        profile = load_json(SKILL / s["profile"])
        product = product_from_shorthand(s["product"], profile) if "product" in s else None
        if product:
            sub = Report(sid)
            product_checks(product, SKILL, sub)
            for e in sub.errors:
                rep.error(f"{sid}: invalid product shorthand: {e}")
        prefs, degrade = s.get("prefs", []), s.get("degrade", 0)
        r = resolve(profile, product, None, prefs, degrade)
        results[sid] = r
        for v in check_invariants(r, profile, prefs, degrade):
            rep.error(f"{sid}: invariant: {v}")
        for a in s.get("assert", []):
            try:
                actual = get_path(r, a["path"])
            except (KeyError, IndexError, ValueError, TypeError):
                rep.error(f"{sid}: {a['path']} not found")
                continue
            if not OPS[a["op"]](actual, a["value"]):
                rep.error(f"{sid}: expected {a['path']} {a['op']} {a['value']!r}, got {actual!r}")
        if "sameAs" in s:
            other = results.get(s["sameAs"])
            strip = lambda x: {k: v for k, v in x.items() if k != "notes"}  # noqa: E731
            if other is None:
                rep.error(f"{sid}: sameAs {s['sameAs']} must come earlier")
            elif strip(other) != strip(r):
                rep.error(f"{sid}: result differs from {s['sameAs']}")
    rep.note(f"{len(data['scenarios'])} scenarios")
    return results


# --------------------------------------------------------------------------- budgets
def check_budget(profile: dict, usage: dict, rep: Report):
    b = profile["budgets"]
    for k, used in usage.items():
        key = "max" + k[0].upper() + k[1:] if not k.startswith("max") else k
        if key not in b:
            rep.warn(f"{k}: no budget field {key} in profile schema")
            continue
        lim = b[key]
        if lim is None:
            if used:
                rep.error(f"{k}: used {used} but {key} is not established (null)")
            continue
        if not isinstance(used, (int, float)):
            rep.error(f"{k}: usage must be numeric")
        elif used > lim:
            rep.error(f"{k}: {used} exceeds {key} {lim}")
        else:
            rep.note(f"{k}: {used} / {lim}")


# --------------------------------------------------------------------------- lint
FUTURISTIC = re.compile(r"\b(orbitron|audiowide|exo 2|exo|rajdhani|michroma|oxanium|share tech|press start|syncopate|tektur|bungee)\b", re.I)
COLOR_TOKEN = re.compile(r"#[0-9a-fA-F]{3,8}\b|rgba?\([^)]*\)|hsla?\([^)]*\)")


def parse_css_color(s: str):
    s = s.strip()
    if s.startswith("#"):
        return parse_hex(s) if HEX_RE.match(s) else None
    m = re.match(r"rgba?\(([^)]*)\)", s)
    if m:
        parts = [x for x in re.split(r"[\s,/]+", m.group(1).strip()) if x]
        try:
            vals = [float(x[:-1]) * 2.55 if x.endswith("%") else float(x) for x in parts[:3]]
            a = 1.0
            if len(parts) > 3:
                a = float(parts[3][:-1]) / 100 if parts[3].endswith("%") else float(parts[3])
            return (*vals, a)
        except ValueError:
            return None
    m = re.match(r"hsla?\(([^)]*)\)", s)
    if m:
        parts = [x for x in re.split(r"[\s,/]+", m.group(1).strip()) if x]
        try:
            h = float(parts[0].replace("deg", "")) / 360
            sat = float(parts[1].rstrip("%")) / 100
            li = float(parts[2].rstrip("%")) / 100
        except (ValueError, IndexError):
            return None
        import colorsys
        r, g, b = colorsys.hls_to_rgb(h, li, sat)
        a = float(parts[3].rstrip("%")) / (100 if parts[3].endswith("%") else 1) if len(parts) > 3 else 1.0
        return (r * 255, g * 255, b * 255, a)
    return None


class _HTML(html.parser.HTMLParser):
    CONTAINER = re.compile(r"\b(card|panel|tile|box)\b", re.I)

    def __init__(self):
        super().__init__()
        self.css, self.inline, self.stack, self.nested, self.cards, self.in_style = [], [], [], 0, 0, False

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        if tag == "style":
            self.in_style = True
        if a.get("style"):
            self.inline.append(f"[inline]{{{a['style']}}}")
        is_box = bool(self.CONTAINER.search(a.get("class") or ""))
        if is_box:
            self.cards += 1
            if any(self.stack):
                self.nested += 1
        if tag not in ("br", "img", "input", "meta", "link", "hr", "source", "path", "circle", "rect", "line", "use", "stop"):
            self.stack.append(is_box)

    def handle_endtag(self, tag):
        if tag == "style":
            self.in_style = False
        if self.stack and tag not in ("br", "img", "input", "meta", "link", "hr"):
            self.stack.pop()

    def handle_data(self, data):
        if self.in_style:
            self.css.append(data)


def css_rules(css: str):
    css = re.sub(r"/\*.*?\*/", "", css, flags=re.S)
    for m in re.finditer(r"([^{}]+)\{([^{}]*)\}", css):
        decls = {}
        for d in m.group(2).split(";"):
            if ":" in d:
                k, v = d.split(":", 1)
                decls.setdefault(k.strip().lower(), []).append(v.strip())
        yield m.group(1).strip(), decls, css[:m.start()].count("\n") + 1


def lint_file(path: Path, rep: Report):
    text = path.read_text(encoding="utf-8")
    css_parts = []
    if path.suffix.lower() != ".css":  # any markup or template file
        h = _HTML()
        h.feed(text)
        css_parts = h.css + h.inline
        if h.nested:
            rep.warn(f"{path.name}: nested-containers: {h.nested} card/panel inside card/panel (heuristic)")
        if h.cards > 8:
            rep.warn(f"{path.name}: card-soup: {h.cards} card/panel/tile containers (heuristic)")
    else:
        css_parts = [text]
    css = "\n".join(css_parts)
    vars_ = {}
    for _, decls, _ in css_rules(css):
        for k, vs in decls.items():
            if k.startswith("--"):
                vars_[k] = vs[-1]

    def expand(v, depth=0):
        if depth > 5:
            return v
        return re.sub(r"var\((--[\w-]+)(?:,([^)]*))?\)",
                      lambda m: expand(vars_.get(m.group(1), m.group(2) or ""), depth + 1), v)

    upper = 0
    for sel, decls, line in css_rules(css):
        where = f"{path.name}:{line} {sel[:40]}"
        get = lambda k: [expand(x) for x in decls.get(k, [])]  # noqa: E731
        bgs = get("background") + get("background-color")
        has_backdrop = bool(get("backdrop-filter") or get("-webkit-backdrop-filter"))
        for bg in bgs:
            for c in COLOR_TOKEN.findall(bg):
                rgb = parse_css_color(c)
                if not rgb:
                    continue
                if max(rgb[:3]) < 56 and chroma(rgb) > 6 and rgb[3] > 0.5:
                    rep.error(f"{where}: tinted-dark-surface: {c} is a chromatic dark neutral; use achromatic surfaces")
                if has_backdrop and rgb[3] < 1 and min(rgb[:3]) >= 40:
                    rep.error(f"{where}: grey-glass: {c} over backdrop-filter reads grey or milky; tint toward black")
            if "gradient(" in bg:
                stops = [parse_css_color(c) for c in COLOR_TOKEN.findall(bg)]
                hues = [s for s in stops if s and chroma(s) > 24 and s[3] > 0.05]
                if len(hues) >= 2:
                    rep.error(f"{where}: arbitrary-gradient: decorative chromatic gradient")
        if has_backdrop:
            for b in get("border") + get("border-color") + get("outline"):
                for c in COLOR_TOKEN.findall(b):
                    rgb = parse_css_color(c)
                    if rgb and min(rgb[:3]) > 180 and rgb[3] > 0.18:
                        rep.warn(f"{where}: light-perimeter: bright full border on glass; use a local specular edge (partial check)")
        for k in ("box-shadow", "text-shadow", "filter"):
            for v in get(k):
                for c in COLOR_TOKEN.findall(v):
                    rgb = parse_css_color(c)
                    if rgb and chroma(rgb) > 40 and rgb[3] > 0.15:
                        rep.error(f"{where}: rgb-lighting: colored glow {c} in {k}")
        for tt in get("text-transform"):
            if "uppercase" in tt:
                upper += 1
        for ff in get("font-family") + get("font"):
            if FUTURISTIC.search(ff):
                rep.error(f"{where}: futuristic-type: {ff}")
        for tr in get("transition") + get("transition-property"):
            if re.search(r"(^|[\s,])all\b", tr):
                rep.warn(f"{where}: indiscriminate-animation: transition: all (partial check)")
        for an in get("animation") + get("animation-iteration-count"):
            if "infinite" in an and not re.search(r"spin|progress|loading|busy", sel + an, re.I):
                rep.warn(f"{where}: indiscriminate-animation: infinite animation outside a progress indicator")
    if upper > 3:
        rep.warn(f"{path.name}: excessive-uppercase: {upper} rules use text-transform: uppercase")


# --------------------------------------------------------------------------- docs
LINK_RE = re.compile(r"(?<!!)\[[^\]]*\]\(([^)\s]+)\)")
COMPONENT_HEADINGS = ["Purpose", "Use", "Avoid", "Anatomy", "Layout", "Tokens", "Typography", "Material", "Interaction",
                      "Inputs", "States", "Motion", "Accessibility", "Localization", "Performance", "Fidelity",
                      "Platforms", "Acceptance"]
OPERATION_HEADINGS = ["When", "Inputs", "Load", "Steps", "Constraints", "Outputs", "Verify"]
TOKEN_REF_RE = re.compile(r"`((?:color|spacing|radius|typography|motion|material|icon|accessibility|performance)\.[A-Za-z0-9_.]+)`")


def strip_code(md: str) -> str:
    return re.sub(r"```.*?```", "", md, flags=re.S)


def slug(h: str) -> str:
    h = re.sub(r"[`*_]|\[([^\]]*)\]\([^)]*\)", lambda m: m.group(1) or "", h.strip().lower())
    h = re.sub(r"[^\w\- ]", "", h, flags=re.U)
    return h.replace(" ", "-")


def anchors(md: str) -> set[str]:
    out, counts = set(), {}
    for line in strip_code(md).splitlines():
        m = re.match(r"^#{1,6}\s+(.*?)\s*#*\s*$", line)
        if m:
            s = slug(m.group(1))
            n = counts.get(s, 0)
            out.add(s if n == 0 else f"{s}-{n}")
            counts[s] = n + 1
    return out


def headings(md: str, level=2):
    return [m.group(1).strip() for m in re.finditer(rf"^{'#' * level}\s+(.+)$", strip_code(md), re.M)]


# Obsidian is technology-agnostic: skill guidance must not prescribe or embed an application framework.
# The source register (provenance) and the changelog (history) are exempt.
FRAMEWORK_RE = re.compile(r"\b(rails|hotwire|turbo(?:[ -](?:drive|frames?|streams?))?|stimulus|"
                          r"react(?:[ -]native)?|next\.js|nuxt|angular(?![ -](?:or|gradient|velocity))|svelte(?:kit)?|vue(?:\.js)?|htmx|"
                          r"tailwind|gsap|reanimated)\b", re.I)
FRAMEWORK_EXEMPT = {"SOURCE_REGISTER.md", "CHANGELOG.md"}


def framework_mentions(text: str) -> list[str]:
    return sorted({m.group(0) for m in FRAMEWORK_RE.finditer(text)})


def check_docs(rep: Report, root: Path):
    skip = {"generated", "node_modules", ".git"}
    files = sorted(p for p in root.rglob("*.md") if not skip & set(p.parts))
    cache = {}
    guarded = [p for p in sorted(SKILL.rglob("*")) if p.suffix in (".md", ".json", ".html", ".js")
               and not skip & set(p.parts) and p.name not in FRAMEWORK_EXEMPT and p.is_file()]
    for f in guarded:
        found = framework_mentions(f.read_text(encoding="utf-8"))
        if found:
            rep.error(f"{f.relative_to(SKILL)}: framework-specific guidance ({', '.join(found)}); "
                      "describe criteria and non-exclusive platform techniques instead")
    for f in files:
        md = f.read_text(encoding="utf-8")
        for link in LINK_RE.findall(strip_code(md)):
            if re.match(r"^[a-z]+:", link):
                continue
            target, _, frag = link.partition("#")
            tp = f if not target else (f.parent / target).resolve()
            name = f.relative_to(root)
            if not tp.exists():
                rep.error(f"{name}: broken link {link}")
                continue
            if frag and tp.suffix == ".md":
                if tp not in cache:
                    cache[tp] = anchors(tp.read_text(encoding="utf-8"))
                if frag not in cache[tp]:
                    rep.error(f"{name}: missing anchor #{frag} in {tp.name}")
    skill_md = SKILL / "SKILL.md"
    if skill_md.exists():
        text = skill_md.read_text(encoding="utf-8")
        m = re.match(r"^---\n(.*?)\n---\n(.*)$", text, re.S)
        if not m:
            rep.error("SKILL.md: missing YAML frontmatter")
        else:
            fm = dict(re.findall(r"^(\w+):\s*(.*)$", m.group(1), re.M))
            name, desc = fm.get("name", "").strip(), fm.get("description", "").strip().strip('"')
            if name != SKILL.name or not re.match(r"^[a-z0-9]+(-[a-z0-9]+)*$", name) or len(name) > 64:
                rep.error(f"SKILL.md: name {name!r} must match folder {SKILL.name!r}, kebab-case, <=64 chars")
            if not desc or len(desc) > 1024:
                rep.error(f"SKILL.md: description length {len(desc)} must be 1-1024")
            lines = m.group(2).count("\n") + 1
            words = len(m.group(2).split())
            (rep.error if lines >= 500 else rep.note)(f"SKILL.md body: {lines} lines, ~{int(words * 1.35)} tokens (estimate)")
    toks = load_tokens()
    for f in sorted((SKILL / "components").glob("*.md")):
        md = f.read_text(encoding="utf-8")
        hs = headings(md)
        missing = [h for h in COMPONENT_HEADINGS if h not in hs]
        if missing:
            rep.error(f"components/{f.name}: missing sections {missing}")
        elif [h for h in hs if h in COMPONENT_HEADINGS] != COMPONENT_HEADINGS:
            rep.error(f"components/{f.name}: sections out of order")
        fid = re.search(r"^## Fidelity\n(.*?)(?=^## )", md, re.S | re.M)
        rows = re.findall(r"^\|\s*\**(F[0-3])", fid.group(1), re.M) if fid else []
        if sorted(set(rows)) != TIERS:
            rep.error(f"components/{f.name}: Fidelity table needs F0-F3 rows, found {sorted(set(rows))}")
    for f in sorted((SKILL / "operations").glob("*.md")):
        missing = [h for h in OPERATION_HEADINGS if h not in headings(f.read_text(encoding="utf-8"))]
        if missing:
            rep.error(f"operations/{f.name}: missing sections {missing}")
    for f in files:
        if f.name == "CHANGELOG.md" or "docs" in f.relative_to(root).parts:
            continue  # history may name removed tokens
        for ref in TOKEN_REF_RE.findall(f.read_text(encoding="utf-8")):
            ref = ref.rstrip(".")
            if ref.endswith(".*"):
                ref = ref[:-2]
            if not toks.has_path(ref):
                rep.error(f"{f.relative_to(root)}: unknown token path {ref}")
    rep.note(f"{len(files)} Markdown files checked")


# --------------------------------------------------------------------------- build-tokens
def camel(parts):
    out = parts[0]
    for p in parts[1:]:
        out += p[:1].upper() + p[1:]
    return out


def css_value(t, v):
    if t == "color":
        r, g, b = (round(c * 255) for c in v["components"])
        a = v.get("alpha", 1)
        return to_hex(r, g, b).lower() if a == 1 else f"rgb({r} {g} {b} / {a})"
    if t in ("dimension", "duration"):
        return f"{v['value']}{v['unit']}"
    if t == "cubicBezier":
        return "cubic-bezier(%s)" % ", ".join(str(x) for x in v)
    if t == "fontFamily":
        fams = v if isinstance(v, list) else [v]
        generic = {"sans-serif", "serif", "monospace", "system-ui", "ui-monospace", "system"}
        return ", ".join(f if f in generic else f'"{f}"' for f in fams)
    if t == "shadow":
        return f"{css_value('dimension', v['offsetX'])} {css_value('dimension', v['offsetY'])} " \
               f"{css_value('dimension', v['blur'])} {css_value('dimension', v['spread'])} {css_value('color', v['color'])}"
    return str(v)


def flat_tokens(toks: Tokens):
    out = []
    for path in toks.by_path:
        v, t = toks.resolve(path)
        out.append((path.split("."), t, v))
    return out


def gen_css(flat):
    lines = ["/* Generated by scripts/obsidian.py build-tokens. Do not edit. */", ":root {"]
    for parts, t, v in flat:
        name = "--obsidian-" + "-".join(re.sub(r"([A-Z])", r"-\1", p).lower() for p in parts)
        if t == "typography":
            lines.append(f"  {name}-font-family: {css_value('fontFamily', v['fontFamily'])};")
            lines.append(f"  {name}-font-size: {css_value('dimension', v['fontSize'])};")
            lines.append(f"  {name}-font-weight: {v['fontWeight']};")
            lines.append(f"  {name}-letter-spacing: {css_value('dimension', v['letterSpacing'])};")
            lines.append(f"  {name}-line-height: {v['lineHeight']};")
        else:
            lines.append(f"  {name}: {css_value(t, v)};")
    lines.append("}")
    return "\n".join(lines) + "\n"


def nest(flat, conv):
    root = {}
    for parts, t, v in flat:
        node = root
        for p in parts[:-1]:
            node = node.setdefault(p, {})
        node[parts[-1]] = conv(t, v)
    return root


def js_plain(t, v):
    if t == "typography":
        return {"fontFamily": css_value("fontFamily", v["fontFamily"]), "fontSize": v["fontSize"]["value"],
                "fontWeight": v["fontWeight"], "letterSpacing": v["letterSpacing"]["value"], "lineHeight": v["lineHeight"]}
    if t in ("dimension", "duration"):
        return v["value"]
    if t in ("color", "fontFamily", "shadow"):
        return css_value(t, v)
    return v


def ts_type(o, ind=1):
    pad = "  " * ind
    if isinstance(o, dict):
        inner = "".join(f"{pad}readonly {k}: {ts_type(x, ind + 1)};\n" for k, x in o.items())
        return "{\n" + inner + "  " * (ind - 1) + "}"
    if isinstance(o, list):
        return "readonly [" + ", ".join(ts_type(x, ind) for x in o) + "]"
    if isinstance(o, str):
        return "string"
    if isinstance(o, bool):
        return "boolean"
    return "number"


def gen_js(flat):
    data = nest(flat, js_plain)
    js = "// Generated by scripts/obsidian.py build-tokens. Do not edit.\n" \
         "// Units: dimensions in CSS px, durations in ms.\n" \
         f"export const tokens = Object.freeze({json.dumps(data, indent=2)});\nexport default tokens;\n"
    dts = "// Generated by scripts/obsidian.py build-tokens. Do not edit.\n" \
          f"export declare const tokens: {ts_type(data)};\nexport default tokens;\n"
    return js, dts


def native_rows(flat):
    """Rows shared by native generators: (camelName, type, value). Composite types are expanded."""
    rows = []
    for parts, t, v in flat:
        n = camel(parts)
        if t == "typography":
            rows += [(n + "FontSize", "dimension", v["fontSize"]), (n + "FontWeight", "number", v["fontWeight"]),
                     (n + "LineHeight", "number", v["lineHeight"]), (n + "LetterSpacing", "dimension", v["letterSpacing"])]
        elif t == "shadow":
            rows += [(n + "Color", "color", v["color"]), (n + "OffsetY", "dimension", v["offsetY"]),
                     (n + "Blur", "dimension", v["blur"])]
        else:
            rows.append((n, t, v))
    return rows


def rgba255(v):
    return tuple(round(c * 255) for c in v["components"]) + (v.get("alpha", 1),)


def gen_swift(flat):
    out = ["// Generated by scripts/obsidian.py build-tokens. Do not edit.",
           "// Dimensions in points (1 CSS px = 1 pt), durations in seconds. Not compiled in this repository.",
           "import SwiftUI", "", "public enum ObsidianTokens {"]
    for n, t, v in native_rows(flat):
        if t == "color":
            r, g, b, a = rgba255(v)
            out.append(f"    public static let {n} = Color(.sRGB, red: {r / 255:.4f}, green: {g / 255:.4f}, blue: {b / 255:.4f}, opacity: {a})")
        elif t == "dimension":
            out.append(f"    public static let {n}: CGFloat = {float(v['value'])}")
        elif t == "duration":
            sec = v["value"] / 1000 if v["unit"] == "ms" else v["value"]
            out.append(f"    public static let {n}: Double = {sec}")
        elif t == "cubicBezier":
            out.append(f"    public static let {n} = Animation.timingCurve({', '.join(str(float(x)) for x in v)}, duration: 0.28)")
        elif t == "number":
            out.append(f"    public static let {n}: Double = {float(v)}")
        elif t == "fontFamily":
            fams = v if isinstance(v, list) else [v]
            out.append(f"    public static let {n}: [String] = [{', '.join(json.dumps(f) for f in fams)}]")
    out.append("}")
    return "\n".join(out) + "\n"


def gen_kotlin(flat):
    out = ["// Generated by scripts/obsidian.py build-tokens. Do not edit.",
           "// Dimensions in dp (1 CSS px = 1 dp), durations in ms. Not compiled in this repository.",
           "package design.obsidian.tokens", "", "import androidx.compose.animation.core.CubicBezierEasing",
           "import androidx.compose.ui.graphics.Color", "import androidx.compose.ui.unit.dp", "",
           "object ObsidianTokens {"]
    for n, t, v in native_rows(flat):
        if t == "color":
            r, g, b, a = rgba255(v)
            out.append(f"    val {n} = Color(0x{round(a * 255):02X}{r:02X}{g:02X}{b:02X})")
        elif t == "dimension":
            out.append(f"    val {n} = {v['value']}.dp")
        elif t == "duration":
            ms = v["value"] if v["unit"] == "ms" else v["value"] * 1000
            out.append(f"    const val {n}: Int = {int(ms)}")
        elif t == "cubicBezier":
            out.append(f"    val {n} = CubicBezierEasing({', '.join(f'{float(x)}f' for x in v)})")
        elif t == "number":
            out.append(f"    const val {n}: Float = {float(v)}f")
        elif t == "fontFamily":
            fams = v if isinstance(v, list) else [v]
            out.append(f"    val {n}: List<String> = listOf({', '.join(json.dumps(f) for f in fams)})")
    out.append("}")
    return "\n".join(out) + "\n"


def opaque_rows(flat):
    """Rows for displays without alpha: opaque colors as 0xRRGGBB, numbers; translucent colors skipped."""
    rows, skipped = [], []
    for n, t, v in native_rows(flat):
        if t == "color":
            r, g, b, a = rgba255(v)
            if a < 1:
                skipped.append(n)
                continue
            rows.append((n, "color", f"0x{r:02X}{g:02X}{b:02X}"))
        elif t in ("dimension", "duration"):
            rows.append((n, t, v["value"]))
        elif t == "number":
            rows.append((n, t, v))
    return rows, skipped


def upper_snake(n):
    return re.sub(r"([a-z0-9])([A-Z])", r"\1_\2", n).upper()


def gen_zepp(flat):
    rows, skipped = opaque_rows(flat)
    body = ",\n".join(f"  {n}: {v}" for n, _, v in rows)
    return ("// Generated by scripts/obsidian.py build-tokens. Do not edit.\n"
            "// Zepp OS: colors are 0xRRGGBB, dimensions are design px at the reference width; scale with px().\n"
            f"// Translucent tokens omitted (no per-widget alpha assumed): {', '.join(skipped)}\n"
            f"export const OBSIDIAN = {{\n{body}\n}};\n")


def gen_monkeyc(flat):
    rows, skipped = opaque_rows(flat)
    lines = ["// Generated by scripts/obsidian.py build-tokens. Do not edit. Not compiled in this repository.",
             f"// Translucent tokens omitted: {', '.join(skipped)}", "module ObsidianTokens {"]
    for n, t, v in rows:
        lit = v if isinstance(v, str) else (f"{v}f" if isinstance(v, float) else str(v))
        lines.append(f"    const {upper_snake(n)} = {lit};")
    lines.append("}")
    return "\n".join(lines) + "\n"


def gen_c(flat):
    rows, skipped = opaque_rows(flat)
    lines = ["/* Generated by scripts/obsidian.py build-tokens. Do not edit. Not compiled in this repository. */",
             f"/* Translucent tokens omitted: {', '.join(skipped)} */",
             "#ifndef OBSIDIAN_TOKENS_H", "#define OBSIDIAN_TOKENS_H", "",
             "/* Colors are 0xRRGGBB; use lv_color_hex(OBSIDIAN_COLOR_...) with LVGL. */"]
    for n, t, v in rows:
        lit = v if isinstance(v, str) else (f"{v}f" if isinstance(v, float) else str(v))
        lines.append(f"#define OBSIDIAN_{upper_snake(n)} {lit}")
    lines += ["", "#endif /* OBSIDIAN_TOKENS_H */"]
    return "\n".join(lines) + "\n"


def yaml_scalar(v):
    if isinstance(v, (int, float)) and not isinstance(v, bool):
        return str(v)
    s = str(v)
    return json.dumps(s) if re.search(r"[:#{}\[\],&*?|<>=!%@`'\"]|^\s|\s$", s) or s == "" else s


def gen_design_md_frontmatter(toks: Tokens):
    """YAML frontmatter for DESIGN.md (Google DESIGN.md alpha shape)."""
    R = lambda p: toks.resolve(p)[0]  # noqa: E731
    hexof = lambda p: css_value("color", R(p))  # noqa: E731
    lines = ["version: alpha", "name: Obsidian",
             "description: Void Black canvas, precision editorial typography, color as information, Black Mirror controls.",
             "colors:"]
    color_map = [("primary", "color.text.primary"), ("on-primary", "color.surface.canvas"),
                 ("canvas", "color.surface.canvas"), ("recessed", "color.surface.recessed"),
                 ("raised", "color.surface.raised"), ("overlay", "color.surface.overlay"),
                 ("text-strong", "color.text.strong"), ("text-secondary", "color.text.secondary"),
                 ("divider", "color.line.divider"), ("control-boundary", "color.line.controlBoundary"),
                 ("focus", "color.interaction.focus"), ("selected-face", "color.interaction.selectedSurface"),
                 ("accent", "color.brand.accent"), ("on-accent", "color.brand.onAccent")]
    kebab = lambda k: re.sub(r"([a-z0-9])([A-Z])", r"-", k).lower()  # noqa: E731
    color_map += [(f"semantic-{kebab(k)}", f"color.semantic.{k}") for k in toks.data["color"]["semantic"] if not k.startswith("$")]
    color_map += [(f"data-{kebab(k)}", f"color.data.{k}") for k in toks.data["color"]["data"] if not k.startswith("$")]
    lines += [f"  {k}: {yaml_scalar(hexof(p))}" for k, p in color_map]
    lines.append("typography:")
    for role, node in toks.data["typography"]["role"].items():
        if role.startswith("$"):
            continue
        v = R(f"typography.role.{role}")
        fam = v["fontFamily"][0] if isinstance(v["fontFamily"], list) else v["fontFamily"]
        lines += [f"  {role}:", f"    fontFamily: {yaml_scalar(fam)}",
                  f"    fontSize: {v['fontSize']['value']}{v['fontSize']['unit']}",
                  f"    fontWeight: {v['fontWeight']}", f"    lineHeight: {v['lineHeight']}",
                  f"    letterSpacing: {v['letterSpacing']['value']}{v['letterSpacing']['unit']}"]
    for group, key in (("rounded", "radius"), ("spacing", "spacing")):
        lines.append(f"{group}:")
        for k in toks.data[key]:
            if not k.startswith("$"):
                lines.append(f"  {k}: {css_value('dimension', R(f'{key}.{k}'))}")
    lines.append("motion:")
    for k in ("feedback", "micro", "quick", "standard", "morph", "hero"):
        lines.append(f"  {k}: {css_value('duration', R(f'motion.{k}'))}")
    for k in toks.data["motion"]["easing"]:
        if not k.startswith("$"):
            lines.append(f"  easing-{k}: {yaml_scalar(css_value('cubicBezier', R(f'motion.easing.{k}')))}")
    lines += ["components:",
              "  mirror-action:", '    backgroundColor: "{colors.raised}"', '    textColor: "{colors.text-strong}"',
              '    rounded: "{rounded.control}"',
              "  open-data-row:", '    textColor: "{colors.primary}"', '    padding: "{spacing.md}"',
              "  floating-sheet:", '    backgroundColor: "{colors.overlay}"', '    rounded: "{rounded.container}"']
    return "\n".join(lines) + "\n"


def build_outputs(toks: Tokens) -> dict[str, str]:
    flat = flat_tokens(toks)
    js, dts = gen_js(flat)
    return {
        "obsidian.css": gen_css(flat),
        "obsidian.tokens.js": js,
        "obsidian.tokens.d.ts": dts,
        "ObsidianTokens.swift": gen_swift(flat),
        "ObsidianTokens.kt": gen_kotlin(flat),
        "obsidian.zepp.js": gen_zepp(flat),
        "ObsidianTokens.mc": gen_monkeyc(flat),
        "obsidian_tokens.h": gen_c(flat),
        "design-md-frontmatter.yaml": gen_design_md_frontmatter(toks),
    }


def sync_design_md(front: str, write: bool) -> bool | None:
    p = SKILL / "DESIGN.md"
    if not p.exists():
        return None
    text = p.read_text(encoding="utf-8")
    m = re.match(r"^---\n.*?\n---\n", text, re.S)
    new = f"---\n{front}---\n" + (text[m.end():] if m else text)
    if new == text:
        return True
    if write:
        p.write_text(new, encoding="utf-8", newline="\n")
    return False


def build_tokens(check: bool, rep: Report):
    toks = validate_tokens(rep)
    if rep.errors or toks is None:
        return
    outs = build_outputs(toks)
    GENERATED.mkdir(parents=True, exist_ok=True)
    for name, content in outs.items():
        p = GENERATED / name
        current = p.read_text(encoding="utf-8") if p.exists() else None
        if current == content:
            continue
        if check:
            rep.error(f"tokens/generated/{name} is stale; run build-tokens")
        else:
            p.write_text(content, encoding="utf-8", newline="\n")
            rep.note(f"wrote tokens/generated/{name}")
    synced = sync_design_md(outs["design-md-frontmatter.yaml"], write=not check)
    if synced is False:
        (rep.error if check else rep.note)("DESIGN.md frontmatter " + ("is stale" if check else "updated"))


# --------------------------------------------------------------------------- commands
def cmd_validate(_a) -> bool:
    ok = True
    rep = Report("tokens/obsidian.tokens.json")
    validate_tokens(rep)
    ok &= rep.print()
    rep = Report("schemas")
    for f in sorted(SCHEMAS.glob("*.json")):
        try:
            Schema(load_json(f))
        except Exception as e:  # noqa: BLE001
            rep.error(f"{f.name}: {e}")
    ok &= rep.print()
    for f in sorted(PROFILES.glob("*.json")):
        rep = Report(f"profiles/{f.name}")
        profile_checks(load_json(f), rep)
        ok &= rep.print()
    rep = Report("tokens/dial-presets.json")
    pres = load_json(PRESETS)
    if pres["dials"] != DIALS:
        rep.error("dial list differs from the canonical eight dials")
    for name, vals in pres["presets"].items():
        if set(vals) != set(DIALS) or not all(isinstance(x, int) and 0 <= x <= 10 for x in vals.values()):
            rep.error(f"preset {name}: needs all eight dials as integers 0-10")
    if [pres["presets"]["default"][d] for d in DIALS] != [6, 7, 5, 7, 7, 7, 3, 7]:
        rep.error("default preset must be 6, 7, 5, 7, 7, 7, 3, 7")
    enum = load_json(SCHEMAS / "product-context.schema.json")["properties"]["dials"]["properties"]["preset"]["enum"]
    if sorted(enum) != sorted(pres["presets"]):
        rep.error("product schema preset enum differs from dial-presets.json")
    for group in ("tier", "capabilityMissing", "preference", "colorMode", "layoutProfile"):
        for k, caps in pres["caps"][group].items():
            bad = set(caps) - set(DIALS)
            if bad:
                rep.error(f"caps.{group}.{k}: unknown dials {bad}")
    ok &= rep.print()
    rep = Report("assets/OBSIDIAN.template.md")
    tpl = SKILL / "assets" / "OBSIDIAN.template.md"
    product_checks(read_product(tpl), tpl.parent, rep)
    ok &= rep.print()
    rep = Report("tokens/generated (up to date)")
    build_tokens(True, rep)
    rep.notes = [n for n in rep.notes if not n.endswith("tokens")]
    ok &= rep.print()
    return ok


def cmd_validate_product(a) -> bool:
    rep = Report(a.file)
    p = Path(a.file)
    try:
        cfg = read_product(p)
    except (ValueError, OSError) as e:
        rep.error(str(e))
        return rep.print()
    product_checks(cfg, p.parent, rep)
    return rep.print()


def cmd_validate_profile(a) -> bool:
    rep = Report(a.file)
    profile_checks(load_json(Path(a.file)), rep)
    return rep.print()


def cmd_resolve(a) -> bool:
    profile = load_json(Path(a.profile))
    rep = Report(f"profile {a.profile}")
    profile_checks(profile, rep)
    if rep.errors:
        rep.print()
        print("Profile invalid: use the verified Core primitives of the platform (F0).")
        return False
    product = read_product(Path(a.product)) if a.product else None
    prefs = [p.strip() for p in (a.prefs or "").split(",") if p.strip()]
    unknown = [p for p in prefs if p not in PREF_MAP and p not in ("always-on", "low-power")]
    if unknown:
        print(f"unknown prefs: {unknown}", file=sys.stderr)
        return False
    out = resolve(profile, product, a.target, prefs, a.degrade)
    bad = check_invariants(out, profile, prefs, a.degrade)
    if a.json:
        print(json.dumps(out, indent=2))
        return not bad
    f = out["fidelity"]
    print(f"target       {out['targetId']}  (preset {out['preset']})")
    print(f"fidelity     desired {f['desired']}, effective {f['effective']}, "
          f"if probes pass {f['conditional']}, fallback {f['fallback']}")
    for r in out["tierReasons"]:
        print(f"  reason: {r}")

    def block(label, b):
        m = b["material"]
        pr = m["properties"]
        print(f"{label} tier {b['tier']}, motion {b.get('motion', 'design')}")
        print("  dials      " + ", ".join(f"{d}={b['dials'][d]}" for d in DIALS))
        for c in b.get("caps", []):
            print(f"  cap        {c['dial']}: {c['from']} -> {c['to']} ({c['reason']})")
        for role, x in m["roles"].items():
            flags = [k for k in ("liveSampling", "dynamicReflection", "refraction") if x[k]]
            print(f"  {role:<18} {x['technique']}" + (f"  [{', '.join(flags)}]" if flags else ""))
        bs = pr["backdropSampling"]
        print(f"  material   static reflectivity {pr['staticReflectivity']}, optical depth {pr['opticalDepth']}, "
              f"dynamic {pr['dynamicReflectivity']}, live regions {bs['regions']}/{bs['budget']} ({bs['budgetSource']}), "
              f"refraction {pr['refraction']}, boundary {pr['boundary']}")
        if m["degradation"]:
            print("  degraded   " + " > ".join(m["degradation"]))

    block("design", out["design"])
    block("runtime", out["runtime"])
    if out["ifProbesPass"]:
        print(f"probes       {', '.join(out['ifProbesPass']['probes'])}")
        block("if probes pass", out["ifProbesPass"])
    for n in out["notes"]:
        print(f"note: {n}")
    for v in bad:
        print(f"INVARIANT VIOLATED: {v}")
    return not bad


def cmd_scenarios(a) -> bool:
    rep = Report(f"scenarios {a.file or SCENARIOS.relative_to(SKILL)}")
    run_scenarios(Path(a.file) if a.file else SCENARIOS, rep)
    return rep.print()


def cmd_check_budget(a) -> bool:
    rep = Report(f"budget {a.profile}")
    profile = load_json(Path(a.profile))
    profile_checks(profile, rep)
    if not rep.errors:
        check_budget(profile, load_json(Path(a.usage)), rep)
    return rep.print()


def cmd_lint(a) -> bool:
    ok = True
    for f in a.files:
        rep = Report(f"lint {f}")
        lint_file(Path(f), rep)
        ok &= rep.print()
    return ok


def cmd_contrast(a) -> bool:
    toks = None if (HEX_RE.match(a.fg) and HEX_RE.match(a.bg)) else load_tokens()
    r = contrast_ratio(color_arg(a.fg, toks), color_arg(a.bg, toks))
    passed = r + 1e-9 >= a.min
    print(f"{a.fg} on {a.bg}: {r:.2f}:1 ({'pass' if passed else 'fail'} at {a.min}:1)")
    return passed


def cmd_check_docs(_a) -> bool:
    rep = Report("docs")
    repo = SKILL.parent.parent
    check_docs(rep, repo if SKILL.parent.name == "skills" and (repo / "README.md").exists() else SKILL)
    return rep.print()


def cmd_build_tokens(a) -> bool:
    rep = Report("build-tokens" + (" --check" if a.check else ""))
    build_tokens(a.check, rep)
    return rep.print()


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(prog="obsidian.py", description=__doc__.split("\n")[0])
    sub = ap.add_subparsers(dest="cmd", required=True)
    sub.add_parser("validate").set_defaults(fn=cmd_validate)
    s = sub.add_parser("validate-product"); s.add_argument("file"); s.set_defaults(fn=cmd_validate_product)
    s = sub.add_parser("validate-profile"); s.add_argument("file"); s.set_defaults(fn=cmd_validate_profile)
    s = sub.add_parser("resolve")
    s.add_argument("--profile", required=True); s.add_argument("--product"); s.add_argument("--target")
    s.add_argument("--prefs", help="comma list: " + ", ".join([*PREF_MAP, "always-on", "low-power"]))
    s.add_argument("--degrade", type=int, default=0, choices=range(0, 8),
                   help="apply the first N steps of the material degradation order (measured pressure)")
    s.add_argument("--json", action="store_true"); s.set_defaults(fn=cmd_resolve)
    s = sub.add_parser("scenarios"); s.add_argument("file", nargs="?"); s.set_defaults(fn=cmd_scenarios)
    s = sub.add_parser("check-budget"); s.add_argument("--profile", required=True); s.add_argument("--usage", required=True)
    s.set_defaults(fn=cmd_check_budget)
    s = sub.add_parser("lint"); s.add_argument("files", nargs="+"); s.set_defaults(fn=cmd_lint)
    s = sub.add_parser("contrast"); s.add_argument("fg"); s.add_argument("bg")
    s.add_argument("--min", type=float, default=4.5); s.set_defaults(fn=cmd_contrast)
    sub.add_parser("check-docs").set_defaults(fn=cmd_check_docs)
    s = sub.add_parser("build-tokens"); s.add_argument("--check", action="store_true"); s.set_defaults(fn=cmd_build_tokens)
    a = ap.parse_args(argv)
    try:
        return 0 if a.fn(a) else 1
    except (OSError, ValueError, KeyError) as e:
        print(f"error: {e}", file=sys.stderr)
        return 2


if __name__ == "__main__":
    sys.exit(main())
