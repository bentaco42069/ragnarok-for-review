---
name: ragnarok-font4g-valhagreat-rootcause
description: "ROOT CAUSE of the \"invisible/blacked-out/runic game text all over the system, auto-changes when adding games\" — the English game-list font var font4g was Valhagreat (runic)"
metadata: 
  node_type: memory
  type: project
  originSessionId: 8e429598-b6f8-4270-962a-758383b9f079
  modified: 2026-07-30T01:15:41.724Z
---

**The system-wide text bug Cole raged about on 7/29 = ONE theme variable.**

The theme's game-list textlist font is `${font4g}`. In **`lang/en.xml` line 36** (ENGLISH ONLY) that variable was set to **`Valhagreat.otf`** — his Old-Norse *runic display* font. Every other language (es/de/fr/pt/ru/jp/zh) already pointed font4g at readable `OpenSans-SemiBold.ttf`.

Because `font4g` is the font for **every gamelist textlist** (`gamelists11.xml`) — i.e. SNES, every console, AND the collection/tool "systems" (Tools, Odin's, Rage, Favorites, Library) — every game/entry NAME on the English box was drawn in the runic font. Symptoms this produced, all from the ONE font:
- Stylized caps → looked like **runes** ("ENG"→runes, "SNES"→runes, "4"→"D").
- Glyphs Valhagreat lacks → rendered as **solid boxes = "blacked out"** or blank = **"invisible"**.
- Looked like it "changed automatically when games were added" because a new game shows its FILENAME, instantly drawn in the runic font.

It was NEVER the games, the auto-sorter (that only `shutil.move`s files, never renames — verified), the kernel, or per-system. The auto-sorter and filenames are clean ASCII.

**FIX = `font4g` Valhagreat.otf → NorseBold.otf** (his readable English display font — same one the "MUSIC PLAYER"/"LAST PLAYED" tile labels use). Applied in ALL four places 7/29:
1. Device live mount: `/usr/share/themes/es-theme-alekfull-nx/lang/en.xml`
2. Device persistent backing: `/storage/ragnarok-en.xml` (bind-mount source, survives reboot)
3. Build TRUE SOURCE: `projects/ROCKNIX/packages/ui/themes/es-theme-alekfull-nx/theme/lang/en.xml:36`
4. Build STAGING: `build.ROCKNIX-RK356X.aarch64/install_pkg/es-theme-alekfull-nx-ragnarok/usr/share/themes/es-theme-alekfull-nx/lang/en.xml:36`

**DO NOT touch the Norse system-name TITLE** — that stays Valhagreat via DIRECT refs in `theme.xml:240` (`rag_sysname_norse`) and `theme.xml:302` (`system_name`). Those are the intentional runic Old-Norse titles with NorseBold English underneath. font4g is separate (the game LIST), confirmed. [[ragnarok-bilingual-scope-and-fonts]] rule: game titles = NorseBold, which this now honors.

SSH access 7/29: box at 192.168.68.97, key auth gone → use `sshpass -p ragnarok` from WSL root (installed sshpass) with `-o UserKnownHostsFile=/dev/null` (host key changed after reflash). Bind-mounted files: edit via `cat newfile > mountpoint` to preserve inode, or edit /storage backing.

STILL OPEN after this (separate roots, NOT font4g): Rage wrongly in MAIN MENU (ES binary menu patch), giant BACK button, oversized version footer, tiny help-bar buttons, Kodi missing from carousel. See [[ragnarok-HIS-master-checklist]].
