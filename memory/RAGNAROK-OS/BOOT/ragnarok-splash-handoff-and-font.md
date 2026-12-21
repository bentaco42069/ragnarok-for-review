---
name: ragnarok-splash-handoff-and-font
description: "Boot splash 7/21: he LOVED it (no black lines, progress bar great). Fixed: it painted over ES after handoff. Open: wrong font, no Norse line, ES blue screen."
metadata: 
  node_type: memory
  type: project
  originSessionId: 0f1e52c0-89b8-48c0-a25d-0e942df75929
  modified: 2026-07-22T05:33:16.116Z
---

# ✅ FONTS + NORSE LINE DONE IN SOURCE 2026-07-22 (compiles; preview rendered; not yet on hardware)
The splash draws from a **baked bitmap atlas**, not a TTF — it runs before anything can load a font. There was only ONE atlas (`bootfont.h`, generated from **Valhagreat**), so **the English was rendering in the Norse display face**, exactly what he caught.
- **Generator rebuilt**: `/home/builder/rehearsal/gen_bootfont.py <font> <prefix> <cellh> <out.h>`.
- **Second atlas added**: `bootfont_en.h` (prefix `bfe_`) from **NorseBold.otf** = the ENGLISH line. `bootfont.h` (Valhagreat) regenerated with the fuller Norse charset — it was **missing `á`**. Both verified to have real INK (a glyph entry alone proves nothing; a missing glyph still has an advance width — sum the coverage bytes).
- **drawtext** gained `FONT_NORSE` / `FONT_ENGLISH` + `draw_text_font()` / `draw_text_centered_font()` / `text_width_font()` / `text_height_font()`.
- **main.c** splits the status on `|` and draws **Norse above English** (gold over near-white). No `|` = single English line, so English can never fall back into the Norse face.
- **`ragnarok-boot-progress`** now passes `"Norse | English"` for all six lines, same divider format as every menu row.
- ⚠️ **`package.mk` copies source files BY NAME** — `bootfont_en.h` had to be added to the copy list or the build dies at `#include`.
- **Norse wording built from ATTESTED vocabulary** already shipping in his 1898 strings (`Hleð`, `Geymsla`, `Skrár`, `Valmyndir`, `Leikja`, `Byggi`, `Byrja`, `Kerfi`) — not invented. `Tilbúið` is the one constructed word; **flagged to him for approval, not silently shipped.** Used `ö` not `ǫ` per the earlier Valhagreat finding.
- Preview (real draw code + real atlases, not a hand-drawn mockup): `F:\Files\Ragnarok-SPLASH-PREVIEW.png`.

# ✅ HIS VERDICT 2026-07-21 — the splash itself is RIGHT
> *"The splash screen looked great, there were no black lines, nothing. Everything that was wrong the first time is gone. You gave me that awesome progress bar, that was good."*
> *"my splash screen showing me my population of the game files that led to the carousel, that was awesome"*

**The black-streak fix is confirmed on hardware** ([[ragnarok-black-streaks-rootcause]]) and the framebuffer progress bar is a keeper. Do NOT disable `ragnarok-boot-progress.service` again.

# 🔴 FIXED — the splash was fighting EmulationStation for the framebuffer
His report: *"when ES's blue screen loaded up it didn't do anything, it came back to the splash screen and then seemed like it was acting up afterwards — those two were acting up together."*

`ragnarok-boot-progress` phase 4 did:
```sh
while ...; do es_up && break; done   # ES has started
draw 100 "Ready.  Skol!"             # ...then paint the framebuffer ANYWAY
sleep 1
```
It broke out *because ES was up*, then drew one more frame **on top of a running EmulationStation**. Two programs owning one framebuffer. **Fixed**: track `es_started`; if ES came up, `exit 0` immediately and never touch the framebuffer again. The final frame now only draws on the timeout path, so a stalled boot still ends on something sane instead of a frozen 98%.

# ⬜ STILL OPEN on the splash

