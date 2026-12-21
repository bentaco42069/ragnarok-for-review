---
name: ragnarok-ui-polish-0730
description: "7/30 marathon UI polish — exact theme-override values (help bar size, version footer, carousel name pos, highlight color, outlines). Source of truth = apply-outline.py."
metadata: 
  node_type: memory
  type: project
  originSessionId: 8e429598-b6f8-4270-962a-758383b9f079
  modified: 2026-07-30T08:08:55.246Z
---

All of tonight's UI tweaks live in **one generator**: `scratchpad/apply-outline.py`, which reads pristine `/storage/theme-src/{gamelists11.xml,theme.xml}` and writes `/storage/ragnarok-gamelists11.xml` + `/storage/ragnarok-theme.xml`, then **bind-mounts** them over the read-only squashfs theme (autostart: `theme-gamelists-mount.sh`, `theme-main-mount.sh`). Re-apply with `push-outline.sh`. Values persist across a full reboot (Cole confirmed). Theme files under `/usr/share/themes/es-theme-alekfull-nx/` are READ-ONLY — never edit in place, always override + mount.

**Locked values Cole approved (7/30):**
- **Selected highlight color** = `FFF2B0FF` (light-gold) — he said "looks actually better." selectorColor/End = transparent (00000000), NO bar. selected word just goes light. NO black backgrounds/boxes ever.
- **Outlines** (black `000000FF`): option list glowSize **2**, titles (rag_sysname/system_name) 2, carousel shortdescription 3. Dark box (`bg-detailed`) hidden (`<visible>false</visible>`).
- **Help bar / button prompts = fontSize 0.033 EVERYWHERE** — carousel `<helpsystem>` (theme.xml sysview, was 0.02), gamelist `<helpsystem>` (gamelists11, was 0.028, x3), menu `<menuText name="menufooter">` (theme.xml, was 0.025). Cole: "all buttons everywhere that size."
- **Carousel system name** (`rag_sysname_norse/div/en`) moved from y `0.668` → **0.695** (just above the tile-selection box, out of long descriptions).
- **Version footer** (`rag_list_version` image, gamelists11, x3): pos `0.5 0.9535`→**0.5 0.935**, maxSize `0.62 0.021`→**0.90 0.05** (much larger; it's a baked-in image strip, scale the whole strip). Only in gamelist views; carousel bottom text is a SEPARATE watermark.
- gamelist description fontSize `0.027`→**0.034** + lineSpacing 1.55.

**Still OPEN:** the Tools/Odin/Rage **md_description outline** — glowSize 3 is in the override file but the bilingual render path ([[ragnarok-rombios-shrink-blackbar-fix]] / TextComponent setRagBilingual) is swallowing it; not visibly showing. Engine binary bind-mounted from `/storage/es-newbuild`. See [[ragnarok-rombios-shrink-blackbar-fix]] for the RAG_SHRINK/glow-fill engine work done tonight.
