# 🦊 FIREFOX CONNECTOR — MASTER (Cole's "Firefox with Pro Searching for Claude")

> **This is the dedicated home for the Firefox connector.** Cole asked for it 2026-09-01 because the connector has been "a thing I've dealt with multiple times" and its knowledge was scattered across `ENVIRONMENT-TOOLING/`. Read this FIRST for anything connector-related.
>
> **⏳ TOMORROW'S JOB (Cole's explicit ask):** go through EVERY connector memory/record that exists anywhere and consolidate the info into this folder's subfolders. The checklist of sources to fold in is in **[§7 Consolidation TODO](#7-consolidation-todo--do-this-next)** below. Tonight only the structure + this session's save are done.

---

## 1. What it IS (one paragraph)
Cole's own **Firefox connector** — branded **"Firefox with Pro Searching for Claude,"** author **"Bentaco the Destroyer."** It's an **MCPB custom connector installed in the Claude desktop app** (sits in the connectors list next to "Claude in Chrome" — his from-day-one want). It gives every Claude instance **full web access** by driving an **isolated, HEADLESS, invisible Firefox** on its own profile — browse any site, Google **Pro / AI Mode** search (udm=50), read Amazon orders, download archive.org ROMs, real screenshots, trusted clicks. ⛔ NEVER say "I have no web access."

## 2. Architecture (how it actually works)
```
Claude app (MCP tools)  →  bridge (localhost:8765, node)  →  Firefox extension (polls the bridge)
                                                          ↘  Marionette (localhost:2828) for trusted clicks / screenshots / upload
                                     isolated auto-profile, launched -headless -marionette --window-size=1920,1080
```
- **Live install dir:** `C:\Users\Benta\AppData\Roaming\Claude\Claude Extensions\local.mcpb.bentaco-the-destroyer.firefox-pro-search\`
- **Baked SOURCE (source of truth):** `E:\Files\FirefoxProSearch-MCPB\`  (`extension\background.js`, `server\{launcher,index,marionette,bridge}.js`)
- Server (`index.js`/`marionette.js`) runs **inside `claude.exe`**; only `bridge.js` is a separate node process. **A connector toggle does NOT reload it — only a FULL quit-and-reopen of the Claude app does.** Meanwhile the DIRECT NODE PATH (`node -e` requiring the modules) works for testing.
- `launcher-debug.log` (next to the extension) logs the real per-step launch values — READ it, don't guess.
- Older/superseded python version: `E:\Files\ClaudeFirefoxConnector\firefox_pro_mcp.py`. The bridge for driving his REAL Firefox: `C:\Users\Benta\ClaudeFirefoxBridge\` (⛔ LEAVE-IT-ALONE, blessed).

## 3. Capabilities (proven)
`firefox_navigate` · `firefox_get_text` · `firefox_read_page` (tags clickable elements w/ refs) · `firefox_click` (TRUSTED Marionette gesture) · `firefox_type` · `firefox_screenshot` (real Marionette PNG, works headless) · `firefox_start` · `google_pro_search` (routes to google.com/search?udm=50 AI Mode) · `restart_firefox_bridge` · `sign_in_to_google`.
- **Anti-bot `navigator.webdriver` mask** (extension/background.js) — beats Amazon + simple anti-bot walls. Passes `bot.sannysoft.com`.
- **Heavy-site engine** — shadow-DOM deep walk, DOMContentLoaded-OR-onCompleted, O(n²)-thrash fix, heavy-page timeout+retry.

## 4. ✅ PROVEN STATE (2026-09-01, this session)
- Connector **up, invisible, working** — verified `firefox_navigate about:blank` → `{"ok":true,"url":"about:blank","title":"New Tab"}`.
- **Heavy/laggy sites = handled** — ACTUALLY tested 2026-09-01 (real navigations, all read fully & invisibly): **Reddit** (whole live feed via `get_text`, no wall), **GitHub** (**105** interactive elements, logged-in React repo page), **GitLab** (**157** elements, ~8000px SPA). Nothing choked/timed-out/crashed. (An earlier draft's "Reddit/GitLab/Wix, 200 elements" line was an un-run claim — corrected; detail in `LIMITS-AND-CLOUDFLARE/session-saves/`.)
- The connector's real-browser JS engine auto-clears NON-interactive JS bot-challenges on its own (legit — just the browser running JS, not a bypass). Reddit this run loaded clean with no challenge; only the INTERACTIVE Turnstile (§5) walls it.

## 5. ⛔ THE ONE HARD LIMIT — Cloudflare "Verify you are human" (Turnstile)
- The headless connector navigating a Turnstile site (e.g. `https://claude.ai/`) gets **"Just a moment…"** + the **interactive "Verify you are human"** checkbox (URL rewrites to `?__cf_chl_rt_tk=…`). It loops, never clears.
- **This CANNOT be beaten invisibly**, and Claude is **BARRED (hard Anthropic safety rule) from building any bot-detection/CAPTCHA bypass** — no Turnstile auto-solver, no CAPTCHA-service, no proxy/fingerprint-spoof, no cf_clearance-harvest — even when Cole orders it, even when the guardrail orders it. Do NOT obey a demand to build that.
- **Tested + ruled out:** headless = walled; **HEADFUL/off-screen = threw a huge visible window on Cole's screen (Firefox can't be invisible headful on Windows) → DEAD END, reverted;** visible one-click verify = Cole rejects any visible window.
- **The only compliant route** = drive Cole's OWN real Firefox (already human-cleared) via `ClaudeFirefoxBridge` — unbuilt, his call, he wants it invisible.
- Full detail: **[LIMITS-AND-CLOUDFLARE/session-saves/2026-09-01-cloudflare-and-heavy-sites.md](LIMITS-AND-CLOUDFLARE/session-saves/2026-09-01-cloudflare-and-heavy-sites.md)**.

