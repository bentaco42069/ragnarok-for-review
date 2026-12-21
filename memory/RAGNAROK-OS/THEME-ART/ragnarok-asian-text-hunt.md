---
name: ragnarok-asian-text-hunt
description: "Every place Asian text hid in the Ragnarok OS build, how each was fixed, and why text-grep alone kept missing them"
metadata: 
  node_type: memory
  type: project
  originSessionId: 72c5f8ee-fc81-4bfd-a895-ff305aa0983b
---

Bentaco demanded ZERO Asian text in his OS ("if I make 6 SD cards I want every one of them to not have Asian"). I twice reported "DTB selector: done" while it was still Chinese. **The reason both times: I searched somewhere that could not contain the answer, then trusted the clean result.** `grep -I` skips binaries; text search cannot see into compressed data. A false "no hits" looks identical to a real one.

**Fixed 2026-07-16 (all verified in the shipped image):**
1. **`DtbselectWin64.exe`** — a PyInstaller bundle with the ORIGINAL CHINESE `dtb_selector.py` **zlib-compressed inside it**. Invisible to every text search. Translating the loose .py did nothing — the exe is what he runs. PyInstaller cannot be cross-built from Linux → **deleted it**, wrote a native English `Dtbselect.bat` + `Dtbselect.ps1` (same 6 devices, option 6 = RG43V Pro v1) in `devices/RK356X/packages/rk356x-dtb-select/prebuilt/`.
2. **`projects/ROCKNIX/bootloader/mkimage`** copies boot-partition files **BY NAME** — patched `mkimage_rk356x_dtb_select()` or the new .ps1/.bat would never have reached the card.
3. **3 of 4 `dtb_selector.py`** were still fully Chinese (only `rk356x-dtb-select` was translated). RK3326 (his R40XX) even defaulted to `LANG = "zh"` with a Chinese language-picker → forced `LANG = "en"`, deleted the picker, global-renamed the Chinese dict keys (a GLOBAL replace keeps keys and their `startswith()` lookups in sync — verified group counts vs git HEAD: 15 orphans before AND after, so nothing broke).
4. **MOD_TOOLS scripts** (his own Tools menu) printed Chinese — `Install Ragnarok to EMMC.sh` said `已按下 A。`. Translated all 6 + `update_controller.py`, `firstboot/update.sh`, `start_freej2me.sh`.
5. **`gen_drastic.sh`** — ships inside the DOWNLOADED `rocknix_meta-0.9.tar.gz` (AveyondFly), not in the tree at all. Fix: `rocknix-meta/makeinstall_target` does `cp -rf ${PKG_DIR}/scripts/*` **after** extracting, so an English copy in `oem/rocknix-meta/scripts/gen_drastic.sh` overwrites theirs.
6. **Baidu Netdisk client** — 18MB `commander-baidupcs` (861 Chinese strings in BaiduPCS-Go) + a `Start Baidu Sync` entry in his Tools menu. Removed the module, its gamelist entry, the wget/extract in rocknix-meta, **and `install_script "MOD_TOOLS/Start Baidu Sync.sh"` in `virtual/emulators/package.mk:1539`** — deleting a module without removing its install_script line BREAKS THE BUILD.
7. **19 quirks `ledcontrol`** scripts (other handhelds) — Chinese comments, translated. His RG43V quirk dirs (`AISLPC RG43V Pro`, `... Pro v1`) were already clean.

**Deliberately LEFT (he agreed):** ES `.po` locales (zh/ja/ko), emulator language packs, `winetricks`, RetroArch/PPSSPP/ScummVM built-in i18n (109 binaries), Dolphin/PPSSPP game DBs with real Japanese titles. All inert unless the language is switched; removing them breaks function for zero visible gain.

**FOUND LATER (2026-07-16, missed by the whole hunt): SIX CHINESE MANUALS.** `rocknix-user-docs` ships 12 PDFs to `/usr/share/misc/doc/rocknix-user-man/` — **half are Chinese**: `USER_MANUAL_cn.pdf`, `FLASH_USER_MANUAL_cn.pdf`, `DRASTIC_USER_MANUAL_cn.pdf`, `J2ME_USER_MANUAL_cn.pdf`, `MRP_SDL2_KEY_MAPPING_cn.pdf`, `EKA2L_SDL2_USER_GUIDE.cn.pdf`. Whole Chinese documents — **not** the emulator i18n he agreed to leave. Deleted in the package's `makeinstall_target` (`rm -f ${DEST_DOC}/*_cn.pdf ${DEST_DOC}/*.cn.pdf`).
**WHY THE HUNT MISSED THEM:** the Chinese is **inside PDF binaries** — no text grep can see it. Same hiding place as the PyInstaller-frozen `DtbselectWin64.exe`. **Check by FILENAME (`*_cn.*`, `*.cn.*`, `*zh*`) as well as by content — PDFs, archives, and binaries never grep clean.**

**FALSE POSITIVES — do not chase again:** `strings` on any big binary yields ~10k fake "CJK" (the DOS stub "This program cannot..." decodes as UTF-16LE CJK). zlib-scanning PNGs (`gbpwood.png`, LUTs, `Atomiswave.png`) yields fake CJK from pixel data. Require **3+ ideographs in a row that decode as clean UTF-8** to call it real.

**Two self-inflicted bugs worth remembering:** (a) English translations containing **apostrophes** inserted into single-quoted awk (`stick's`) terminate the quote and destroy the script — `bash -n` caught it; never put an apostrophe in a replacement. (b) Normalise fullwidth punctuation (`，：（）`) FIRST or phrase patterns written with ASCII commas never match.

See [[ragnarok-os-fixes-applied]], [[wsl-write-root-owned]], [[wsl-no-approval-prompts]].
