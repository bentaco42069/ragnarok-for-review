---
name: ragnarok-es-patch-crlf
description: "The ES patch fails all 19 GuiGamelistOptions.cpp hunks on a FRESH extract — upstream ships that one file as CRLF. Fixed patch-side, permanently."
metadata: 
  node_type: memory
  type: project
  originSessionId: 0f1e52c0-89b8-48c0-a25d-0e942df75929
  modified: 2026-07-22T20:35:31.261Z
---

# ☠️ 2026-07-22: I STRIPPED THE 228 CARRIAGE RETURNS AGAIN, WITH PYTHON
Editing the patch with a **whole-file Python read/write** (the hunk-count fixer, the feral→Viking-rage rename) silently removed every `\r`. Result: 55 files applied, `GuiGamelistOptions.cpp` rejected, and the ES source would not build.

**The rule: NEVER round-trip this patch through Python text mode.**
- Read with `open(p,"rb").read().decode("utf-8","surrogateescape")`, write with `open(p,"wb").write(s.encode(...))`. Text mode's universal-newline handling eats `\r` on the way in.
- **A `\r` count check written in Python text mode always reports 0** — it lies. Verify from the shell: `grep -c $'\r' <patch>` → must be **228**.
- Restore script if it happens again: `rehearsal/restore_crlf.py` (re-adds `\r` to the `GuiGamelistOptions.cpp` hunk bodies only; every other file in the patch is LF and must stay LF).
- **Proof it is fixed = a fresh extract with 0 `.rej`**: `rm -rf build.../build/emulationstation-master && ./scripts/unpack emulationstation`, then `find ... -name '*.rej' | wc -l`.

**2026-07-21. `make image` died at 712/713 with `19 out of 19 hunks FAILED -- different line endings` on `es-app/src/guis/GuiGamelistOptions.cpp`.**

**Cause:** upstream EmulationStation ships that ONE file with **CRLF** line endings (691 of 691 lines). Every other file the patch touches is LF, and `0100-ragnarok-menu-bg.patch` was LF throughout. `patch` refuses on the mismatch.

**Why it stayed hidden for weeks:** the build reused an already-converted working copy in `build/emulationstation-master`. It only surfaced when I `rm -rf`'d that directory to force an ES rebuild, which re-extracted the pristine CRLF original. **A latent bug I exposed, not one I created** — my edit to the patch was one character (`2496.0f`→`2592.0f`) and the pre-edit backup had identical line endings.

**FIX (permanent, patch-side):** `/home/builder/rehearsal/crlf_patch_section.py` appends `\r` to the 228 hunk-body lines belonging to that file's sections only — headers, other files, and the rest of the 655 hunks untouched. Now the patch matches upstream and applies on ANY fresh extract. Converting the *source* after each wipe also works but is a manual step that WILL be forgotten.

## Traps this cost me, don't repeat them
- **The patch mixes prefix styles.** Most files are `--- a/path`; GuiGamelistOptions.cpp is `--- path` with NO `a/`. My first fix-up grepped `^--- a/`, found 11 files, silently skipped the ONE that mattered, and reported "converted: 0" while the file still had 691 CRLF lines. **Match `^--- (a/)?` .**
- **A failed patch run leaves the source half-applied.** The retry then reports `Reversed (or previously applied) patch detected` and skips hunks, which looks like success. **Wipe `build/emulationstation-master` and re-extract before testing a patch fix.**
- **Proving it:** `./scripts/unpack emulationstation` extracts AND patches, so it is the cheap test — no full build needed. `unpack exit=0` plus `grep RAG_CPU_MAX` landing in `es-app/src/guis/GuiMenu.cpp` is real proof. The `ERROR: ... failed to determine git HEAD` line in that log is benign noise, not a failure.
- Backup of the pre-CRLF patch: `/home/builder/rehearsal/menu-bg.patch.before-crlf`.

Related: [[ragnarok-crlf-boot-bug]] (the other CRLF disaster — Set-Content on files Linux parses), [[NEVER-GUESS-verify-or-dont]] (§"editing a .patch? recompute hunk headers"), [[ragnarok-max-clocks-2592-4266]].
