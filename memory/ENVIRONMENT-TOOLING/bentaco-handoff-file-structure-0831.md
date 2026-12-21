---
name: bentaco-handoff-file-structure-0831
description: "The compaction HANDOFF file structure. DONE + VERIFIED 8/31: ONE file LAST-COMPACTION-HANDOFF.md, a section per instance, auto-triggers every turn. OPEN (Cole's 8/31 spec, build next with fresh context): nest each instance's content into a real File-Manager folder tree. Read before touching the handoff writer."
metadata: 
  node_type: memory
  type: project
  originSessionId: 30a26590-9fe0-41e4-881d-9fa39e2484a9
  modified: 2026-09-01T00:54:52.594Z
---

# Compaction HANDOFF file — structure (8/31)

## DONE + VERIFIED (8/31, do NOT revert — it works)
- ONE file: `C:\Users\Benta\.claude\hooks\.gate-state\LAST-COMPACTION-HANDOFF.md` (was scattered per-session `-<sid>.md` files that read stale/weird; those were deleted).
- Written by `precompact-save.py` `write_handoff()` (called auto every turn from `bake-and-save-gate.py` on Stop + `research-gate-reset.py` on UserPromptSubmit + `precompact-save.py` on PreCompact). Readers `session-catchup-gate.py` + `catchup-stop-gate.py` point at this one file + "find YOUR section".
- Layout: title + web-access STANDING FACT header + `## 📂 INSTANCES (N)` index + one `<!-- INSTANCE:sid -->## 📁 Instance <sid> · updated <ts> · from <trigger> ... <!-- /INSTANCE:sid -->` section per instance. Each instance rewrites ONLY its own section (finds by marker, keeps others — no clobbering). Sections >3h old auto-mark ⚠️ STALE.
- PROVEN 8/31 20:33 from stop-gate.log: `saved handoff (sections)` firing every turn across 3 live instances (30a26590, db20098f, 4585fa49), 3 BEGIN == 3 END markers (all sections complete), 46 KB.

## OPEN — Cole's 8/31 structure spec (build the nesting NEXT, with fresh context — his EXACT words):
> "everything should be completely and utterly organized 100 percent from the front all the way into the back... nothing just slapped anywhere stupidly[,] put into its own folder for their own skills[,] all the... stuff they're building for Ragnarok OS, stuff for building for [RETROROK]... it should be the front of the file that it tells them[.] If there is not a file for the what they're going to save in there make sure they save that file in the right sub folder... everything is folded properly just like a File Manager... Any program you open in File Manager is filed properly into multiple subsections subfolders all properly folded and organized properly."
- Meaning to implement: inside each instance's section, nest the content into a real folder-tree — folders per PROJECT (Ragnarok-OS / RETROROK / Thor / Odin / etc.) and per SKILL, with an index/tree at the FRONT saying where everything is; create the folder/subfolder if it doesn't exist, add to it if it does; nested subfolders; nothing dumped flat. Like opening a program in File Manager.
- ⚠️ Design note: handoff content = a conversation tail (Cole's last msgs + my recent tools) — mapping it into project/skill subfolders needs a real classification pass; design it carefully, do NOT guess the buckets. Confirm the exact bucket scheme with Cole as you build.

## Related
[[bentaco-bake-save-files-by-folder-0831]] [[bentaco-hookify-activation-notices-0831]] [[session-start-memory-hook]]
