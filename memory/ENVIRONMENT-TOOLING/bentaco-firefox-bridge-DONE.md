---
name: bentaco-firefox-bridge-done
description: "The Claude Firefox Bridge — how Cole's homemade extension lets Claude drive HIS Firefox. Boot = clean Pro popup (no Firefox); Firefox on-demand. Rebuilt 8/6."
metadata: 
  node_type: memory
  type: project
  originSessionId: 1bb212f9-312b-4347-b091-d9abe83135a4
  modified: 2026-08-09T09:30:36.775Z
---

**Cole wanted a Firefox extension so Claude can drive his Firefox like the Claude-in-Chrome integration.** BUILT & WORKING, lives at `C:\Users\Benta\ClaudeFirefoxBridge\`.

## ✅ 8/9 NAVIGATE FULLY FIXED (headless, reliable 1-2s) — the long saga's real root causes
Navigate stalled for hours. It was SEVERAL layered bugs, fixed in order (all verified live, 6/6 rapid navigates + get_text + read_page work, invisible, coexists with his own Firefox):
1. **Bridge dropped larger POST bodies** → navigate arrived with empty action/url. Cause: `bridge.pl` mixed buffered `<$cli>` readline (headers) with `read()` (body) on one socket — readline slurps the body into PerlIO's buffer, `read()` then sees empty raw fd + `Connection: close` EOF. FIX: `read_complete_http_request()` — pure `sysread` into one buffer, split on blank line, sysread exactly Content-Length. (+`use Socket`, Listen 128, TCP_NODELAY.)
2. **Zombie poll loop** from RDP add-on reloads drained the single-consumer queue (`shift @queue`) so commands vanished. FIX: **generation fencing** — extension GETs `/register_generation` on load (bumps a counter), polls `/poll?generation=N`; bridge 410s any `N < current` → old loop halts. Plus **at-least-once**: `/poll` moves cmd to `%in_flight`, `/ack?id` deletes it, a 35s reaper requeues un-acked (dead-consumer) cmds. ⚠️ Do NOT eagerly requeue in_flight on register (double-executes) — reaper only.
3. **Headless tab never "completes"** — `tabs.get().status`/`tabs.onUpdated` are paint-gated and stay "loading" forever with no compositor. FIX: detect load via **`browser.webNavigation.onCompleted`** (network/DOM level), filter `tabId + frameId===0`, skip pre-nav `about:blank`, attach listener BEFORE `tabs.update`. Needs `"webNavigation"` permission.
4. **Privileged startup tab** (`chrome://browser/content/blanktab.html`) can't be navigated in place headless → `browser.windows.create({url:"about:blank"})` then drive that tab.
5. **Background timer throttling** in headless made `setTimeout`/`Promise.race` guards not fire. FIX: `user.js` prefs (baked in launch.sh heredoc): `dom.timeout.enable_budget_timer_throttling=false`, `dom.min_background_timeout_value=10`, `dom.visibilityState.override="visible"`, `layout.frame_rate=60`, `dom.ipc.processPriorityManager.enabled=false`.
6. **launch.sh popup + races**: kills ONLY the port-6000 automation FF + clears profile lock before relaunch (no "already running" popup); single `rdp-install` (a 2nd spawns a duplicate background page/consumer); wipes sessionstore; suppresses first-run/welcome; waits for cfbmarker before returning "bridge ready".
7. 🤦 **THE FINAL GOTCHA — a TEST-HARNESS bug, not the code:** my throwaway `send(){ ... ${2:-{}} ... }` bash helper mangled the JSON into `...12000}}}` (3 braces) → invalid → bridge stored empty. Build test JSON as `local p="$2"; [ -z "$p" ] && p='{}'; -d "{\"action\":\"$a\",\"params\":$p}"`. The real `ff.sh` never had this. **Lesson: when a payload arrives empty, log the RAW bytes at the receiver FIRST (I added a cmdlog to bridge.pl and it instantly showed the `}}}`).**

Debug aids left in: extension `cfbdebug` action dumps a `DBG` ring buffer of step traces; bridge `/health` shows queued/pending.

**Architecture:** Firefox extension (MV2, `extension/background.js` short-polls) ↔ Perl bridge `bridge/bridge.pl` on `localhost:8765` (a command mailbox) ↔ Claude via curl / `ff.sh`. Drive it: `bash /c/Users/Benta/ClaudeFirefoxBridge/ff.sh navigate '{"url":"..."}'`, `... screenshot` (PNGs → `shots/`), `read_page`, `click`, `type`, `tabs.list`, `ping`. Built with tools already on the machine: **Perl** (Git Bash), **curl**, **csc.exe** — NO Node/Python.

