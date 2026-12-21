---
name: ragnarok-bilingual-divider-slash
description: "He wants the bilingual 'Old Norse | English' divider to be a crooked SLASH '/', not a straight bar, EVERYWHERE (names above tiles + the help bar below: Menu/Search/Random/Select/Choose). The 4:3 help-bar GOTCHA that ate the English half, how it's fixed, and how the whole thing ships reproducibly."
metadata:
  node_type: memory
  type: project
  originSessionId: 8e429598-b6f8-4270-962a-758383b9f079
  modified: 2026-07-25T19:53:46.169Z
---

# ⚔️ Bilingual divider = crooked SLASH " / ", not the straight bar " | "

His call (2026-07-25): "the line between the names for old norse and English needs to be the slash crooked... do the same thing on the options on the bottom too (menu/search/random/choose)." So the Norse↔English divider is **" / " everywhere**, replacing " | ".

## How it's applied (reproducible, in `ui/emulationstation/package.mk` → `pre_build_target()`)
- **`sources/slash-divider.py <PKG_BUILD>`** — replaces ` | ` → ` / ` **only inside gettext `_("...")` strings**, so C++ bitwise-OR (`GL_..._BIT | ...`, `WS_CAPTION | ...`, `0xFF00 | ...`) and shell pipes are NEVER touched. Verified once: 1904 dividers across 52 files, 0 pipes left in `_()`, the 207 remaining pipes are all operators. **Must run LAST** in pre_build_target — after the seds (lines ~328-329) that CREATE the bilingual help prompts with `|`, else the help prompts stay piped while everything else goes slash.
- System **names** (above tiles) come from `es_systems.cfg` `<fullname>` via `ragnarok-system-names.tsv` + `apply-norse-names.py` — the TSV already uses " / " (119 names). See [[ragnarok-system-names-norse-COMPLETE]].
- The Odin's Blessings folder name in `misc/modules/sources/gamelist.xml` was `Óðins Blessanir | Odin's Blessings` → changed to ` / `.

## 🔴 THE 4:3 GOTCHA — a "/" in a help prompt DELETES the English half
`es-core/src/components/HelpComponent.cpp` on 4:3 screens (RG43V = 1024×768) shortens each prompt: `text.find("/")` then `text.substr(0, split)` — chops at the FIRST "/". So `_("Velja / Select")` rendered as just **"Velja"** (Norse only). "He got rid of the menu words on the bottom, now it's only Old Norse." This is exactly why the original design used `|` for help prompts.
- **Fix = `sources/fix-help-4x3.py <PKG_BUILD>`** (also in pre_build_target, runs after slash-divider): rewrites the shortener to only cut at an **UNSPACED** "/" (a real action separator like `SEARCH/RANDOM`) and KEEP the spaced " / " bilingual divider. Idempotent. Confirmed: help bar now renders `VALMYND / MENU · LEITA / SEARCH · SLEMBI / RANDOM · VELJA / SELECT · KJÓSA / CHOOSE`, both halves.
- Requires a native ES rebuild to see in rehearsal (`rehearsal/rebuild_es.sh` — es-native builds from the build.ROCKNIX…/emulationstation-master source, copies binary to where `render_used.sh` reads it).

## 🟡 The slash ANGLE — Valhagreat's "/" is steep
The name font is **Valhagreat.otf** (theme `font4g`). Measured (`rehearsal/font_slash_test.py`): its "/" IS diagonal (corr −0.98) but STEEP — ~21° off vertical vs ~27° for OpenSans — so at tiny carousel size it reads a bit like an upright line. Asked him if he wants it more crooked/slanted. **PENDING his answer.** If yes, options: a more-slanted slash char, or render the divider run in a more-diagonal font.

## Verifying renders (never Read a screenshot — [[ragnarok-only-used-systems]])
OCR the help bar with `rehearsal/ground_truth_ocr.py <png>` (crops + zooms the bottom strip and the name band). `strings <binary> | grep "Velja / Select"` proves the slash is baked into the built binary.
