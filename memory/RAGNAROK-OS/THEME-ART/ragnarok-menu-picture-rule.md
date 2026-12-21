---
name: ragnarok-menu-picture-rule
description: "THE menu-art rule he has repeated over and over: art follows the HIGHLIGHTED option into its window. ONLY Ride of the Valkyries + Valhalla Mode have special/changing art. Splash replaces ONLY Batocera bacteria, never menu backgrounds. Stop asking, stop reverting."
metadata: 
  node_type: memory
  type: project
  originSessionId: bd3a2492-71d4-4f93-bb23-4d10c02ec83e
  modified: 2026-07-25T03:42:38.445Z
---

# 🖼️ THE MENU PICTURE RULE — he has said this "over and over and over"

On 2026-07-23 he blew up because I kept forgetting this and kept asking about per-screen pictures like each was a separate decision. It is NOT. The rule is simple and universal:

1. **Every menu option shows its own picture when HIGHLIGHTED, and that same picture FOLLOWS the option into its window when you click it.** One picture per option, highlight → window. This is already coded: `GuiMenu::updateMenuBg()` swaps the bg on cursor move, and `GuiSettings::ragCurrentMenuArt` carries it into the opened screen (patch `0100-ragnarok-menu-bg.patch`).
2. **The picture NEVER "changes"/animates/swaps — EXCEPT the two Performance Manager modes: [[ragnarok-performance-modes]] — Ride of the Valkyries and Valhalla Mode.** Those two are the ONLY special ones.
   - ~~2026-07-24 — Performance Manager Thor picture-sequence idea~~ **CANCELED 2026-07-24 by him** ("I'm done with it I don't want it fuck it"). The image AI kept giving him only PORTRAIT Thor (832×1248), blur-fill into the wide slot looked garbage, so he dropped Thor entirely. **Performance Manager stays NORMAL** — its `performance.png` (king & queen sparring) follows highlight→window like every other option; Ride of the Valkyries + Valhalla mode keep their own perf-bg pics inside the Performance Manager. Nothing Thor was ever wired. Do NOT bring Thor back unless he asks.
   - ⚠️ **Rehearsal bug (fix next render):** `render_leadinto.sh`/tours do `cp -a sources/ragnarok-menu-bg /usr/share/ragnarok/menu-bg` — if the dest already exists it NESTS to `/usr/share/ragnarok/menu-bg/ragnarok-menu-bg/`, so ES finds no per-option art and shows the theme fallback (that's how Thor leaked). Copy the CONTENTS (`cp -a sources/ragnarok-menu-bg/. /usr/share/ragnarok/menu-bg/`) or rm the dest first. On the DEVICE the art loads fine (package.mk copies it right).
3. **His boot/fire SPLASH art replaces ONLY the Batocera "bacteria" loading/splash screens.** NEVER stamp the splash onto a menu background. (I did this to Advanced/Games and he was furious.)
4. **🔴 THE MENU PICTURE IS OPAQUE — NOT see-through.** 2026-07-24: the build shipped `mMenuBg`/`mRagBg` at `setOpacity(90)` (~35%), so the highlighted picture was a faint ghost and the CAROUSEL bled through behind it — he saw "three pictures in one / like a shadow / old All Games melding into the emulator menu." FIXED: all four opacity spots → `setOpacity(255)` (GuiMenu.cpp mMenuBg + GuiSettings.cpp ×2 + GuiTextEditPopupKeyboard.cpp mRagBg), in patch `0100-ragnarok-menu-bg.patch`. One clean picture per option, nothing behind it. Never revert to see-through.

## What this means for me
- **Do NOT ask "what picture goes on screen X" as if it's novel** — every screen just gets ITS art and it follows to the window. He's told me repeatedly.
- **Do NOT put the boot splash on menu screens.** Splash = anti-bacteria only.
- **Do NOT revert art we already picked together** (e.g. the Input völva `input.jpg`, picked 2026-07-23). He is done with the revert pattern — see [[apply-fixes-be-proactive]]. "We do not revert, we fix."
- "Games" (Games Settings menu) ≠ "All Games" (the collection). Don't confuse them — we covered it many times.

## 🔥⚔️ SPLASH SCREENS = TWO PICS, ALTERNATING (2026-07-24, he was FURIOUS I kept re-asking)
He has **two** splash pictures that replace EVERY Batocera "bacteria"/loading/splash screen in the OS, used **interchangeably, never both at once, alternating** across the spots:
1. **FLAME** = the new fire pic with the Old Norse + Rune Stone title (`ᛒᛖᚾᛏᚨᚲᛟᛊ ᚱᚨᚷᚾᚨᚱᛟᚲ ᛒᛏ ᛟᛊ` over "Bentaco's Ragnarök BT OS"). → the **VERY FIRST boot screen**.
2. **AXE/BTOS emblem** = crossed axes + Valknut (`ES Boot Screen.jpg`). → the **ES loading splash** (the ROMs/emulators-loading screen).
3. Every OTHER splash found → **alternate** flame/axe.

**Where it's wired (`projects/ROCKNIX/packages`):**
- First boot = `tools/ragnarok-splash/sources/ragnarok_logo.h` — a 640×480 RGB C array. Regenerate it from the flame PNG (`rehearsal/gen_flame_logo_header.py`). Progress bar `bary` moved 84%→66% in `main.c` so it clears the baked runes.
- ES splash = `ui/emulationstation/sources/ragnarok-splash/ragnarok-boot.png` (the axe emblem). Splash.h + AlternateSplashScreen all point here; `logo.png`/`splash.svg` redirected to it. Batocera `splash.svg`/`splash_batocera.svg` deleted in package.mk.
- Only TWO splash surfaces exist (swept RetroArch/Kodi/plymouth/ES = none else).
The flame splash PNG lives at `Pictures\Bentacos Ragnarok OS pics\Bentacos Ragnarok BT OS Splash (Norse Runes) Boot.png`. Runes = **Elder Futhark** (OS convention), his editor tofus runes so always BAKE them as pixels. See [[ragnarok-runic-names-tofu-fix]].

### ✅ FLAME FIRST-BOOT LAYOUT — FINAL (2026-07-24, dialed in over many rounds)
- **Runestone line** (`ᛒᛖᚾᛏᚨᚲᛟᛊ ᚱᚨᚷᚾᚨᚱᛟᚲ ᛒᛏ ᛟᛊ`) at the **very top tip**, **50% opacity** (he loves it there — "as high as they can go"), orange `#E0900A`, italic-slanted 0.25. English title "Bentaco's Ragnarök BT OS" stays at the bottom. This baked image = `rehearsal/make_clean_splash.py` → `FIRSTBOOT_clean.png` → `gen_flame_logo_header.py` → `ragnarok_logo.h`.
- **Progress bar** at `LH*888/1000` (down low, right above the English title, NOT on it). **No outline on the bar** (he said the bar's already visible).
- **Status text** = ONE line, side by side, `<Old Norse> / <English>` (slash divider), BOTH his orange, with a **black outline** (he loved that it made them pop). Wired in `tools/ragnarok-splash/sources/main.c` (ORANGE + `draw_outlined()` helper). Real first-boot messages come from `ragnarok-boot-progress` (e.g. "Byggi Valmyndir Leikja / Building your game menus"). He loves "Preparing your realm" but 🔴 NO MOCK WORDS — see [[ragnarok-no-mock-words]].

### ⚔️ AXE ES-SPLASH TEXT — styled to match the flame (2026-07-24)
The ES loading splash (axe/BTOS emblem) shows the **real bilingual system name** ES draws (`Himinhǫll 64 / Nintendo 64`, `Draumkast / Dreamcast`, etc. — never a mock). Restyled to match the flame: **carved NorseBold font** (`Font::get(FONT_SIZE_MEDIUM, ":/NorseBold.ttf")`), his **orange #E0900A**, **strong black outline** (glow 0x000000FF size 3), name at 0.79, **progress bar at 0.87 — right above the axe's BT/OS** (default 0.892 sat on them). Edited in `es-core/src/Splash.cpp` AND **persisted for the device via a `package.mk` sed block** (right after the Splash.h sed). Words = colour/font/outline/position only, never changed. He said "like it" on the Master System preview (`Meistarakerfi / MASTER SYSTEM`).

Related: [[ragnarok-menus-COMPLETE-SPEC]], [[ragnarok-for-his-niece-and-nephew]] (blood/skulls OK now), [[ragnarok-performance-modes]], [[ragnarok-splash-handoff-and-font]].
