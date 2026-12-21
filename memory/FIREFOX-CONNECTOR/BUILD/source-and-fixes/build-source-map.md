# BUILD — source map & fixes

**Source of truth (baked):** `E:\Files\FirefoxProSearch-MCPB\` — `extension\background.js` (poll loop + `navigator.webdriver` mask + heavy-site page fns), `server\launcher.js` (finds Firefox/profile, launches `-headless -marionette`), `server\index.js` (MCP tools + ensureBridge/liveness), `server\marionette.js` (trusted click / screenshot / upload), `server\bridge.js` (localhost:8765 mailbox).
**Live install:** `C:\Users\Benta\AppData\Roaming\Claude\Claude Extensions\local.mcpb.bentaco-the-destroyer.firefox-pro-search\`.
**Packaged:** `E:\Files\READ THIS CLAUDE - CONNECTOR\FirefoxProSearch-PRO.mcpb`. **GitHub:** `github.com/bentaco42069/firefox-bridge-for-claude`.
**Older/superseded:** `E:\Files\ClaudeFirefoxConnector\firefox_pro_mcp.py` (python).
**Real-Firefox bridge (separate, ⛔ leave alone):** `C:\Users\Benta\ClaudeFirefoxBridge\` — Perl bridge + extension that drives Cole's OWN Firefox.

**The 6 fixes (2026-08-29) — full detail to fold in:** `ENVIRONMENT-TOOLING/bentaco-firefox-connector-fixes-0829.md` → (1) `navigator.webdriver` mask, (2) real Marionette headless screenshots, (3) trusted Marionette clicks, (4) autoplay-runaway removed, (5) liveness-cache reset fix, (6) persistent Marionette connection. ⛔ go-live needs a FULL Claude app restart (a connector toggle does NOT reload the in-app server).

**To consolidate here:** [[bentaco-firefox-connector-fixes-0829]] · [[bentaco-firefox-connector-BUILT-AND-INSTALLED]] · [[bentaco-firefox-bridge-DONE]] · [[bentaco-firefox-bridge-LEAVE-IT-ALONE]] · [[bentaco-firefox-browser-pro]]
