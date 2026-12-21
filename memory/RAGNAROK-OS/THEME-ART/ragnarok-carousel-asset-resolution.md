---
name: ragnarok-carousel-asset-resolution
description: "How the alekfull-nx carousel resolves each system's 3 per-slug assets (background art, controller image, tile logo) — the exact paths, the default fallbacks, and how to give collections their own."
metadata: 
  node_type: memory
  type: reference
  originSessionId: 8e429598-b6f8-4270-962a-758383b9f079
  modified: 2026-07-25T05:17:55.920Z
---

# 🎠 CAROUSEL PER-SYSTEM ASSETS — 3 files, all keyed by `${system.theme}` slug

Theme root: `packages/ui/themes/es-theme-alekfull-nx/theme/`. Every system/collection screen pulls THREE separate assets by its slug. Miss one → you get the default.

1. **Background art** (fullscreen): `assets/backgrounds/{Artflix,Alekfull}/${slug}.jpg` (both style folders). His Viking art lives here. Fallback = theme default.jpg (Street Fighter).
2. **Controller image** (the pad, center-right): defined in `11/horizontal_details.xml` as `<image name="controllers">` → `./assets/controllers/${slug}.png`, **fallback `./assets/controllers/default.png` = the 8BitDo SN30 Pro**. That default is why the SAME controller showed on every collection. Give each its own: drop `assets/controllers/<slug>.png`. Plenty of real console pads exist there (snes/n64/genesis/gba/dreamcast/psx/saturn/gc/nes/psp/wii/nds/...).
3. **Carousel tile logo** (the little thumbnail in the bottom row): `options/logosets/color.xml` → `assets/logos/color_logo/${slug}.jpg`, fallback `default.png` (blank-ish). A MISSING logo = a blank tile. There is a `library.jpg` (good for ebook).

## His collection slugs (from es_systems.cfg)
`music` (Sǫngr/Music), `ebook` (Bøker/eBooks), `tools` (Tól/Tools), `mplayer` (Miðilsleikari/Media Player), `imageviewer` (Skjámyndir/Screenshots), and the auto-collections `auto-allgames` / `auto-favorites` / `auto-lastplayed`.

## CollectionSystemsAuto SETTING names ≠ theme slugs
The es_settings key `CollectionSystemsAuto` takes **`all,favorites,recent`** — NOT `allgames`/`lastplayed`. Those create systems whose THEME slugs are `auto-allgames`/`auto-favorites`/`auto-lastplayed`. 2026-07-25 I set `allgames,favorites,lastplayed`; only favorites loaded, so All Games + Last Played never appeared in the rig. Fix = `all,favorites,recent`.

## The system-view layout chain (where to edit carousel/name/controller)
`theme.xml` (status bar + bilingual system-name pair) → includes `config.xml` → `config.xml` includes `./systems/${slug}.xml` (per-system art/console/description, mostly empty→default.xml), `./options/logosets/color.xml` (tile logo), `./${ratset}/horizontal_details.xml` (**the carousel + controller image live here**, ratset=11). "controller" appears NOWHERE as a literal except here and the menu icon — grep `name="controllers"` in `11/horizontal_details.xml`.

Wiring script: `rehearsal/wire_carousel.sh`. Live capture: `rehearsal/render_collection_live.sh` (now `all,favorites,recent`). Links: [[ragnarok-no-mock-words]] [[ragnarok-art-placement-DONE]] [[ragnarok-system-names-norse-COMPLETE]].
</content>
