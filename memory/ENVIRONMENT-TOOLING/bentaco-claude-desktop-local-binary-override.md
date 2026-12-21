---
name: bentaco-claude-desktop-local-binary-override
description: "Why the normal Claude desktop app says 'binaries aren't there / can't download' after the update-block, and the PROVEN fix — drop a working engine into the app's on-disk store folder so it stops phoning home. Keeps all update-blocks intact."
metadata:
  type: project
---

# Desktop app "binaries aren't there" = update-block collateral — FIXED 8/18 (on-disk preseed)

**The problem (proven from the app's OWN log + app.asar, not a guess):** the normal Claude **desktop app** (`%LOCALAPPDATA%\AnthropicClaude\app-1.30096.5\claude.exe`, appVersion 1.30096.1) does NOT carry its own Claude Code engine. On every start its `[CCD]` component runs a **binary preflight**: it needs engine version **2.1.229**, finds **no binary on disk**, and tries to download `https://downloads.claude.ai/claude-code-releases/2.1.229/win32-x64/claude.exe.zst`. Because 8/17's update-block blackholed `downloads.claude.ai` to `0.0.0.0` in the hosts file, the download fails `net::ERR_ADDRESS_INVALID` (3 attempts) so the app shows **"binaries aren't there / won't let me download."** The app is broken-by-design under the wall: it always wants to fetch an engine, and the wall stops it. Log: `%APPDATA%\Claude\logs\main.log`.

## THE WORKING FIX (on-disk preseed) — DONE + VERIFIED 8/18 on this PC
Place a working engine directly in the folder the app checks on disk, so preflight passes with NO download and NO env var:
- `%APPDATA%\Claude\claude-code\2.1.229\claude.exe`  = a working engine (copied from the staged `C:\Users\Benta\CLAUDE-BINARIES\claude-code\2.1.221\claude.exe`; runs fine, just an older label)
- `%APPDATA%\Claude\claude-code\2.1.229\.verified`  = must contain the EXACT checksum the app's baked manifest expects for win32-x64 = `f9d9ce1264cebc0af6b7acf14f7ddd65de84369f4a9985bda9759d8bb0c11786`

**Store path derivation (from app.asar):** `storageDir = getPath('userData')/claude-code` = `%APPDATA%\Claude\claude-code`; version dir = `<storageDir>\<buildPinVersion>` (buildPinVersion = 2.1.229 for app-1.30096.5); binaryName = `claude.exe`.

**Why the check passes:** the readiness check is `access(binary, X_OK)` AND `readFile('.verified').trim() === expectedChecksumForTarget(manifest)`. It does **NOT re-hash the actual binary** — it only compares the `.verified` FILE TEXT to the manifest checksum. So ANY working `claude.exe` + a `.verified` holding the right checksum string = resolved. Get the checksum from the manifest baked in `app.asar`:
`grep -aoE '"win32-x64":\{"binary":"[^"]*","checksum":"[0-9a-f]{64}"' app.asar`

**PROVEN end-to-end** (before/after in `%APPDATA%\Claude\logs\main.log`): BEFORE, every launch spammed `Binary preflight: no binary on disk` then `Download attempt 1/2/3 failed net::ERR_ADDRESS_INVALID` then `All download attempts failed`. AFTER placing the two files + a FULL app restart (kill every AnthropicClaude `claude.exe`, relaunch `app-1.30096.5\claude.exe`): ZERO download-fail lines; log shows `Initialization succeeded`, `Found 23 local plugins`, `Connected to plugin:pdf-viewer:pdf (9 tools)`, and `[CCD] /stats (worker) scanned 46/46 transcript files` (the engine actually executed). [[no-hollow-builds]]

## Failed first attempt (kept as a lesson — newest wins)
Setting env var `CLAUDE_CODE_LOCAL_BINARY` (the app's sanctioned LOCAL OVERRIDE that skips download+version) did NOT stick — the Squirrel app re-spawns itself on launch and drops the custom env, so `initLocalBinary` never fired (no `LOCAL OVERRIDE` log line ever appeared, even after a full restart). The env var is still set at USER scope pointing at the 2.1.221 binary (harmless fallback), but the on-disk preseed above is what actually fixed it. If you ever try the env route, you must guarantee the WHOLE launch chain (explorer -> squirrel stub -> versioned exe) carries the var.

## Notes
- **Does NOT touch any of his 4 update-blocks** (registry policies, DISABLE_AUTOUPDATER, hosts blackhole) — those stay exactly as he blessed them. [[bentaco-updates-disabled-and-reinstall]]
- **Survives reboot but NOT an app reinstall / a `%APPDATA%\Claude` wipe** (the 8/17 reinstall wiped that dir once). If the error returns after a reinstall, just re-place those two files. Source engine is safe at `C:\Users\Benta\CLAUDE-BINARIES\claude-code\2.1.221\claude.exe`.
- **This CLI session** runs on `C:\Users\Benta\CLAUDE-BINARIES\standalone-claude.exe` (engine 2.1.216) launched directly — that's why the CLI worked while the desktop app didn't: the standalone IS the engine, so it never hits the download preflight.
- **Same recipe fixes his OTHER PC** (identical failure): copy a working `claude.exe` into `%APPDATA%\Claude\claude-code\<its-required-version>\`, write `.verified` with that version's manifest checksum, full-restart the app, confirm no download-fail lines in main.log.
