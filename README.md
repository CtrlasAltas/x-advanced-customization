# X — Advanced Customization

An original, configurable **X/Twitter userstyle** for the **Stylus** browser extension, designed for Firefox. The project will combine appearance presets with independent customization controls.

**Status:** Alpha 11 candidate — standalone UserCSS; live-site verification pending. No stable release.  
**License:** GPL-3.0-only

## Initial candidate features

- Twelve selectable presets: all eleven approved Once Human Web Timers palettes plus Black Terminal Green.
- Nine independent custom-color controls: background, surface, accent, primary text, secondary text, links, borders, popup and button text, with per-role Preset/Custom selection.
- Font family, size and color customization.
- Background image, overlay, opacity and blur controls.
- Light, dark and AMOLED appearance options.
- Optional navigation and promotional-panel visibility controls.
- Responsive layouts and consistent hover, focus, selected and disabled states.

All implementation will be original. This project is not a fork of another userstyle.

## Development and releases

| Stage | Purpose |
| --- | --- |
| Alpha | Introduce core functionality and test on Firefox with Stylus. |
| Beta | Complete features, improve coverage and resolve reported bugs. |
| Release candidate | Validate the intended stable build and update path. |
| Stable | Publish to GitHub and UserStyles.world when approved. |

[Changelog](CHANGELOG.md) · [Release plan](docs/RELEASE_PLAN.md) · [GitHub releases](https://github.com/CtrlasAltas/x-advanced-customization/releases)

The alpha is intentionally isolated on its candidate branch. Use the [testing guide](docs/TESTING.md) for a manual Firefox/Stylus test; live X coverage is pending and no stable automatic-update target is published yet. Do not install an experimental edition alongside another X style. The main branch and UserStyles.world will be promoted only after validation and approval.

## Compatibility

Install only the UserCSS through Stylus. No companion add-on, userscript, or separate installation is required or supported. X's Chat and Calls currently reset their design tokens inside shadow-root components; those internal surfaces may keep their native appearance. Other light-DOM elements remain the target of ongoing CSS-only coverage work. Alpha 11 is not a claim of full live-X coverage.

## Feedback

[Open an issue](https://github.com/CtrlasAltas/x-advanced-customization/issues/new) with your browser and Stylus versions, the affected interface and a screenshot with all personal information obscured. Never include sign-in information, cookies or private messages.

## Maintenance and collection

[Browse all CtrlasAltas Stylus themes](https://github.com/CtrlasAltas/stylus-themes) · [Architecture](docs/ARCHITECTURE.md) · [Testing](docs/TESTING.md)

## License

Copyright © 2026 CtrlasAltas. Released under the [GNU General Public License v3.0](LICENSE), GPL-3.0-only.

Independent community-made userstyle; not affiliated with or endorsed by X or Twitter.
