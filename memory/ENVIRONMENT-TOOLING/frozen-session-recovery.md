---
name: frozen-session-recovery
description: App froze 7/11/2026 and wiped the session list — the lost session is saved on disk; exact file path and how to resume it
metadata: 
  node_type: memory
  type: reference
  originSessionId: 72c5f8ee-fc81-4bfd-a895-ff305aa0983b
---

On 7/11/2026 ~8:35 PM the Claude desktop app froze (black screen, wouldn't restart). Bentaco had to delete and reinstall it, which wiped the app's session list — but the conversation transcripts survive on disk.

**The frozen session's full transcript (166 MB, everything intact):**
`C:\Users\Benta\.claude\projects\C--Claude\c4348026-fa90-4ac9-ab6d-9784e465deea.jsonl`

It contains BOTH major projects: the honeycomb grip work ([[honeycomb-grip-project]]) earlier, and the dArkOS SD-card/eMMC work ([[r40xx-darkos-status]]) at the end — the dArkOS work is where it froze.

**How to recover any "lost" session in the future:** transcripts live under `C:\Users\Benta\.claude\projects\<project-folder>\*.jsonl` and are written continuously, so a crash never loses conversation content. To resume: open the project folder (e.g. `C:\Claude`) in the app, or run `claude --resume` in a terminal there. To find the most recent one, sort the .jsonl files by LastWriteTime.
