#!/usr/bin/env python3
"""Synthetic semantic-DOM fixture; optional Firefox/Chromium smoke test.
Not a live-X or Firefox/Stylus test. SPDX-License-Identifier: GPL-3.0-only
"""
import json
import os
from playwright.sync_api import sync_playwright
from test_config import PALETTES, expand, unscoped_fixture_css

HTML = """<!doctype html><meta charset="utf-8"><title>UserCSS fixture</title>
<div id="react-root"><header role="banner"><nav role="navigation">
  <a id="home" href="/" aria-current="page">Home</a>
  <a id="grok" href="/i/grok">Grok</a>
  <a id="premium" href="/i/premium_sign_up">Premium</a>
  <a id="compose" data-testid="SideNav_NewTweet_Button" href="/compose/post"><span>Post</span></a>
</nav></header><main role="main"><div data-testid="primaryColumn">
 <div role="tablist"><button role="tab" aria-selected="true">Selected</button></div>
 <article data-testid="tweet" id="post">
  <div data-testid="User-Name"><span id="primary" style="color: rgb(231, 233, 234)">Fixture name</span></div>
  <div data-testid="tweetText" id="bodytext"><span>Example content</span> <a id="link" href="/example">Example link</a></div>
  <div><span id="muted" style="color: rgb(113, 118, 123)">Secondary text</span></div>
  <span id="semantic" style="color: rgb(249, 24, 128)">Semantic indicator</span>
 </article>
 <input id="input" type="text" placeholder="Example" value="Example">
 <button data-testid="tweetButton" id="button"><span>Action</span></button>
 <button data-testid="tweetButtonInline" id="disabled" disabled style="background-color: rgb(100, 100, 100)">Disabled</button>
 </div><aside data-testid="sidebarColumn"><section>Sidebar</section><nav aria-label="Footer" id="footer">Footer</nav></aside>
 </main><div role="dialog" id="popup">Example popup</div>
</div>"""

def rgb(hex_value):
    vals = [int(hex_value[i:i+2],16) for i in [1,3,5]]
    return f"rgb({vals[0]}, {vals[1]}, {vals[2]})"

def test():
    palettes = json.loads(PALETTES.read_text(encoding="utf-8"))
    with sync_playwright() as pw:
        engine = os.environ.get("BROWSER_ENGINE", "firefox")
        launcher = getattr(pw, engine)
        launch_args = {"headless": True}
        if os.environ.get("BROWSER_PATH"):
            launch_args["executable_path"] = os.environ["BROWSER_PATH"]
        browser = launcher.launch(**launch_args)
        page = browser.new_page(viewport={"width": 900, "height": 700})
        def load(params):
            page.set_content(HTML)
            page.add_style_tag(content=unscoped_fixture_css(expand(params)))
        def value(selector, prop):
            return page.locator(selector).evaluate("(e,p)=>getComputedStyle(e).getPropertyValue(p).trim()", prop)
        for key,palette in palettes.items():
            load({"xacPreset":key})
            c = palette["colors"]
            assert value("html","background-color") == rgb(c[0]), key
            assert value("#post","background-color") == rgb(c[1]), key
            assert value("#button","background-color") == rgb(c[2]), key
            assert value("#primary","color") == rgb(c[3]), key
            assert value("#muted","color") == rgb(c[4]), key
            assert value("#link","color") == rgb(c[2]), key
            assert value("#popup","background-color") == rgb(c[1]), key
            assert value("#home","background-color") == rgb(c[6]), key
            assert value("#disabled","background-color") == "rgb(100, 100, 100)", key
            assert value("#semantic","color") == "rgb(249, 24, 128)", key
            assert value("#grok","display") != "none", key
        override_selectors = {"bg":("html","background-color"),"surface":("#post","background-color"),
          "accent":("#button","background-color"),"text":("#primary","color"),"muted":("#muted","color"),
          "link":("#link","color"),"border":("#post","border-top-color"),"popup":("#popup","background-color"),
          "button-text":("#button","color")}
        for role,(selector,prop) in override_selectors.items():
            load({"xacPreset":"daylight","mode-"+role:"custom","color-"+role:"#123456"})
            assert value(selector,prop) == "rgb(18, 52, 86)", (role,selector,prop,value(selector,prop))
        load({"font-mode":"consolas","font-size-mode":"custom","font-size":19,"visibility-grok":"hide",
              "visibility-footer":"hide","wallpaper-mode":"on","wallpaper-image":'linear-gradient(red, blue)',
              "wallpaper-overlay":30,"wallpaper-blur":5,"panel-opacity":85})
        assert "Consolas" in value("#bodytext","font-family")
        assert value("#bodytext","font-size") == "19px"
        assert value("#grok","display") == "none"
        assert value("#footer","display") == "none"
        assert "linear-gradient" in page.locator("html").evaluate("(e)=>getComputedStyle(e,'::before').backgroundImage")
        assert page.locator("html").evaluate("(e)=>getComputedStyle(e,'::before').filter") == "blur(5px)"
        assert page.locator("html").evaluate("(e)=>getComputedStyle(e,'::before').opacity") == "0.7"
        page.set_viewport_size({"width":360,"height":700})
        assert page.locator("#post").is_visible()
        browser.close()
        print("PASS: 12 palettes, 9 independent overrides, semantic states, optional typography, wallpaper and visibility in synthetic browser fixture (" + engine + ")")

if __name__ == "__main__":
    test()
