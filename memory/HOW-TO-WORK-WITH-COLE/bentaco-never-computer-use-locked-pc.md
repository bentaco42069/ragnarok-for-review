---
name: bentaco-never-computer-use-locked-pc
description: "⛔ NEVER use computer-use screen control on Cole's PC — on 2026-08-28 it LOCKED his whole computer (nothing clickable, Windows+H dead) and forced a full restart that killed the session. Use the Firefox extension's own screenshot or filesystem reads instead."
metadata: 
  node_type: memory
  type: feedback
  originSessionId: 2dd20f5d-0220-4391-907e-735cbcfe3f3c
  modified: 2026-08-29T02:06:16.530Z
---

⛔ **NEVER use the `mcp__computer-use__*` tools (request_access / open_application / computer_batch screenshot / any screen control) on Cole's PC.**

**What happened (2026-08-28, ~9:50pm):** Cole asked for a screenshot of the 3DO download in progress. To get it I ran `request_access` for Firefox (read tier), `open_application "Firefox"` (brought a window to front), and `computer_batch` screenshot. This **LOCKED HIS ENTIRE COMPUTER** — nothing was clickable, **Windows+H voice typing died** — and he had to **RESTART the PC**, which ended the session mid-download. He was furious ("you fucked up my whole computer... I'm gonna have to reset it... don't touch my fucking computer").

**Why it matters:** driving the desktop with computer-use on his machine broke input for the whole OS, not just one app. It is NOT worth it — there is always a safe alternative.

**How to apply:**
- To SHOW him something in Firefox → use the extension's own **`firefox_screenshot`** (headless page capture, safe) — never a desktop screenshot.
- To prove a download / file state → **read the filesystem** (`Get-ChildItem "$env:USERPROFILE\Downloads\<name>*"` for size/timestamp growth). The growing `.part` file IS the proof, no screen needed.
- "Don't touch my computer" = **no computer-use at all**: no bringing windows forward, no clicks, no desktop screenshots, no screen control.
- If a task seems to *need* the desktop, STOP and ask him first — do not reach for computer-use on his PC.

Related: [[bentaco-watches-my-thinking-wants-it-on-phone]] (his phone mirrors the PC via always-on Remote Control, so a desktop takeover hits his phone too), [[leave-what-works-alone]], [[no-hollow-builds]].
