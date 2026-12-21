> ## ✅ THE UPDATER IS FIXED (2026-07-17) — it was worse than "points at the wrong repo"
> ES defaults **`updates.enabled=true`** and runs `rocknix-update check` **by itself**, with a live "UPDATE AVAILABLE / START UPDATE" screen. It was aimed at **AveyondFly/distribution_rocknix** — taking that update would have **flashed the fork's ROCKNIX over Ragnarok**. (Only luck saved it: `DISTRO_PREFIX="Ragnarok"` means it hunts a `Ragnarok-*.tar` asset that does not exist in their releases.)
> **TWO places, both had to change** — fixing either alone does nothing:
> 1. `distributions/ROCKNIX/options` → `GIT_ORGANIZATION=""` `GIT_REPO=""` (+ `HOME_URL`/`WIKI_URL`/`BUG_REPORT_URL` emptied — they were rocknix.org / the fork's issues page)
> 2. `projects/ROCKNIX/packages/rocknix/sources/scripts/rocknix-update` → had **`${GIT_ORGANIZATION:-AveyondFly}`**, so it defaulted BACK to the fork even with os-release clean. Now no fallback; unconfigured = exit 1 = ES shows "NO UPDATE AVAILABLE".
> **When he has his own GitHub listing (Q5), fill in those two vars — that is the only switch.** Never guess a repo name for him.
> `OSNAME="rocknix"` deliberately LEFT ALONE: load-bearing (rocknix.target, /usr/bin/rocknix-update, config paths). Not user-visible. Renaming = a real refactor, not a sed.

---
name: ragnarok-ai-server-and-updater
description: "The AI translation server he wants self-hosted at his house (password-protected), and the broken online-updater URL"
metadata: 
  node_type: memory
  type: project
  originSessionId: 72c5f8ee-fc81-4bfd-a895-ff305aa0983b
---

## ✅ TESSERACT — FULLY FIXED (2026-07-27, proven building 100% clean from scratch)
All THREE issues solved + baked; `su builder ... clean leptonica tesseract && build leptonica && build tesseract` → exit 0.
1. **ICE (leptonica /usr/include):** `graphics/leptonica/package.mk` post_makeinstall now rewrites `Leptonica_INCLUDE_DIRS` to config-relative (`${CMAKE_CURRENT_LIST_DIR}/../../..`) in **BOTH** the `${INSTALL}` copy AND the **`${SYSROOT_PREFIX}`** copy — the sysroot copy is the one tesseract reads and it's installed during makeinstall (before post_makeinstall), so patching only ${INSTALL} was NOT enough (the original bug in my first attempt).
2. **try_run cross-run:** `textproc/tesseract/package.mk` has `-DLEPT_TIFF_RESULT=1` (leptonica has no TIFF → correct).
3. **docqual/legacy removal:** `textproc/tesseract/patches/010-ragnarok-fix-legacy-removal.patch` replaces tesseract's broken `prepend_path`+`REMOVE_ITEM` with a form-agnostic `list(FILTER TESSERACT_SRC EXCLUDE REGEX "(${_rag_legacy_re})$")`.
Lesson: a cross-compiled cmake package's SYSROOT config copy is separate from the ${INSTALL}/target copy — fix both.

## 🧨 (historical) TESSERACT CROSS-COMPILE BLOCKER — was blocking the full image build (found 2026-07-27)
The FIRST real image build (7/27) got 480/706 packages then FAILED on `install tesseract:target`. `tesseract` + `leptonica` are **Ragnarök-custom packages added THIS feature-cycle** (`projects/ROCKNIX/packages/textproc/tesseract`, `graphics/leptonica`) — they were **never built into an image before** (the 7/25 delivered image predates them), so this is an unvalidated cross-compile bug, not a regression.
- **Error:** tesseract cmake `check_leptonica_tiff_support` (CMakeLists.txt:468) TryCompiles with `-I/usr/include/leptonica`; the ROCKNIX cross-toolchain has a host-contamination guard that **ICEs cc1plus on ANY `/usr/include*` include path** ("CROSS COMPILE Badness: /usr/include in INCLUDEPATH"). Root cause = leptonica exports raw `/usr/include` paths instead of sysroot-prefixed; the TryCompile doesn't honor `PKG_CONFIG_SYSROOT_DIR`. Fiddly cross-compile sysroot fix = **Ultra + fresh context**.
- **HE SAID: NEVER drop AI Live Translation — fix it (7/27).** Do NOT remove it. Keep tesseract, fix it.

### TESSERACT FIX PROGRESS (7/27) — 2 of 3 solved + BAKED, 1 remaining
1. ✅ **Cross-compile ICE — FIXED + BAKED.** `LeptonicaConfig.cmake` hardcoded `set(Leptonica_INCLUDE_DIRS "/usr/include;/usr/include/leptonica")`; tesseract reads it via `find_package(Leptonica CONFIG)` → `-I/usr/include/leptonica` → toolchain host-guard ICEs cc1plus. Fix baked into `packages/graphics/leptonica/package.mk` post_makeinstall: rewrites the include dirs to be CONFIG-RELATIVE (`${CMAKE_CURRENT_LIST_DIR}/../../..`), so they resolve under the sysroot at cross-build (slips the guard) and `/usr` on target.
2. ✅ **try_run cross-compile — FIXED + BAKED.** tesseract's `check_leptonica_tiff_support` uses `try_run()` (can't run aarch64 on x86 host) → cmake demands `LEPT_TIFF_RESULT`. leptonica has `ENABLE_TIFF=OFF` so the correct answer is "no TIFF" = non-zero. Added `-DLEPT_TIFF_RESULT=1` to `packages/textproc/tesseract/package.mk` PKG_CMAKE_OPTS_TARGET.
3. 🔴 **REMAINING: `docqual.cpp` legacy build error — ROOT-CAUSED, one patch away.** With `-DDISABLED_LEGACY_ENGINE=ON`, ~60 legacy files (docqual.cpp, adaptmatch.cpp, wordrec/*, classify/* …) still compile and fail (`incomplete type TWERD/TBLOB`, `garbage_word`/`terrible_word_crunch` not declared — the header `tesseractclass.h` correctly `#ifndef DISABLED_LEGACY_ENGINE`-guards the DECLARATIONS, but the .cpp DEFINITIONS still build). **ROOT CAUSE = a bug in tesseract 5.5.2's own CMakeLists:** lines 657-734 build `TESSERACT_SRC_LEGACY` (the list to drop), run it through a janky `prepend_path()` (note the stray-comma `set(tmp, "")` at line 660) that makes the entries ABSOLUTE `${CMAKE_CURRENT_SOURCE_DIR}/src/...`, then `list(REMOVE_ITEM TESSERACT_SRC ${TESSERACT_SRC_LEGACY})` at 733 — but `TESSERACT_SRC` (from `TESSERACT_SRC_CORE`, defined via `cmake/*SourceLists*` — NOT verified which path form) evidently uses a DIFFERENT path form, so REMOVE_ITEM matches nothing and the legacy files stay in.
   **FIX (fresh Ultra pass):** patch `CMakeLists.txt` so the removal actually matches — simplest robust options: (a) drop the `prepend_path(TESSERACT_SRC_LEGACY ...)` call (line 732) IF `TESSERACT_SRC_CORE` is relative (verify first — grep the SourceLists), so both lists are relative and REMOVE_ITEM matches; or (b) replace 733 with a `list(FILTER TESSERACT_SRC EXCLUDE REGEX "(docqual|adaptmatch|...)")`; or (c) `list(REMOVE_ITEM)` against BOTH forms. Ship as a `.patch` in `packages/textproc/tesseract/patches/`. Verify TESSERACT_SRC_CORE's path form FIRST (find where it's `set`, likely `cmake/SourceLists.cmake` or a `file(GLOB)`).
   Test in isolation: `su builder -c 'cd <AB> && export PROJECT=ROCKNIX DEVICE=RK356X ARCH=aarch64 && ./scripts/clean tesseract && ./scripts/build tesseract'`, log `/tmp/tess-test*.log`. Scripts: `rehearsal/ultra_tess_docqual.sh`, `ultra_tess_fix2.sh`, `ultra_srccore.sh`.
- **To build the image once tesseract builds:** `bash /home/builder/ultra_do_build2.sh` (runs as builder; also `./scripts/clean leptonica tesseract` so the baked fixes apply). Build must run as `builder`, NOT root; chown my root-owned edits first (the script does).

## ✅ ON-DEVICE SERVER BUILT + RENAMED "Auto Live Translation" (2026-07-27)
The "must self-host on his PC" era below is SUPERSEDED. There is now an **on-device** keyless server: `packages/ragnarok/ragnarok-autotranslate/sources/vgtranslate-server.py` (stdlib http.server + tesseract OCR + keyless web translate → transparent PNG overlay RetroArch draws over the game). Systemd `ragnarok-autotranslate.service`, listens `127.0.0.1:4404`. No PC, no API key, just WiFi. `ai_service_pause=0` → overlay is drawn over LIVE gameplay (does NOT freeze) = that's the "live".
- **Tools button** = gamelist.xml entry (`packages/misc/modules/sources/gamelist.xml`): name **`Sjálfvirk Lifandi Þýðing (Auto Live Translation)`**, desc rewritten to say what it really does (live, no pause). Toggle dialog text in `ai-translate.sh` also updated. ES visibility forced by `ragnarok-show-ai-translation.py`.
- 🔒 **SINGLE-FLIGHT LOCK (his hard requirement):** server is locked to **one** OCR+translate at a time (`_JOB_LK`). If the game is sped up/fast-forwarded and frames arrive faster than it translates, extra frames re-serve the last finished overlay instead of spawning parallel tesseracts (which storms the 1GB device → crash). Proven: `rehearsal/test_singleflight.py` — 12 concurrent → max concurrency 1, 0 crashes.
- ⚠️ **gamelist.xml gotcha:** a raw `&` (e.g. "Battery & Manual Control") is invalid XML and breaks the WHOLE tools list parse → escape to `&amp;`. Validate with `xml.etree.ElementTree.parse` after any edit.

## AI GAME TRANSLATION — there is NO built-in server, it must be self-hosted (HISTORICAL — see above)
**Key fact he needs to know:** ROCKNIX ships RetroArch's AI Service **client** pointed at `ai_service_url = "http://localhost:4404/"`, but **nothing on the device serves port 4404**. Searched the whole tree + shipped image on 2026-07-16: no translation package, no binary, no systemd unit. That is why "there are no URLs for that shit" — the URL is meant to be **your own server**. It has never worked out of the box for anyone.

**Done 2026-07-16 (config side, in the image):**
- `projects/ROCKNIX/packages/emulators/libretro/retroarch/sources/RK356X/retroarch.cfg` → `ai_service_url = "http://192.168.68.73:4404/"` (his PC on Wi-Fi).
- `rocknix/config/system/configs/system.cfg` → `global.ai_service_enabled=1`, `global.ai_service_url=http://192.168.68.73:4404/`, `global.ai_target_lang=en`, `global.ai_service_pause=0`.
- ES exposes this at **AI GAME TRANSLATION** (GuiMenu.cpp:4419) incl. an editable "AI TRANSLATION SERVICE URL" row bound to `global.ai_service_url` — so he can retype it on-device if his PC IP changes. **His PC IP is DHCP — consider a static reservation or hostname.**

**STILL TO DO — the actual server (he asked 2026-07-16):**
- Run a RetroArch-AI-compatible translation server on his PC, port **4404**. Candidate: **`vgtranslate`** (self-hosted RetroArch AI service). Alternative: ztranslate.net (online/paid — he does NOT want that; the whole point is local + fast).
- **HE REQUIRES AUTHENTICATION.** His words: personal server, happy to share with **family in other states**, but must NOT be open to the public. So: password/token auth, and if family outside the LAN use it, it is internet-exposed → do it properly. Prefer **Tailscale** (already in this OS! `[REMOVED]` is in the shipped image) over port-forwarding — gives private, authenticated access for family with no public exposure and no password to leak. That is almost certainly the right answer and avoids exposing a homebrew server to the internet.
- If port-forwarding is used instead: HTTPS + a real auth layer (reverse proxy w/ basic auth or a token), never plain HTTP on a public port.

## ONLINE UPDATER — currently points at upstream, not his
- `rocknix/sources/scripts/rocknix-update` hits `https://api.github.com/repos/${GITHUB_ORG}/${GITHUB_REPO_NAME}` → releases/latest.
- `distributions/ROCKNIX/options`: `GIT_REPO="distribution_rocknix"`, `HOME_URL="https://rocknix.org"`, `BUG_REPORT_URL="https://github.com/AveyondFly/distribution_rocknix/issues"` — i.e. **AveyondFly's repo, not his**. Updating would pull THEIR builds over his OS.
- **ES reads `global.updates.url` — NOT SET in system.cfg**, so ES's UPDATES & DOWNLOADS has no URL at all.
- **TODO:** decide where his releases live (his own GitHub repo?) and set `GITHUB_ORG`/`GITHUB_REPO_NAME` + `global.updates.url` to it. Until then the updater is either dead or dangerous (pulls upstream over Ragnarok).

See [[ragnarok-os-fixes-applied]], [[ragnarok-kodi-plan]].
