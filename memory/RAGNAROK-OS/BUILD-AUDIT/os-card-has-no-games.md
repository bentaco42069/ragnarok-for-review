---
name: os-card-has-no-games
description: The OS card is OS-only and gets reflashed; a game card is a SEPARATE thing with nothing to do with the OS build — never mix them
metadata: 
  node_type: memory
  type: feedback
  originSessionId: 537df2e9-0e0f-499e-9c9c-ba9a9d3a8c5a
  modified: 2026-07-20T15:04:50.461Z
---

**A game card has nothing to do with the OS. Keep them completely separate.**

The card we build and flash is **OS-only**. It holds the operating system and gets
reflashed over and over. There are no games on it. Ever.

Games live on a **different, separate card** — that is a whole other thing, unrelated to
building or flashing the OS. When working on the OS, game cards do not enter into it.

**Why this matters — the mistake I almost made (2026-07-20):**
An old note said a card held games and listed "take off Dreamcast / 64 / PSX / PSP." I
read that during OS work and nearly **removed those systems/emulators from the OS**. That
would have wrecked his handheld. Reading the surrounding archive saved it: that line was
about moving big ROM **files** off a games card — never about removing systems from the OS.
He was actively using DuckStation, Flycast, etc., which proves those systems stay in.

**How to apply:**
- Never interpret "take off [system]" / "delete [system]" as removing an OS system or
  emulator unless he says so explicitly, in the OS context, right now.
- Dreamcast, N64, PS1/PSX, PSP, Saturn, etc. STAY in the OS. He wants them.
- The only OS system genuinely cut is **WiiWare** — it needs Dolphin, Dolphin is not built
  for RK356X, so it was a dead menu row that launches nothing. Keep it cut.
- Do not bring game-card/ROM-file topics into an OS build conversation.

Related: [[NEVER-GUESS-verify-or-dont]], [[ragnarok-my-flaws]].
