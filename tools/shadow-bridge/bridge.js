// SPDX-License-Identifier: GPL-3.0-only
// Local optional companion. No network, storage, text extraction or message APIs.
(() => {
  "use strict";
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
  function isXRoot(root) {
    // Match X's observed design-token contract, rather than user content.
    // Probe only the host and a bounded number of shadow descendants.
    const probes = [root.host];
    const walker = document.createTreeWalker(root, NodeFilter.SHOW_ELEMENT);
    for (let e = walker.nextNode(); e && probes.length < 24; e = walker.nextNode()) {
      if (!["STYLE", "LINK", "SCRIPT"].includes(e.tagName)) probes.push(e);
    }
    return probes.some(el => {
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
