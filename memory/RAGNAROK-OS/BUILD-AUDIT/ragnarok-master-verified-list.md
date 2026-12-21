---
name: ragnarok-master-verified-list
description: "THE list: F:\\Files\\Ragnarok-MASTER-LIST\\MASTER-VERIFIED.md — 272 items in 11 categories, every one checked in Ubuntu against the real build. Regenerate with F:\\Claude\\work\\verify_master.py. 257 working / 5 not / 10 device-gated."
metadata: 
  node_type: memory
  type: project
  originSessionId: 85451349-442f-4d68-98f9-9e7e07dcc28c
  modified: 2026-07-19T23:37:57.953Z
---

# ⚔️ THE VERIFIED LIST — 272 items, 11 categories, all checked in Ubuntu

**List:** `F:\Files\Ragnarok-MASTER-LIST\MASTER-VERIFIED.md`
**Generator:** `F:\Claude\work\verify_master.py`
`wsl -d Ubuntu-24.04 -u builder bash -c "python3 /mnt/f/Claude/work/verify_master.py"`

Spine = his `F:\Files\Ragnarok-Master-Checklist.md` (A–Q) + everything since.
**257 ✅ · 5 ❌ · 10 🔬 device-gated.**

| Category | |
|---|---|
| BUILD & BOOT | 13/16 |
| BRANDING & NAMES | 60/62 |
| THEME, ART & FONTS | 33/34 |
| CONTROLS | 28/29 |
| BLUETOOTH | 12/14 |
| POWER & BATTERY | 14/15 |
| PERFORMANCE | 9/10 |
| EMULATORS, BIOS & GAMES | 21/22 |
| TOOLS MENU | 41/43 |
| HIS WISHLIST | 7/8 |
| PROCESS & INTEGRITY | 19/19 |

**He asked for categories because things were scattered** — Bluetooth was split three
ways, naming across four sections. Group by what a thing IS, never by when it was worked on.

## ❌ THE 5 LEFT
1. **armclk** — kernel-owns-CPU-clock patch not in the device tree
2. **Aðalvalmynd in the ES binary** — in source, needs a build
3. **ᛗᚢᛊᛁᚲ in the ES binary** — same
4. **Version string** — still `20260718`; needs Avery's + Finn's birthdays **from him**
5. **Subtitle server** — OS side done and pointed at `192.168.68.73:4404`; nothing serves it

## 🔴 THE BIGGEST THING FOUND (7/19)
**His theme was never in the build.** `es-themes` depended on `es-theme-alekfull-artflix`,
which downloads from GitHub at build time — so the status bar he approved, the calendar,
the fonts, all of it lived only in the working copy at
`/home/builder/alekfull-nx-handheld/es-theme-Alekfull-NX/` and **never reached an image.**
That is why this work kept seeming to regress.
Fixed: `packages/ui/themes/es-theme-alekfull-nx/` now packages HIS files with `PKG_URL=""`,
is the only theme in `es-themes`, is the default ThemeSet, and the 003 boot guard sets it
on an existing /storage. His 7 art files moved in + backed up to `F:\Files\Ragnarok-Art-BACKUP`.
⚠️ I first told him his work was on "the wrong theme" — backwards. **NX is his theme;
the BUILD was pointing at the wrong one.**

## Other real finds this pass
- **9 renamed tools were unreachable** — gamelist.xml still pointed at their old English
  filenames, and the build strips entries whose file is missing. All 9 would have vanished
  from the Tools menu. Plus 2 dead buttons (FixShutdown, Toggle Power Button).
- **theme.xml was invalid XML** — a duplicated block in the calendar element.
- **Hold-B menu was hidden by a setting**, not missing: ES defaults `GameOptionsAtNorth=true`.
  Set false + a boot guard (4/4 tests) since /storage overrides shipped defaults.
- **Valhagreat lacked ð æ ǫ Þ** — his own names would have shown boxes. Added all 8 glyphs
  built from his own letterforms; 154→162 codepoints, nothing lost.
- **CSR clone dongles need no bridge** — kernel btusb already detects the fakes.
- **design_capacity was fine** (2906, inherited via the DTS include chain) — my check only
  read his own .dts. **Read the COMPILED dtb.**
- **Panel is 1024x768.** I wrongly "corrected" it to 720x1280 off an unused node in a
  shared dtsi. The compiled DTB settles it.

## The method that makes this list worth anything
My first run reported 23 fails and **nearly all were my own wrong paths.** Hand-check every
failure before writing it down. Real paths: DDR 3120 lives in `u-boot-RK3562/package.mk` not
the DTS · BT firmware in `usr/lib/kernel-overlays/base/lib/firmware` · audio is PipeWire not
Pulse · scraper is `ragnarok-scraper` · rune-named tools in `packages/virtual/emulators/sources/MOD_TOOLS`
(a SECOND MOD_TOOLS dir) · collection names are compiled into the ES binary (`strings`).
`code()` strips comments — a comment reading "no left-stick-invert" faked a failure once.

Links: [[ragnarok-HIS-master-checklist]] [[NEVER-GUESS-verify-or-dont]] [[ragnarok-norse-lexicon]] [[ragnarok-hold-select-game-menu]].
