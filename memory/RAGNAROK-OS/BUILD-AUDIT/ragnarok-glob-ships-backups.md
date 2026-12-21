---
name: ragnarok-glob-ships-backups
description: "Directory globs install my editor .bak leftovers as live executables — and in autostart they RUN, undoing his theme every boot. Found in two places 7/21."
metadata: 
  node_type: memory
  type: project
  originSessionId: 0f1e52c0-89b8-48c0-a25d-0e942df75929
  modified: 2026-07-22T02:32:18.492Z
---

**My habit of leaving `foo.bak-whatever` next to `foo` is not harmless here. Directory globs install whatever is in the folder.**

## Where it bit, 2026-07-21

**1. `/usr/lib/autostart/common/` — the bad one, because these EXECUTE.**
`/usr/bin/autostart` did `for script in /usr/lib/autostart/common/*` with no filter. Glob order is alphabetical, so every boot ran:
```
002-ragnarok-identity            <- the current one
002-ragnarok-identity.bak-0719b  <- then the OLD one, on top of it
003-ragnarok-theme-once
003-ragnarok-theme-once.bak-nx   <- then the OLD theme script, on top of it
```
His current scripts ran, then stale backups ran immediately after and **silently reverted the theme and identity migrations.** This is a SECOND, independent cause of the theme "regressing" — separate from [[ragnarok-theme-nx-shipping]] (the theme never being in the build at all).

**2. `/usr/bin/` — `packages/rocknix/package.mk` did `cp ${PKG_DIR}/sources/scripts/* ${INSTALL}/usr/bin`**, shipping `ragnarok-perfmode.bak-gates`, `ragnarok-perfmode.bak-valhalla`, and `rocknix-fake-suspend.bak-nosuspend` as live executables — the last one still carrying the OLD OS NAME into an image we'd "debranded".

## Fixed three ways (all three matter)
- Backups **moved out** of both source dirs, into `sources/scripts-backups/` and `autostart-backups/`.
- Both loops now **skip** `*.bak *.bak-* *.orig *.old *.save *~ *.rej *.dpkg-*`, and the autostart runner also requires the file be a regular executable.
- **Preflight guards added** (`F:\Files\ragnarok-preflight.sh`): "no editor-backup files shipped in /usr/bin" and "no backup scripts in /usr/lib/autostart/common". Both PASS as of the 7/21 22:15 build.

## The rule
**After editing any file inside a directory that gets glob-installed, move the backup OUT of that directory.** Keeping `.bak-` siblings is fine in a build-spine folder that never ships (`patches/RK356X/` has 33 of them and they're inert — only `*.patch` is applied); it is NOT fine anywhere under `sources/scripts/`, `autostart/`, or anything copied with `cp dir/*`.

This is the same family as flaw #10 in [[ragnarok-my-flaws]] — "I put the file there" is not "it ships", and its mirror: *a file I never meant to ship, ships*. Also [[NEVER-GUESS-verify-or-dont]]: the rehearsal found #1, the branding audit found #2, and I would have found neither by reading the source.
