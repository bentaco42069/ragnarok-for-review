---
name: wsl-write-root-owned
description: "Files written to \\\\wsl.localhost\\... via the Write tool land root-owned and non-executable, silently breaking builds"
metadata: 
  node_type: memory
  type: reference
  originSessionId: 72c5f8ee-fc81-4bfd-a895-ff305aa0983b
---

Writing to `\\wsl.localhost\Ubuntu-24.04\home\builder\...` with the Write tool creates the file as **root:root, mode 644**. The default WSL user is root, so the 9p share writes as root.

**Why it matters:** a later `chmod +x` run as `builder` FAILS (permission denied), and packages that `cp -rf` a script into the image preserve the mode — so a non-executable script ships and the feature silently does nothing. It bit `rocknix-meta/scripts/gen_drastic.sh` on 2026-07-16.

**How to apply:**
- After Write-ing any file into the WSL tree that must be executable or owned by builder:
  `wsl -d Ubuntu-24.04 -u root bash -c "chown builder:builder <f>; chmod 755 <f>"`
- Watch for `chmod: changing permissions of '...': Operation not permitted` — that is this bug, not a typo.
- Build scripts run as `builder`; anything they must edit/execute has to be builder-owned.

Related: [[wsl-no-approval-prompts]], [[ragnarok-os-fixes-applied]].
