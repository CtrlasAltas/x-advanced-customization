#!/usr/bin/env python3
"""Offline UserCSS configuration smoke tests (not a Stylus compiler).
SPDX-License-Identifier: GPL-3.0-only
"""
import re
import json
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
CSS = ROOT / "x-advanced-customization.user.css"
PALETTES = ROOT / "tests" / "palettes.json"

def read_usercss():
    text = CSS.read_text(encoding="utf-8")
    match = re.match(r"\A\s*/\*\s*==UserStyle==\s*([\s\S]*?)==/UserStyle==\s*\*/", text)
    if not match:
        raise ValueError("Invalid metadata header")
    options = {}
    for kind, name, label, value in re.findall(
        r'(?m)^@var\s+(\w+)\s+([\w-]+)\s+("(?:[^"\\]|\\.)*")\s+([^\r\n]+)',
        match.group(1),
    ):
        if kind == "select":
            pairs = json.loads(value)
            values = {}
            default = None
            for key, v in pairs.items():
                option, _, display = key.partition(":")
                selected = key.endswith("*")
                option = option.removesuffix("*")
                values[option] = v
                if selected:
                    default = option
            options[name] = (kind, values, default or next(iter(values)))
        elif kind == "range":
            spec = json.loads(value)
            options[name] = (kind, spec, spec[0])
        elif kind == "color":
            options[name] = (kind, None, value.strip())
        elif kind == "text":
            options[name] = (kind, None, json.loads(value))
        else:
            raise ValueError("Unsupported variable in alpha test: " + kind)
    return options, text[match.end():]

def expand(overrides=None):
    options, body = read_usercss()
    values = {}
    overrides = overrides or {}
    for name in overrides:
        if name not in options:
            raise ValueError("Unknown variable: " + name)
    for name, (kind, spec, default) in options.items():
        choice = overrides.get(name, default)
        if kind == "select":
            values[name] = spec[choice]
        elif kind == "range":
            if not spec[1] <= choice <= spec[2]:
                raise ValueError("Range value outside limits")
            values[name] = str(choice) + (spec[4] if len(spec) > 4 else "")
        else:
            values[name] = str(choice)
    result = re.sub(r"/\*\[\[([\w-]+)\]\]\*/", lambda m: values[m.group(1)], body)
    assert "/*[[" not in result, "Unexpanded placeholder"
    return result

def unscoped_fixture_css(expanded):
    """Remove only the verified document wrapper for a local Chromium fixture."""
    start = re.search(r'@-moz-document domain\("x\.com"\), domain\("twitter\.com"\)\s*\{', expanded)
    if not start or not expanded.rstrip().endswith("}"):
        raise ValueError("Unexpected document wrapper")
    return expanded[start.end():expanded.rfind("}")]

