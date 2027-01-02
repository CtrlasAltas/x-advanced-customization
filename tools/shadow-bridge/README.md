# X Shadow Theme Bridge — local compatibility test

An optional temporary Firefox add-on for X — Advanced Customization. X Chat,
Calls and the floating Chat panel use open shadow DOM with a locally reset
`--x-*` token palette. A document-level Stylus style cannot override those
internal declarations directly. The bridge applies scoped token overrides
inside detected open roots, using the existing nine `--xac-*` colors from Stylus.
Version 0.1.1 also themes the observed neutral-alpha, tooltip and other neutral
tokens, and requires local X token rules before it injects a stylesheet.
The original warning, destructive, subscription and overlay tokens remain native.
This does not attempt to open closed roots or access web content outside the app shell.

## Testing

1. Install the Alpha 6 UserCSS over the previous alpha and enable it.
2. Extract the bridge ZIP. Open Firefox `about:debugging#/runtime/this-firefox`.
3. Click **Load Temporary Add-on**, select the extracted `manifest.json`.
4. Refresh X, open Chat and Calls, expand floating Chat, switch presets and
   disable/re-enable the Stylus style. Allow up to 2.5 seconds for a new root.
5. Remove the temporary add-on and reload X to revert its injected rules.

The add-on only runs on X/Twitter, reads the theme's CSS variables and checks
for X-design-token open roots. It does not collect or transmit content,
credentials, messages, cookies, or usage data; no background process or
other website access. It does not attempt to open closed shadow roots.
This is experimental, not an AMO-signed package or a required dependency.
Do not publish to the add-on store unless the local test is successful.

## Automated validation

The normal synthetic browser fixture checks the UserCSS and bridge logic.
On environments with geckodriver, the installed-extension fixture also tests
the unchanged bridge content script in a real headless Firefox extension
context on a loopback-only synthetic document, with a test-only origin match.
It exercises the 12 palettes, nested and dynamically created roots, repair
after stylesheet replacement, app containment, theme switching and uninstall.

Run `python3 tests/test_config.py` and `python3 tests/browser_fixture.py`.
The latter requires Playwright's Firefox; the installed-extension fixture
additionally requires system Firefox and geckodriver. It can also be run
independently with `python3 tests/extension_fixture.py`.

These tests do not establish live X compatibility. No inspection captures,
user data, or actual messages are included.
