---
name: bentaco-pc-kodi-in-ports
description: "PC RETROROK backlog (Cole 8/11, NOT now): show his CUSTOM-ART app tiles — Media Player, Library, Music, Gallery — by wiring each a backend (Kodi=media player, etc.); bake Kodi into 'ports' pre-installed. He made the art; he wants to SEE it."
metadata:
  node_type: project
  type: project
  originSessionId: e6083e7c-f698-4c40-ae79-6feb9a44ca04
  modified: 2026-08-11T11:13:17.139Z
---

**Cole 8/11 — CAPTURE, do NOT jump to it now ("just saying that's an added thing we should definitely do"):** bake **Kodi** (media player) into the PC **RETROROK** build so it ships pre-installed — everyone he'd give the installer to would love having the media player already there, zero setup.

**What he wants:**
- **Bring back the `ports` system** on PC (I removed `ports` during the earlier system-list cleanup — it needs to come back for this).
- **Clear out the default sample ports/imports** that RetroBat ships in `ports`.
- **Install Kodi INTO `ports`** "like it's supposed to be" — Kodi = a port/app entry launched from EmulationStation, which is the natural home for a non-emulator app.
- **Bake it into the installer** so it's pre-installed for whoever installs RetroRok (part of the shareable installer bundle).

**🖼️ THE REAL DRIVER (Cole 8/11) — his CUSTOM ART tiles:** He isn't chasing functionality — he **made specific Norse art for each app tile** and wants to SEE it on the carousel. All four exist in `C:\Users\Benta\Pictures\Bentacos Ragnarok OS pics\`: **Media Player** = `Media Player.png` (Odin seeing all realms through his ravens' eyes), **Library** = `Library.jpg` (scrolls with "BenTacos Ragnarok" on the back — a NEW one he made), **Music** = `music.png`, **Gallery** = `Gallery.jpg`. Art = DONE. Why they don't show = the EmulationStation rule: a tile appears only with a `<system>` entry + a real app/content behind it (theme art alone never makes a tile — verified: theme HAS ebook/library/kodi/music art; `mediaplayer`/`music`/`ebook` have NO es_systems entry, `library`/`kodi`/`ports` DO but are empty→hidden). So each needs its backend wired: **Kodi=Media Player, image-viewer=Gallery, player=Music, reader=Library** → then HIS picture shows. Same reason they show on the handheld (we built the backends there) and not PC. NOTE: `ports` is STILL in the PC es_systems (not deleted; just empty/hidden).

**Status:** backlog / definite-do, NOT started, not now. Part of the RETROROK installer work. Handheld Kodi handled separately [[ragnarok-kodi-plan]] (was "no-tile" on the OS — PC approach here is the opposite: give it a ports entry). Ties to [[bentaco-pc-retrobat-0810-fixes]] installer goal.