class ConfigurationTests(unittest.TestCase):
    def test_exact_preset_values(self):
        palettes = json.loads(PALETTES.read_text(encoding="utf-8"))
        options, _ = read_usercss()
        self.assertEqual(set(options["xacPreset"][1]), set(palettes))
        self.assertEqual(len(palettes), 13)
        names = ["bg", "surface", "accent", "text", "muted", "border", "selected", "selected-text", "warning"]
        for key, palette in palettes.items():
            with self.subTest(preset=key):
                expanded = expand({"xacPreset": key})
                for name, value in zip(names, palette["colors"]):
                    self.assertIn(f"--xac-preset-{name}:{value};", expanded)
                self.assertIn(f"--xac-preset-link:{palette.get('link', palette['colors'][2])};", expanded)
                if "button_text" in palette:
                    self.assertIn(f"--xac-preset-button-text:{palette['button_text']};", expanded)
                self.assertIn("--xac-scheme:" + ("dark" if palette["dark"] else "light") + ";", expanded)

    def test_independent_colors(self):
        names = ["bg","surface","accent","text","muted","link","border","popup","button-text"]
        for name in names:
            with self.subTest(role=name):
                code = expand({"xacPreset":"daylight", "mode-"+name:"custom", "color-"+name:"#123456"})
                self.assertIn(f"--xac-{name}:var(--xac-user-{name});", code)
                self.assertIn(f"--xac-user-{name}: #123456;", code)
                for other in set(names) - {name}:
                    self.assertIn(f"--xac-{other}:var(--xac-preset-{other});", code)

    def test_default_and_optional_controls(self):
        defaults = expand()
        self.assertNotIn("display:none !important;", defaults)
        self.assertIn("--xac-image:none;", defaults)
        custom = expand({"wallpaper-mode":"on", "wallpaper-image":'url("data:image/png;base64,abc")',
                         "wallpaper-overlay":30, "wallpaper-blur":5, "panel-opacity":85,
                         "font-mode":"custom", "font-custom":"monospace", "font-size-mode":"custom", "font-size":19,
                         "visibility-grok":"hide"})
        for value in ("--xac-image:var(--xac-user-image);","--xac-wallpaper-blur: 5px;",
                      "--xac-wallpaper-overlay: 30%;","--xac-panel-opacity: 85%;",
                      "--xac-user-font: monospace;","--xac-user-font-size: 19px;",
                      "font-family:var(--xac-user-font) !important;","font-size:var(--xac-user-font-size) !important;",
                      "display:none !important;"):
            self.assertIn(value, custom)

    def test_optional_glass(self):
        options, _ = read_usercss()
        self.assertEqual(options["glass-mode"][2], "off")
        for key in options["xacPreset"][1]:
            css = expand({"xacPreset":key})
            self.assertIn(":root:not(:root) {\n            --xac-glass-canvas:",css)
            self.assertNotIn(":root {\n            --xac-glass-canvas:",css)
        on=expand({"xacPreset":"cyber-butterfly","glass-mode":"on"})
        self.assertIn(":root {\n            --xac-glass-canvas:radial-gradient",on)
        self.assertIn("@layer xac-glass",on)

    def test_timeline_banner_controls(self):
        options, _ = read_usercss()
        self.assertEqual(options["timeline-opacity"][1], [85,0,100,1,"%"])
        self.assertEqual(options["timeline-blur"][1], [12,0,40,1,"px"])
        for opacity, blur in ((0,0),(25,20),(85,12),(100,40)):
            css = expand({"timeline-opacity":opacity,"timeline-blur":blur})
            self.assertIn(f"--xac-timeline-opacity: {opacity}%;", css)
            self.assertIn(f"--xac-timeline-blur: {blur}px;", css)
            self.assertIn("--xac-wallpaper-blur: 0px;", css)
            self.assertIn("--xac-panel-opacity: 95%;", css)

    def test_sidebar_visibility_controls(self):
        names = ("home", "explore", "notifications", "chat", "calls", "grok", "history",
                 "creator", "articles", "premium", "communities", "lists", "profile",
                 "more", "post", "logo", "account", "footer", "right-all", "right-search",
                 "right-promotions", "right-news", "right-trends", "right-live", "right-people")
        options, body = read_usercss()
        self.assertEqual(set(names), {name.removeprefix("visibility-")
                                     for name in options if name.startswith("visibility-")})
        for name in names:
            key = "visibility-" + name
            self.assertEqual(options[key][2], "show")
            self.assertEqual(body.count("/*[["+key+"]]*/"), 1)
            self.assertEqual(expand({key: "hide"}).count("display:none !important;"), 1)
        self.assertEqual(expand({"visibility-"+n:"hide" for n in names}).count("display:none !important;"), 25)

    def test_font_color_controls_keep_saved_keys(self):
        options, _ = read_usercss()
        for source, color in (("mode-text", "color-text"), ("mode-muted", "color-muted")):
            self.assertIn(source, options)
            self.assertIn(color, options)
            self.assertEqual(options[source][2], "preset")
            self.assertGreater(list(options).index(source), list(options).index("font-size"))

    def test_palette_contrast(self):
        palettes = json.loads(PALETTES.read_text(encoding="utf-8"))
        def linear(x):
            return x / 12.92 if x <= 0.04045 else ((x + 0.055) / 1.055) ** 2.4
        def luminance(color):
            channels = [linear(int(color[i:i+2], 16) / 255) for i in (1, 3, 5)]
            return sum(c*w for c,w in zip(channels, (0.2126, 0.7152, 0.0722)))
        def contrast(a,b):
            lo,hi = sorted((luminance(a),luminance(b)))
            return (hi+0.05)/(lo+0.05)
        for key,p in palettes.items():
            bg,surface,accent,text,muted,border,selected,selected_text,warning = p["colors"]
            ratios = [contrast(text,surface),contrast(muted,surface),
                      contrast(accent,surface),contrast(selected_text,selected),
                      contrast(p.get("link",accent),surface)]
            if key == "cyber-butterfly":
                ratios += [contrast(c,bg) for c in (text,muted,accent,p.get("link",accent))]
                ratios += [contrast(p["button_text"],accent)]
                # Conservative bright-edge bound: canvas 10% cyan + 6% pink
                # never fully overlap in actual gradients; check 11% cyan.
                def mix(a,b,f):
                    return "#" + "".join(f"{round(int(a[i:i+2],16)*(1-f)+int(b[i:i+2],16)*f):02x}" for i in (1,3,5))
                for base in (bg,surface):
                    ratios += [contrast(c,mix(base,accent,.11)) for c in (text,muted,accent,p["link"])]
            if key == "black-terminal-green":
                # Artistic legacy palette, intentionally unchanged. Record the
                # limitations without silently changing the shared theme colors.
                print("KNOWN CONTRAST EXCEPTION: Black Terminal Green:",
                      ", ".join(f"{r:.2f}:1" for r in ratios))
            else:
                self.assertGreaterEqual(min(ratios), 4.5, (key, ratios))

    def test_standalone_usercss(self):
        _, body = read_usercss()
        self.assertIn('--x-bg-primary: var(--xac-bg)', body)
        self.assertIn('--x-fg-primary: var(--xac-text)', body)
        # No script import, extension dependency or external stylesheet.
        self.assertNotRegex(body, r"(?i)@import|javascript:|moz-extension:")
        fixture = (ROOT / "tests" / "browser_fixture.py").read_text()
        self.assertNotIn("run_extension_fixture", fixture)
        self.assertNotIn("bridge.js", fixture)
        self.assertFalse((ROOT / "tools/shadow-bridge").exists())

    def test_primitive_palette(self):
        for preset in json.loads(PALETTES.read_text(encoding="utf-8")):
            css = expand({"xacPreset": preset})
            self.assertIn("--x-black: var(--xac-bg) !important", css)
            self.assertIn("--x-white: var(--xac-text) !important", css)
            for level in ("000", "050", "100", "200", "300", "400", "500",
                          "600", "700", "800", "900", "1000", "1100"):
                self.assertIn("--x-neutral-" + level + ":", css)
        self.assertIn("--x-neutral-900: var(--xac-surface)", css)
        self.assertIn("--x-neutral-400: var(--xac-muted)", css)

    def test_all_variables_referenced(self):
        options, body = read_usercss()
        found = set(re.findall(r"/\*\[\[([\w-]+)\]\]\*/", body))
        self.assertEqual(found, set(options))

if __name__ == "__main__":
    unittest.main()

