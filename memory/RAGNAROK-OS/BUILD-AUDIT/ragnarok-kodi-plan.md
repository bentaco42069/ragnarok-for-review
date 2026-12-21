---
name: ragnarok-kodi-plan
description: "Kodi (8/5 CURRENT) = stable 21.3.0 Omega PORT via ragnarok-kodi-port, shown from the PORTS tile — NOT the old 22.0b1-Piers main-menu beta. OPEN: no 'ports' system in es_systems.cfg (0/119) so no tile/Kodi shows; Google question sent. Old main-menu/libfmt plan below is SUPERSEDED."
metadata: 
  node_type: memory
  type: project
  originSessionId: 72c5f8ee-fc81-4bfd-a895-ff305aa0983b
  modified: 2026-08-05T12:03:40.180Z
---

# ⛔ 8/5 SUPERSEDED — Kodi is now a PORT (stable 21.3.0), NOT main-menu beta. Everything below is the OLD plan.
**Cole corrected this (8/5), and he was RIGHT — believe him, don't re-read the old plan as current:**
- The **22.0b1-Piers BETA in the main menu was the WRONG file** ("that beta crap version"). It's abandoned. The good version = **stable Kodi 21.3.0 (Omega)**, shipped as a **PORT**, launched from the **Ports tile** (NOT the main menu).
- Baked package: **`packages/ragnarok/ragnarok-kodi-port`** (PKG_VERSION `21.3.0-Omega`; systemd `ragnarok-kodi-install.service`, copy-if-absent) → seeds `/storage/roms/ports/kodi/` (full 21.3 install) + `/storage/roms/ports/kodi.sh` (its own wayland launcher: `lib/kodi/kodi-wayland --audio-backend=pipewire`, gptokeyb+kodi.gptk). The old beta `kodi.bin` still sits in `/usr/lib/kodi/` = leftover, ignore.
- 🔴 **OPEN BUG (why Cole says "Kodi is nowhere / no port tile"):** EmulationStation has **NO `ports` system** — `es_systems.cfg` = 119 systems, **0** named `ports` (grep `<name>ports</name>` / `/roms/ports` = 0). So there's **no Ports tile**, and Kodi (a port) is invisible. The port FILES + the theme's Ports art (`es-theme-alekfull-nx/.../ports.jpg`, `ports.png`) both exist — only the **system entry** is missing. `es_systems.cfg` appears **generated** (no static template found in source) → a hand-added `/storage` entry reverts.
- FIX = permanently register a `ports` `<system>` in whatever GENERATES es_systems (baked in source, survives flash) → then the tile shows kodi.sh. **Google question sent 8/5:** `F:\Files\Ragnarok-GOOGLE-ports-tile-kodi.md` (awaiting Pro answer → verify vs device before building). ⛔ per [[bentaco-do-not-implement-google-fixes]] wait for his go.
- Still-open sibling fixes from this session (not Kodi): File Manager FIXED (commander SDL GLES2 env, baked); Remove-Files readable popup + folder-picture render = still TODO.

# KODI (OLD PLAN — main-menu beta, SUPERSEDED 8/5 by the Port above) — 2026-07-16

`kodi-22.0b1-Piers` — **kodi.bin = 50,456,800 bytes, ELF ARM aarch64**, 96MB install, in `image/system/usr/lib/kodi/`. ES menu string "KODI MEDIA CENTER" present = the entry is compiled in. Shipped in `Ragnarok-BT-OS-COMPLETE-20260716.img.gz`.

**Where it appears:** MAIN MENU (not the carousel), near the TOP above Game Settings (GuiMenu.cpp:619). Row already carries `"iconKodi"` (line 626) → my per-option background code maps it to `menu-bg/kodi.png`. His art = Odin + the two ravens (`C:\Users\Benta\OneDrive\Pictures\Kodi.jpg`, 399x501) padded to 640x480 on black. **He said LEAVE IT padded** — cropping to fill would cut ~40% off top/bottom and lose Odin's head/sword.
Selecting it quits ES and hands the whole screen to Kodi (`launchKodi()`); exiting returns to ES.

## THE ROOT CAUSE — the five lines nobody questioned
`projects/ROCKNIX/packages/devel/libfmt/package.mk` sources the base package (11.2.0) then:
```
case ${DEVICE} in
  SM8250|SM8550|SDM845) ;;      # only these 3 keep 11.2.0
  *) PKG_VERSION="9.1.0" ;;     # EVERYTHING else pinned to 9.1.0
esac
```
RK356X was on **libfmt 9.1.0**. That single pin broke:
- **spdlog 1.15.3** → needs `fmt/base.h` (libfmt 10+) → "fatal error: fmt/base.h"
- **Kodi 22** → uses fmt consteval format checking (libfmt 10+) → "call to consteval function" in DllLoaderContainer.cpp, died at [94/1664]

**FIX: added `RK356X` to the modern-libfmt case.** Safe — the 3 Qualcomm devices already build the same dependents (spdlog/ccache/kmsxx/kodi) against 11.2.0. After the fix: `fmt/base.h` present, libfmt-11.2.0 built, Kodi sailed [1663/1664] → RC=0.
**MUST purge the old headers when changing this**: `rm -rf toolchain/*/sysroot/usr/include/fmt` + `toolchain/include/fmt`, then clean libfmt/spdlog/kodi. Otherwise stale 9.1.0 headers linger.

