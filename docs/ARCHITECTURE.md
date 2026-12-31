# Architecture and quick feature map (planned)

Pre-alpha: no stylesheet exists or has been released. This document describes intended boundaries, not completed features. Update it with actual section names and selectors once implementation starts.

## Planned source

`x-advanced-customization.user.css` will be the canonical UserCSS. Keep the stable install address on main once the first stable release is approved. Use a candidate branch for experimental work; do not publish on UserStyles.world before stable approval.

| Planned section | Responsibility |
| --- | --- |
| UserCSS metadata and variables | Version, configuration, approved domain scope and license |
| Theme palette/presets | Exact approved Once Human Web Timers palettes plus Black Terminal Green; per-role overrides |
| Background | User-provided image, overlay, opacity and blur |
| Typography | Original font colors, family and sizes |
| Surfaces and components | Timeline, navigation, menus, dialogs, popups and controls |
| Layout visibility | Optional features, nav items and promotional panels |
| Interaction/accessibility | Hover, selected, focus, disabled and accessible contrast |

Retrieve the current authoritative Web Timers palette definitions from the approved source project before creating presets; do not estimate. Use fresh code and independently inspect current X/Twitter DOM and semantic selectors. The third-party style that prompted the project has no redistribution license; do not copy its protected code or assets. Do not collect data or embed unapproved remote artwork.

See [release plan](RELEASE_PLAN.md), [testing](TESTING.md) and [README](../README.md).
