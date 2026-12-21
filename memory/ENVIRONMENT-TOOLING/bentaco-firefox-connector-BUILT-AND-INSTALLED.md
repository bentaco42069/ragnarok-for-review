---
name: bentaco-firefox-connector-built-and-installed
description: "The shareable Firefox-Pro connector IS BUILT, INSTALLED IN HIS APP, and WORKING (8/18). E:\\Files\\FirefoxProSearch-PRO.mcpb. Pro OFF by default, on/off by asking. NOT submitted yet - the form is a Google Form behind a sign-in and needs HIM."
metadata: 
  node_type: memory
  type: project
  originSessionId: ac17bd6c-b597-4420-b269-675e7dd88781
  modified: 2026-08-18T05:39:59.071Z
---

# 🦊 The Firefox-Pro connector — BUILT, INSTALLED, WORKING (2026-08-18)

**The thing he asked for from day one, finally real:** a connector anyone can install from
inside the Claude app, where every user searches with **their own Firefox and their own
Google account**. No tunnel. No Cloudflare. No local server presented as the answer.

- **Package:** `E:\Files\FirefoxProSearch-PRO.mcpb` (15 files, ~407KB)
- **Source:** `E:\Files\FirefoxProSearch-MCPB\`
- **Installed at:** `%APPDATA%\Claude\Claude Extensions\local.mcpb.bentaco-the-destroyer.firefox-pro-search\`
- **Icon:** HIS OWN ART, `C:\Users\Benta\Pictures\FIREFOX Claude AI Connector PRO.png`, copied
  byte-for-byte (sha256 verified). ⛔ He fixed the handle himself and called it PERFECT —
  never edit, crop or "improve" it.

## Proven, not claimed
Installed by him, tools appeared live in conversation, returned real AI Mode answers with
the **PRO** badge and no "Sign in" (Burj Khalifa, Mariana Trench, Eiffel Tower). Before
that, proven standalone twice: killed the Perl bridge so it could not ride existing
infrastructure → started its OWN Node bridge, made its OWN profile, carried **7 Google
login tokens**, launched its own headless Firefox, live PRO answer. Then from a FRESH
extract of the .mcpb.

## How it's built
Perl + Git Bash were ported to **Node** (Node ships with Claude; Python does NOT, and
Anthropic explicitly recommends Node). `bridge.js` (mailbox, generation fencing, 35s
redelivery reaper), `rdp-install.js` (TEMPORARY add-on over RDP → **no Mozilla/AMO signing
for anyone**), `launcher.js` (auto-detects Firefox via registry, resolves the user's own
profile from profiles.ini — nothing hardcoded), `index.js` (MCP over stdio, 7 tools, ALL
annotated read-only/destructive).

## The three bugs that mattered
1. **Cookie bug (why it wasn't Pro):** a plain copy of `cookies.sqlite` is STALE — Firefox
   keeps recent writes, including the Google LOGIN tokens, in the `-wal`. FIX = SQLite
   **online backup** via `node:sqlite`. MEASURED: plain copy → **0** login tokens; online
   backup → **all 7**.
2. **Streaming bug:** AI Mode streams its answer, so reading immediately returned the word
   "Searching". FIX = poll until the text stops growing and the spinner wording is gone.
3. **Render lag:** headless has no compositor, so heavy pages returned ~40 chars of empty
   shell. FIX = software WebRender + forced WebGL + no Fission + `--window-size=1920,1080`.
   MEASURED: Canva ~40 chars → **506 chars rendered**. Warm searches **6.4s**.

## Pro is OFF by default — his call, and he was right
*"Not everybody is paying for Google Pro AI."* So nobody is silently put into a paid mode.
`set_pro_searching` / `get_pro_searching`; the phrases are **"turn on Pro searching"** and
**"turn off Pro searching"** (symmetric, at his request). `pro.state` is deliberately NOT
shipped so nobody inherits his setting. **Every answer states which mode produced it** —
the whole 8/17 failure was searches quietly running in the wrong mode with nothing saying so.

## 🔴 NOT SUBMITTED — and it needs HIM
- Form: **https://clau.de/desktop-extention-submission** (a GOOGLE FORM behind a sign-in —
  I will not touch his credentials, so this step is his)
- **He does NOT need Team/Enterprise** — that requirement is only for REMOTE MCP servers
  going through the claude.ai admin portal. Desktop extensions use the separate form.
- Privacy: `https://github.com/bentaco42069/firefox-bridge-for-claude/blob/main/PRIVACY.md`
- Docs: `https://github.com/bentaco42069/firefox-bridge-for-claude/blob/main/CONNECTOR-README.md`
- Support: `[EMAIL REMOVED]` — all verified live (200)
- Windows only (`platforms: ["win32"]`)

## Sign-out detection (built 8/18)
He was signed out of Google without knowing, so searches silently returned free tier.
Now: the header is checked for "Sign in"; on detection it re-seeds from his live Firefox
and retries once; if still signed out it returns a loud **⚠️ NOT SIGNED IN — FREE-TIER**
banner rather than a fake Pro answer. **⛔ The connector does NOT sign him out** — confirmed.

**🔴 The fix is on disk but needs the extension toggled off/on to go live** — the
extension's server runs INSIDE a Claude.exe process and cannot be restarted from outside.

[[bentaco-firefox-bridge-LEAVE-IT-ALONE]] [[bentaco-connector-stable-url-cloudflare-worker]]
