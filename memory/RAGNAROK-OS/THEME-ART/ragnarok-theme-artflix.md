---
name: ragnarok-theme-artflix
description: "Bentaco is switching the Ragnarok build to the Alekfull-ARTFLIX theme (the R40XX Pro Max theme he loved) — the plan, the status bar, and the Viking port list."
metadata: 
  node_type: memory
  type: project
  originSessionId: 7ebf0232-640f-49ba-b4aa-b3537f9c3957
---

# 🎨 THEME PIVOT — Alekfull-ARTFLIX (his R40XX Pro Max theme, he LOVES it)

Decided 2026-07-18. He wants to move OFF art-book-next onto **Alekfull-ARTFLIX** — the exact theme he ran on the **R40XX Pro Max** and loved. See the old-project memory `C:\Users\Benta\.claude\projects\C--Claude\memory\project_r40xx_pro_max.md` (line ~73) for the original tuning.

## The theme
- Repo: **fagnerpc/Alekfull-ARTFLIX** (`https://github.com/fagnerpc/Alekfull-ARTFLIX`), commit `91695b3f6d3182834d32ef50955915d0b3c50c30`, ~392MB. For BATOCERA/EMUELEC/RETROBAT — **EmuELEC is the closest cousin to ROCKNIX so it drops in**. (Base Alekfull-NX = `fagnerpc/Alekfull-NX`; ARTFLIX is the Netflix-style sibling — the one he means by "artflix".)
- **"artflix" = the `Default Artflix` systemview subset** (`./systemview/7AB.xml`). He wants it ON as the starting default. config.xml systemview options: Default Artflix / Random Box Background / Random Fanart Background / Random Video Background / Dynamic Background / Custom Background Image / Cobalto variants. Other subsets: colorset (Full HD 1080p / HD 720p / Lite 540p — note: resolution is filed under "colorset" here), iconset (many), bordercolor.
- **His carousel vision:** system ART sits full in the BACK (`<image name="art">` + `background`), the system NAME popped forward — carousel already ships `<logoScale>1.3</logoScale>`. When Vikinged, that popped name = **Nordic + English pair**.
- He loves that **All Games actually works** + every menu option does what it says (the batocera collection engine, vs art-book-next quirks). Build already ships `CollectionSystemsAuto=all,favorites,recent` (All=Mead Hall, Fav=Einherjar).

## The status bar he LOVED (all native ES components — CONFIRMED present in ROCKNIX ES)
Battery icon + **percentage**, WiFi icon, **Bluetooth** icon, the **three-line (hamburger) menu**, clock. In ROCKNIX ES these are theme-positionable elements: `BatteryTextComponent`/`BatteryIconComponent`/`BatteryIndicatorComponent`, `NetworkIconComponent`, `ClockComponent`, full Bluetooth GUI (`GuiBluetoothPair`/`GuiBluetoothDevices`). On the R40XX (ArkOS/dArkOS ES) menu+BT+battery were baked into the binary and only movable as one group via `${battpos}`; **here they're theme elements = easier**. R40XX tuned positions (starting point): wifi `pos=0.045 0.025`, battpos `0.10 0.025`, clock `clckpos=0.88 0.047`. NOTE: R40XX had NO native date/calendar next to the clock (binary strings confirmed) — if he wants a calendar, that's a custom add to verify on ROCKNIX ES.

## What's DONE (commit c718548, in the build)
- `es-theme-alekfull-artflix` package created; added to `virtual/es-themes` PKG_DEPENDS_TARGET.
- Shipped default: `ThemeSet=es-theme-alekfull-artflix` + `subset.systemview="Default Artflix"` in es_settings.cfg (fresh installs).
- His EXISTING /storage overrides that, so autostart **`003-ragnarok-theme-once`** nudges his /storage es_settings.cfg once (backs up + verifies + restores on breakage; marker `.ragnarok-artflix-set` so he can switch freely after).

## STAGE 2 — the Viking port (AFTER he confirms it renders on his screen)
Global stuff already carries over (Valhagreat font, A/B B=confirm, Perf Manager, splash). Theme-specific to redo FOR ARTFLIX (art-book-next seds do NOT apply):
- Nordic+English system names on the carousel (his bilingual lexicon → [[ragnarok-norse-lexicon]], [[ragnarok-carousel-nordic-names]]).
- His system/collection art onto ARTFLIX's art slots; his boot splash behind the carousel.
- Status-bar element positions (wifi/battery/clock) + confirm BT + hamburger show.
- Pick the right resolution subset for the RG43V panel (vertical device).
- Verify All Games + every option behaves.

## ⚠️ Compatibility caveat
ARTFLIX is a batocera/emuelec theme; ROCKNIX ES is a fork. Very likely fine (EmuELEC-close, and art-book-next needed only minor tweaks) but UNVERIFIED on-device. Shipped as default BUT art-book-next stays installed as the fallback — if artflix looks broken, UI Settings → Theme → art-book-next recovers, and he reports what broke. **Build into the disk image FIRST, then the card mirrors it — never a card-only hack (his rule).**

## 🔑 THEME DECODED — pulled off his R40XX via SSH (2026-07-19 ~3am)
**The REAL theme he wants is `es-theme-Alekfull-NX`** (capital A), NOT the fagnerpc/Alekfull-ARTFLIX repo I first shipped. "Artflix" is a **background STYLE** *inside* NX (`config.xml`: `subset="style" name="Artflix"→./options/backgrounds/artflix.xml`; other = "Alekfull"). The fagnerpc/Alekfull-**NX** GitHub repo is a dead 2022 version with NO Artflix — his came from the dArkOS/ArkOS theme ecosystem. **I was wrong 3× arguing his handheld had it; it does. Trust his device over stale repos.**
- **His copy = CUSTOMIZED** (`.wifi_icon_patched`, `theme.xml.bak/.pretest.bak`). Pulled to `/home/builder/alekfull-nx-handheld/es-theme-Alekfull-NX` (got 116M art + all XML code; the 15M it missed = art only).
- **Structure:** `theme.xml` (shared) · `systems/*.xml` (200 per-system) · `options/backgrounds/{alekfull,artflix}.xml` (styles) · `options/OS/{arkos,jelosrock}.xml` (**compatibility subset — set `jelos` for ROCKNIX, it's JELOS-based**) · `config.xml`.
- **✅ THE NAME IS LIVE TEXT** — `theme.xml`: `<text name="system_name"><text>— ${system.fullName} —</text><fontPath>./fonts/${font4g}</fontPath>`. So font IS changeable (→ Valhagreat) AND we can add a 2nd text line underneath for Old Norse. Box-art tiles are separate `console` **images** (`./assets/logos/console/${system.theme}.svg/png`, names baked in) → those stay English, untouched.
- **HIS PLAN (decided 7/19):** KEEP the theme + box art; change the name font to Valhagreat; add **Old Norse UNDERNEATH** each name (live text, per-system Norse from our lexicon [[ragnarok-norse-lexicon]] — systems use `Norse / English` slash form per [[ragnarok-carousel-nordic-names]]). Then SHOW HIM A PREVIEW before wiring (his hard rule). Build into image, don't card-hack.
- **SSH:** R40XX = `192.168.68.95`, user/pass `ark`/`ark`, dArkOS (Debian trixie). ⚠️ **Handheld FREEZES on big pulls** (131M rsync froze it 2×) — pull SMALL only (`--exclude='assets/**' --exclude='*.png/jpg/webp/mp4'` = just XML code, instant).