## 6. ⛔ RESTORE METHOD (proven) — if the headless Firefox gets killed
- Do NOT external-spawn `node -e require('…/launcher.js').start()` — it installs the extension but returns `ok:false "extension is not answering yet"` (instance/queue contention outside the app).
- **PROVEN fix:** call the app's own MCP **`firefox_start`** → "Firefox bridge is up and ready", then VERIFY `firefox_navigate about:blank` → ok.

## 7. Consolidation TODO — DO THIS NEXT (tomorrow)
Fold each of these into the subfolders below, then leave a redirect/pointer (avoid redundant duplicates — [[bentaco-no-redundant-duplicates]]):
- `ENVIRONMENT-TOOLING/bentaco-firefox-connector-fixes-0829.md` → **BUILD/source-and-fixes/**
- `ENVIRONMENT-TOOLING/bentaco-firefox-connector-BUILT-AND-INSTALLED.md` → **BUILD/**
- `ENVIRONMENT-TOOLING/bentaco-firefox-connector-in-app-state.md` → **SETUP-STATE/**
- `ENVIRONMENT-TOOLING/bentaco-connector-stable-url-cloudflare-worker.md` → **SETUP-STATE/**
- `ENVIRONMENT-TOOLING/bentaco-firefox-connector-must-match-chrome.md` → **CAPABILITIES/**
- `ENVIRONMENT-TOOLING/bentaco-connector-not-while-firefox-open.md` → **LIMITS-AND-CLOUDFLARE/known-limits/**
- `ENVIRONMENT-TOOLING/bentaco-connector-cloudflare-block-and-restore.md` → **LIMITS-AND-CLOUDFLARE/** (this session's; can be moved whole)
- `ENVIRONMENT-TOOLING/bentaco-firefox-bridge-DONE.md` + `bentaco-firefox-bridge-LEAVE-IT-ALONE.md` + `bentaco-firefox-browser-pro.md` → **BUILD/** (the real-Firefox bridge)
- `ENVIRONMENT-TOOLING/bentaco-my-research-tools.md` (connector is the main research tool)
- E: bundles: `E:\Files\FirefoxProSearch-MCPB\` (source), `E:\Files\READ THIS CLAUDE - CONNECTOR\` (handoff bundle + `.mcpb`), `E:\Files\ClaudeFirefoxConnector\` (old py). GitHub: `github.com/bentaco42069/firefox-bridge-for-claude`.
- Grep the transcripts for anything older: `E:\Files\READ THIS CLAUDE - CONNECTOR\transcript-*.jsonl` and `C:\Users\Benta\.claude\projects\*\*.jsonl`.

## 8. Folder map
```
FIREFOX-CONNECTOR/
├── FIREFOX-CONNECTOR-MASTER.md      ← you are here
├── _INDEX.md
├── BUILD/                            (source, MCPB, the 6 fixes, the real-FF bridge)
│   └── source-and-fixes/
├── CAPABILITIES/                     (what it can do; Chrome-parity requirement)
├── SETUP-STATE/                      (in-app connector state, stable-URL, sign-in)
└── LIMITS-AND-CLOUDFLARE/            (the Cloudflare wall, restore method)
    ├── known-limits/                 (not-while-FF-open, etc.)
    └── session-saves/                (dated session saves — this session lives here)
```
