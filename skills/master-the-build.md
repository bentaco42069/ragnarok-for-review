---
name: master-the-build
description: Mastery of the ROCKNIX / Ragnarok build system. Trigger for any build-source work -- patchers, package.mk, the build tree -- so every change is baked in correctly and survives a clean flash instead of reverting.
---

# Master the build (ROCKNIX / Ragnarök)

So fixes actually SHIP and SURVIVE, instead of looking wired but being dead. Every fault here is
one I have really made on this project. ([[ragnarok-my-flaws]])

## How the build is layered (know which one you're touching)
- **TRUE SOURCE:** `projects/ROCKNIX/packages/…` — the pristine tree. Edits here + a clean
  rebuild are the only ones that last.
- **Patchers:** `packages/ui/emulationstation/sources/*.py` — idempotent Python that re-applies a
  change against pristine source on every build. **The only way an ES-engine change survives a
  clean rebuild.** Each one must be wired into `package.mk`.
- **BUILD DIR** (`build.ROCKNIX-*/build/…`): scratch. **Wiped on clean rebuild.** Edits here are
  for quick on-device testing only — never the final home of a fix. ([[no-revert]])
- **STAGING** (`install_pkg/…`) and **IMAGE** (`image/system`, the squashfs): what actually
  ships. **Verify the fix in `image/system`, not the tree.**

## The faults this stops
1. **"I put the file there" != it ships. This tree copies BY NAME.** `bootloader/mkimage` and many
   `package.mk` files have one `cp` / enumerated entry per file. **After adding ANY file, grep the
   package.mk for its name.** No cp line = never installed, however wired it looks.
2. **Build-dir-only edit = gone on clean rebuild.** Encode it as a patcher or it dies.
   ([[no-revert]], [[bake-and-save]])
3. **Editing a `.patch`? Recompute the hunk headers.** Change one word inside a hunk and
   `@@ -a,b +c,d @@` goes stale → "malformed patch" → the build STOPS at unpack. Run
   `F:\Claude\work\rehunk.py <patch>` then `patch --dry-run` against pristine. Prefer a NEW
   post-patcher over editing a .patch. ([[ragnarok-es-patch-crlf]])
4. **My scripts fail silently — guard them.** Anchor every patcher; make it ABORT LOUDLY (print
   MISS, refuse if the blob survives) — never succeed quietly having done nothing. A false "done"
   is worse than an error.
5. **My audit script is usually the bug, not the build.** Eaten `$VARS` in `wsl bash -c`, wrong
   folder, case-sensitive grep → false FAIL / MISSING. **Re-check every FAIL by a second method**
   before it reaches Cole. ([[ragnarok-audit-method]])
6. **Line endings:** never write Linux files with CRLF (no PowerShell `Set-Content` for device
   files) — CRLF in a boot script = boot bug. ([[ragnarok-crlf-boot-bug]])

## The one-line test
Before calling a build change done: **"Is it a patcher (survives a clean flash), is it actually
copied in package.mk (by name), and did I verify it in `image/system` — not the build tree?"**
