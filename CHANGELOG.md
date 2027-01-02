# Changelog

All notable changes to X — Advanced Customization will be documented here.

## 0.1.1 — stable (2027-01-02)

- New Cyber Butterfly preset and optional experimental glass effects for all presets (off by default).
- Adjustable timeline and sticky sidebar search transparency and backdrop blur; remove the opaque search backing.
- Seven new right-sidebar visibility controls, bringing the total to 25.
- Fix initial floating Chat icon, new-posts indicator hover/pressed states, carousel navigation states and ordinary blue verification marks.
- Document custom wallpaper setup and refresh illustrative configuration and palette previews.
- Promote the maintainer-approved Alpha 8 CSS without behavior changes.

## 0.1.1-alpha.8 — candidate (2027-01-02)

- Rework Cyber Butterfly after live aesthetic feedback. Medium steel-blue and cyan surfaces, pale cyan primary actions, rose links and selected items.
- Add optional optical finish: ambient canvas gradients, gentle metallic reflections across feed and sidebar, luminous action buttons, tinted translucent chrome using existing opacity/blur controls. Glass effects are Off by default and explicitly enabled in Stylus. The selector switch never matches when disabled, preserving all native and existing themed values.
- Add tests for preset isolation, Off behavior, disabled controls and gradient contrast. Refresh the illustrative palette chart. No image, script, animation, or extension dependency.

## 0.1.1-alpha.7 — candidate (2027-01-02)

- Brighten Cyber Butterfly based on maintainer feedback: cool pearl/skin-inspired silver-blue page, soft turquoise cards, rose-pink selected states and berry links. Use darker teal controls and text for contrast.
- Check contrast against both the page and cards for the revised preset. Update the illustrative palette chart.
- No changes to the other twelve presets or existing interface behavior.

## 0.1.1-alpha.6 — candidate (2027-01-02)

- Add Cyber Butterfly, a dark preset inspired by sampled midnight-blue, electric cyan, icy white and dusty pink colors. Cyan accents, pink links and rose selected states are independently customizable through existing controls.
- Preserve the original twelve palettes and all Alpha 5 CSS behavior; Alpha 5 passed maintainer live review.
- Expand palette and contrast tests; refresh the illustrative palette chart. Reference image is not distributed.

## 0.1.1-alpha.5 — candidate (2027-01-02)

- Theme ordinary blue account verification marks using the configured accent in the feed, sidebar and other audited account rows. Preserve gold/gray account categories and unrelated artwork.
- Correct pressed-state specificity of horizontal scroll arrows discovered by synthetic Firefox tests on Alpha 4.
- Local configuration tests passed; live verification pending.

## 0.1.1-alpha.4 — candidate (2027-01-02)

- Correct search pill CSS specificity identified by Alpha 3 synthetic Firefox testing.
- Generalize circular scroll navigation across audited ScrollSnap containers (including topic tabs and media galleries), including normal, hovered, pressed and disabled states. Match full-screen photo viewer controls independently of native background color. Preserve player controls and native positioning.
- Expand browser fixture for timeline, non-feed carousel and full-screen viewer states, including native-colored wrappers. Local configuration tests passed; live-site review pending.

## 0.1.1-alpha.3 — candidate (2027-01-02)

- Add right-sidebar visibility controls for the entire column, search, promotions, news, trends, live/Spaces and people modules; retain the footer setting. Separate the left Premium setting from the right promotions setting.
- Remove opaque backing on the fixed sidebar search; keep the rounded input, share the timeline opacity/blur settings, preserve focus and dropdown backgrounds.
- Use audited shell structures and semantic fallback selectors. Related promotion and people variants share controls; unknown modules can be hidden with the whole-column switch. Local configuration tests passed; live verification of module-specific selectors is pending.

## 0.1.1-alpha.2 — candidate (2027-01-02)

- Add independent timeline banner opacity (0–100%, default 85%) and backdrop blur (0–40 px, default 12 px) controls. Keep unrelated sticky headers, wallpaper settings and other components independent.
- Theme the new-posts indicator through native hover/pressed class replacement, preserving custom accent, button text and unrelated status buttons.
- Maintainer confirmed Alpha 1 launcher and timeline fixes in live Firefox/Stylus. Ten local configuration tests passed for Alpha 2; synthetic browser and live candidate review pending.

## 0.1.1-alpha.1 — candidate (2027-01-02)

