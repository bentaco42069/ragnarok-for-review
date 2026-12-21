---
name: ragnarok-master-list-and-verification
description: "THE MASTER LIST (1,734 line items mined from all 22 archived sessions) + the verification pass against the build. Where the files are, what's verified good, what's confirmed broken, and the traps found."
metadata:
  node_type: memory
  type: project
  originSessionId: 4a5b076e-150f-48d0-b48b-146b4748c2dc
  modified: 2026-07-19T20:59:43.946Z
---

# 🗡️ THE MASTER LIST + VERIFICATION PASS (2026-07-19)

He said: *"go through the Bentaco OS work archive… read the entire OS work file FIRST… you're going to have a big ass giant list 200+ things long"* and *"between changing names and hotkeys and settings and upgrades and bug fixes and Bluetooth and charging there's a ginormous list, not tiny."* Then: **"do not stop, do not ask, go through every item and get it done."**

## Where everything is — `F:\Files\Ragnarok-MASTER-LIST\`
- **`MASTER-GRANULAR-CHECKLIST.md`** ← **THE list. 1,734 unique line items**, each with the date he asked. Sections: hotkeys/controls 125 · theme/UI/carousel 183 · charging/power 108 · BIOS/ROMs/card 143 · boot/image 98 · netplay 27 · wifi/BT 67 · emulators 40 · audio 20 · perf/OC 103 · tools/menu 42 · storage 77 · **uncategorised 701 (still real asks — mine this bucket, it holds name-changes + one-off bug fixes)**
- `MASTER-CHECKLIST.md` — the curated/organised version (16 sections, with status)
- `ALL-BENTACO-ASKS.txt` (6,061 msgs) → `ACTIONABLE-ASKS.txt` (2,872) → `by-topic/` → `distinct/` → `line-items/`
- Scripts that built it (rerunnable): `F:\Claude\work\` — extract_all_asks.py, filter_asks.py, categorize_asks.py, dedupe_topics.py, extract_line_items.py, merge_master.py

## ✅ VERIFIED GOOD against the build
ES A/B swap (`a`→btn1, `b`→btn0 ⇒ **B=confirm, A=back**) · RetroArch hotkey modifier=Select(8) · **Menu=Select+X** · **Save=Select+D-pad Down(14)** · **Load=Select+D-pad Up(13)** · slots Select+Left/Right · Kodi installed · version→kids' birthdays (7-29-15 in the ES binary) · carousel systems `ebook`/`music`/`mplayer`/`tools` present in es_systems.

## 🟢 FIXED this pass
1. **Accidental reset** — `input_reset_btn` was `0` (a lower face button beside confirm) = his 07-04 "I keep hitting reset by accident". Set to `nul` in **BOTH** `sources/RK356X/retroarch.cfg` **and** `retroarch-joypads/gamepads/rk3562-joystick.cfg`.
2. **Ride of the Valkyries + Valhalla were MISSING entirely** (0 entries; preflight FAIL "20b consent gate" wanted a file literally named `Ride of the Valkyries.sh`). Built both in MOD_TOOLS **adjacent** (his ask: "valhalla should be directly next to Ride of the Valkyrie"), registered in gamelist.xml, XML validated. Valkyries = typed-consent gate ("I UNDERSTAND") + logs consent to `/storage/.config/ragnarok-overclock-consent.log` + calls `ragnarok-perfmode valkyries`. Valhalla = mellow, no gate.

## 🔴 TRAPS (cost me real time — do not repeat)
- **The per-pad joypad autoconfig `retroarch-joypads/gamepads/rk3562-joystick.cfg` carries its OWN hotkey binds and OVERRIDES retroarch.cfg. Fix BOTH or the change silently does nothing.** (Likely explains historic "you didn't change it".)
- **Resolve button IDs through `input_x_btn`/`input_y_btn` before editing.** btn2 = X, btn3 = Y. I "fixed" menu 2→3 and BROKE it, then reverted.
- **`$VAR` inside `wsl bash -c '…'` gets eaten** → greps silently search wrong paths and you get false "MISSING" results. **Inline full paths, always.** I twice concluded things were missing that were fine.
- **His pad GUID = `1900a4dd726b333536322d6a6f797300`** (from es_input.cfg) — this unblocks the YabaSanshiro/Saturn keymap I'd said was impossible without hardware.

## ⬜ CONFIRMED OPEN / NEXT
- **Perf-Manager SLIDER TRAP** — he re-flagged it: the slider froze the machine and wouldn't let you out. Slider lives in ES patch `packages/ui/emulationstation/patches/RK356X/0100-ragnarok-menu-bg.patch` (it includes `SliderComponent.h`). **Verify the escape/trap guard — do NOT assume the old "slider-trap fix" note.**
- Same patch also carries the **menu-background** work (his "main menu is solid black, not see-through") and excludes tools/ebook/music from `mIsGameSystem`.
- Preflight FAIL: `10 rocknix-update syntax` (broken updater script breaks the ES menu) — still open.
- Menu hotkey/save/load verified only on the RetroArch side; **standalones still need their own** ([[ragnarok-hotkey-scheme]]).
Links: [[ragnarok-hotkey-scheme]] [[ragnarok-upgrade-batch-0718]] [[ragnarok-preflight-script]] [[apply-fixes-be-proactive]].
