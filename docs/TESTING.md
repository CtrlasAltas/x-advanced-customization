# Testing and regression checklist (planned)

No current implementation exists. The following must be verified before an alpha or release is called working.

- Validate UserCSS metadata, GPL-3.0-only license, version, stable update destination and approved x.com/twitter.com domain scopes.
- Test installation in Firefox + Stylus, each preset against its actual approved palette, independent overrides, custom background and blur, font family/size and text color.
- Inspect timeline/home, navigation, post composing, search, notifications, profile, menus, dialogs, optional hidden items, narrow and wide layouts.
- Preserve identity/semantic states, focus, readable text and safe controls; never collect user data or embed unlicensed images.
- Use privacy-redacted screenshots. Document untested states.
- Follow RELEASE_PLAN.md: alpha candidate branches and versioned prereleases, beta coverage, RC validation, stable promotion to main on approval; only then publish to UserStyles.world.

Shared validation workflow is staged to run on stylesheet changes after the first implementation. No manual run is expected until that file exists.