- Theme the initial collapsed Chat launcher, including its icon and border, before the drawer is opened.
- Remove the opaque timeline tab-list layer so the existing translucent header shows through; retain a translucent selected-tab highlight and native blur/fades.
- Add synthetic regressions for all twelve palettes, independent popup/text/border overrides and unrelated tabs and buttons. Local configuration tests passed; synthetic Firefox and live Firefox/Stylus review pending.

## 0.1.0 — stable (2027-01-02)

- First stable standalone Stylus release, promoted from the maintainer-confirmed Alpha 14 candidate. No stylesheet behavior or palette changes during promotion.
- 12 presets, 9 independent color roles, typography, optional wallpaper, and 18 interface visibility settings.
- Map native color primitives to theme tokens for Chat, Calls and floating Chat; retain standalone CSS-only architecture.
- Theme image viewer surroundings, carousel buttons and hover states, Creator Studio, composer inputs, dialogs, menus and other audited surfaces.
- Preserve media, native semantic colors and interaction behavior.
- Configuration tests and synthetic Firefox rendering tests passed for Alpha 14; live Firefox/Stylus confirmation received from the maintainer.
- Add original illustrative palette and customization previews. The deliberately subdued Black Terminal Green contrast and potential isolated native component colors remain documented.

## 0.1.0-alpha.11 — candidate (2027-01-02)

- Replace the photo viewer's 40% backdrop tint with the full configured background color, based on Alpha 10 live audit evidence.
- Theme audited viewer navigation controls and neutral action-strip icon/count colors to maintain readability in light and dark presets. Preserve active reaction colors, video controls and original images.
- Verify exact palette background and control colors with synthetic Firefox regressions across all twelve presets.
- Chat, Calls and floating Chat remain a CSS-only compatibility limitation; no new styling hook is verified. No companion add-on, stable publication or live-site verification claim.

## 0.1.0-alpha.10 — candidate (2027-01-02)

- Reuse the audited native poll select wrapper in Schedule dialogs; improve dropdown arrow and focus colors.
- Theme Save/Confirm header actions, preserving disabled states, and the Edit Photo card. Restrict rounded search styles to search inputs; preserve ordinary profile form geometry.
- Theme the compact Grok/Premium offer card and CTA, leaving offer details and artwork unchanged.
- Theme the media viewer reply column and tint its surround while preserving media and native white-control contrast.
- Expand synthetic Firefox regression coverage for all of the above.
- Chat, Calls and floating chat locally reset their shadow-root colors; no exposed styling hook verified in supplied audits. Standalone Stylus remains the requirement. Live-site rendering is pending; no stable publication.

## 0.1.0-alpha.9 — candidate (2027-01-02)

- Address audited light-DOM poll length controls, remove-poll panel, composer action colors, bookmark state, confirmation toast, and post expansion action.
- Extend Creator Studio layout coverage beyond a fixed nesting depth; target the subscription modal header, billing selector and plan CTAs.
- Improve resilience to native search focus class changes; retain the rounded sidebar hover treatment.
- Expand synthetic browser fixtures for all twelve palettes, media and semantic-color preservation.
- Native Firefox dropdown rendering, focused live search, subscription badge/other uncovered details and locally reset Chat/Calls shadow DOM remain subject to live-site verification. Standalone Stylus only; no companion extension or stable publication.

## 0.1.0-alpha.8 — candidate (2027-01-02)

- Enforce standalone Stylus-only installation; remove the experimental companion extension and its tests from this branch (preserved in Alpha 7 history).
- Rework search focus around captured structural input-row identity, separate sidebar flyout and account hover states, and use scoped native design tokens for light-DOM embedded apps.
- Match the audited Grok voice icon structure; preserve media and semantic colors.
- Add standalone browser regression cases for class replacement, nested navigation, local token resets, inherited shadow tokens and non-overridable shadow resets.
- Chat/Calls shadow-root limitations and actual live-site verification remain open. No stable or UserStyles.world release.

## 0.1.0-alpha.1 — candidate (2027-01-02)

- Original UserCSS scaffold, twelve appearance presets, nine independent custom-color settings, optional wallpaper/opacity/blur, typography and presentation-only navigation visibility controls.
- Conservative semantic CSS for timeline, navigation, menus, forms and primary post actions.
- Configuration expansion tests and synthetic Firefox fixture workflow.
- Live X selectors, native modes and installed Firefox/Stylus behavior still require verification. Candidate branch only; no stable release or UserStyles.world publication.

## Pre-alpha

- Established the project repository, GPL-3.0-only license and release plan.