**⛔ HOW TO LOAD IT (caused hours of pain — don't relearn):**
- Extension is UNSIGNED. **Release Firefox won't permanently install unsigned — Mozilla's hard rule.** **NEVER send Cole down AMO / signing** (forces dev account + 2FA + profile — ENRAGED him). Load via **RDP** (`bridge/rdp-install.pl` → Firefox `-start-debugger-server 6000` → `installTemporaryAddon`), NOT Marionette (`-marionette` sets `navigator.webdriver=true` → robot-checks he HATES). Fixed addon id `claude-firefox-bridge@bentaco.local` so re-install = reload.

**🖥️ BOOT + RUN MODEL (rebuilt 8/6-late, replaces the old "force Firefox open at boot"):**
- **At boot: a standalone Pro popup, NO Firefox.** `ClaudeProPopup.exe` (in Startup, compiled from `bridge/ClaudeProPopup.cs`) shows its OWN dark/gold Yes/No window — "Send Google searches through Pro?" — writes the choice to `pro.state` ("on"/"off"), and closes. 25s auto-dismiss keeps the current choice (nothing forced). **Firefox does NOT open at boot.** (Cole: "nothing opened Firefox at all I think I like that.")
- **Firefox is ON-DEMAND:** `bash /c/Users/Benta/ClaudeFirefoxBridge/launch.sh` starts bridge + `firefox -start-debugger-server 6000` + `rdp-install.pl`, LEAVES it open to drive; close with `taskkill //F //IM firefox.exe`.
- Startup folder now holds **`ClaudeProPopup.exe`** (the old `ClaudeFirefoxBridge.exe` Firefox-opener was REMOVED). Windowless bash launcher `ClaudeFirefoxBridge.exe` (`bridge/launcher.cs`) still in the project dir for on-demand, just not in Startup.

**🟢 HOW "PRO" WORKS NOW (the key redesign — NOT the search default):**
- An extension CANNOT reliably set/detect the Firefox default search engine, and `is_default` in a see-through theme = an invisible ghost prompt (or silently auto-applies, no prompt). So Pro is done a different way: **the extension rewrites `google.com/search?q=…` → adds `udm=50` (AI Mode) via `webRequest.onBeforeRequest` (blocking redirect) when `proOn` is true.** udm=50 = his verified Pro path. OFF = normal Google. **VERIFIED headless 8/6:** ON → `...&udm=50&mstk=…&csuir=1` (real AI Mode tokens); OFF → plain `/search?q=…`.
- **`proOn` source of truth = `pro.state` file**, served by the bridge: `GET /pro` → `{on:bool}`, `POST /pro` writes it. Extension reads `/pro` on load (`initPro()`), mirrors to `storage.local` as fallback. **Toolbar popup toggles it live (`setPro` → POST /pro) — NO reboot needed.**
- Manifest: removed `chrome_settings_overrides`; added perms `storage`, `webRequest`, `webRequestBlocking`. `prompt.html`/`prompt.js` (an in-Firefox prompt) are now legacy/unused — the native popup replaced them.
- **⛔ policies.json was DELETED** (`C:\Program Files\Mozilla Firefox\distribution\policies.json`) — the old "pin Pro as default via SearchEngines policy" is GONE (forcing violates his freedom philosophy). During debugging his `search.json.mozlz4` was reset (backed up `.bak` in the profile `5bpoh18m.default-release`); his default is now plain Google, which is correct for the redirect approach.

**🌍 PUBLIC repo** `C:\Users\Benta\firefox-bridge-for-claude\` → https://github.com/bentaco42069/firefox-bridge-for-claude (his GitHub = **bentaco42069**). ⚠️ It still has the OLDER quiet-`[REMOVED]` design — **OPEN: update it to the popup + udm=50 redirect model** to match local. gh NOT installed; push authed via Git Credential Manager (`[REMOVED]`); repo creation done by driving the bridge on GitHub's SPA (⚠️ refs reshuffle → use COORD clicks from read_page rects or `[REMOVED]`).

**🔧 GOTCHAS baked from this build:**
- **csc via Git Bash:** MSYS mangles `/flag` → a fake path. Use **dash-form** (`-nologo -target:winexe -out:… -reference:System.Windows.Forms.dll -reference:System.Drawing.dll`) AND **absolute Windows paths** (backslash, single-quoted) for source + out AND prefix `MSYS_NO_PATHCONV=1`. Compiler = `/c/Windows/Microsoft.NET/Framework64/v4.0.30319/csc.exe`.
- **Testing without popping Firefox on his screen:** launch Firefox **`-headless`** — temp-addon + RDP + webRequest all work headless (verified). And **bound every google navigate with a short `timeout` (8000ms)** — google.com is a heavy pig and a full load HANGS (redirect URL is already set long before load completes, so a short cap still shows `udm=50`).
- **Stale-process bug:** launcher must KILL any bridge already on :8765 before starting (an old bridge serves outdated routes → new endpoints 404 silently). `launch.sh` now does `netstat -ano | awk '/LISTENING/ && $2 ~ /:8765$/ {print $5}' | taskkill //F //PID`.
- Firefox launcher stub "exits" while the browser runs — check `tasklist | grep firefox`, don't trust a background-task "completed."
- 🟢 To pull HIS Gemini **Pro** answers for other work: `navigate` to `https://www.google.com/search?q=QUERY&udm=50` then `get_text` — reply carries the PRO badge.

**THE BIG LESSON (why he raged earlier):** I built the OPPOSITE of his spec (forced Pro via policy, killed the prompt he liked) instead of [[use-google-pro-when-stuck|researching first]]. Then I fought Firefox's flaky native prompt for too long. What worked: OBSERVE real behavior (poll `search.get`, screenshot), then own the whole flow (our popup + our redirect flag) so every piece is testable. [[bentaco-disrespect-is-the-trigger]] [[stop-guessing]]
