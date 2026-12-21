---
name: bentaco-pc-hotkeys-full-list-reverse-engineer
description: "Cole's REAL, FULL hotkey list + the ask: reverse-engineer the handheld OS's ENTIRE RetroArch Input+Hotkey menu onto the PC, EXACTLY, every option working (mine were hollow). His list is in his archives + E:\\Files\\Ragnarok-hotkeys-FINAL.md — NOT the OS build-tree defaults (those are wrong). 3 tiers = Function(PS)/Select/Start. Select+Start pressed TWICE = exit (REAL OS default, never doubt it). Source to port = the OS input_sense daemon + rocknix-hotkey + OS retroarch.cfg in WSL."
metadata:
  node_type: memory
  type: project
  originSessionId: 72fbcbc1-c616-418e-ac62-5831570fc0b5
  modified: 2026-08-30T15:59:18.161Z
---

# 🎮 PC HOTKEYS — Cole's FULL list + reverse-engineer the OS's RetroArch menu (2026-08-28)

## ⛔⛔⛔ ARCHITECTURE — I HAD IT BACKWARDS ALL SESSION (Cole, hard correction 2026-08-30). READ THIS FIRST.
**THE SOURCE IS RETROARCH + THE SYSTEM — NOT THOR.** Cole told me "over and over": the entire input/hotkey/controller/DAEMON system is supposed to be **reverse-engineered from the OS version and built INTO the PC's RetroArch + the system**, so you change it IN RetroArch (its native home).
- **The OS version ALREADY HAS EVERYTHING built in** — every hotkey, all the daemons, WHERE every setting goes, and the **auto-DETECTABILITY of the daemons** (it "finds the daemons automatically because it's built into their code"). The job = **port that complete, working OS RetroArch+daemon system onto the PC, MISS NO SETTING**, then add our custom settings on top. Source to study = OS `input_sense`/`rocknix-hotkey`/`gptokeyb` + OS `retroarch.cfg` in WSL (paths in "THE PORT SOURCE" below).
- **THOR = ONLY THE CALIBRATOR.** Its whole point: set controls/hotkeys/timer for **ALL systems / ALL games / ALL cores / ALL standalones AT ONCE** (RetroArch alone is game-by-game; Thor does the bulk). Thor PUSHES settings into the source. **Thor is NOT the home/source of the timer or the daemon or the tiers.**
- ❌ MY MISTAKE (do NOT repeat): I made THOR the home of the idle-timer + the Select/Start tier config, and I built a NEW standalone PowerShell SDL2 daemon instead of reverse-engineering the OS's already-built daemon system onto the PC. The daemon/timer/tiers belong in the PC RetroArch + a ported-from-OS system layer; Thor only bulk-configures them. Believe Cole, port the OS's real system, don't invent a parallel one in Thor.

