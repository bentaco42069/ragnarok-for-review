---
name: ragnarok-rombios-shrink-blackbar-fix
description: "The BIOS/ROM installer row (Odin's Blessings, bottom) rendered as a black bar / invisible — root cause = RAG_SHRINK + fixed-pixel outline. Cost ~1.5h. Don't repeat."
metadata: 
  node_type: memory
  type: project
  originSessionId: 8e429598-b6f8-4270-962a-758383b9f079
  modified: 2026-07-30T07:35:35.050Z
---

The "Innset Skráasöfn og BIOS (Install ROM Directories and BIOS)" entry — **always** at the bottom of **Odin's Blessings** (`./MOD_TOOLS`, NOT Rage) — showed as a solid **black bar** (with the outline) or **invisible** (thin outline). Burned ~90 min guessing (runes, name length, glow size, selected color) before finding it.

**Root cause (3 layers on ONE row):**
1. `es-core/src/components/TextListComponent.h` has a custom **RAG_SHRINK** (`if (ragW > ragAvail)` ~line 359): any list row wider than the column gets its **font shrunk to fit, down to 0.55×**. The BIOS name is the longest → drawn at ~13px.
2. The list outline (`renderTextCacheEx` in `Font.cpp`) draws the glow as **16 offset copies** of the whole line for glowSize≥2. On the tiny 13px shrunk glyphs the copies **merge into a solid black fill** → the black bar. (Same reason the 0.84× bilingual English filled.)
3. That row's own art (`installroms.png` = bright golden library) is blinding, so at glow 1 the light text just **washed out** (invisible).

**THE FIX (what worked):** disable the shrink so the long row renders **full-size like every other row** and the list marquees/clips it — changed the shrink trigger to `if (false)` in TextListComponent.h, rebuilt ES, deployed to `/storage/es-newbuild`. Full-size gold + 2px outline reads on any art (like the description does). Also left a safety `glowSize` cap in `Font.cpp::renderTextCacheEx` (cache height < mSize*0.75 → glow 1) — keyed off the CACHE height, not the calling font (the shrink lives in the cache, the row is drawn through the full-size font).

**Cole's hard rules for this:** NEVER shorten the name; NO black backgrounds / boxes / bars; it must look like **every other text**. He LIKES the **light-gold selected highlight** (`FFF2B0`, set as `selectedColor` in gamelists11 override) — keep it. Removing the dark box ([[ragnarok-0729-ondevice-fixes-and-tofu]]) is what exposed this (the box had been hiding it).

Related: [[ragnarok-font4g-valhagreat-rootcause]] (other blacked-out-text cause), [[ragnarok-es-clean-build-debt]] (ES build), the ES binary is bind-mounted from `/storage/es-newbuild`.
