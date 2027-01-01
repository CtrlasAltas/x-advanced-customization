# UserCSS maintenance instructions

Start with `README.md`, `docs/ARCHITECTURE.md`, `docs/TESTING.md`, then the canonical stylesheet and `CHANGELOG.md`. Read the current GitHub branch and commit before changes. Scope edits to the requested feature; preserve the design palette, native semantics, existing license/namespace/update URL and application domain boundaries.

Use feature/candidate branches for alpha/beta/RC experiments. The main branch is the stable automatic-install target (or docs-only before a first stable release). Never push a prerelease UserCSS to main. Validate through the shared GitHub Actions workflow and real Firefox/Stylus review; structural checks alone are not browser rendering tests. Keep screenshots private/redacted. Record actual test results and limitations. Promote stable CSS to main only when approved, preserve prior release history, and update the individual README/changelog and public catalog accordingly.

Public catalog: https://github.com/CtrlasAltas/stylus-themes

Shared validator and release maintenance: https://github.com/CtrlasAltas/stylus-themes/blob/main/docs/MAINTENANCE.md

Project: X — Advanced Customization. Canonical file: `x-advanced-customization.user.css`.
Alpha 1 candidate exists on an alpha branch. Start from the intended candidate when developing new features, keep main as the unmodified stable target, and follow the release plan and exact palette-source decision.
