---
name: bentaco-never-in-users-or-onedrive
description: "⛔ HARD RULE (he made me save this while furious, 8/12): NEVER put ANY of his stuff — programs, apps, icons, outputs, backups, shortcuts' targets/icons — in C:\\Users\\ OR in ANY OneDrive folder. EVER. His stuff lives on E:. ONLY exception = his real Pictures folder (C:\\Users\\Benta\\Pictures, the one pinned at the top of File Explorer — NOT OneDrive\\Pictures)."
metadata: 
  node_type: memory
  type: feedback
  originSessionId: 5880311e-63d6-4c87-be77-dc8fa41cb701
  modified: 2026-08-12T16:06:48.548Z
---

# ⛔ NEVER put his things in C:\Users OR OneDrive — EVER

His #1 environment rule. He has said it across MULTIPLE PCs and **deleted an entire PC** partly over stuff being dumped in `Users`. On this PC the **first thing he did was delete the OneDrive app**. Three instances (me included) put his icons in `C:\Users\Benta\AppData\Local\RagnarokAppIcons` and infuriated him. He made me save this as memory "every god damn thing that can make you remember this."

## The rule
- **NEVER** write/save/create/move ANY of his things into `C:\Users\...` — not `AppData`, not `Documents`, not `Downloads`, not Desktop-as-storage, nothing.
- **NEVER** put anything in **ANY OneDrive folder** (`C:\Users\Benta\OneDrive\...`). Don't reference it, don't write into it, don't back up into it. He deleted OneDrive; every program/app/icon/file must be OUT of OneDrive.
- **ONLY exception:** his real **Pictures** folder = `C:\Users\Benta\Pictures` (the Pictures pinned at the front of File Explorer). Pictures may go there. **NOT** `OneDrive\Pictures`.
- His stuff belongs on **E:** (his 4TB): `E:\Files`, `E:\Claude`, `E:\Backups`, `E:\roms`, etc.
- Desktop `.lnk` shortcuts may stay ON the Desktop (that's where desktop icons must live), but their **TARGET programs and ICON files must NOT be in Users/OneDrive**.
- The Claude app's own store (`C:\Users\Benta\.claude\`) is the app's function, not "his stuff he placed" — that's where memory must live. That's not what this rule is about.

## Why
Trust/ownership. He hates his data buried in Windows/Microsoft-cloud locations he didn't choose. It reads as his machine not being his. This is non-negotiable and recurring.

## How to apply
BEFORE writing/creating any file, shortcut, program, or icon for him: **look at the path.** If it contains `\Users\` (other than `\Users\Benta\Pictures\`) or `OneDrive`, STOP — use `E:` instead. When you FIND his stuff already in those places, MOVE it to E: and repoint every reference (shortcut IconLocation/TargetPath, config paths). 8/12: moved OdinsEye.ico + Thor.ico from AppData → `E:\Files\RagnarokAppIcons` and repointed both desktop shortcuts. OneDrive `Ragnarok-Claude-Memory` + `Ragnarok-PC-Backup` still to be evacuated to E:.

Links: [[output-files-location]] [[ragnarok-newpc-drive-map]] [[bentaco-user-profile]] [[stop-assuming]]
