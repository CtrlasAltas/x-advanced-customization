#!/usr/bin/env python3
"""Real Firefox WebExtension smoke test on a synthetic, loopback-only page.

The test-only manifest changes only origin matches to localhost; bridge.js
is the exact shipped code. No connection to X, login, account or data.
Uses geckodriver's WebDriver HTTP endpoints (no Selenium dependency).
SPDX-License-Identifier: GPL-3.0-only
"""
from contextlib import contextmanager
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
import json
import os
from pathlib import Path
import shutil
import socket
import subprocess
import tempfile
from threading import Thread
import time
from urllib.request import Request, build_opener, ProxyHandler
from urllib.parse import urlsplit, parse_qs
from zipfile import ZipFile

from test_config import PALETTES, expand, unscoped_fixture_css

ROOT = Path(__file__).resolve().parents[1]
BRIDGE = ROOT / "tools/shadow-bridge"
HTML = b"""<!doctype html><meta charset="utf-8"><title>Local test</title>
<link id="theme" rel="stylesheet" href="/theme.css">
<div id="react-root"><div id="host"></div></div>"""
PALETTE_DATA = json.loads(PALETTES.read_text())
THEMES = {key: unscoped_fixture_css(expand({"xacPreset": key})).encode() for key in PALETTE_DATA}
def rgb(hex_value):
    vals = [int(hex_value[i:i+2],16) for i in [1,3,5]]
    return f"rgb({vals[0]}, {vals[1]}, {vals[2]})"
SETUP = """
const host = document.getElementById('host');
const r = host.attachShadow({mode:'open'});
const native = new CSSStyleSheet();
native.replaceSync(`
  .native { --x-bg-primary:#000; --x-fg-primary:#fff;
    --x-bg-alpha-40:#0006; --x-fg-alpha-05:#ffffff0d;
    --x-tooltip-bg:#aaa; --x-tooltip-fg:#000;
    --x-fg-warning:#f80; --x-btn-destructive:#f00; --x-overlay-normal:#0006;
    background:var(--x-bg-primary); color:var(--x-fg-primary); }
  .warning { color:var(--x-fg-warning); }
  .action { background:var(--x-btn-primary); color:var(--x-fg-inverted); }
  .muted { color:var(--x-fg-secondary); }
  .tooltip { background:var(--x-tooltip-bg); color:var(--x-tooltip-fg); }
  .alpha { background:var(--x-bg-alpha-40); }
  .destructive { background:var(--x-btn-destructive); }
  .overlay { background:var(--x-overlay-normal); }
`);
r.adoptedStyleSheets=[native];
r.innerHTML='<div class="native">Fixture<span class="warning">Warning</span><button class="action">Action</button><span class="muted">Muted</span><span class="tooltip">Tooltip</span><span class="alpha"></span><span class="destructive"></span><span class="overlay"></span><div id="foreign"></div><div id="nested"></div></div>';
const foreign=r.querySelector('#foreign').attachShadow({mode:'open'});
foreign.innerHTML='<div>Untouched</div>';
const nested=r.querySelector('#nested').attachShadow({mode:'open'});
const nestedNative=new CSSStyleSheet();
nestedNative.replaceSync('.inner {--x-bg-primary:black;--x-fg-primary:white;background:var(--x-bg-primary);color:var(--x-fg-primary)}');
nested.adoptedStyleSheets=[nestedNative];
nested.innerHTML='<div class="inner">Nested</div>';
window.fixture={r,native,foreign,nested};
return getComputedStyle(r.querySelector('.native')).backgroundColor;
"""
MAGENTA_BG = "rgb(43, 23, 37)"
MAGENTA_TEXT = "rgb(243, 223, 232)"
MAGENTA_SURFACE = "rgb(63, 35, 53)"

class Handler(BaseHTTPRequestHandler):
    def do_GET(self):
        uri = urlsplit(self.path)
        if uri.path == "/theme.css":
            key = parse_qs(uri.query).get("palette", ["magenta"])[0]
            if key not in THEMES:
                self.send_error(404)
                return
            content, content_type = THEMES[key], "text/css"
        elif uri.path == "/fixture":
            content, content_type = HTML, "text/html; charset=utf-8"
        else:
            self.send_error(404)
            return
        self.send_response(200)
        # Native styles use constructed sheets. The bridge must function in the
        # isolated content-script context even when inline style/script is blocked.
        self.send_header("Content-Security-Policy", "default-src 'none'; style-src 'self'; connect-src 'none'; base-uri 'none'")
        self.send_header("Content-Type", content_type)
        self.send_header("Content-Length", str(len(content)))
        self.end_headers()
        self.wfile.write(content)
    def log_message(self, *_):
        pass

