---
name: ragnarok-blackbar-folderart-baked
description: "8/2 — the black-bar + Odin/Rage folder-art reverts: real root cause (build-dir-only edits wiped every clean build) + the EXACT proven fixes, now BAKED as patchers."
metadata: 
  node_type: memory
  type: project
  originSessionId: 905181ea-8378-4d11-be68-deb8281f2b95
  modified: 2026-08-02T14:22:06.572Z
---

8/2. Cole raged that the **black/invisible text in Tools** and the **Odin's Blessings / Ragnarǫks Reiði folder pictures being switched** kept reverting. He was right — they WERE fixed before (proven live 7/29–31 in session `8e429598`), and they reverted for one reason:

**REVERT ROOT CAUSE (the whole story in one line): edits made only to the build dir (`build.ROCKNIX-RK356X.aarch64/build/emulationstation-master/…`) are DESTROYED on any clean rebuild** — the build system re-extracts pristine source, re-applies patches, and re-runs the `packages/ui/emulationstation/sources/*.py` patchers. Only fixes encoded as **patchers** survive. The Aug-1 rebuild (SSH-icon work) wiped both engine fixes.

Specifically:
1. **Black bar** ("Innset Skráasöfn og BIOS / Install ROM Directories and BIOS" rendered as a solid black bar / invisible). Cause: `TextListComponent.h` has a **RAG_SHRINK** step that shrinks over-long rows to fit (~0.55×). A fixed **2px outline (mGlowSize)** on the tiny glyphs makes the 16 offset copies **merge into a solid black fill**. AND `ragnarok-fix-everything.py` (section 6) was **baking the shrink** — so every clean build re-created the bug. The proven final fix (record L43450/L43463) was NOT "scale the outline" — it was **DON'T SHRINK: render every row FULL size** (full outline strokes cleanly; the list marquees the selected row and clips the rest). FIX: rewrote `ragnarok-fix-everything.py` section 6 so the injected RAG_SHRINK builds the cache with the full `font` (no shrink loop).
2. **Odin/Rage folder art switched** (Odin's showed the Tools gears; Rage showed Odin's). TWO engine edits, both proven live (record L41771/L41794), were **build-dir-only, in NO patcher** → wiped. Re-baked as new patcher `ragnarok-folder-art.py`:
   - `DetailedContainer.cpp` `updateDetailsForFolder`: if a folder has its **OWN** picture, show THAT (with `mImage->onShow()` / `mThumbnail->onShow()` to force-load immediately) and `return` **before** the first-child / montage fallback.
   - `ISimpleGameListView.cpp` `createParentFolderData`: the "you-are-here" header row is (a) NAMED after the current folder and (b) bound to the **CURRENT** folder's own picture (`mCursorStack.top()`), not the parent/grandparent or the system logo.

**BAKED (survives clean flash):** `ragnarok-folder-art.py` added to `…/sources/` and wired in `package.mk` right AFTER `ragnarok-fix-everything.py` (before `ragnarok-footer-final.py`). `ragnarok-fix-everything.py` section 6 now bakes no-shrink. Both also applied to the current build dir + a **clean ES rebuild** run to PROVE the patchers (footer-final + folder-art + no-shrink had never been through a clean build before).

**DO NOT TOUCH — the selector highlighter held and did NOT revert** (Cole confirmed 8/2). `cselector=EBF0F6` + `cselected/cselectedtext=12161C` in `artflix.xml` stay exactly as-is. The "blacked out selector" is DONE. Do not re-edit selector colors.

**DEAD END — do NOT use `md_image`.** The old approach (`fix-md-image.py`, editing `gamelists11.xml` `md_image`) was WRONG (folders drive `md_thumbnail`, and the real fix is the two engine edits above). Reverted. See [[ragnarok-carousel-code-and-render-verify]].

Also do NOT change fonts — Valhagreat (Old Norse) + NorseBold (English) are settled; the black text is NOT a font problem. See [[ragnarok-font4g-valhagreat-rootcause]] (that note is about a DIFFERENT, older invisible-text issue).

Deploy after rebuild = copy new binary to `/storage/es-newbuild` and rebind (`es-binpatch-mount.sh`). See [[ragnarok-0802-revert-hunt-state]].
