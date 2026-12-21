---
name: bentaco-firefox-connector-fixes-0829
description: "The 6 Firefox 'Pro Searching' connector fixes built + proven 2026-08-29 — webdriver mask (beats Amazon/anti-bot walls), real headless screenshots, trusted button clicks, autoplay-runaway removed, connector-reset liveness cache, and a persistent Marionette connection. ALL baked to source; go native only on a FULL Claude restart (a connector toggle does NOT reload the in-app server)."
metadata: 
  node_type: memory
  type: project
  originSessionId: 2dd20f5d-0220-4391-907e-735cbcfe3f3c
  modified: 2026-08-29T07:25:45.874Z
---

# 🦊 Firefox Connector — the 6 fixes (2026-08-29), all baked + proven

Cole's asks: the connector must work on ANY heavy site, take REAL screenshots, press ANY button (repeatedly), stop the video runaway, and STOP resetting.

**Files:** live = `C:\Users\Benta\AppData\Roaming\Claude\Claude Extensions\local.mcpb.bentaco-the-destroyer.firefox-pro-search\` ; source (baked) = `E:\Files\FirefoxProSearch-MCPB\`. Both have `extension\background.js`, `server\index.js`, `server\marionette.js`, `server\launcher.js`. All `node --check` clean.

1. **`navigator.webdriver` mask** (extension/background.js) — Marionette launch sets `navigator.webdriver=true`; Amazon + anti-bot walls read it and block. A `document_start` content script (`browser.contentScripts.register`) sets it → `false` in the PAGE world via Firefox `wrappedJSObject`+`exportFunction` (CSP-proof). ✅ PROVEN: Amazon served the real cart, not the "Continue shopping" wall.
2. **Real headless screenshots** (server/marionette.js `screenshot()` + server/index.js returns an MCP `{type:image}` block). Old `firefox_screenshot` used `tabs.captureVisibleTab` (blank headless) + returned the PNG as TEXT (undisplayable). Now Marionette `WebDriver:TakeScreenshot`. ✅ PROVEN: shot his Amazon cart, read the item = **"RgAmbernic RG406V"** ($189.99, his test item).
3. **Trusted button clicks** (server/marionette.js `click()` + index.js `firefox_click` = Marionette-first, synthetic fallback). Synthetic clicks are UNtrusted → gesture-gated actions (YouTube play) never fire; Marionette `WebDriver:ElementClick` is a real gesture. ✅ PROVEN 5/5 silent counter test + an audible on/off/on/off YouTube demo.
4. **Autoplay runaway removed** (server/launcher.js) — I'd forced `media.autoplay.default=0`, which made every navigated video autoplay AND chain into the next (Cole heard ~20 videos, restarted his PC). Reverted → video plays ONLY on a trusted click. ⛔⛔ Cole can ONLY HEAR the headless browser, never SEE it — NEVER leave video playing; `navigate about:blank` kills audio instantly.
5. **Reset fix part A — liveness cache** (server/index.js `ensureBridge`+`bridgeCmd`). It ran `extensionAlive()` on EVERY command + did a full Firefox restart when the check was slow → a merely BUSY extension was mistaken for dead and the connector reset, losing the page. FIX: trust the extension 120 s after any success; a timed-out command clears the cache to still self-heal.
6. **Reset fix part B — persistent Marionette connection** (server/marionette.js `getShared()`). Old code opened a new connection + `newSession` and CLOSED it on EVERY op = the "resets every time between it" Cole named. Now ONE live connection+session reused across all ops; reconnect only if the socket died. ✅ PROVEN: 3 screenshots → `connectionsOpened=1`.

## ✅ COLE-CONFIRMED WORKING (his eyes, 2026-08-29)
Cole confirmed the reset/persistence fixes (#5 + #6) HOLD in real use: **"I even got the Firefox connector fixed so it doesn't drop its connection between the connector every time."** The connector no longer drops its connection between calls — the thing he named as broken ("it resets every time") is fixed and proven by his own use. This is the his-eyes proof on top of the node-path proofs above.

## ⛔⛔ ACTIVATION REALITY (proven, do not forget)
The connector's SERVER (index.js/marionette.js) runs **inside `claude.exe`** — only `bridge.js` is a separate node process (was PID 12456). **A connector off/on TOGGLE does NOT reload it** — Cole toggled and `firefox_screenshot` still returned old text, bridge PID + startup log unchanged. The reliable reload = a **FULL quit-and-reopen of the Claude app**. Until then the tools run the OLD in-memory server, but **everything works via the DIRECT NODE PATH**: `node -e`/scripts that `require` marionette.js and call `screenshot()`/`click()` — that is how I proved the cart shot, the on/off demo, and the 5/5 presses. To SHOW Cole an image: drive `marionette.js screenshot()` via node → save PNG → `Read` it (I see it) → `SendUserFile` (he sees it).

Related: [[bentaco-never-computer-use-locked-pc]] · [[bentaco-god-complex-believe-his-fix]] · [[bentaco-firefox-connector-in-app-state]] · [[DAILY-LOG]] (2026-08-29 entry has the same 6 with line detail).
