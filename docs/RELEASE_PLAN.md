# Development and release plan

## Implementation principles

- Build original CSS for Firefox + Stylus; do not copy source code or assets from unrelated styles.
- Retrieve the current authoritative Once Human Web Timers palette definitions before implementing presets. Preserve the actual colors, and include our Black Terminal Green appearance.
- Prefer durable semantic selectors when practical; scope rules carefully to X/Twitter domains.
- Keep configurable options meaningful, modular and independently overrideable.
- Standalone Stylus UserCSS only: no companion extension, userscript, scripts, analytics or data collection. Locally reset Shadow DOM colors that cannot be reached with CSS must be documented instead of hidden or altered with global filters. Let users supply their own background images instead of bundling others' unlicensed assets.
- Document unthemed or incompatible elements honestly. Keep screenshots privacy-safe.

## Alpha

Start with `0.1.0-alpha.1` for the first working build. Subsequent alpha versions are prereleases, not stable software. Each should have a changelog, a manual test checklist, a versioned UserCSS file and documented known issues.

Initial scope:
- Theme preset and independent custom-color controls.
- Font family, size and color controls.
- Background image and overlay/blur controls.
- Core navigation, timeline, dialogs, popups and controls.
- Firefox/Stylus installation, update behavior and responsive-width testing.

## Beta

Promote only after the agreed core features are implemented and usable, installation works, and significant regressions have been addressed. Perform broader checks across pages, interaction states and appearance modes. Retain the prerelease designation and document remaining limitations.

## Release candidate and stable

- Validate version metadata, license notice, domain scope, update URL and clean installation.
- Test intended appearance presets and independent configuration.
- Review screenshots for privacy, check both desktop and narrower layouts, and resolve release-blocking bugs.
- Add a validated UserCSS artifact, README installation instructions and release notes.
- Publish a stable GitHub release only after maintainer approval.
- Publish to UserStyles.world when the stable release is approved, using the same maintained source and automatic-update path.

## Maintenance

Use GitHub issues for reproducible bugs and feature requests. Add automated CSS/UserCSS validation and regression checks when implementation begins. Keep the stable install path distinct from experimental builds where necessary, and never describe an untested build as stable.
