---
name: ragnarok-system-names-norse-complete
description: "All 119 system carousel names, Old Norse / English. HIS RULE: translatable words -> real Old Norse (Latin); ONLY untranslatable brands/acronyms -> Elder Futhark runes; Hacks -> runes (his call). Reproducible source of truth: ragnarok-system-names.tsv + apply-norse-names.py wired into ui/emulationstation/package.mk. NEVER rebuild names from scratch."
metadata: 
  node_type: memory
  type: project
  originSessionId: 5f5b0161-a056-4471-b8c3-ff6355460754
  modified: 2026-07-25T05:32:39.179Z
---

# 🗿 SYSTEM NAMES — his translate-vs-rune rule, and the REPRODUCIBLE fix (2026-07-22)

**HIS RULE (verbatim intent):** *"only words that couldn't be translated get rune font"* / *"All the words on the old Norse side should be completely different, I should not see a single word in English I can read."* So: **translatable word → real Old Norse in Latin letters; ONLY a genuinely untranslatable brand name / acronym / model code → Elder Futhark runes.** Runes render via the NotoSansRunic Font.cpp fallback ([[ragnarok-runic-names-tofu-fix]]).
- **"Hacks" → TRANSLATED to `Breytingar`** (changes/mods) on the Norse side — HIS FINAL call. (History: it flip-flopped Breytingar→runes→removed→Breytingar; he was furious. It is **Breytingar**, NOT runes, NOT removed. Leave it.) Format: `Norse (Breytingar) / English (Hacks)`. English side keeps "(Hacks)".
- **NOTHING raw-English on the Old Norse side, EVER** — every word there is real Old Norse OR runes. Fixed 2026-07-22: Jaguar→`ᛃᚨᚷᚢᚨᚱ` (runes, untranslatable animal), CHIP-8→`Flaga-8` (chip=Flaga). Audit with the English-leak scan in `rehearsal/fix_norse_english.sh`.
- Brand words INSIDE a product name that IS translatable → translate (Dreamcast→Draumkast, PlayStation→Leikstǫð, Genesis→Skǫpun, Windows→Vindaugu). But a bare app/emulator proper-noun stays runes (Moonlight=Mánaljós was already done, but he flagged Moonlight/FinalBurn as APP names — don't invent translations for those).

## 🔴 THE REPRODUCIBILITY FIX — names used to "live ONLY in the generated es_systems.cfg"
A one-time "runetool" had edited the generated file; a clean build would DROP every Norse name. FIXED permanently:
- **`packages/ui/emulationstation/sources/ragnarok-system-names.tsv`** — the COMPLETE map, 119 lines, `English<TAB><Norse / English>`. **Source of truth.**
- **`packages/ui/emulationstation/sources/apply-norse-names.py`** — reads the tsv, for each `<fullname>` extracts the ENGLISH half (stable base-ROCKNIX key) and writes the full bilingual name. Works whether the generated file is English-only OR already bilingual; idempotent.
- **Wired into `ui/emulationstation/package.mk`** make_target (right after the Neo→Nýr sed, on `${ES_SYS}`): `python3 …/apply-norse-names.py "${ES_SYS}" …/ragnarok-system-names.tsv`. Verified: from an English-only file it applied 116/119 (3 already-correct), re-run = 0.
- **To change a name:** edit the ONE line in the `.tsv`. Do NOT hand-edit es_systems.cfg (regenerated) and do NOT re-run a from-scratch generator (`rehearsal/norse_rename.py` was only for the initial audit — it does token-level rune fixes, never rebuild the whole name or you lose the good hand-done ones).

## ✅ Good translations already done (DON'T touch, he likes them)
Nintendo→**Himinhǫll** (×8), Super Nintendo→**Stórr Himinhǫll**, Genesis→**Skǫpun**, PlayStation→**Leikstǫð**, Game Boy→**Leiksveinn**, Windows→**Vindaugu** (wind-eyes), WonderSwan→**Undrsvanr**, Virtual Boy→**Sýndarsveinn**, Atari→**Hǫgg** (a "hit"), Sega→**Þjónustuleikar** (Service Games), Dreamcast→**Draumkast**, Moonlight→**Mánaljós**, Saturn→**Sáðr**, Naomi→**Yndi**, Master System→**Meistarakerfi**, Game & Watch→**Leikr ok Klukka**, Neo Geo→**Nýr Jǫrð**. Collections he set: **Tól (Tools)**; **Sǫngleikari / Music Player** (music, 2026-07-25); **Bókasafn / Library** (ebook, 2026-07-25). (Old: Music=Sǫngr, eBooks=Bøker — both superseded, see 2026-07-25 note below.)

## The 7 I fixed 2026-07-22 (had a translatable word wrongly runed)
Mega Drive→**Mikill Drif**, Mega CD→**Mikill Diskr**, Mega Drive (Hacks)→**Mikill Drif (ᚺᚨᚲᚲᛊ)**, PC Engine→**ᛈᚲ Vél**, PC Engine CD→**ᛈᚲ Vél Diskr**, Adobe Flash→**ᚨᛞᛟᛒᛖ Leiftr**, Super Famicom→**Stórr ᚠᚨᛗᛁᚲᛟᛗ** (Famicom stays runed = brand).

## 🔴 2026-07-25 — HE RENAMED TWO COLLECTIONS HIMSELF (supersedes the old "Sǫngr FINAL" rule)
The old "MUSIC = Sǫngr, NEVER CHANGE" rule existed to stop ME flip-flopping. **He, the user, deliberately changed it and approved the new word** ("Sǫngleikari 👍 that means I like it, go"). So the NEW final for the CAROUSEL COLLECTIONS:
- **Music collection (id `music`) → `Sǫngleikari / Music Player`** — to MATCH its tile logo which says "Music Player". `Sǫngleikari` = song-player, built to parallel Media Player = `Miðilsleikari`. Set in `ragnarok-system-names.tsv` (`Music<TAB>Sǫngleikari / Music Player`) + rehearsal esroot es_systems.cfg.
- **eBooks collection (id `ebook`) → `Bókasafn / Library`** — to MATCH its tile logo (the "Library" graphic). `Bókasafn` = book-collection/library. Reason: he HATES redundancy/mismatch — the tile said "Library" while the name said "Bøker/eBooks". Rather than make a new tile, he chose to rename the scroll name to match the existing tile. TSV: `eBooks<TAB>Bókasafn / Library`.
- ⚠️ NOT YET CHANGED (he only spoke about the carousel name "up top"): the INTERNAL music-PLAYER menu labels are still `Sǫngr (Music)` (4 seds in package.mk: FAVORITE SONGS / SELECTION OF FAVORITE SONGS / MUSIC PLAYER / FAVORITE MUSIC). If he wants those to match "Music Player / Sǫngleikari" too, change those seds. Ask/flag before assuming.

History (do not reintroduce): music word flip-flopped Skalds ↔ runes `ᛗᚢᛊᛁᚲ` ↔ Sǫngr and he was furious at ME for it. `Sǫngleikari` is HIS deliberate 2026-07-25 pick, not a flip. "Skalds" stays abandoned; any `Skalds`/`Sǫngr /Music` left in `.bak` = stale.

Full readable list: `F:\Files\Ragnarok-system-names.html`. Rune audit: `rehearsal/scan_runes.py`. [[ragnarok-runic-names-tofu-fix]] [[ragnarok-menus-COMPLETE-SPEC]] [[ragnarok-norse-lexicon]] [[ragnarok-system-names-neo-fix]]
