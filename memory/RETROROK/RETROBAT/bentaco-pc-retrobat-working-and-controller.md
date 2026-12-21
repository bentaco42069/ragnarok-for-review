---
name: bentaco-pc-retrobat-working-and-controller
description: "8/9 VERIFIED: RetroBat on Cole's PC works when launched via RetroBat.exe (NOT emulationstation.exe directly). The 'systems config invalid' dialog = ES launched direct (dbg.bat) so %ROMPATH%/env never set -> 0 systems. Fix = launch C:\\RetroBat\\RetroBat.exe. Game Gear gamelist was double-written (653->384 deduped). DualSense connects WIRELESSLY over BT, stable (36s watch, 0 flaps); single BT radio, no audio endpoints, power-save off verified."
metadata: 
  node_type: memory
  type: project
  modified: 2026-08-25T13:24:02.699Z
  originSessionId: d3bcec98-a391-4939-89a6-1794e23a9697
---

# RetroBat PC — WORKING (8/9), + DualSense wireless state

## RetroBat launch — THE fix (verified, screenshot-proven 8/9)
- **Launch via `C:\RetroBat\RetroBat.exe`** (the real entry point). It sets `%ROMPATH%`,
  regenerates `es_systems.cfg` to only systems-with-games, plays intro, launches ES right.
- **DO NOT launch `emulationstation.exe` directly.** A prior session left `dbg.bat` /
  `orchestrate*.bat` that `start` emulationstation.exe with `--home` directly. Launched that
  way, ES gets no env/rompath setup -> 0 systems with games -> the dialog Cole photographed:
  **"It looks like your systems configuration file has not been set up or is invalid."**
  es_systems.cfg itself was FINE (187KB, parsed; `System "mess" is missing...` = benign).
- The theme-error FLOOD (`!${simpleMode}`, `system.collection`, "Unrecognized unary operator")
  in es_log came from my SCRAPPED rebuild `emulationstation-rag.exe` (older ES engine, can't
  read es-theme-carbon syntax). Stock RetroBat exe (8371712 bytes, sha 4f210b84...) renders
  carbon clean. Live emulationstation.exe = the stock one (restored). rag build parked as
  `emulationstation-rag.exe` (6445056 bytes) — do NOT put it back as emulationstation.exe.
- ⚠️ CORRECTED 8/25: roms WERE Windows junctions (`C:\RetroBat\roms\<sys>` → `E:\roms\<Name>`, made 8/9 by make_links2.bat). **Cole BANNED symlinks/junctions; REMOVED ~8/22; VERIFIED 8/25 = 0 symlinks, 233 REAL folders** (es_systems points directly at E:\roms). E: = master drive; D: (GameCard) not used by RetroBat.

## Duplicate games — root cause (data, 8/9)
- Cole reported games listed many times. DATA: only **Game Gear** was duplicated — its
  `gamelist.xml` was double-written, every `<game>` twice (653 entries / 384 unique). Every
  OTHER system clean (1x). Rom folder itself clean (308 zips, no dupe files).
- **Fixed:** deduped gamelist.xml by `<path>` keep-first -> 653->384, 0 dupes. Backup saved
  `gamelist.xml.dup-backup-*`. NOTE: gamelist.xml had the **read-only attribute** set (E:
  copy artifact) — `attrib -R` first, and ES must be CLOSED (it locks + rewrites on exit).
- Cores work: es_launch_stdout showed RetroArch ran Alex Kidd (Genesis Plus GX) fine.

## DualSense wireless (BT) — verified state 8/9
- Currently paired + connected **over Bluetooth only** (BTHENUM\DEV_A0FA9C3F9FE1), Status OK.
  MAC A0:FA:9C:3F:9F:E1, VID 054C / PID 0CE6.
- **Stable:** 36s live watch = Dev=OK & HID=OK every 3s sample, 0 USB nodes, 0 BT
  connect/disconnect events in-window; only 3 BTHUSB events in 6h. Not flapping.
- **Ruled out by data:** only ONE BT radio (MediaTek Adapter USB\VID_13D3&PID_3608) — no
  dual-radio conflict. Pairing exposes only **HID + Device-ID services, NO audio endpoints**
  (no Handsfree/Headset) — so the classic "DualSense audio-service flap floods Connected"
  cause does NOT apply here. COD 0x2508 = gamepad.
