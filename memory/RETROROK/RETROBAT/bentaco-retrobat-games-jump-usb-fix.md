---
name: bentaco-retrobat-games-jump-usb-fix
description: "RetroBat 'All Games' count JUMPING = a game system (proven: PSX) intermittently fails its path check at ES launch because the external USB game drive (Cole's E: = ROG ESD-S1C USB SSD, exFAT) isn't awake when ES scans. ROOT: USB selective suspend was ENABLED (0x1). FIX applied+verified: disabled USB selective suspend + disk sleep (0x1->0x0). Baked to build. ⛔ GameListOnly=1 is BANNED (locks ES to the 29,465 gamelist = drops his 40k)."
metadata:
  node_type: project
  type: project
  originSessionId: 36b3c631-150c-49e5-bd51-95883cc5021c
  modified: 2026-09-02T03:18:19.591Z
---

# 🎮 RetroBat "All Games" count JUMPS — USB game drive not ready at launch (2026-08-27)

**Symptom (Cole):** the RetroBat "All Games" tile count keeps SWITCHING between launches.

**PROVEN root cause** (compared his own `es_log.txt` vs `es_log.txt.bak` = two consecutive launches): in one launch **`psx` (Sony PlayStation, game-bearing) logged "path does not exist" and dropped ENTIRELY**, present the next launch. Drive returns a CONSISTENT **40,517** files every read (6x `find`) -> NOT the drive data; it's a **launch-time readiness race**. E: = **ROG ESD-S1C = external USB SSD** (BusType USB, exFAT; Windows even holds a stale ghost device instance from unplugging). **USB selective suspend was ENABLED (0x1 AC+DC)** -> Windows sleeps/lags the USB drive -> the instant ES scans every system folder at launch, a system's path check fails -> that system drops -> count jumps. Different launches drop different systems = variable jump.

**FIX (applied + verified on his PC 2026-08-27; Cole: "fuck power saving for everything, I want my shit working properly"):** disabled **USB selective suspend** (0x1->0x0 AC+DC, confirmed by read-back) + **hard-disk sleep -> Never**. First post-fix launch (13:14) = **ZERO game systems dropped** (only empty shells hbmame/singe/ports/steam etc., which are always absent). Intermittent bug -> keep checking the log across his launches to be fully sure; one clean launch is NOT final proof.
**BAKED INTO BUILD:** `E:\es-build\ragnarok-tools\power-fix\disable-usb-powersaving.ps1` + BUILD-NOTES.txt -> RETROROK installer runs it so every machine gets it. Same USB-suspend root also underlies [[bentaco-mic-usb-suspend]] (mic) + the controller drops.