@contextmanager
def local_server():
    server = ThreadingHTTPServer(("127.0.0.1", 0), Handler)
    thread = Thread(target=server.serve_forever, daemon=True)
    thread.start()
    try:
        yield f"http://127.0.0.1:{server.server_port}/fixture"
    finally:
        server.shutdown()
        server.server_close()
        thread.join(timeout=3)

def eventually(check, *, timeout=10, label="condition"):
    deadline = time.monotonic() + timeout
    last = None
    while time.monotonic() < deadline:
        try:
            last = check()
            if last:
                return last
        except (OSError, ValueError):
            pass
        time.sleep(0.15)
    raise AssertionError(f"Timed out: {label}; last={last!r}")

def run_extension_fixture():
    driver = shutil.which("geckodriver")
    if not driver and os.environ.get("GECKOWEBDRIVER"):
        candidate = Path(os.environ["GECKOWEBDRIVER"]) / "geckodriver"
        if candidate.is_file():
            driver = str(candidate)
    if not driver:
        if os.environ.get("GITHUB_ACTIONS") == "true":
            raise AssertionError("GitHub runner is missing its expected geckodriver")
        print("SKIP: installed-extension fixture (geckodriver unavailable locally)")
        return
    manifest = json.loads((BRIDGE / "manifest.json").read_text())
    assert manifest["content_scripts"][0]["matches"] == [
        "https://x.com/*", "https://*.x.com/*", "https://twitter.com/*", "https://*.twitter.com/*"]
    assert not any(key in manifest for key in ("permissions", "host_permissions", "background"))
    # Test the production script without modification, on a local substitute
    # origin only. Never contact an actual X or Twitter domain.
    manifest["content_scripts"][0]["matches"] = ["http://127.0.0.1/*"]
    with tempfile.TemporaryDirectory() as temp, local_server() as url:
        package = Path(temp) / "bridge-test.xpi"
        with ZipFile(package, "w") as archive:
            archive.writestr("manifest.json", json.dumps(manifest))
            archive.write(BRIDGE / "bridge.js", "bridge.js")
        with socket.socket() as sock:
            sock.bind(("127.0.0.1", 0))
            port = sock.getsockname()[1]
        base = f"http://127.0.0.1:{port}"
        opener = build_opener(ProxyHandler({}))
        def api(method, path, body=None):
            data = None if body is None else json.dumps(body).encode()
            request = Request(base + path, data=data, method=method,
                              headers={"Content-Type": "application/json"})
            with opener.open(request, timeout=30) as response:
                return json.load(response)["value"]
        log = Path(temp) / "gecko.log"
        with log.open("w") as logfile:
            proc = subprocess.Popen([driver, "--host", "127.0.0.1", "--port", str(port)],
                                    stdout=logfile, stderr=subprocess.STDOUT)
            session = None
            try:
                eventually(lambda: api("GET", "/status"), label="geckodriver ready")
                opts = {"args": ["-headless"], "prefs": {
                    "datareporting.healthreport.uploadEnabled": False,
                    "toolkit.telemetry.enabled": False,
                    "network.prefetch-next": False,
                    "network.dns.disablePrefetch": True,
                    "browser.safebrowsing.downloads.remote.enabled": False,
                }}
                session = api("POST", "/session", {"capabilities": {"alwaysMatch": {
                    "browserName": "firefox", "moz:firefoxOptions": opts
                }}})["sessionId"]
                root = "/session/" + session
                def js(script, args=None):
                    return api("POST", root + "/execute/sync", {"script": script, "args": args or []})
                def navigate():
                    api("POST", root + "/url", {"url": url})
                    return js(SETUP)
                def prop(selector, name):
                    return js("return getComputedStyle(fixture.r.querySelector(arguments[0])).getPropertyValue(arguments[1])",
                              [selector, name])
                assert navigate() == "rgb(0, 0, 0)", "native baseline"
                addon_id = api("POST", root + "/moz/addon/install", {"path": str(package), "temporary": True})
                api("POST", root + "/url", {"url": url})
                js(SETUP)
                eventually(lambda: prop(".native", "background-color") == MAGENTA_BG, label="installed add-on styles local root")
                assert prop(".native", "color") == MAGENTA_TEXT
                assert prop(".warning", "color") == "rgb(255, 136, 0)"
                assert prop(".destructive", "background-color") == "rgb(255, 0, 0)"
                assert prop(".overlay", "background-color") == "rgba(0, 0, 0, 0.4)"
                assert prop(".tooltip", "background-color") == MAGENTA_SURFACE
                assert prop(".tooltip", "color") == MAGENTA_TEXT
                assert prop(".alpha", "background-color") != "rgba(0, 0, 0, 0.4)"
                assert js("return fixture.foreign.adoptedStyleSheets.length + fixture.foreign.querySelectorAll('style[data-xac-shadow-bridge]').length") == 0
                assert js("return getComputedStyle(fixture.nested.querySelector('.inner')).backgroundColor") == MAGENTA_BG
                # Exercise every palette and check primary text, muted text,
                # surfaces and action contrast using the installed add-on.
                for key, palette in PALETTE_DATA.items():
                    c = palette["colors"]
                    js("document.getElementById('theme').href='/theme.css?palette='+arguments[0]", [key])
                    eventually(lambda: prop(".native", "background-color") == rgb(c[0]) and
                                       prop(".native", "color") == rgb(c[3]), label="palette " + key)
                    assert prop(".tooltip", "background-color") == rgb(c[1]), key
                    assert prop(".muted", "color") == rgb(c[4]), key
                    assert prop(".action", "background-color") == rgb(c[2]), key
                    assert prop(".action", "color") == ("rgb(255, 255, 255)" if key in ("daylight","blush-pink","black-terminal-green") else "rgb(0, 0, 0)"), key
                js("document.getElementById('theme').href='/theme.css?palette=magenta'")
                eventually(lambda: prop(".native", "background-color") == MAGENTA_BG, label="switch back to Magenta")
                # A SPA-style late root, even amid thousands of unrelated nodes.
                js("""const shell=document.querySelector('#react-root');
                  const batch=document.createDocumentFragment();
                  for(let i=0;i<3000;i++) batch.append(document.createElement('div'));
                  shell.append(batch);
                  const late=document.createElement('div'); late.id='late';shell.append(late);
                  const shadow=late.attachShadow({mode:'open'}); const native=new CSSStyleSheet();
                  native.replaceSync('div{--x-bg-primary:black;--x-fg-primary:white;background:var(--x-bg-primary);color:var(--x-fg-primary)}');
                  shadow.adoptedStyleSheets=[native]; shadow.innerHTML='<div>Late</div>';
                  window.late=shadow;""")
                eventually(lambda: js("return getComputedStyle(late.querySelector('div')).backgroundColor") == MAGENTA_BG,
                           label="late-created root")
                js("document.documentElement.style.setProperty('--xac-bg','#123456')")
                eventually(lambda: prop(".native", "background-color") == "rgb(18, 52, 86)", label="custom color live sync")
                js("document.documentElement.style.removeProperty('--xac-bg'); fixture.r.adoptedStyleSheets=[fixture.native]; fixture.r.querySelector('style[data-xac-shadow-bridge]')?.remove()")
                eventually(lambda: prop(".native", "background-color") == MAGENTA_BG, label="repair replaced stylesheet")
                js("document.body.append(document.getElementById('host'))")
                eventually(lambda: prop(".native", "background-color") == "rgb(0, 0, 0)", label="restore moved-out root")
                js("document.getElementById('react-root').append(document.getElementById('host'))")
                eventually(lambda: prop(".native", "background-color") == MAGENTA_BG, label="restore reinserted root")
                for _ in range(2):
                    js("document.getElementById('theme').disabled=true")
                    eventually(lambda: prop(".native", "background-color") == "rgb(0, 0, 0)", label="disable restores native")
                    js("document.getElementById('theme').disabled=false")
                    eventually(lambda: prop(".native", "background-color") == MAGENTA_BG, label="re-enable applies theme")
                assert js("return fixture.r.adoptedStyleSheets.length + fixture.r.querySelectorAll('style[data-xac-shadow-bridge]').length") == 2, "one bridge sheet only"
                api("POST", root + "/moz/addon/uninstall", {"id": addon_id})
                assert navigate() == "rgb(0, 0, 0)", "uninstall and reload restore native"
                print("PASS: installed Firefox add-on, restricted-CSP loopback document, all 12 palettes, nested roots, 3,000-node late root, live changes, sheet repair, scope cleanup, toggles, semantics and uninstall")
            except Exception:
                logfile.flush()
                print(log.read_text(errors="replace")[-8000:])
                raise
            finally:
                if session:
                    try:
                        api("DELETE", "/session/" + session)
                    except OSError:
                        pass
                proc.terminate()
                try:
                    proc.wait(timeout=10)
                except subprocess.TimeoutExpired:
                    proc.kill()
                    proc.wait()

if __name__ == "__main__":
    run_extension_fixture()
