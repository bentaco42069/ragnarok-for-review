---
name: bentaco-art-scene-spec-sacred
description: "🔴 COLE'S GAME-ART SCENE = SACRED. He has shown the exact look MANY times and is enraged when it's wrong. The composite PNG = gameplay screenshot (flush TOP, see-through LEFT/RIGHT/BOTTOM edges) + cased box art BOTTOM-LEFT + game logo BOTTOM-RIGHT, 800x600, US region unless no-US-release→country-of-origin. His THEME adds (NOT in the PNG): system/console name TOP-RIGHT + scrolling description over the box that SCROLLS UP when the text is too long to fit (Cole NEVER said "enlarge" — that was my bad wording, he corrected it 8/7). RetroBat on PC is MISSING those two theme elements (it uses es-theme-carbon) = the SUNDAY to-do. Read this before ANY art/display work."
metadata: 
  node_type: memory
  type: project
  originSessionId: 4fad30ac-c8d0-40b8-868d-e358c5a7848e
  modified: 2026-08-07T15:22:30.759Z
---

# 🔴 COLE'S ART SCENE — the exact look. SACRED. Do not ever mess it up again.

He said, furious: *"I can't believe you fucked up my art that was already done, even after I showed you multiple times what to [do]."* Treat his art as sacred. Believe him about how it looks. NEVER strip, flatten, re-scrape, or "improve" it. Before any art/display work: READ THIS, match both layers exactly, then SHOW him — his eyes rule.

## THE FULL ON-SCREEN SCENE (every game) = TWO layers

**Layer A — the composite PNG (the scrape art file, in `media/screenshots` / `media/images`):**
- Gameplay **screenshot** fills the frame, **flush/opaque at the TOP**, with thin **see-through (transparent) margins on LEFT, RIGHT, and BOTTOM** (so the carousel shows through those edges).
- **Cased box art in the BOTTOM-LEFT** corner (3D game case, correct per console), with drop shadow.
- Game **logo / wheel in the BOTTOM-RIGHT** corner, with drop shadow.
- **800×600 RGBA.** Region = **US, unless the game had no US release → its country-of-origin box** (Cole locked this 8/6).
- ✅ **BAKED 8/6 (was NOT baked = would've reverted to Skyscraper default on a fresh card):** his EXACT `[REMOVED]` (byte-verified `[REMOVED]` copy of `E:\Files\Ragnarok-Skyscraper-Bundle\skyscraper\artwork.xml` — screenshot center/top, cover left/bottom, wheel right/bottom) is now `packages/apps/skyscraper/config/artwork.xml`, installed by `packages/apps/skyscraper/package.mk` → `/usr/config/skyscraper/` → `[REMOVED]` rsyncs to `/storage/.config/skyscraper/` on first boot (`[REMOVED]` keeps user edits). Skyscraper reads `$HOME/.config/skyscraper` (HOME=/storage). `[REMOVED]` seeded = `[REMOVED]` region=us/lang=en ONLY, **NO ScreenScraper creds** (never bake his password). Backup `[REMOVED]`. So a fresh flash now scrapes NEW games in HIS art, not default.

**Layer B — rendered by his RAGNAROK ES THEME (NOT baked into the PNG):**
- **System / console NAME in the TOP-RIGHT corner.**
- **Scrolling description over the box art — it SCROLLS UP when the description is too long to fit** (from the gamelist `<desc>`).
- ✅ **VERIFIED 8/7 in the LIVE theme source** — `projects/ROCKNIX/packages/ui/themes/es-theme-alekfull-nx/theme/gamelists11.xml`, `<view name="detailed">` (ThemeSet=`es-theme-alekfull-nx`, confirmed in es_settings.cfg both source seed + built image; it's in SOURCE so it survives a clean flash):
  - **Description** = `<text name="md_description">` gold `FFE066FF`, NorseBold, `pos 0.025 0.395`, `size 0.46 0.155` → sits left, over the art. **Scrolls** via ES's native auto-scroll for long text.
  - **System top-right** = `<image name="logo">` at **`pos 0.73 0.10`** → the CONSOLE LOGO art (`./assets/logos/console/${system.theme}.svg|.png`). So it's shown as the console's **logo graphic**, NOT literal typed text (functionally = "system name top-right").
  - ✅ **The scroll IS the whole requirement — DONE, nothing to add.** Cole (8/7) NEVER asked for "enlarge/grow" — that was MY fabricated word (I wrote it into this spec; he corrected me hard). What he actually wants = the description **scrolls up when it's too long to fit**, which is exactly ES's native `md_description` auto-scroll (present + confirmed). ⛔ NEVER reintroduce "enlarge/zoom/grow" for the description.
  - 📝 Noted: in this view `md_image` is `visible=false`; the scraped composite (Layer A) displays via the theme's `art`/`md_thumbnail` element (his ~4k card art proves it renders — don't rat-hole unless he asks).

## ⏭️ SUNDAY TO-DO — "my pictures" in RetroBat (his exact ask)
RetroBat (PC) shows Layer A but is **MISSING Layer B** (name-top-right + scrolling description) because it runs **`es-theme-carbon`**, NOT his Ragnarok theme.
- FIX (SIMPLE — Cole's point 8/7, and he's RIGHT): RetroBat IS the same EmulationStation as his handheld, and Layer B is drawn by his **Ragnarok ES theme, which ALREADY EXISTS** — do NOT rebuild it (rule #1 "it's been done, use it"). Find his theme (OS build tree `/home/builder/aurknix-build/...`, the card, or the device `/storage/.config/emulationstation/themes/`), **COPY it into `C:\RetroBat\emulationstation\themes\`, and set `ThemeSet` to it in `es_settings.cfg`**. Same ES + his theme + the Skyscraper scrape (already installed on the PC) = his exact scene. That's the whole job. Sunday when credits refill (or on his go).
- ⚠️ His art FILES are NOT damaged — verified intact; only gamelist `<path>`/`<image>` prefixes were rewritten (`/mnt/f/roms/…` → `./`), each backed up `.bak-winfix`. Layer B was never in the PNG — it's theme-drawn — so it was never his file that was "lost," it's RetroBat's theme not drawing it.

📄 **DIAGRAM of the full scene (to SHOW Cole without re-explaining) — `E:\Files\Ragnarok-scrape-art-scene.svg`:** self-contained SVG (his gold `FFE066` on dark `#12131f`), plots BOTH layers from his real `artwork.xml` numbers — screenshot flush-top 760×548 w/ see-through L/R/bottom, box bottom-left, logo bottom-right (GOLD solid = in the scrape PNG); theme's system-logo top-right + description that **scrolls up when too long** (TEAL solid = drawn by theme). ⚠️ **Draw BOTH layers SOLID + "✓ confirmed"** — Cole 8/7 HATED the earlier dashed style for Layer B (he read dashed as "not sure / cut it out"); both are a SURE thing (verified in `gamelists11.xml` this session), so NEVER render Layer B dashed/tentative. ⛔ NEVER the word "enlarge" for the description (verified 0 in the file). Made + Cole-approved 8/7. Any instance can `SendUserFile` it or open it in the Browser pane — this is how a future me shows him the scene.

Links: [[bentaco-pc-retrobat-games-fix]] [[bentaco-disrespect-is-the-trigger]] [[ragnarok-0803-skyscraper-is-the-scraper]] [[bentaco-pc-retrobat-setup]]
