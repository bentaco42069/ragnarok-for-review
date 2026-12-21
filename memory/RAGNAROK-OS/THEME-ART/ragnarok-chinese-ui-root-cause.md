---
name: ragnarok-chinese-ui-root-cause
description: "IT BOOTED 7/21. The Chinese UI, the black carousel, the missing Norse names and art were ONE bug: es_settings.cfg had no Language key."
metadata: 
  node_type: memory
  type: project
  originSessionId: 0f1e52c0-89b8-48c0-a25d-0e942df75929
  modified: 2026-07-22T03:30:09.259Z
---

# 🟢 2026-07-21 23:00 — IT BOOTED. Splash + progress bar + carousel, on his device.

**The five-day black screen is genuinely fixed** ([[ragnarok-idb-stale-hash]]), and **the overclock held** — CPU rungs to 2592 and RAM at 4266 MT/s booted on his silicon. He said it himself: *"your tables seem to have worked."* His words on the splash: *"that was my splash screen showing me my population of the game files that led to the carousel, that was awesome"* — the boot-progress bar I re-enabled works and he wants it kept.

# 🔴 THE UI FAULT WAS ONE MISSING LINE, NOT FOUR BUGS

He booted to: Chinese button hints along the bottom, a Chinese label on the carousel, systems showing as raw `recent / music / tools` instead of his Norse names, and **no art at all**.

**Root cause: `es_settings.cfg` had NO `Language` key.** ES's compiled default is `en_US` (`Settings.cpp:165`) but with the key absent something else won and it ran Chinese. That cascades, because the theme picks its language file from ES:
```
NX config.xml:  <include lang="zh">./lang/zh_min.xml</include>
zh_min.xml =  3,385 bytes   <- a STUB
en.xml     = 54,335 bytes   <- the real file
```
The stub has **none** of his Norse system names, no `font4g` (Valhagreat), no art definitions. So the Chinese UI *also* produced the black carousel and the raw system names. **One key, four symptoms — don't chase them separately.**

## Fixed (all verified in the built image)
- **`<string name="Language" value="en_US" />`** pinned in `packages/ui/emulationstation/config/common/es_settings.cfg`. **Never leave this unset.**
- **Asian catalogues deleted at install** in the ES `package.mk` so the fallback can't exist: `usr/config/locale/{zh_CN,zh_TW,ja,ko}` + the 3.6 MB `arcaderoms_chs.xml`. ⚠️ My earlier Asian purge only hunted Chinese *files in Tools* and never touched **ES's own translations** — that was the gap he caught ([[ragnarok-asian-text-hunt]]).
- **A/B backwards**: ES ships `InvertButtons=true` (A confirms) while his RetroArch uses `menu_swap_ok_cancel_buttons=true` (B confirms). Frontend and emulator disagreed. Pinned `InvertButtons=false`. **His pad's raw IDs (A=1 B=0) were never wrong — do not "fix" the autoconfig.**
- **Boot replaying the whole setup every time**: `ragnarok-bios-install` wrote `.ragnarok-setup-done` only at the very end, but `cd "${SRC}" || exit 0` returned before it. Now `trap mark_done EXIT` writes it on every path.

## ⚠️ XML COMMENTS CANNOT CONTAIN `--`
I broke `es_settings.cfg` **twice in a row** writing `word -- word` inside a `<!-- -->` comment. A malformed es_settings would take ES down entirely. After ANY edit:
`python3 -c "import xml.dom.minidom; xml.dom.minidom.parse('<file>')"`
Also: don't put CJK characters in a comment in a build he wants Asian text purged from.

## Still open from his 7/21 boot report
- **Menu is see-through/washed out.** `mMenuBg.setOpacity(90)` (of 255) and the center alpha is `0x00` in `0100-ragnarok-menu-bg.patch`. May look correct once the real theme loads instead of the white fallback — **check before changing it**; there are `.bak-seethru`/`.bak-seethru2` from a previous fight over this.
- **Volume control** — he reported it wrong, not yet diagnosed.
- **First boot went black and restarted once** before the splash. Unexplained. DDR training at 4266 is the suspect; the log now comes out **ttyS2 @1500000**.
- He wants the whole boot sequence **faster**.

## Delivered
`F:\Files\Ragnarok-BT-OS-RG43V-V.072915061518\` · SHA-256 `AD35C7F6D03EF07CF22A9A92269AF28D2772B0AA7DE1AAB88B1C205D4FE74EBB` · preflight **160 PASS / 0 FAIL** · build emits his name itself and it unzips to `Ragnarok-BT-OS-RG43V-V.072915061518.img` ([[ragnarok-gz-stored-filename]]).
⚠️ A 1-byte locked stub named `...img` sits in that folder from his failed extract — **it is a DIRECTORY, locked by Explorer.** He must close the window and delete it or the next extract collides.