## 🔁 2026-08-29 — RE-PROVEN it STILL jumps, and the REAL fix (a drive-readiness GATE, not just power settings)
Cole reported the All-Games tile STILL jumping. Re-diagnosed with hard data:
- **The 8/27 powercfg fix IS still in place (NOT reverted):** USB selective suspend = 0x0 AC+DC, hard-disk sleep = Never (0x0), confirmed via `powercfg /q` (use the **PowerShell tool**, not Bash — Git Bash mangles the `/` args). E: = ROG ESD-S1C, Online, exFAT, Healthy.
- **Yet the bug reproduced:** compared his two consecutive `es_log.txt` vs `.bak` (04:54) — the `.bak` launch dropped **`psx` (419) + `3do` (110)** with "path does not exist"; the next launch they were back. So **disabling power-suspend is NECESSARY BUT NOT SUFFICIENT** — the USB SSD still has a brief enumeration/wake latency at the instant ES does its ONE-SHOT path check (no retry) → intermittent drop.
- **Extra gap found:** per-device USB power-off ("Allow the computer to turn off this device") is STILL ENABLED (`Enable=True`) on ALL USB Root Hubs/hubs — separate from powercfg selective-suspend. Optional extra hardening (disable per-device via MSPower_DeviceEnable / PnPCapabilities) — NOT applied live (would reset his USB mid-session); the GATE below already makes the slowness harmless.
- **✅ THE REAL FIX BUILT + VERIFIED — a drive-readiness GATE.** His launch chain (confirmed): `RetroBat.lnk → wscript ragnarok-launch.vbs → runs ragnarok-es-guard.bat HIDDEN & waits → RetroBat.exe`. Added **`C:\RetroBat\user\ragnarok\ragnarok-wait-drives.ps1`** (parses es_systems.cfg for the drive letters it references — no hardcoded paths — and polls until each is actually *enumerable*, 20s cap, 250ms) and wired it into **`ragnarok-es-guard.bat`** before `exit /b 0`. So RetroBat won't start until the game drive is ready → ES never scans a not-ready drive → psx/3do can't drop → **count can't jump.** VERIFIED: gate detects E:, runs exit 0 in ~1s when ready, never hangs; bat parses clean. **✅ MECHANISM EMPIRICALLY PROVEN (subst test): with a drive that appears 3s late, the gate BLOCKED 4113ms (held launch until the drive showed, then released); with the drive already ready it returned 853ms. So it demonstrably holds the launch until the game drive is enumerable — not "wait and see."** Runs hidden (VBS window mode 0) = no console flash. ⚠️ Intermittent bug → final proof is across several of Cole's real launches, same as 8/27. **BAKED:** live files + `E:\es-build\ragnarok-tools\drive-gate\` (wait-drives.ps1 + es-guard.bat + launch.vbs) so the installer ships the whole working chain.
**BONUS:** fixed his DualSense/Bluetooth controller-drop-in-RetroBat issue (Cole confirmed 2026-08-27: "you did fix it properly, it has not reverted").

## 🔁 2026-09-01 — USB-suspend REVERTED (Armoury Crate reinstall) → RE-APPLIED + verified
Revert audit 9/01: **only USB selective-suspend had reverted** back to `0x1` (ON) — Cole reinstalled the full Armoury Crate stack that day (~21:20–21:42), which reset the power plan. Everything else HELD (disk-sleep `0`, Fast-Startup off, `optionsmenu=full`, `input_joypad_driver=sdl2`, `ParseGamelistOnly=false`). ✅ **RESTORED** via `E:\es-build\ragnarok-tools\power-fix\disable-usb-powersaving.ps1` (run elevated, silent) → verified read-back `0x0/0x0` OFF. ⇒ this powercfg fix is **reset-EVENT-fragile** (a driver/ASUS reinstall re-enables it), NOT constant churn — **re-run the power-fix after any such reinstall.** The drive-readiness GATE (separate, primary count-jump fix) held. Also relevant to the BT mouse+controller fix → [[bentaco-bt-mouse-controller-feedback]] (its bt-fix leaves USB-suspend OFF on revert on purpose).

## HARD RULES from this (both cost trust)
- **`GameListOnly=1` is BANNED.** It locks ES to read ONLY the gamelists (29,465) instead of live-scanning -> **drops his live 40k**. Cole SHUT THE PC DOWN to stop me from doing this. NEVER flip GameListOnly to 1.
- **His LIVE count = ~40,517 and his "40k" is REAL** -- never tell him otherwise ([[bentaco-god-complex-believe-his-fix]]). My earlier "you only have 29k" was a WRONG undercount (gamelists catalog 29,465, but the live scan finds all 40,517 incl New roms + zips). 29,519 canonical = the DEDUPED-unique count; his frontends show the raw ~40,517 and that's what he lives with.

## Timer (separate, still OPEN -- Cole parked it 8/27 "another day")
Controller idle-off timer still not turning off reliably; Cole has a manual way to turn the pad off and deprioritized it. [[bentaco-pc-hotkey-daemon]]

[[bentaco-pc-retrobat-games-fix]] [[bentaco-pc-retroarch-playlists-fixed]] [[bentaco-pc-hotkey-daemon]]
