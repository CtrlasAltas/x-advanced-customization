# Testing and regression checklist — Stable v0.1.1

## Automated

- Shared pinned UserCSS validator: expected version, namespace metadata, exact stable update URL, GPL-3.0-only and explicit domain scopes, lexical structure.
- `python3 tests/test_config.py`: checks 13 palettes, nine independent role overrides, option expansion glass option expansion, 25 visibility options and variable references. The test substitutes known metadata values; it is not the installed Stylus compiler.
- `python3 tests/browser_fixture.py`: optional synthetic semantic-DOM fixture using Playwright Firefox (install Playwright 1.62.0 and Firefox). Tests computed colors, disabled/semantic states, font, wallpaper, visibility, navigation pill and input-focus variants, light-DOM token resets, timeline/search transparency, carousel and new-posts controls, verification marks, glass opt-in and disabled states, and the standalone CSS shadow boundary. No companion extension runs. It is not a recreated X application or live X inspection. The local browser binary was unavailable; CI is configured to run this separately.
- Shared and fixture workflow results are authoritative on GitHub Actions. Local configuration and structural validation passed at candidate preparation.

## Maintainer: real Firefox + Stylus

1. Install the candidate UserCSS from its GitHub branch/commit using Stylus (not the raw standard CSS editor). Disable other competing X/Twitter styles. For stable testing, install from main; for candidate testing, use its explicit branch.
2. Open X then use Stylus's gear settings for the style. Select each preset. Keep color-source dropdowns at Preset first. Change a single role to Custom, verify only that role changes, and restore it to Preset.
3. Verify background image off/on, dimming, blur, card opacity; supply a user-authorized CSS `url("...")`. Check on desktop and narrow width. Default no remote image. Confirm interactions still respond.
4. Test native/default font; custom font family and post/input size. Check readability, focus, selected/hover/disabled states and contrast.
5. Check authenticated home/timeline, navigation, post composing, search, notifications, profile, menus, dialogs, popups, sidebar and optional visibility settings. Preserve native status/identity colors and functionality. Record missed selectors or site changes precisely.
6. Use privacy-redacted screenshots only; report exact theme setting, browser version and page/state.

## Status

Alpha 8 passed configuration and synthetic Firefox tests and the maintainer confirmed live X operation before promotion to stable v0.1.1. Synthetic tests do not represent exhaustive live-site coverage. Internally reset shadow components may retain native colors. Revalidate future changes before promotion.
