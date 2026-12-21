---
name: ragnarok-es-clean-build-debt
description: "CRITICAL: the emulationstation package was never clean-buildable — huge body of build-tree-only edits never made permanent + source pinned to drifting git master. Clean build fails. Recovery map here."
metadata: 
  node_type: memory
  type: project
  originSessionId: 8e429598-b6f8-4270-962a-758383b9f079
  modified: 2026-07-27T16:30:21.288Z
---

# ✅ RESOLVED 2026-07-27 — ES now builds 100% clean from scratch
The consolidation worked. `su builder ... clean emulationstation && build emulationstation` → **0 errors, binary produced (9.95MB), install stamp set.** Three fixes:
1. **`fix_everything_0727.py` → permanent fail-safe patcher** `packages/ui/emulationstation/sources/ragnarok-fix-everything.py`, wired LAST in package.mk (after inline-header, so idempotency guards vs viewoptions-art line up). Its `rep()` + 2 standalone asserts made skip-if-absent. Recovers `ragApplyBottom` + all 6 categories.
2. **Brace-wrap in `ragnarok-viewoptions-art.py`**: it appended `ragPinRow(...)` after a statement, which broke a **brace-less if/else** (the "Other Filters" row) → now inserts `{ <stmt> ragPinRow(...); }` so it's valid in any context. Also made all its anchors separator-agnostic (`_match()`, handles `|` vs `/` since slash-divider runs later) + fail-safe.
3. **`ragApplyBottom` `(void)text;` strip**: fix-everything copied the `ragSetBottomText` body (has `(void)text;`) into `ragApplyBottom` which has NO `text` param → `new_body.replace("(void)text;", "")`.
**Drift note:** the git-master re-fetch is a ONE-TIME event per broken source dir; once re-cloned, the cached source is stable across `clean`+`build` (clean removes the build dir, not the cached source), so no further drift mid-consolidation. Still worth PINNING `PKG_VERSION` off `master` eventually for reproducibility.
**Full image build reuses the freshly-built ES** (`ultra_do_build2.sh` no longer cleans/rm's emulationstation).

---
## (historical) 🧨 THE BIG ONE: emulationstation is NOT clean-buildable (discovered 2026-07-27)
Every Ragnarök image (incl. the delivered 7/25 one) was built from an **accumulated dirty ES build tree** — pristine ES + `.patch` files + the wired `.py` patchers + a LARGE pile of **build-tree-only hand-edits from session scripts that were NEVER wired/made permanent.** A true clean build (re-fetch + patches + only the wired patchers) is MISSING all those hand-edits and FAILS to compile.

Surfaced when I did a proper clean image build 7/27 (rm'd `build.ROCKNIX-RK356X.aarch64/build/emulationstation-*` + cleaned the ES package). It got to **701/706 packages** (tesseract fixed — see [[ragnarok-ai-server-and-updater]]) then ES failed compiling.

## What's build-tree-only (missing on clean build) + WHERE to recover it
- **`GuiSettings::ragApplyBottom`** (version-footer renderer) — CALLED by `ragnarok-version-canon.py` (wired) but DEFINED nowhere permanent. Full impl is in **`/home/builder/rehearsal/fix_everything_0727.py`** (declares it ~line 169, defines it ~line 184).
- **`fix_everything_0727.py`'s SIX categories** (all build-tree-only): 1) MenuComponent `addWithLabel` dual-font, 2) ButtonComponent dual-font, 3) GuiGamelistOptions dual-font + window art + measured bottom, 4) `ragApplyBottom`, 5) Quick-Access quit-group art pins, 6) TextList shrink-to-fit. It hard-asserts every anchor + is idempotent.
- Likely MORE session scripts made build-tree-only edits too (audit `/home/builder/*.sh` + `rehearsal/*.py` for ES edits not wired into `package.mk`).
- Already-permanent (in patches/patchers, fine): `ragSetBottomText`, `ragCurrentMenuArt`, `ragRowCount`, `ragPinRow` (viewoptions-art), the two-font header (I made `ragnarok-inline-header.py` this session).

## Two compounding problems
1. **Build-tree-only debt** (above).
2. **ES source = unpinned `git master`** (`packages/ui/emulationstation/package.mk` `PKG_VERSION="master"`). Each clean build RE-FETCHES latest master → "failed to determine git HEAD" re-fetch → **source drifts** → patcher/script anchors silently mis-match → mangled code (e.g. viewoptions-art produced `'it' does not name a type`). **PIN ES to a known-good commit.**

## THE FIX (fresh Ultra pass — big, careful, iterative)
1. **Pin ES**: set `PKG_VERSION` to the exact master commit the working tree used (or vendor the source) so anchors are stable.
2. **Consolidate ALL build-tree-only ES edits into permanent, FAIL-SAFE, correctly-ORDERED patchers** wired in `package.mk` pre_build. Start by converting `fix_everything_0727.py` into a wired patcher (make its asserts skip-if-absent like I did for version-canon/viewoptions-art). Audit for other unwired session scripts.
3. **Ordering**: `slash-divider.py` runs LAST, so bilingual anchors are still `|` when earlier patchers run — anchors must match `|` OR be separator-agnostic (see `_match()` I added to `ragnarok-viewoptions-art.py`).
4. Iterate: clean-build ES in isolation (`su builder ... ./scripts/clean emulationstation && ./scripts/build emulationstation`), fix each missing symbol, repeat until ES compiles clean.
5. Then full image build (`ultra_do_build2.sh`) — the other 705 pkgs incl. the fixed tesseract/leptonica already build clean.

## ⚠️ DO NOT rm the ES build dir again until the above is done — it clears the only working state. `ultra_do_build2.sh` currently does `rm -rf build.../build/emulationstation-*`; that's what exposed this. See [[ragnarok-sliders-norse-and-permanence]] (the header half of this debt), [[ragnarok-es-patch-crlf]].
