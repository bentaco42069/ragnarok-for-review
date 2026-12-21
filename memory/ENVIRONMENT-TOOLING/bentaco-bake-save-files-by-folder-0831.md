---
name: bentaco-bake-save-files-by-folder-0831
description: "8/31 - bake-and-save now FILES memories into their PROJECT FOLDER (+ pointer in that folder's _INDEX.md, + bump the count), never dumps loose on the memory root or MEMORY.md front page; DAILY-LOG entries go UNDER their PROJECT section. Skill AND gate both updated to match - no contradiction. Read before saving any memory."
metadata: 
  node_type: memory
  type: project
  originSessionId: a7fdce4e-ce30-45b2-906e-412a39d9ec98
  modified: 2026-08-31T16:24:19.230Z
---

# 8/31 - BAKE-AND-SAVE FILES BY FOLDER (the memory dir is a real tree now)

## Cole's rule (8/31)
The memory dir, daily log, and per-project save logs were all RESTRUCTURED into a folder tree. Instances must STOP dumping saves loose on the root / MEMORY.md front page - they must FILE into the right project folder. His words: "structure it properly into the right folders... actually go and put the information into the right spot." And: make sure NO hook or rule CONTRADICTS this, or they file it wrong.

## The filing rule (now baked into the SKILL and the GATE)
- A new memory file goes IN its PROJECT folder; its one-line pointer goes in THAT folder's `_INDEX.md` (format `- **[name.md](name.md)** - one-line hook`) and you bump that folder's `## Files (N)` count.
- Only `MEMORY.md`, `DAILY-LOG.md`, and `RAGNAROK-RETROROK-MASTER-BUILD-BIBLE.md` live at the memory ROOT.
- Folders: `RETROROK/` * `THOR/` * `ODIN-ALL-SEEING-EYE/` (Blood Eagle + Volva inside) * `RAGNAROK-OS/` (sub: BOOT/THEME-ART/HARDWARE-POWER/SCRAPER-GAMES/CONTROLS/BUILD-AUDIT/DEVICES) * `CLAUDE-MOBILE/` * `BTOS-iOS/` * `BTOS-GAME-STICKS/` * `ENVIRONMENT-TOOLING/` (PC setup, connectors, hooks/skills infra) * `HOW-TO-WORK-WITH-COLE/` * `HARDWARE-PHYSICAL/`.
- DAILY-LOG.md: file the entry UNDER today's date AND its PROJECT-section header (RETROROK / THOR / ODIN / RAGNAROK OS / CLOUD->ANDROID / ENVIRONMENT), never a flat date-dump that jams projects together.

## What was changed (8/31)
1. **`bake-and-save` SKILL.md** (materialized at `...\local-agent-mode-sessions\skills-plugin\...\skills\bake-and-save\SKILL.md`): the Memory step + the DAILY-LOG step were rewritten to the folder rule above (they used to say the old flat "dump in /memory/ + pointer in MEMORY.md").
2. **`bake-and-save-gate.py`** (Stop hook, `.claude\hooks`): its block message rewritten to the SAME folder rule (it used to say the old flat "add a dated line to DAILY-LOG.md"). Skill + gate now agree - no contradiction. **HARDENED 8/31:** the gate's `SAVE_RX` was ALSO changed so a bare dump in the memory ROOT no longer counts as a save (only a memory SUBFOLDER write, or DAILY-LOG.md / MEMORY.md / the Bible, counts) -> the gate now REDIRECTS a root dump to proper filing, it does not just ask. VERIFIED by running the module: compiles OK, root-dump=False, subfolder=True, DAILY-LOG/MEMORY=True.
3. **`newest-info-gate.py`** (PreToolUse, fires for EVERY instance) — added a **ROOT-DUMP BLOCK**: any Write/Edit that creates a NEW loose `.md` straight in the memory ROOT is DENIED and redirected to its project folder; subfolder writes + MEMORY.md/DAILY-LOG.md/Bible/_INDEX all pass. Stops a dump BEFORE it happens. VERIFIED by running the module: compiles OK, root-dump=block, subfolder/root-3/_INDEX=allow. Scope: gates the Write/Edit tools (how memory files are actually made); a raw shell WriteAllText to root isn't gated here (left out on purpose - false-positive-prone), but the bake gate's SAVE_RX won't credit a shell root-dump as a save either.
- NOTE: Claude Code's BUILT-IN generic "pointer in MEMORY.md" default cannot be edited, but the skill + gate + this folder tree override it for anything running bake-and-save.
- This memory file itself was filed into `ENVIRONMENT-TOOLING/` (+ this pointer + count bump) as the first proof the rule is followed.

## Related
[[bentaco-hookify-enforceable-fix]] [[bentaco-hookify-activation-notices-0831]] [[session-start-memory-hook]]
