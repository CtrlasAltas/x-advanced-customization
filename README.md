# X — Advanced Customization

Customize X/Twitter with an original, standalone **Stylus UserCSS**, designed and tested with Firefox.

[![Thirteen available palettes — illustrative mockup](assets/theme-palettes.png)](assets/theme-palettes.png)

**Stable v0.1.0** · GPL-3.0-only

Candidate branch 0.1.1-alpha.8: reworks Cyber Butterfly with medium steel-blue surfaces, luminous cyan, rose highlights and opt-in glass effects. Alpha 5 passed live review. The stable link below is unchanged.

## Install

- [Install with Stylus from GitHub](https://raw.githubusercontent.com/CtrlasAltas/x-advanced-customization/main/x-advanced-customization.user.css)
- [Get Stylus for Firefox](https://addons.mozilla.org/firefox/addon/styl-us/)
- [Browse GitHub releases](https://github.com/CtrlasAltas/x-advanced-customization/releases)

Install from one online source only to receive updates. Disable other conflicting X/Twitter themes. Open X, click the Stylus icon, then open the gear beside this style to configure it. No companion extension or userscript is needed.

## Customization

[![Customization settings — illustrative mockup](assets/customization-options.png)](assets/customization-options.png)

- **13 presets (candidate):** Original, AMOLED, Daylight, Ember, Hazard, Terminal, Jade, Arctic, Cyber Butterfly, Magenta, Dusty Rose, Blush Pink, Black Terminal Green.
- **Glass effects (candidate):** Opt in to ambient gradients, reflective glass-like highlights and a restrained glow with Glass effects (experimental) → On. Designed for Cyber Butterfly; Off is the safe default for every preset.
- **9 independent color roles:** page, cards, accent, link, border, popup, button text, primary font and secondary font. Choose Custom as a role's source to use its picker.
- Font family, custom font family, post/input font size and font colors.
- Candidate: shared timeline banner and sidebar search opacity (0–100%) and backdrop blur (0–40 px).
- Optional wallpaper with adjustable dimming, blur and card opacity. Supply your own authorized image URL.
- **25 visibility controls (candidate):** 17 left navigation, 7 new right-sidebar controls and existing footer. Right-sidebar promotions and people cards each have a category control; the whole right sidebar can also be hidden. All default to site behavior.
- Themed timeline, search, menus, dialogs, polls, media viewer, carousel arrows, Creator Studio, Chat, Calls and floating Chat.

Both illustrations are purpose-built configuration/palette mockups, not screenshots of X or Stylus.

## Custom background image

1. Open X, click the Stylus icon, then the gear next to **X — Advanced Customization**.
2. Set **Background image** to **Custom image**.
3. In **Custom image (CSS url(...), or none)**, enter a direct link to your image using this format (replace the example address with your own):

   ```css
   url("https://example.com/wallpaper.jpg")
   ```

   Use a direct, browser-accessible HTTPS image URL, not a link to a gallery or webpage. The image is loaded by your browser from that address; it is not uploaded to this theme or included in the repository. Use images you have permission to use. Some hosts restrict embedding, so not every URL will work.

4. Adjust the three wallpaper controls:

   | Setting | What it does |
   | --- | --- |
   | Wallpaper dimming | 0% shows the image at full strength; 100% hides it behind the theme background color. |
   | Wallpaper blur | Softens the image, from no blur (0 px) up to 40 px. |
   | Card opacity with wallpaper | 100% makes feed/sidebar cards solid; lower values let more of the wallpaper show through. |

The image stays fixed, centered and scaled to cover the viewport; it may be cropped on different screen sizes. For a first setup, try 55% dimming, 4 px blur and 80% card opacity, then adjust for readability. To restore the regular theme, set **Background image** to **Off**. The chosen preset and custom colors remain in effect.

## Compatibility and feedback

The maintainer confirmed the Alpha 14 candidate works in live Firefox/Stylus before this stable release. Automated synthetic Firefox checks cover all thirteen candidate presets; these are not exhaustive tests of the live website. X may change its interface or reset colors inside isolated components. Black Terminal Green intentionally uses subdued contrast; custom colors can improve readability. Native status colors, media, and interaction behavior are preserved where possible.

[Report an issue](https://github.com/CtrlasAltas/x-advanced-customization/issues/new) with your browser and Stylus versions, preset, affected interface and a privacy-redacted screenshot. Never include sign-in information, cookies or private messages.

[Changelog](CHANGELOG.md) · [Testing](docs/TESTING.md) · [Architecture](docs/ARCHITECTURE.md) · [All CtrlasAltas themes](https://github.com/CtrlasAltas/stylus-themes)

Copyright © 2027 CtrlasAltas. [GNU General Public License v3.0 only](LICENSE). Independent community-made userstyle; not affiliated with or endorsed by X or Twitter.
