# X Shadow Theme Bridge — local compatibility test

An optional temporary Firefox add-on for X — Advanced Customization. X Chat,
Calls and the floating Chat panel use open shadow DOM with a locally reset
`--x-*` token palette. A document-level Stylus style cannot override those
internal declarations directly. The bridge applies scoped token overrides
inside detected open roots, using the existing nine `--xac-*` colors from Stylus.

## Testing

1. Install the Alpha 5 UserCSS over the previous alpha and enable it.
2. Extract the bridge ZIP. Open Firefox `about:debugging#/runtime/this-firefox`.
3. Click **Load Temporary Add-on**, select the extracted `manifest.json`.
4. Refresh X, open Chat and Calls, expand floating Chat, switch presets and
   disable/re-enable the Stylus style. Allow up to 2.5 seconds for a new root.
5. Remove the temporary add-on and reload X to revert its injected rules.

The add-on only runs on X/Twitter, reads the theme's CSS variables and checks
for X-design-token open roots. It does not collect or transmit content,
credentials, messages, cookies, or usage data; no background process or
other website access. It does not attempt to open closed shadow roots.
This is experimental, not an AMO-signed package or a required dependency.
Do not publish to the add-on store unless the local test is successful.
