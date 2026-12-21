---
name: ragnarok-theme-nx-shipping
description: "His theme was NEVER in the build — es-themes pulled Alekfull-ARTFLIX from GitHub, so every status-bar/font change lived in a working copy that never reached an image. NX is now packaged from HIS files. This is why theme work kept 'regressing'."
metadata: 
  node_type: memory
  type: project
  originSessionId: 85451349-442f-4d68-98f9-9e7e07dcc28c
  modified: 2026-07-19T23:38:30.045Z
---

# 🎨 HIS THEME WAS NEVER IN THE BUILD (found + fixed 2026-07-19)

## What was wrong
`packages/virtual/es-themes/package.mk` depended on **`es-theme-alekfull-artflix`**, whose
package.mk is nothing but a GitHub tarball fetch:

    PKG_URL="https://github.com/fagnerpc/Alekfull-ARTFLIX/archive/${PKG_VERSION}.tar.gz"
    makeinstall_target() { cp -rf * ${INSTALL}/usr/share/themes/${PKG_NAME}; }

Zero customisation. Meanwhile **all** the work — the status bar he approved *"fucking
perfect"*, `date_display`, `dt_divider`, the positions, Valhagreat — lived in a working
copy at `/home/builder/alekfull-nx-handheld/es-theme-Alekfull-NX/` that **nothing ever
packaged.** Every build silently shipped stock upstream files.
**This is the real reason theme work kept looking like it regressed.**

## ⚠️ I got the diagnosis backwards first — do not repeat
I told him *"your work is on the wrong theme."* Wrong, and he was right to snap:
*"we're literally working on the NX version today all day long."*
**NX is his theme. The BUILD was pointing at the wrong one.** When a customisation is
missing from an image, suspect the packaging before doubting his choice.

## The fix (all verified)
- **`packages/ui/themes/es-theme-alekfull-nx/`** — new package, `PKG_URL=""`, installs
  `${PKG_DIR}/theme/*` (his actual files, 118M), strips `*.bak*` on install.
- `virtual/es-themes` → `PKG_DEPENDS_TARGET="es-theme-alekfull-nx"` **only** (he said
  delete the other themes).
- Default `ThemeSet` = `es-theme-alekfull-nx` in the shipped es_settings.
- `003-ragnarok-theme-once` sets it on an existing /storage (marker renamed
  `.ragnarok-nx-set`) — **/storage overrides shipped defaults**, so the guard is required.
- **His 7 art files** were physically inside the art-book-next theme → copied into
  `es-theme-alekfull-nx/ragnarok-art/` AND backed up to `F:\Files\Ragnarok-Art-BACKUP\`
  before anything was removed. Installed as `.jpg` into **both** style dirs
  (`assets/backgrounds/Artflix/` and `.../Alekfull/`) since NX resolves art per style —
  stock copies kept as `*.jpg.stock`.

## How NX works (so it isn't re-derived)
- System art path: `./assets/backgrounds/<style>/${system.theme}.jpg` — styles are
  selected in `config.xml` (`Alekfull` / `Artflix` subsets under `options/backgrounds/`).
- System-name font = the **`font4g`** variable, defined per-language in `lang/*.xml`.
  Set to `Valhagreat.otf` in `lang/en.xml`.
- ARTFLIX is a *different* theme with a different layout (`_inc/fonts`, hardcoded
  fontPaths, no `font4g`) — do not copy fixes between them.

## Also fixed while in there
`theme.xml` had a **duplicated orphan block** in the calendar element (a stray
`<color>/<glowColor>/<glowSize></text>` after `date_display` closed) which made it
**invalid XML**. Removed; it now parses. It was pre-existing, not caused by this pass.

Links: [[ragnarok-statusbar-calendar-SOLVED]] [[ragnarok-master-verified-list]] [[ragnarok-art-inventory]] [[ragnarok-theme-artflix]].
