// SPDX-License-Identifier: GPL-3.0-only
// Local optional companion. No network, storage, text extraction or message APIs.
(() => {
  "use strict";
  // These neutral alpha steps were present in every captured X shadow root.
  const alphaSteps = [100,95,90,85,80,70,60,50,40,30,20,15,10,9,8,7,6,5,4,3,2,1,0];
  const neutralAlpha = alphaSteps.flatMap(n => {
    const suffix = String(n).padStart(2, "0");
    return [
      `--x-bg-alpha-${suffix}: color-mix(in srgb, var(--xac-bg) ${n}%, transparent) !important;`,
      `--x-fg-alpha-${suffix}: color-mix(in srgb, var(--xac-text) ${n}%, transparent) !important;`
    ];
  }).join("\n");
  const css = `
:host, * {
  --x-bg-primary: var(--xac-bg) !important;
  --x-bg-secondary: var(--xac-surface) !important;
  --x-bg-tertiary: color-mix(in srgb, var(--xac-surface) 92%, var(--xac-text)) !important;
  --x-bg-quaternary: color-mix(in srgb, var(--xac-surface) 85%, var(--xac-text)) !important;
  --x-bg-inputs: var(--xac-surface) !important;
  --x-bg-sheets: var(--xac-popup) !important;
  --x-bg-modal: var(--xac-popup) !important;
  --x-fg-primary: var(--xac-text) !important;
  --x-fg-secondary: var(--xac-muted) !important;
  --x-fg-tertiary: var(--xac-muted) !important;
  --x-fg-inverted: var(--xac-button-text) !important;
  --x-fg-brand: var(--xac-link) !important;
  --x-fg-on-brand: var(--xac-button-text) !important;
  --x-ring: var(--xac-accent) !important;
  --x-btn-primary: var(--xac-accent) !important;
  --x-btn-primary-hover: color-mix(in srgb, var(--xac-accent) 90%, var(--xac-text)) !important;
  --x-btn-primary-pressed: color-mix(in srgb, var(--xac-accent) 80%, var(--xac-text)) !important;
  --x-btn-secondary: var(--xac-surface) !important;
  --x-btn-secondary-hover: color-mix(in srgb, var(--xac-surface) 88%, var(--xac-text)) !important;
  --x-btn-secondary-pressed: color-mix(in srgb, var(--xac-surface) 80%, var(--xac-text)) !important;
  --x-btn-tertiary: var(--xac-surface) !important;
  --x-btn-tertiary-hover: color-mix(in srgb, var(--xac-surface) 90%, var(--xac-text)) !important;
  --x-btn-tertiary-pressed: color-mix(in srgb, var(--xac-surface) 82%, var(--xac-text)) !important;
  --x-btn-ghost-hover: color-mix(in srgb, var(--xac-text) 8%, transparent) !important;
  --x-btn-ghost-pressed: color-mix(in srgb, var(--xac-text) 14%, transparent) !important;
  --x-btn-brand: var(--xac-accent) !important;
  --x-btn-brand-hover: color-mix(in srgb, var(--xac-accent) 90%, var(--xac-text)) !important;
  --x-btn-brand-pressed: color-mix(in srgb, var(--xac-accent) 80%, var(--xac-text)) !important;
  --x-border-normal: var(--xac-border) !important;
  --x-border-divider: var(--xac-border) !important;
  --x-border-hover: var(--xac-muted) !important;
  --x-border-active: var(--xac-accent) !important;
  --x-border-media: var(--xac-border) !important;
  --x-hover-faint: color-mix(in srgb, var(--xac-text) 6%, transparent) !important;
  --x-hover-subtle: color-mix(in srgb, var(--xac-text) 10%, transparent) !important;
  --x-tooltip-bg: var(--xac-popup) !important;
  --x-tooltip-fg: var(--xac-text) !important;
  --x-segmented-control-thumb: var(--xac-selected) !important;
  --x-skeleton-shimmer: color-mix(in srgb, var(--xac-text) 6%, transparent) !important;
  --chat-accent-gray: var(--xac-muted) !important;
  ${neutralAlpha}
  /* Deliberately leave semantic, subscription, media and overlay tokens native. */
}`;
  const roles = ["bg","surface","accent","text","muted","link","border","popup","button-text"];
  const installed = new Map();
  function active() {
    const values = getComputedStyle(document.documentElement);
    return roles.every(role => {
      const color = values.getPropertyValue("--xac-" + role).trim();
      return color && CSS.supports("color", color);
    });
  }
  function hasLocalTokenStyles(root) {
    // Inherited host tokens alone are not evidence of an X component. Check
    // locally owned CSS declarations/references too, including nested rules.
    // The audited roots contained at most 4,469 accessible native rules.
    let budget = 12000;
    const sheets = [...root.styleSheets, ...(root.adoptedStyleSheets || [])];
    function inspect(rules) {
      for (const rule of rules || []) {
        if (--budget < 0) return false;
        const style = rule.style;
        if (style && (
          style.getPropertyValue("--x-bg-primary") ||
          style.getPropertyValue("--x-fg-primary") ||
          /var\(\s*--x-(?:bg|fg|btn|border|ring)[-\w]*/.test(style.cssText)
        )) return true;
        if (rule.cssRules && inspect(rule.cssRules)) return true;
      }
      return false;
    }
    for (const sheet of sheets) {
      try { if (inspect(sheet.cssRules)) return true; }
      catch (_) { /* Do not attempt to cross inaccessible CSS boundaries. */ }
      if (budget <= 0) break;
    }
    return false;
  }
  function isXRoot(root) {
    // Match X's observed design-token contract, rather than user content.
    // Probe only the host and a bounded number of shadow descendants.
    const probes = [root.host];
    const walker = document.createTreeWalker(root, NodeFilter.SHOW_ELEMENT);
    for (let e = walker.nextNode(); e && probes.length < 24; e = walker.nextNode()) {
      if (!["STYLE", "LINK", "SCRIPT"].includes(e.tagName)) probes.push(e);
    }
    return hasLocalTokenStyles(root) && probes.some(el => {
      const style = getComputedStyle(el);
      return ["--x-bg-primary", "--x-fg-primary"].every(name => style.getPropertyValue(name).trim());
    });
  }
  function remove(root, item) {
    try {
      if (item.sheet) root.adoptedStyleSheets = root.adoptedStyleSheets.filter(s => s !== item.sheet);
      else item.element.remove();
    } catch (_) { /* A detached root needs no further work. */ }
    installed.delete(root);
  }
  function ensure(root) {
    const prior = installed.get(root);
    try {
      if (prior?.sheet && root.adoptedStyleSheets.includes(prior.sheet)) return;
      if (prior?.element?.parentNode === root) return;
      if (prior) remove(root, prior);
      if (!isXRoot(root)) return;
      // Constructed stylesheet avoids inline style restrictions when supported.
      if ("adoptedStyleSheets" in root && typeof CSSStyleSheet === "function") {
        try {
          const sheet = new CSSStyleSheet();
          sheet.replaceSync(css);
          root.adoptedStyleSheets = [...root.adoptedStyleSheets, sheet];
          installed.set(root, {sheet});
          return;
        } catch (_) { /* Fall back to the standard style element. */ }
      }
      const element = document.createElement("style");
      element.setAttribute("data-xac-shadow-bridge", "");
      element.textContent = css;
      root.append(element);
      installed.set(root, {element});
    } catch (_) { /* Leave inaccessible components unchanged. */ }
  }
  function scan(container) {
    // Inspector confirmed div hosts; include other HTML elements for future
    // versions without entering closed roots or accessing any frame.
    for (const host of container.querySelectorAll("*")) {
      const root = host.shadowRoot;
      if (!root) continue;
      ensure(root);
      scan(root);
    }
  }
  function sync() {
    if (document.hidden) return;
    if (!active()) {
      for (const [root, item] of installed) remove(root, item);
      return;
    }
    for (const [root, item] of installed) if (!root.host.isConnected) remove(root, item);
    const container = document.getElementById("react-root");
    // Root replacement can leave still-connected portals outside the current
    // application shell. Revert any patched root no longer in that shell.
    function withinShell(root) {
      let host = root.host;
      while (host.getRootNode() instanceof ShadowRoot) host = host.getRootNode().host;
      return !!container && container.contains(host);
    }
    for (const [root, item] of installed) if (!withinShell(root)) remove(root, item);
    if (container) scan(container);
  }
  sync();
  // Bounded polling covers SPA route changes, new roots, and Stylus toggles
  // without a high-frequency mutation listener or inspecting message contents.
  const timer = setInterval(sync, 2500);
  document.addEventListener("visibilitychange", sync);
  // pagehide may indicate a bfcache entry; polling is suspended by the browser.
  addEventListener("pagehide", event => {
    if (!event.persisted) {
      clearInterval(timer);
      document.removeEventListener("visibilitychange", sync);
    }
  });
})();
