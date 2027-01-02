# Architecture and quick feature map — Stable v0.1.1

Canonical source on the stable main branch: `x-advanced-customization.user.css`. It is an original, CSS-only UserCSS with Stylus's USO preprocessor. The stable main branch is the canonical install/update channel. No scripts, collected data, bundled external images or protected source are used.

## Source sections

| Numbered section | Responsibility |
| --- | --- |
| 01 | Preset values and separate per-role custom-color choices |
| 02 | Canvas and optional user-supplied wallpaper, dimming, blur, card opacity |
| 03 | Semantic timeline/sidebar surfaces and borders |
| 04 | Neutral primary/muted text and link colors; preserve other semantic colors |
| 05 | Navigation, selected tabs, hover and selected states |
| 06 | Dialogs, menus, search/input, placeholders and focus |
| 07 | Explicit post action buttons, avoiding disabled-state overrides |
| 08 | Optional font family and post/input font size |
| 09 | Optional presentation-only navigation/upsell/footer visibility (25 options) |

The 13 presets include Cyber Butterfly and preserve the 11 selected Once Human Web Timers palette values and Black Terminal Green's original four base values. Popup and link defaults derive from surface/accent, and button foreground is derived from contrast against the preset accent. `tests/palettes.json` records the authorized appearance values, not application source. Native status colors are deliberately not blanket-recolored; low contrast is intentional in Black Terminal Green and may need custom overrides. A custom accent may need a custom button-text color.

Configuration uses single-line JSON `@var select` declaration snippets with stable option keys and `@var color/range/text` inputs. Switch any individual color's source to Custom before changing its picker. Default font and visibility choices emit no declarations. The timeline and sticky sidebar search share independent opacity and blur controls. Experimental glass effects use a selector switch that never matches when disabled, preserving all preset styling; no script or animation dependency.

Historical privacy-filtered live DOM audits guide the selectors, but the maintainer confirmed Alpha 8 works in live Firefox/Stylus before stable promotion. Native design tokens are mapped in the light DOM and inherited where a component permits it; an internally reset shadow-root token cannot be overridden by document CSS. No companion extension or script is permitted. Semantic selectors are candidate targets and should be checked against the actual affected interface before promotion; avoid generated class names and broad property overrides. User images are optional, supplied by the user, and may be limited by browser/site image rules. The style uses the chosen palette independently of X's own theme settings, so unthemed components may differ until tested.

See [testing](TESTING.md) and [release plan](RELEASE_PLAN.md).