## ALL KODI FIXES (in the tree, verified)
**`packages/mediacenter/kodi/package.mk`:**
- `PKG_VERSION="22.0b1-Piers"` (was commit `c0ad652...`). **NOT 21.3-Omega** — Omega needs **PCRE v1** which this tree does NOT have (only pcre2). The original commit was a 22/master build; Omega is a DOWNGRADE. Piers keeps pcre2. PKG_SHA256 removed (version changed).
- `-DCROSSCOMPILING=ON` — kodi's ffmpeg cross block is gated on kodi's OWN var (`tools/depends/target/ffmpeg/CMakeLists.txt:15`), normally set by kodi's depends Makefile which this tree bypasses → ffmpeg ran ARM test binaries on x86 → "Exec format error".
- `-DENABLE_DAV1D=OFF`
- **REMOVED `-DFFMPEG_PATH=${SYSROOT_PREFIX}/usr`** — `FindFFMPEG.cmake`: `if(FFMPEG_PATH) set(ENABLE_INTERNAL_FFMPEG OFF) endif()` **silently overrode** our flag and pinned kodi to sysroot ffmpeg **6.0.1** (needs 7.0+).
- `-DENABLE_INTERNAL_FFMPEG=ON` → kodi builds its own private **ffmpeg 7.1.1**. **The tree's 6.0.1 is UNTOUCHED — every emulator links it. NEVER upgrade the tree's ffmpeg.**
- `gnutls` in `PKG_DEPENDS_TARGET`.
- `-DWAYLANDPP_PROTOCOLS_DIR=$(echo ${TOOLCHAIN}/*/sysroot/usr/share/waylandpp/protocols)` **AT FILE SCOPE**. At file-source time `${TOOLCHAIN}` IS set but `${TARGET_NAME}`/`${SYSROOT_PREFIX}` are EMPTY → path collapsed to host `/usr/share/...` → `ninja: presentation-time.xml missing`. **Appending in `pre_configure_target()` does NOT work.** Other packages (libcec, soxr) append at file scope — that is the pattern.

**Source patches** `packages/mediacenter/kodi/patches/`:
- `kodi-999.01-ragnarok-ffmpeg-cross-compile.patch` — `if(CROSSCOMPILING)` → `if(CROSSCOMPILING OR CMAKE_CROSSCOMPILING)`
- `kodi-999.03-ragnarok-ffmpeg-gnutls.patch` / `kodi-999.04-ragnarok-ffmpeg-dav1d.patch` — only enable the lib if its `.pc` is in `${DEPENDS_PATH}/lib/pkgconfig` (the path ffmpeg's configure ACTUALLY searches). cmake's `find_package` finds them in the sysroot and enables them, then ffmpeg can't see them and dies.
- **`patches/disabled-for-omega/`** — 9 stale upstream ROCKNIX patches written for the old commit that no longer apply (RSS-news, disable-online-check, service-addons wrapper, udevil-umount, binary-addons-executable, disable-minimize, handle-SIGTERM, headers-only, + my dead-end 999.02 pkgconfig-sysroot). **After ANY kodi version bump, re-test every patch** — `/home/builder/rag_omega2.py` does this automatically (dry-run each, quarantine failures).

**`packages/devel/spdlog/package.mk`: `SPDLOG_FMT_EXTERNAL=ON` → `OFF`** (bundled fmt). Now redundant with libfmt 11.2.0 but harmless; leave it.

**`ui/emulationstation/package.mk`: `PKG_CMAKE_OPTS_TARGET+=" -DCMAKE_CXX_FLAGS=-D_ENABLE_KODI_"`** + `kodi.enabled=1` in system.cfg. **ESSENTIAL** — ES gates the Kodi menu on `#ifdef _ENABLE_KODI_` (GuiMenu.cpp:617). Without it Kodi installs and NO MENU APPEARS.

**Turned ON:** `virtual/image/package.mk` `PKG_MULTIMEDIA="ffmpeg vlc mpv kodi"` · `distributions/ROCKNIX/options` `MEDIACENTER="kodi"` (was only in LibreELEC's options; ROCKNIX never had it).

## THIS TREE'S DISEASE (bit me ~8 times)
**package.mk versions LIE about what is installed** (libfmt 11.2.0→9.1.0 via the device pin; ffmpeg 7.1.1→6.0.1 built). **Libs live in the toolchain sysroot but kodi's nested sub-builds only search their own private dir.** **Paths get composed from variables that are empty at file-source time.** Nobody had ever built Kodi here so none of it was shaken out.

## My own mistakes — do not repeat
- Appended a SECOND `pre_configure_target()`; bash keeps the LAST one → silently clobbered kodi's original for 3 build cycles. **Never append a function that exists; merge into it.**
- Put `#` comments INSIDE the quoted `PKG_CMAKE_OPTS_TARGET="... \"` string → literal cmake args → "CMake Error: Unknown argument --".
- `/home/builder/kodi-build.log` APPENDS across runs — my greps counted old history and lied. **Truncate it (`: > log`) before each run.**

Driver: `/home/builder/rag-kodifix.sh` · RK356X is `DISPLAYSERVER="wl"` → wayland path.
See [[ragnarok-os-fixes-applied]], [[bentaco-do-not-say]].
