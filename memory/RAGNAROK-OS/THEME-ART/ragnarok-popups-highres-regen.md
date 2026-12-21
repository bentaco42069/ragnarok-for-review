---
name: ragnarok-popups-highres-regen
description: "8/1 DONE + approved: the 127 blurry emulator/genre POP-UP wordmarks regenerated crisp at 1592px from art-book-next vector SVGs + the gold+glow recipe. Baked to source + live on .73."
metadata: 
  node_type: memory
  type: project
  originSessionId: d2bc4a71-19ba-4ab7-b95c-2597da401dd8
  modified: 2026-08-01T10:35:21.729Z
---

**The blurry emulator pop-up wordmarks are FIXED (8/1) — regenerated high-res and Cole-approved ("that looks so clean", SNES/Genesis confirmed live).** These are the big top-left system wordmark pop-ups (GENESIS/SUPER NINTENDO/etc.), NOT tiles, NOT the highlighter.

**🆕 8/1 late — HE THEN ADDED: crisp OUTLINE on ALL pop-ups (he LOVED it, "that's fucking perfect").** Recipe now (`regen_console_popups.py` = `mkpopup_final.py`): pad60, dark-separation glow (0,0,0,120)@blur12, **THICK BLACK outline** (dilate MaxFilter ow=11, subtract mask, 0,0,0,255), **bright-gold edge** (255,225,120,220 — so the outline reads even on DARK backgrounds like Genesis's fire art; without it a dark outline vanished on dark art and he caught it), see-through fill (255,214,66,135 — DO NOT make solid, he verified see-through over a rainbow bg), sheen. ALL normalized to **1500px wide (=1620 with pad)** so they render the SAME SIZE (the collection ones were rendering small because they were wider→scaled down more; theme fits by width). **Collection pop-ups (tools/music/mplayer/auto-allgames/auto-favorites/auto-lastplayed/ebook/imageviewer) use `outline_preserve()`** — resize + add outline BEHIND, then paste the ORIGINAL wordmark on top so his icons/branding (cog, Walkman+CD-dot, disks, clock, star) are UNTOUCHED (pristine originals snapshotted to `/home/builder/console_collection_orig`). ⚠️ `moto.svg` + (transiently under batch load) some SVGs fail ImageMagick — retry standalone; `moto` genuinely broken.

**The problem:** 132 of 189 console pop-ups were ≤600px wide (median 496px) → muddy/blurry when the theme scaled them up. Only 9 collection ones (tools 1210, music 2381, mplayer 2448, allgames, favorites, lastplayed, ebook, imageviewer, kodi) were sharp. The original SVGs (`console_svg_orig`) were gone.

**The fix / how to redo it (`regen_console_popups.py`, stashed in the theme package root `projects/ROCKNIX/packages/ui/themes/es-theme-alekfull-nx/`):**
- **High-res vector source = the SIBLING theme `es-theme-art-book-next`**: `.../es-theme-art-book-next/_inc/systems/logos/*.svg` (319 SVGs) covers 125/132 blurry slugs. Name-maps: `msdos→dos`(n/a), `pokemonmini→pokemini`, `snes-hacks→snes`.
- **Rasterize with ImageMagick** (device/WSL `convert`, delegate rsvg): `convert -background none -density 400 X.svg -resize 1500x out.png` → RGBA, use its **alpha as the shape mask**.
- **Gold+glow recipe** (POP-UP big, from [[ragnarok-carousel-gold-popups-done]], "bright ≠ solid"): pad 46; darkglow `(0,0,0,110)`@blur10 → gold RING (`blur6 − mask`, `255,210,70,175`) → see-through fill (`255,214,66,135`) → sheen (`255,240,170,80`, MinFilter(5) then blur2). alpha_composite in that order.
- **127 regenerated → 1592px wide**, written straight into source `theme/assets/logos/console/*.png` (ships via `package.mk cp -rf theme/*`). Originals backed up to `/home/builder/console_lowres_bak` (OUTSIDE theme so they don't ship — [[ragnarok-glob-ships-backups]]).
- **5 left low-res** (no clean vector): `alg, msdos, retroarch, vhs, wolf` — niche/utility, not systems he uses.
- **Live on .73:** staged at `/storage/ragnarok-console/` (all 189), bind-mounted over the theme console dir via `nsenter -t 1 -m -- mount -o bind` + persisted in `/storage/.config/autostart.sh`. Device `/usr` is squashfs RO → MUST bind, can't write direct.

## 🔴 OPEN (8/1 6:30am) — collection pop-up LETTERS too small vs emulators (his #1 next)
MEASURED on-screen: **SUPER NINTENDO text = 99px tall, MUSIC PLAYER = 36px** (nearly 3×). He's RIGHT, it's real. Cause: SNES/emulator logos are **compact blocks** (2 lines: name + "ENTERTAINMENT SYSTEM") so letters render big; the collection wordmarks (MUSIC PLAYER / ALL GAMES / LAST PLAYED / FAVORITES) are **one long line** so letters are small. **maxSize can't fix it** — to get MUSIC PLAYER letters to 99px the box would be ~0.8 of the screen wide (he already rejected "half the screen"). I bumped the box (music/auto-allgames 0.52, auto-favorites 0.50, auto-lastplayed 0.55 in `systems/*.xml`, bound + autostart-persisted) which helped but does NOT match SNES letter size.
**THE REAL FIX (do fresh, carefully):** re-lay-out the collection wordmarks into a COMPACT block so letters can be big — **STACK the two-word ones** ("MUSIC / PLAYER", "ALL / GAMES", "LAST / PLAYED") with the icon tucked in, aspect ~3.5 like SNES. ⚠️ The pop-up font **NotoSansDisplay-BlackItalic is NOT installed** in the theme/tree (only Nanum/OpenSans/Norse/Bebas/Homizio/Valhagreat) → do NOT re-type the text (won't match). Instead **reuse the EXISTING rendered letters**: from the pristine originals (`/home/builder/console_collection_orig/*.png`), split the wordmark at the word-gap (widest empty column) and re-stack the words vertically, keep the icon, then re-apply the outline recipe. **FAVORITES is one word** → needs its own treatment (bigger single line, or split FAVOR/ITES, ask him). Icons to preserve: Walkman+CD-dot (music), cog (tools), stacked disks (allgames), clock (lastplayed), star (favorites).

## ⚠️ ALSO OPEN 8/1: see-through slightly muted — the dark-separation glow behind the pop-ups is too strong (0,0,0,120@blur12). He said "a little less see-through, all of them." Reduce that alpha (~60) on the next regen. Keep the outline (he loves it).
- **Verify live** by `grim` on the carousel (pop-up shows for centered system); nav with `/storage/uinput_key.py`. See [[ragnarok-gamelist-highlighter-darkness3]].