## 1. WRONG FONT on the English line
`packages/tools/ragnarok-splash/sources/` draws text via **`bootfont.h` — a bitmap font compiled into the binary.** It never touches **Valhagreat**, which is why he said *"the English was not in the right font."* Fixing means getting Valhagreat glyphs into that C program (render to a bitmap header, or link a TTF rasteriser). Not a config change.

### 🔴 HIS EXACT PAIRING — I had this BACKWARDS, he corrected me 2026-07-21
> *"Incorrect. It is Valhagreat for Old Norse, and then bold Norse font for English."*

| Line | Font |
|---|---|
| **Old Norse (top)** | **Valhagreat** |
| **English (below)** | **the bold Norse font** |

I had written it as Stormning-for-Norse / Valhagreat-for-English — **wrong and reversed. Valhagreat is the OLD NORSE face.** Do not flip these again; [[ragnarok-never-substitute-his-numbers]] applies to his design choices too, not just numbers.

## 2. NO NORSE LINE — his pairing rule is violated
> *"you forgot to put the old above the English on the splash image for the boot screen"* / *"get the words above English and they both need to be in the right font"*

`main.c` draws exactly ONE line: `draw_text_centered(fb, LW/2, bary - th2 - 6, msg, GOLD, ...)`. Every status string in `ragnarok-boot-progress` is English only: "Preparing storage...", "Unpacking game system files...", "Seeding BIOS files X / Y", "Building your game menus...", "Starting Ragnarok...", "Ready. Skol!".
**Needs: Norse ABOVE English, two lines** ([[ragnarok-norse-lexicon]] pairing rule). ⚠️ **DO NOT INVENT THE NORSE.** His settled rule is literal Old Norse; get his words or show him the proposed translations first ([[show-assets-before-using]], [[NEVER-GUESS-verify-or-dont]]).

## 3. ⚠️ THE BLUE SCREEN — DO NOT "FIX" IT BY TURNING ES'S SPLASH OFF
**2026-07-22 — I nearly shipped the wrong fix.** I set `SplashScreen=false` + `SplashScreenProgress=false` to kill the blue screen. **WRONG — that deletes the thing he actually asked for.** His words:
> *"I want the progress bar to become part of the splash screen progress, show it shows all the games being populated along with the emulators, but in the splash screen progress bar."*

Those settings, together, ARE that feature:
- `SplashScreen=true` → ES draws a splash while loading
- `AlternateSplashScreen` → **HIS** fire art is what it draws (`resources/ragnarok-boot.png` — **verified PRESENT in the image, 849,622 bytes, 1024x768 RGBA**, path correct)
- `SplashScreenProgress=true` → the game/emulator population progress is reported ON that splash

**Both are now pinned TRUE.** The blue was never a missing image and never ES's splash being wrong. The real fault was `ragnarok-boot-progress` painting one more frame AFTER ES took the framebuffer (fixed above) — which made ES's splash flip back to the boot splash and the two "act up together". **Re-test the boot before touching these settings again.**

## 3b. (superseded) ES's BLUE LOADING SCREEN
He wants it gone and the progress bar carried straight through to the carousel: *"that weird part where it went to the blue screen needs to get solved so that doesn't happen anymore and is now transferred to the progress bar."* `es_settings.cfg` already sets `AlternateSplashScreen` to `resources/ragnarok-boot.png`, so something overrides it — not yet found. The handoff fix above may change the symptom; re-test before digging.

## 4. First boot went BLACK and self-restarted once before the splash
Unexplained. DDR training at 4266 is the suspect. The training log now comes out **ttyS2 @1500000** (`uart id=2`).

# 🔑 THE UNLOCK: get SSH on the device
`sshd.service` **is enabled** (symlinked into `multi-user.target.wants`); login **root / ragnarok**. WiFi radio comes up automatically (`002-ragnarok-identity`: `wifi.enabled=1`, `rfkill unblock`, `connmanctl enable wifi`) but **nothing auto-joins his SSID** — he joins once on-device and it persists. His framing, and he is right: *"getting on there, figuring out what's wrong, so you can then put it in the disk image — that's what matters."* Diagnose live over SSH, then bake into the image. Every UI bug tonight was found by inference from a chroot with no GPU, and two of them I got wrong first.
