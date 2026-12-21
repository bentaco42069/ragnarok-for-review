---
name: bentaco-pc-gamemode-vrr-allm-build
description: "PC RETROROK: Game Mode + VRR + ALLM must be BAKED INTO THE BUILD (not a personal-PC tweak), auto-engaging when a game launches, buttons REAL. Includes the RetroArch settings-RESET root cause + fix."
metadata:
  node_type: memory
  type: project
  originSessionId: e6083e7c-f698-4c40-ae79-6feb9a44ca04
  modified: 2026-08-11T09:41:43.446Z
---

**Cole's ask (8/11):** He wants **Game Mode + VRR + ALLM** working on the PC build — NOT as a one-off toggle on his personal machine, but **part of the RETROROK OS/installer for the PC**, so they **turn on automatically when a game launches** (same idea as the handheld), and the **buttons/toggles are REAL and actually work** (his complaint: programs "say things turn on and then don't"). Handheld parallel: FeralInteractive GameMode daemon + HDMI content-type=GAME + FreeSync-over-HDMI patches, armed on game launch via runemu [[ragnarok-gamemode-baked]] [[ragnarok-hdmi-out-rk628-and-content-type]] [[ragnarok-freesync-vrr-hdmi]].

**🔴 RETROARCH SETTINGS-RESET ROOT CAUSE (why NOTHING he sets sticks — REMEMBER THIS):** RetroBat **regenerates the live `C:\RetroBat\emulators\retroarch\retroarch.cfg` from the TEMPLATE `C:\RetroBat\system\templates\retroarch\retroarch.cfg` on launch.** So any change Cole makes in the RetroArch UI is **wiped on the next launch** unless it's baked into the TEMPLATE. This is the same root cause as every other "revert." **FIX PATTERN: bake persistent settings into the TEMPLATE, not the live cfg.** (Broader job still open: make ALL his RetroArch settings persist = template-based; his scanned playlists + "show config files" + core mappings all got reset — the freeze/persist layer.)

**✅ DONE 8/11 — VRR button made real in the build:** template shipped `vrr_runloop_enable = "false"` (line ~3386) → forced VRR off every regen → his click could never stick. Set to **`"true"` in the TEMPLATE** so it survives the reset and ships with the product. (Live regenerates → true on next RetroBat open.)

**✅ DONE 8/11 — HIS RETROARCH HOTKEYS + MENU-SHOW baked into the template (persist fix applied):** Cole hand-set up his RetroArch hotkeys + turned on menu options that weren't showing (Save Current Config). I diffed live vs template and baked **69 keys into the TEMPLATE** = his **48 `input_*` hotkeys** + the **menu-show toggles** (content_show_*, menu_show_*, settings_show_*, quick_menu_show_*, desktop_menu_enable) + rewind_enable/savestate_auto_index. Backup `retroarch.cfg.pre-hotkeybake`. **DELIBERATELY LEFT ALONE** (he said he had NOT done graphics/drivers — "nothing else"): all `video_*`/`audio_*`/`crt_*`/aspect/viewport/user_language/menu opacity/timedate/netplay/cheats = kept RetroBat's template values (those diffs were RetroArch's own save-defaults, NOT Cole's changes — do NOT treat as his, and NEVER say "somebody set them," he sets his own settings). Baseline snapshot: `scratchpad/retroarch.cfg.BASELINE`. So his hotkeys/menu survive the reset now; graphics still to come from him.

**Actual PC state checked 8/11 (read-only):** RetroArch `vrr_runloop_enable`=false→now baked true; Windows Game Mode (`HKCU\...\GameBar\AutoGameModeEnabled`)=not set (Win11 default-on but not locked); Windows VRR (`HKCU\...\DirectX\UserGpuPreferences\DirectXUserGlobalSettings`)=absent = OFF.

**TODO to finish (the "auto-on when a game launches", baked into the installer — build on his GO):**
- **Windows Game Mode ON** at install: `HKCU\Software\Microsoft\GameBar` `AutoGameModeEnabled=1`.
- **Windows VRR ON** at install: `DirectXUserGlobalSettings` = `VRROptimizeEnable=1;SwapEffectUpgradeEnable=1;` (the Settings→Display→Graphics "Variable refresh rate" toggle).
- Do it in the RETROROK **Inno Setup `[Code]` ssPostInstall** block (windowless — NOT a PowerShell .bat, Cole hates window flashes) so it ships for everyone [[bentaco-pc-seethrough-windows]]. Installer plan: `E:\Files\Ragnarok-PC-Installer-Thor-BLUEPRINT.md`.
- **ALLM** = auto-negotiated by the GPU/driver over an HDMI 2.1 display when a fullscreen game runs — no Windows toggle; depends on the connected TV/monitor supporting it.
- **AMD FreeSync** (ROG Flow Z13 = AMD Radeon) = **AMD Software: Adrenalin → Display → AMD FreeSync ON** + the monitor/TV's own VRR/FreeSync setting. Driver/display-side — can't be flipped headlessly; point Cole to it.
Ties to the RETROROK installer bundle + the broader RetroArch-settings-persist fix. NEVER just tweak his personal Windows as the deliverable — it goes in the BUILD.
