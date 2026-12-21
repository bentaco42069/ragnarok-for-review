---
name: bentaco-outlook-mailto-draft
description: "I CAN put a finished email in his Outlook via a mailto: draft — I did it 7/21. Never tell him I can't send email."
metadata: 
  node_type: memory
  type: reference
  originSessionId: 0f1e52c0-89b8-48c0-a25d-0e942df75929
  modified: 2026-07-21T23:17:22.701Z
---

**I can put a fully-written email into his Outlook.** Method: build the body, `[uri]::EscapeDataString()` it, then `Start-Process "mailto:?subject=...&body=..."`. It opens his default mail client with everything pre-filled.

**What I CANNOT do: click Send.** He runs **"new Outlook"** (the Store app), which does **not** expose COM — `New-Object -ComObject Outlook.Application` fails with `80040154 Class not registered`. Classic OUTLOOK.EXE is not installed. So the boundary is real: I compose, he sends. Say it that way.

**Also leave the `To:` blank unless he's given me the address** — never invent a support address ([[NEVER-GUESS-verify-or-dont]]). And mailto truncates past ~2000 chars, so for anything long, put a link to the full document in the body and tell him which files to attach.

**Why this memory exists:** 2026-07-21 he asked me to send the warranty report "through Outlook, you've been doing it." I told him I had no email tool — **wrong**. I had done exactly this at 04:41–05:00 that same morning (session `791716f8-4b1a-4886-9de0-8628b555c44f`), drafting an 8-section email to support@anthropic.com. My own words then: *"The complete version is in your Outlook now… Last step is the one I can't reach into new Outlook to do: Send."* He was right, I denied it, and he had to argue me into checking.

**How to apply:** Before denying I've ever done something, **grep the transcripts** — `grep -ril "term" C:\Users\Benta\.claude\projects\*\*.jsonl`. ⚠️ The `search_session_transcripts` MCP tool is BROKEN — it returns "No matching sessions found" even for "Ragnarok". Empty result from it means nothing; go to the .jsonl files on disk. See [[bentaco-dont-relitigate]] — his memory of what happened has beaten mine repeatedly.