- The historical "Connected" FLOOD correlated with the controller being on **USB and BT at the
  same time** (both enumerated in the prior session). BT-only now = stable. (Stated as
  correlation from the record, not asserted as the sole cause.)
- Power config VERIFIED applied: BT adapter `SelectiveSuspendEnabled=0`; `PnPCapabilities`
  blank/default (my earlier WRONG 256 is removed — see [[stop-guessing]] rule 6);
  `HiberbootEnabled=0` (Fast Startup off). Runtime flag `DeviceSelectiveSuspended=1` clears
  on a normal restart (cold init, since Fast Startup is off).
- ✅ **8/9 COLE CONFIRMED: the controller worked wirelessly INSIDE RetroBat** (his own words,
  his hands — his eyes outrank my logs). Wireless DualSense in-game = DONE/working.
- ⛔ Cole's hard rule: NEVER answer "play it wired." He wants WIRELESS. It IS wireless now.
- 🔴 **8/12 "1000 INSTANCES" / "DualSense Wireless Controller connected" FLOOD — THE DEFINITIVE FIX (found in the ARCHIVED instance, applied+verified):** ES floods stacked "DualSense Wireless Controller connected" toasts, blocking RetroBat. Cole was ADAMANT it was "dealt with" once by an instance he archived, with a Google Pro answer; it came back "after an update." ⛔ **My ghost-instance cleanup (pnputil /remove-device the 12 phantom VID_054C nodes) did NOT fix it** — the flood continued (do NOT record ghost-cleanup as the fix). **REAL ROOT (archived + Pro-verified):** the **MediaTek MT7922 BT adapter's USB selective-suspend** power-saving cycles the DualSense connection on/off; every reconnect = one ES "connected" toast → flood. The per-device registry flag ALONE doesn't hold (`DeviceSelectiveSuspended` stayed 1); ⛔ `PnPCapabilities=256` was a WRONG value an instance applied from assumption (Pro caught it). **THE FIX (proven, same mechanism as [[bentaco-mic-usb-suspend]]):** (1) GLOBAL `powercfg` USB selective-suspend = 0 (AC+DC: subgroup `2a737441-1930-4402-8d77-b2bebba308a3` setting `48e6b7a6-50f5-4782-a5d4-53bb8f07e226`); (2) on every `VID_13D3` node's `Device Parameters`: `SelectiveSuspendEnabled/EnhancedPowerManagementEnabled/AllowIdleIrpInD3/DeviceSelectiveSuspended=0` + WMI `MSPower_DeviceEnable=false`; (3) `Disable-PnpDevice`+`Enable-PnpDevice` the BT radio to re-enumerate LIVE (NOT `pnputil /restart-device` = needs reboot); (4) Cole **re-pairs the DualSense** (remove+re-add in Win BT settings) to clear corrupted pairing. Run ELEVATED via silent RunAs [[windows-silent-elevation]]. **8/12 applied + VERIFIED `DeviceSelectiveSuspended=0` on both MediaTek nodes (it actually flipped this time), radio Status=OK.** Script `scratchpad/bt-suspend-fix.ps1`. ⚠️ **A Windows/driver UPDATE re-enables selective-suspend → the flood returns** = Cole's "updated it and it came back." Make it a re-appliable Desktop fix (like the mic button, but he's OK with it for the controller). Also keep BT-only (USB+BT both breeds ghosts, separate minor issue).
- 🟢✅ **8/12 DEFINITIVE ROOT + FIX (Cole ran a Google Pro answer — THE authoritative fix):** the flood + `audiodg` high-CPU + NO-SOUND = a **Bluetooth bandwidth/profile conflict** — the DualSense mounts as a COMPOSITE (controller + **audio** = Speaker + Mic), the **MediaTek MT7922 can't hold the audio profile stable**, so `audiodg.exe` hangs handshaking it → the BT stack resets the device repeatedly (the flood) + audio engine stuck (no sound). **FIX = kill the DualSense's Bluetooth AUDIO, keep it as a controller:** (Pro Step A) Devices & Printers → Wireless Controller → Properties → **Services tab → uncheck Audio Sink / Hands-free Telephony / Wireless iAP** (keep HID checked); (Step B) `mmsys.cpl` → disable the "Wireless Controller" playback + recording devices; (Step C PERMANENT, survives updates) **`gpedit`/registry `HKLM\SOFTWARE\Policies\Microsoft\Windows\DeviceInstall\Restrictions` `DenyDeviceIDs=1` + `DenyDeviceIDsRetroactive=1` + subkey `DenyDeviceIDs\1,2,...` = the AUDIO device hardware IDs** → Windows can never install the DualSense audio again. ⚠️ Copy the REAL audio hardware ID from the device (Device Mgr → Sound → Wireless Controller → Details → Hardware Ids, a `BTHENUM\{...}` A2DP `{0000110b}` / HFP `{0000111e}` id) — it only exists while the controller is CONNECTED (do it while flooding). **8/12 APPLIED (script `scratchpad/ds-audio-block.ps1`, elevated):** set the GPO DenyDeviceIDs + Retroactive with the A2DP+HFP patterns `BTHENUM\{0000110b/111e-...}_VID&0002054c_PID&0ce6` (⚠️ controller was OFF so used the STANDARD pattern, NOT a live-grabbed id — if it still floods on reconnect, grab the exact id live + replace). HID controller class never blocked. This SUPERSEDES the ghost-cleanup + selective-suspend as the real fix (those were partial). Windows-11 + MT7922 + DualSense = documented conflict; keyless.
- 🎮✅ **8/12 DUALSENSE NOT SENSED IN RETROARCH = joypad driver was `xinput`.** A directly-BT-connected DualSense is a DirectInput/HID device (Windows shows "DualSense Wireless Controller" + "HID-compliant game controller", both Present/OK), NOT XInput → the `xinput` joypad driver literally can't see it. **FIX: `input_joypad_driver = "sdl2"`** (RetroArch → Settings → Drivers → Joypad → sdl2, then RESTART RA). sdl2 has native DualSense support AND still handles Xbox pads = safe universal choice; `dinput` is the fallback. **VERIFIED BAKED 8/12:** template `C:\RetroBat\system\templates\retroarch\retroarch.cfg` line 291 already = `"sdl2"`, and NOTHING in `retrobat.ini`/`es_settings.cfg` forces a joypad driver (grepped) → it survives RetroBat's regen. Cole set the live cfg to sdl2 and it stuck across an RA restart. **The ONLY thing that flips it to xinput is a full RetroArch "reset to defaults"** (writes xinput straight into the live file, bypassing the template until the next ES-launch regen) — a normal DualSense connect does NOT change it.

## HOTKEYS on PC RetroBat (OPEN — being wired 8/9)
- His finalized hotkey list = `E:\Files\Ragnarok-hotkeys-FINAL.md` (made 8/7 1:18PM) + memory
  [[ragnarok-hotkey-scheme]] (8/7 17:47, NEWER/authoritative). List: SELECT+START×2=exit,
  SELECT+A=pause, SELECT+X=menu, SELECT+L1=rewind, SELECT+R1=HOLD-FF, SELECT+R3=netplay;
  START+Dpad=load/save/slots; L1+A=screenshot, L1+B=perf, L1+X=guides, L1+Y=FPS;
  FN-layer=toggle-FF/mute/cheats/babelfish/brightness/keyboard.
- 🔴 **On PC/DualSense: "FN" (Function) = the PS button** (PlayStation logo btn). Cole 8/9.
  The whole FN layer rides on PS on the PC.
- 🔴 SUSPECT (verify, don't assert): PC `retroarch.cfg` has `input_enable_hotkey_btn = "20"`
  — on the handheld the modifier=SELECT=btn8. Btn 20 likely isn't a real DualSense button →
  hotkey combos dead = "not seeing all my hotkeys." Must verify DualSense's real RetroArch
  button numbers (autoconfig) BEFORE changing (rule 6). retroarch.cfg = `C:\RetroBat\emulators\retroarch\retroarch.cfg`.
- PERSISTENCE: RetroArch CORES all read one retroarch.cfg (covers most systems). STANDALONE
  emus (Flycast/PPSSPP/Dolphin/etc.) each need own keymap — the "daemon" Cole heard = the
  HANDHELD's `input_sense`; on PC RetroBat's own launcher writes per-emu configs. Standalone
  hotkey coverage on PC = separate open item. [[ragnarok-hotkey-scheme]]
- ⚠️ Cole's theory: adding hotkeys "locked my shit up" — DON'T dismiss; a bad enable_hotkey
  modifier or overloaded SELECT can break input. Verify the config is sane.

## 🔴 8/9 PM — THEME/BILINGUAL/CLOCK/WIFI/FRENCH/BIOS + RetroBat 8.2 (big session)
- **⛔ HARD RULE (Cole raged repeatedly): NEVER launch RetroBat / open ANY window on his
  screen while he's working.** "Keep going" = keep doing FILE work, NOT launch. He opens/views
  RetroBat himself. Do all edits in files; only launch+screenshot if he EXPLICITLY says show me
  now AND isn't mid-something. The see-through window mod + Firefox on top also make screenshots
  unreliable anyway.
- **Handheld is now `192.168.68.101`** (was .73). SSH root/[REMOVED] via **WSL sshpass**
  (git-bash has NO sshpass): `wsl -e bash -lc "sshpass -p ragnarok ssh root@192.168.68.101 ..."`.
- **RetroBat updated 8.1.2 → 8.2** (his in-app updater was slow; I downloaded the official
  installer from GitHub `RetroBat-Official/retrobat/releases/download/8.2.0/RetroBat-v8.2.0-stable-win64-setup.exe`,
  ~1.9GB, sha256 `f07a59cd…3717ee` verified, he ran it). The update RESET es_settings (theme,
  netplay, bezel) — re-apply after any update.
- **NX THEME wasn't showing in the picker** = it was in `emulationstation\themes\` but RetroBat 8.2
  scans `emulationstation\.emulationstation\themes\` (where carbon lives). Copied it there +
  `ThemeSet=es-theme-alekfull-nx`. Installed copy IS his customized Ragnarok theme (gold FFE066,
  gamelists11 byte-identical to WSL `es-theme-alekfull-nx-ragnarok`).
- **🔴 BILINGUAL SYSTEM NAMES root cause (my research, Pro got it WRONG):** theme's name elements
  read `${system.fullNameNorse}` + `${system.fullNameEnglish}` — CUSTOM vars that only exist in his
  handheld's PATCHED ES (splits `<fullname>` "Norse / English" so each half gets its own font:
  Valhagreat/NorseBold). RetroBat STOCK ES doesn't create them → blank names. **FIX: repointed all
  4 name elements (theme.xml ~239/262/299/314) to `${system.fullName}`** (standard, = es_systems
  fullname; carbon uses it too) + hid the split-half + divider elements. One font (NorseBold),
  bilingual shows. Two-font split needs the ES source patch (rebuild only).
- **Bilingual names DATA:** ran his `apply-norse-names.py` + `ragnarok-system-names.tsv` on
  `es_systems.cfg` (copied both to `C:\RetroBat\system\scripts\`), + added 8 ALIAS lines to the tsv
  for RetroBat's verbose names ("Super Nintendo Entertainment System"→"Stórr Himinhöll / Super
  Nintendo", "Megadrive - Genesis"→"Mikill Drif / Mega Drive", Master System/32X/Jaguar/Lynx/FBNeo).
  es_systems.cfg does NOT regenerate on plain launch (mtime unchanged across launches) → edits persist.
- **🟢🔴 BILINGUAL MENUS — DEFINITIVE mechanism (READ es-core/src/LocaleES.cpp #else WIN32 branch;
  source at C:\es-build\es-stable):** RetroBat's WINDOWS ES does **NOT use gettext or .mo** — it has
  its own `.po` TEXT parser (`EsLocale::checkLocalisationLoaded`) that reads
  `resources/locale/<lang>/LC_MESSAGES/{emulationstation2.po, es-features.po}` DIRECTLY. **My earlier
  `.mo` work was USELESS — the engine never reads .mo on Windows.** AND there's an **en_US BYPASS:**
  `mCurrentLanguage` defaults to `"en_US"`; `checkLocalisationLoaded()` early-returns WITHOUT loading
  when language==en_US → every string stays raw English. `system.language` = the es_settings.cfg
  `<string name="Language">` value (verified SystemConf.cpp: `name=="system.language"`→`"Language"`;
  GuiMenu.cpp:1004 sets it). **THE FIX (all in place, no rebuild):** set `Language=en_GB` (NON-en_US →
  bypasses the block, loads the catalog) + put BILINGUAL **`.po`** (not .mo) for BOTH
  `emulationstation2.po` (menus, 774) AND `es-features.po` (option/emulator lists, 46) in
  `resources/locale/en_GB/LC_MESSAGES/` + copy theme `lang/en.xml`→`lang/en_GB.xml` (descriptions load
  by same lang code) + `LanguageDetection=0`. Scripts: `build_bilingual_locale.py` + `build_esfeatures.py`
  (scratchpad); source strings = 882 bilingual pulled from handheld binary (⚠️ PYTHON UTF-8 extract, NOT
  ascii `strings` which TRUNCATES multibyte Í/Þ/ð). ⚠️ Pro was WRONG twice (said gettext/.mo; invented a
  retrobat.ini "Language" key — only LanguageDetection exists; pushed a risky read-only hack — unneeded).
- **⚠️ HOME env var trap (RetroBat forum t2558):** ES honors a Windows `HOME` env var OVER its `--home`
  arg. HOME is NOT persistently set on Cole's PC (registry User+Machine empty) so his DESKTOP launches
  read the correct `.emulationstation` folder. BUT **Git Bash sets HOME=/c/Users/Benta in MY shell**, so
  when *I* launch RetroBat via the Bash tool, ES reads config from `C:\Users\Benta\.emulationstation`
  (wrong/empty) → my verification launches were UNRELIABLE. To test-launch correctly, unset HOME first.
- Two-font Norse/English SPLIT, live SSH/BT icons, runic-glyph fallback = compiled-in only (need the ES
  rebuild). ES rebuild DONE once (C:\es-build, 24/30 patches compiled, runic+live-icons in) but its
  scraper-menu patch CRASHES on Windows (Linux `system()` call) → reverted to stock. Fix = ShellExecuteA
  in GuiMenu.cpp then rebuild. Scraper meanwhile = desktop shortcut "Ragnarok Scrape All.bat".
- **CLOCK/DATE:** `${todaydate}` var (date_var.xml) only filled by a handheld script → on PC blank
  `%d %b %Y`. Wrote `C:\RetroBat\system\scripts\ragnarok-statusdate.ps1` (writes real "dd MMM yyyy"
  into date_var.xml; scheduled-task register needs admin — do at-logon another way). `ClockMode12=true`
  (AM/PM). Clock group compact in the corner (theme.xml date=0.879 / divider=0.888 / clock=0.980,
  right-origin). Cole is PICKY: compact + in the corner, matching his handheld "04 Aug 2026 /02:50 PM".
- **WIFI icon** wasn't drawing: theme uses engine `networkIcon` but needs `ShowNetworkIndicator=true`
  in es_settings (was unset). Set → shows. Live SSH/BT icons = compiled ES patch (rebuild only).
- **FRENCH RetroArch fix:** `retroarch.cfg` `user_language = "2"` (French) → `"0"` (English) +
  `retrobat.ini LanguageDetection=1→0` so it can't re-detect. `C:\RetroBat\emulators\retroarch\retroarch.cfg`.
- **🎮 BIOS AUDIT (bios_local.json `C:\RetroBat\system\modules\rb_gui\`, md5-verified):** the REAL
  breakage = **`neogeo.zip` WRONG md5** (`00dad01a`, needs `dffb72f1` — breaks Neo Geo + Neo Geo CD,
  they share it) + **Dreamcast `dc\dc.zip` MISSING**. Also missing: neogeocd neocdz.zip, jaguar,
  atari7800 hi-score, mastersystem (optional), ngpc (optional). CORRECT `neogeo.zip` (dffb72f1) is at
  `E:\roms\bios\neogeo.zip`. `bios_fix.py` (scratchpad) indexes his bios sources by md5 + copies
  correct ones into `C:\RetroBat\bios`. SNES/NES/Genesis/N64/PSP/GG need no bios.
- **⚠️ NETPLAY keys DON'T persist:** `global.retroarch.netplay_public_announce/nat_traversal/
  use_mitm_server=false` get DROPPED from es_settings on every RetroBat launch (it rewrites the file).
  Need to apply them in retroarch.cfg directly or a RetroBat config that survives. OPEN.
- **RUNIC tofu:** theme ships no NotoSansRunic; runic-only names (jaguar `ᛃᚨᚷᚢᚨᚱ`) render blank on
  stock ES (handheld had `ragnarok-font-fallback.py` compiled). Most used systems = Latin Norse, fine.
- **ALL portable for the shareable friend install** (Cole's goal: "Ragnarok on his PC"): theme, the
  .mo, apply-norse-names.py+tsv, statusdate.ps1, es_settings — all bundle-able. [[bentaco-pc-retrobat-scraper-build]]

Related: [[stop-guessing]] [[research-not-speculate]] [[ragnarok-hotkey-scheme]] [[ragnarok-newpc-drive-map]] [[bentaco-pc-seethrough-windows]] [[ragnarok-system-names-norse-COMPLETE]] [[gamecard-bios-state]]
