# Testing and regression checklist — Alpha 8 candidate

## Automated

- Shared pinned UserCSS validator: expected version, namespace metadata, exact stable update URL, GPL-3.0-only and explicit domain scopes, lexical structure.
- `python3 tests/test_config.py`: checks 12 palette values, nine independent role overrides, option expansion and all variable references. The test substitutes known metadata values; it is not the installed Stylus compiler.
- `python3 tests/browser_fixture.py`: optional synthetic semantic-DOM fixture using Playwright Firefox (install Playwright 1.62.0 and Firefox). Tests computed colors, disabled/semantic states, font, wallpaper, visibility, navigation pill and input-focus variants, light-DOM token resets, and the standalone CSS shadow boundary. No companion extension runs. It is not a recreated X application or live X inspection. The local browser binary was unavailable; CI is configured to run this separately.
- Shared and fixture workflow results are authoritative on GitHub Actions. Local configuration and structural validation passed at candidate preparation.

## Maintainer: real Firefox + Stylus

1. Install the candidate UserCSS from its GitHub branch/commit using Stylus (not the raw standard CSS editor). Disable other competing X/Twitter styles. This is a separate alpha: there is no stable install/update file on main yet; alpha revisions are manual until stable is approved.
2. Open X then use Stylus's gear settings for the style. Select each preset. Keep color-source dropdowns at Preset first. Change a single role to Custom, verify only that role changes, and restore it to Preset.
3. Verify background image off/on, dimming, blur, card opacity; supply a user-authorized CSS `url("...")`. Check on desktop and narrow width. Default no remote image. Confirm interactions still respond.
4. Test native/default font; custom font family and post/input size. Check readability, focus, selected/hover/disabled states and contrast.
5. Check authenticated home/timeline, navigation, post composing, search, notifications, profile, menus, dialogs, popups, sidebar and optional visibility settings. Preserve native status/identity colors and functionality. Record missed selectors or site changes precisely.
6. Use privacy-redacted screenshots only; report exact theme setting, browser version and page/state.

## Status

Candidate only. Historical live X audits exist; the newest selectors require independent verification on the current live interface. The browser test is a synthetic fixture, not a live X or installed Stylus validation. Locally reset shadow components may remain native. No installable stable release or UserStyles.world listing. Do not promote to main before validation and maintainer approval.
