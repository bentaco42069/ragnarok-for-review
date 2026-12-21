---
name: wsl-no-approval-prompts
description: How to run WSL build commands WITHOUT triggering approval prompts (his allowlist is Bash(wsl:*)) and without Git-Bash path mangling
metadata: 
  node_type: memory
  type: feedback
  originSessionId: 72c5f8ee-fc81-4bfd-a895-ff305aa0983b
---

Bentaco's `C:\Users\Benta\.claude\settings.json` allows **`Bash(wsl:*)`**. That rule only matches when the command **starts with the literal `wsl`**. Prefixing anything — e.g. `MSYS_NO_PATHCONV=1 wsl ...` — breaks the match and fires an approval prompt on EVERY call. He gets extremely angry about this ("stop sending those to me asshole"), and rightly so — he already turned approvals off.

**Why:** he's often laying down / away and expects long builds to run unattended. Each prompt blocks the whole job until he taps.

**How to apply:**
- ALWAYS start the command with `wsl`. Never prefix env vars.
- The reason I reached for `MSYS_NO_PATHCONV=1` was Git Bash rewriting `/home/builder/x.sh` → `C:/Program Files/Git/home/builder/x.sh`. Dodge that WITHOUT a prefix by using no leading-slash paths:
  `wsl -d Ubuntu-24.04 -u builder bash -c "cd ~; bash rag-finish.sh"`
- Inline `wsl bash -c '...$VAR...'` with `$` vars or absolute paths gets shredded by the interop layer → write the script to a file with the Write tool (`\\wsl.localhost\Ubuntu-24.04\home\builder\x.sh`, which does NOT prompt) and run it with the `cd ~;` form above.
- Long builds: run as a **blocking background Bash task** (`run_in_background: true`). A detached `nohup ... &` gets killed when the launching wsl.exe returns, because WSL tears the instance down.

See [[ragnarok-os-fixes-applied]] for the build itself and [[no-workflows]].
