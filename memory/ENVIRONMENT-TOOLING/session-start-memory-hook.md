---
name: session-start-memory-hook
description: "The SessionStart hook that loads his memory index, the hard-gate memories, and the archive map into context at the start of every session"
metadata: 
  node_type: memory
  type: reference
  originSessionId: 0f1e52c0-89b8-48c0-a25d-0e942df75929
  modified: 2026-08-05T08:35:47.829Z
---

## 🔴 2026-08-05 — ROOT CAUSE FOUND: "my skills never work." The hook grew to **74KB** (21KB index + 19KB of 4 full gate-memories + **34KB of all 12 skills in full**). The harness TRUNCATES a hook's `additionalContext` to a ~2KB inline preview and persists the rest to a file Claude never reads — and the skills were emitted **LAST** (bytes ~40k-74k), so they landed in the void EVERY session. The skills weren't ignored; they were **never in context.** This is why Cole raged they "don't work in any way."
**FIX (v2, digest-first):** rewrote `session-start-memory.ps1` to emit a compact **ALWAYS-ON RULES digest FIRST** — all 8 behavioral skills + the safety gates + the one-line test, distilled, **fitting within the first 2048 bytes** (verified: valid JSON, digest fully in first 2KB, total cut 74KB→24KB). So the behavior now reaches context even under worst-case 2KB truncation. Dropped the 53KB of full skill/gate text (the `skills\*\SKILL.md` files still exist + are `/invocable`; the digest carries their behavior). Backup of the working v1: `session-start-memory.ps1.bak-pre-digest`. Order now: DIGEST → skill names → MEMORY.md index → archives. ⚠️ Keep the .ps1 **pure ASCII** (em-dashes broke parsing during this fix — same trap as line below). Takes effect at the next session start.

**Built 2026-07-21 at his ask: "make something to read your memories at the start of each session... and all the archives."**

- Script: `C:\Users\Benta\.claude\session-start-memory.ps1`
- Wired as a **`SessionStart` hook** in `C:\Users\Benta\.claude\settings.json`
- Emits `hookSpecificOutput.additionalContext` (~29k chars) containing: the full **MEMORY.md index**, the **full text** of the four hard gates ([[NEVER-GUESS-verify-or-dont]], [[bentaco-do-not-say]], [[never-build-without-asking]], [[bentaco-which-card-is-which]]), and a **map of every archive** with the grep commands.

**This is NOT a startup program.** It fires once when a session opens and exits — no daemon, no launcher, no background process. That distinction matters because he ordered every background launcher killed on 7/21 and told me never to rebuild one ([[bentaco-remote-control-phone]]). I checked that before building this and said so.

## Why it exists — and the honest limit
The memory always persisted; **82 files were on disk the whole time.** The failure on 7/21 was that I *didn't read them*. He said "go through every memory file", I read three, and inside two minutes had the boot-progress bug, the naming history, and why 2500 was unreachable — all of it already written down. So the hook doesn't add knowledge, it removes my excuse. **If I still don't act on what it injects, the hook has not failed — I have.**

## Gotchas if it ever needs editing
- **UTF-8 both ways.** PowerShell 5.1 reads a BOM-less UTF-8 `.ps1` as ANSI, so his Norse names (`Aðalvalmynd`, `Eftirlæti`, `Síðast Leikit`) arrive as mojibake. Fixed with `[Console]::OutputEncoding`, `$OutputEncoding`, and `$PSDefaultParameterValues['Get-Content:Encoding']='utf8'` — **and by keeping the script's own literals pure ASCII.** Verify after ANY edit that those three names come through intact; corrupting HIS words is worse than not loading them.
- Keep it under the 30s timeout and mind the size — ~29k chars is roughly 7-8k tokens of every session's budget. Don't let it grow unchecked.
- `SessionStart` fires outside a turn, so it can't be proven from inside the session that wrote it. **It takes effect on the NEXT session.**
- Adding to `settings.json`: MERGE, never replace. His `permissions.allow` (11 entries), `defaultMode: bypassPermissions`, `remoteControlAtStartup: false` and `enableWorkflows: false` are all deliberate — the last two are standing orders.