## ⛔ THE ASK (Cole, exact intent)
**Reverse-engineer the handheld OS's ENTIRE RetroArch Input + Hotkey/Controls menu onto the PC's RetroArch — EXACTLY, every option, every binding, actually WORKING** (his added ones were HOLLOW — binding Start+button / Select+button did nothing). "I want every button and every setting inside RetroArch on my PC to look just like the RetroArch on the OS." Also check **Game Mode** (he doesn't think the PC has it). The manual **hold-PS-to-power-off already exists (he made it) — don't redo.**

## ⛔⛔ MY FAILURES THIS SESSION — do NOT repeat
1. **I doubted the Select+Start-double-press-exit existed** — it's REAL, an OS default "from day one." NEVER question it again (it's literally in the code, below).
2. **I said "4 tiers" / kept adding L1** — Cole says **THREE tiers: Function(PS) / Select / Start.**
3. **I read him the OS build-tree DEFAULTS + the sparse `hotkeys.txt` starter maps as if they were his list.** They are NOT. His real list = `E:\Files\Ragnarok-hotkeys-FINAL.md` + his archive messages + his live handheld. ⛔ Do NOT put the OS defaults on his PC.
4. **I built hollow settings** (daemon binds that don't actually bind). NEVER report a control "added" unless it truly binds + fires.

## ✅✅ FOUND IT — Cole's REAL hotkeys, recovered 2026-08-29 (Cole confirmed "mostly the right list")
**The set he "went through every key" for = his Thor Controls dialog, session `91b8ceaa`, built 8/13 (the day Thor's controls were made).** He set them in the GUI dropdowns → saved to config → an instance read the FINAL list back at 16:16 (8/13). It is baked in `thor_calibrate.py` `HOTKEY_SCHEME` + `C:\RetroBat\user\inputmapping\controller_hotkeys.yml`. Cole CONFIRMED on 8/29 this is "mostly the right list."

### HIS FUNCTION TIER (hold PS button = the hotkey-enable, btn 5) — the confirmed saved set:
- Menu=Triangle(3) · Pause=Circle(1) · Mute=Cross(0)
- **Save state=D-Down(12) · Load state=D-Up(11)** ⚠️ every saved config agrees (Thor 8/27, controller_hotkeys.yml 8/24, handheld live-pull 8/27) — but Cole said 8/29 "save/load is different, look better." NOT resolved: the record is unanimous Save=Down/Load=Up (what he set in the dialog); if he wants it flipped it's a one-line change. Do NOT guess the flip — use HIS word.
- Slot −/+ = D-Left(13)/D-Right(14) · Fast-forward=R1(10) · Slow-mo=L1(9)
- Screenshot=L3(7) · Close content=Select(4) · Reset=Start(6) · FPS=btn20
- **AI Service=R3(8)** ← his Odin's-Eye button (Function+R3 = Odin's All-Seeing Eye after the hijack)
- Netplay host=Square(2) · Netplay chat=btn15 · Netplay watch=R2(+5)/ping=L2(+4)
- **QUIT = Select+Start, DOUBLE-PRESS** (`input_quit_gamepad_combo=4`, independent of the Function button; press-twice like the OS — Cole re-confirmed 8/29 it's a double press).

### THE OTHER TWO TIERS (Select-hold, Start-hold) = the "farther" Cole remembers — a BUILD ITEM, not lost data:
Per Cole's OWN words 8/13 16:18–16:22: **PC RetroArch has only ONE hotkey-enable button = one layer.** The OS gives 3 layers (Function+ / Select+ / Start+) via a background gamepad daemon (`rocknix-hotkey` / gptokeyb + oga_controls), NOT a RetroArch patch. So on PC the Select/Start tiers were NEVER populated — they need a **Windows gamepad-hotkey daemon** built first (works across every emulator = his universal mandate). TO BUILD: the daemon → then fill Select+ and Start+ tiers key-by-key like the Function tier. That is why the saved set "doesn't look like all of them."

### ⛔ prior wrong bakes (superseded): the "dictated 3 tiers in one sitting / echoed back on a page" theory was WRONG — no such approved 3-tier list exists on disk; he set the Function tier in the Thor dialog 8/13. The 8/07 list below = OLD reference only.

## ✅ HIS FULL LIST (typed by Cole 8/7 "RAGNARÖK HOTKEYS — COMPLETE LIST"; = `E:\Files\Ragnarok-hotkeys-FINAL.md`) — REFERENCE ONLY (see correction above)
- **Hold SELECT:** +Start(**press twice**)=Exit · +A=Pause/resume · +X=RetroArch menu · +L1=Rewind · +R1=Fast-forward(HOLD) · +R3=Netplay
- **Hold START:** +D-pad Up=Load state · +Down=Save state · +Left=Prev slot · +Right=Next slot
- **L1 = a 4th tier that IS PRESENT but EMPTY (Cole 8/28 — I first wrote the OPPOSITE, "no L1 tier"; DEAD WRONG).** RETROROK must be **EXACTLY the OS**, so the L1 tier IS brought into RETROROK and **left there** — with **NO hotkeys mapped to it.** His words: *"bring it into the OS for the PC, but not put any hotkeys on it… let it be there, I'm alright with a 4th tier."* So the tier EXISTS (part of mirroring the OS exactly); it's just empty. His **ACTIVE, hotkey'd tiers = Function(PS)/Select/Start.** The 4 things a prior instance had mapped onto L1 (Screenshot/Perf/Guides/FPS) = that instance's doing, which he declined — do NOT put them on L1, do NOT invent them onto the 3 tiers; their real home (if any) = his OS's ACTUAL config, found when reverse-engineering.
- **Hold FN:** +Up/Down=Brightness · +A=Fast-forward(TOGGLE) · +B=Mute · +X=Babel Fish(translate+TTS) · +Y=Cheats on/off · +Touch=Keyboard
- **No modifier:** D-pad Up/Down=Volume · **hold SELECT on a game (list)** = that game's options menu
- **Removed (don't set):** disk prev/next, dup screenshot, WiFi on/off, LED/power-off · **Left open:** SELECT+L2, SELECT+R2, FN+Left, FN+Right

## ✅ HIS REFINEMENTS AFTER 8/7 (archive scan; newest-info-wins)
- **8/12 (sess 5880311e):** the **PS button = the REAL RetroArch "Function button"** — RetroArch has a set-a-function-button option; turn it on so PS IS the function button, replacing fumbly double-presses (for hotkeys; the Select+Start exit double-press stays, per 8/27).
- **8/13 (sess 91b8ceaa):** **EVERY button** must be mappable — R3, L3, the **touchpad click**, L1/R1/L2/R2, D-pads, all of it. Every button on the DualSense.
- **8/27 (sess 36b3c631):** **THREE tiers = Function(PS) / Select / Start.** And **Select+Start ×2 = exit** — he LOVES it, it's real, keep it.

## 📌 CURRENT BUILD STATE (2026-08-29/30) — READ THIS, do NOT re-flail or blind-search WSL; it's all here
⛔ THE REAL TASK (Cole re-confirmed 8/30): rebuild the **ENTIRE RetroArch Input + Hotkeys + Controller menu on the PC, reverse-engineered from the OS** so PC RetroArch = OS RetroArch exactly. NOT just Thor's dialog. The OS binds + PC binds + the 5-step plan are already documented BELOW — use them; do NOT re-search WSL (wasted time doing that today when the data is right here).
**What EXISTS + is verified (files on disk):**
- **Daemon = `C:\RetroBat\system\tools\ragnarok\hotkey-daemon\ragnarok-hotkeys.ps1`** — SDL2 GameController read (fixed button numbers, no driver, SAC-safe via PowerShell host), fires via keybd_event, focus-gated to RetroBat windows, HKCU autostart. Config = `hotkeys.txt`. VkFor sends single-char/F-keys/SPACE/ESC/ENTER/TAB/BACKSPACE. Modifiers: function=5,select=4,start=6,l1=9.
- **Thor GUI (`thor_gui.py`) hotkey dialog:** Tier 1 (Function) = his confirmed 17 (`HOTKEY_SCHEME`, matches his posted list). Tier 2 (Select) + Tier 3 (Start) now hold the **OTHER** hotkeys, NOT Tier-1 duplicates (`TIER2_ROWS`=Rewind/FF-toggle/Shader±/Fullscreen; `TIER3_ROWS`=Disk±/Frame-advance/Grab-mouse) — sourced from his cfg, verified the daemon can fire each. `write_daemon_hotkeys()` (in `thor_calibrate.py`) turns Select/Start into `hotkeys.txt` on Save.
- Full RetroArch hotkey set = **57 actions** (pulled from his live retroarch.cfg 8/29) — Tier 1 uses 17; the other 40 are available for the tiers.
**What's LEFT (the 5-step plan below, NOT done):** (a) daemon DOUBLE-PRESS exit (Select+Start armed 2s → 2nd press exits) — NOT built yet; (b) set PC `input_quit_gamepad_combo=0` in retroarch.cfg so RA stops single-exiting; (c) port the FULL input/controller menu (deadzones, drivers, port binds, turbo — not just hotkeys); (d) LIVE in-game fire test (needs his controller); (e) confirm FINAL binds vs his handheld `192.168.68.88` when ON; (f) per-standalone `.gptk` coverage. ⛔ NOTHING here is baked to E: or saved-everywhere yet — Cole had not said "yes" to the tier defaults.
⛔ LESSON (today's failure): I blind-searched WSL for the OS config when it's ALREADY documented in THIS file (below). USE this record. Cole: "I asked you to learn this system before you touched it... save every bit... I went through every last bit of this with you last night."

## 🔑 THE PORT SOURCE (found in WSL — reverse-engineer FROM here, NOT the sparse hotkeys.txt)
OS build tree: `\\wsl$\Ubuntu-24.04\home\builder\aurknix-build\build.ROCKNIX-RK356X.aarch64\build\...`
- **`system-utils-/scripts/input_sense`** (543 lines) — the OS gamepad daemon = the multi-tier combos. Modifiers read from system.cfg: `key.hotkey.a`=BTN_TL(L1), `key.hotkey.b`=BTN_SELECT, `key.hotkey.c`=BTN_START, + `key.function.*`. **`RAGNAROK_EXIT_COMBO` (lines 184-202): Select+Start armed for `RAGNAROK_EXIT_WINDOW=2` sec, a SECOND press fires `/usr/bin/ragnarok-exit-emu` — the double-press exit, verbatim.** `ragnarok_pause_combo` (Select+A → `/usr/bin/ragnarok-pause-emu`).
- **`rocknix-hotkey/configs/default.gptk`** — base gptokeyb menu keymap.
- **`retroarch-*/RK356X/retroarch.cfg`** — OS RetroArch binds: `input_enable_hotkey_btn=8`(Select), `input_exit_emulator_btn=9`(Start), `input_menu_toggle_btn=2`(X), `input_load_state_btn=13`, `input_save_state_btn=14`, `input_state_slot_de/increase=15/16`, `input_rewind_btn=4`(L1), `input_toggle_fast_forward_btn=5`(R1), `input_ai_service_btn=3`(Y), **`input_quit_gamepad_combo=0`** (OFF → the double-exit is the DAEMON's job, not RetroArch's combo — that's why it "always existed").
- Per-emulator **`.gptk`** keymaps (flycast/ppsspp/drastic/etc.) for standalones — his rule: hotkeys must work in EVERY emulator, not just RetroArch [[ragnarok-hotkey-scheme]].

## 🔬 PORT GAP — PC RetroArch vs the OS (read from LIVE `C:\RetroBat\emulators\retroarch\retroarch.cfg`, 2026-08-28)
- **RetroArch natively has only ONE hotkey-enable modifier** (`input_enable_hotkey_btn`) → RA config ALONE cannot do the 3 tiers. **The 3-tier scheme (Function/Select/Start) MUST come from the DAEMON** (`ControllerIdleOff` — already holds the pad + has the 15-mapping/3-layer mechanism), replicating the OS `input_sense`. RA config carries only the single Select-tier in-game binds; the daemon does Function+/Select+/Start+ universally (every emulator).
- **PC's current live RA binds:** `input_enable_hotkey_btn=4`, `input_exit_emulator_btn=6`, **`input_quit_gamepad_combo=4`** (= Select+Start, SINGLE-press, exits), menu=3, pause=0, save=12, load=11, slot −/+=13/14, rewind=9, hold_ff=10 (screenshot/fps/reset = nul).
- **EXIT gap:** the PC exits on a SINGLE Select+Start (RA combo=4). Cole wants **DOUBLE-press** (anti-fumble) → the DAEMON handles the double-press (like the OS `RAGNAROK_EXIT_COMBO`, armed 2 s), and set RA `input_quit_gamepad_combo=0` (exactly like the OS's retroarch.cfg) so RA doesn't single-exit.
- **THE BUILD (when un-gated — ⛔ Cole gated it behind the mouse):** (1) daemon = the 3 tiers + double-exit (port `input_sense`'s combos + his `FINAL.md` binds); (2) RA `retroarch.cfg` = the Select-tier in-game binds + `quit_combo=0`; (3) L1 = the 4th tier present-but-empty; (4) EVERY button mappable; (5) works in EVERY emulator (RA + standalones via `.gptk`).

## ⏳ OPEN (resolve from his RECENT finalization or his word — do NOT guess)
- **✅ RESOLVED 2026-08-28 (Cole's word, CORRECTED — I first saved the OPPOSITE): the L1 (4th) tier IS PRESENT in RETROROK but EMPTY.** RETROROK = **EXACTLY the OS** → bring the L1 tier over and **leave it there**, but put **NO hotkeys on it** (he doesn't use it; a prior instance mapped stuff to it which he declined). ⛔ Do NOT delete/"never build" the L1 tier (that was my wrong bake) AND do NOT map hotkeys onto it — it exists, empty. His HOTKEY'D tiers = Function(PS)/Select/Start. The 4 ex-L1 tools' real placement = his OS's actual config (do NOT invent).
- **L1 & R1 are BUTTONS, not tiers** (Cole 8/28): in his list Select+L1=Rewind, Select+R1=Fast-forward(hold). They live inside a tier as buttons — part of why it's THREE tiers.
- His **live handheld** (`192.168.68.88` root/[REMOVED], [[ragnarok-device-ssh]]) has his current config — pull `/storage/.config/system/configs/system.cfg` + retroarch.cfg when it's ON to confirm the final binds. (He'll turn it on.)

## 🌐 SIDE NOTE — Wi-Fi/ethernet auto-switch = ✅ SOLVED via the WATCHER — see [[bentaco-adaptive-wifi-mic]]
⛔ **SUPERSEDED 2026-08-28:** the `fMinimizeConnections=1` note below **FAILED** (Cole tested — Wi-Fi stayed ON when ethernet was replugged; both on). The REAL fix = the **adaptive-devices WATCHER** (WinRT `Windows.Devices.Radios` radio toggle), **PROVEN both ways + Cole-confirmed working**. Full detail: [[bentaco-adaptive-wifi-mic]]. Old (failed) note kept below as history only:

### (superseded / FAILED) original note:
**FIX = the native Windows policy `HKLM\SOFTWARE\Policies\Microsoft\Windows\WcmSvc\GroupPolicy\fMinimizeConnections = 1`** (DWORD; grounded via MS Learn — "Minimize simultaneous connections": Ethernet is always preferred, Wi-Fi **soft-disconnects when ethernet is present** and **auto-reconnects when ethernet is unplugged** = BOTH directions, no script/daemon needed). **APPLIED to Cole's PC (elevated) + value read back = 1.** ⚠️ NOT yet his-eyes-proven: the actual off/on toggle confirms on his next ethernet plug/unplug — the value is verified, the live behavior is pending his physical test. **Value meanings (MS docs):** `1` = soft-disconnect Wi-Fi on ethernet, manual Wi-Fi reconnect still allowed; `3` = also blocks manually turning Wi-Fi on while wired. 🏗️ **RETROROK distribution:** the installer can set this same reg value to ship the behavior on other PCs (Cole's call — not every user may want it). Ties to [[bentaco-bt-mouse-controller-feedback]].

[[ragnarok-hotkey-scheme]] [[bentaco-pc-hotkey-daemon]] [[ragnarok-controller-function-hotkey]] [[ragnarok-device-ssh]]
