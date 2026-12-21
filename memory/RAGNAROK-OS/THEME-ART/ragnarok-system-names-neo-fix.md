---
name: ragnarok-system-names-neo-fix
description: "System carousel names: the 4 systems he has games for that I wrongly called missing (they exist as fbn/neocd), the Neo->Nýr consistency fix, and the CRITICAL fact that fullnames live only in the GENERATED es_systems.cfg not source."
metadata: 
  node_type: memory
  type: project
  originSessionId: 5f5b0161-a056-4471-b8c3-ff6355460754
  modified: 2026-07-22T22:29:43.672Z
---

# 🎮 CAROUSEL SYSTEM NAMES — what's real, and the Neo fix (2026-07-22)

## 🔴 I WRONGLY CALLED SYSTEMS "MISSING" — THEY EXIST UNDER DIFFERENT IDS
He said Arcade, FB Neo, and Neo Geo CD are all SEPARATE systems he has games for. They ARE — I searched for the wrong ids and reported them missing. The real ids:
| Shows | System id | Fullname | ROM folder |
|---|---|---|---|
| Arcade | **arcade** | `Leikhǫll / Arcade` | `/storage/roms/arcade` |
| FB Neo (FinalBurn Neo) | **fbn** | `Síðasti Bruni Nýr / Final Burn Neo` | `/storage/roms/fbneo` |
| Neo Geo CD | **neocd** | `Nýr Jǫrð Diskr / Neo Geo CD` | `/storage/roms/neocd` |
| Neo Geo | **neogeo** | `Nýr Jǫrð / Neo Geo` | `/storage/roms/neogeo` |
Each is its own `add_es_system` in `packages/virtual/emulators/package.mk` (arcade=235, fbn=442, neogeo=822, neocd=828). **`fbneo` is also a CORE name (19 `add_emu_core` lines) — do not confuse the core with the `fbn` system.** Before ever saying a system is missing, check the real id in that package.mk, not the obvious spelling.

## 🩹 THE NEO CONSISTENCY FIX — his catch
"Neo" was rendered TWO ways: **fused** as `Nýjǫrð` (Ný-jǫrð = new-earth) for Neo Geo, but **standalone** `Nýr` in FB Neo's `Síðasti Bruni Nýr`. He caught it: *"why is Neo not the same word... it should be the same in all the words."*
**Rule he restated:** the Old Norse side (left of `/`) has **zero readable English** — everything is Old Norse OR runes; anything untranslatable (FB, CD, CPS, DS) becomes runes; and a repeated word like Neo must be IDENTICAL everywhere. Neo = **`Nýr`** (new).
Fixed all 4 Neo systems to `Nýr Jǫrð...`: Neo Geo, Neo Geo CD, Neo Geo Pocket, Neo Geo Pocket Color. Verified: 4 now read `Nýr Jǫrð`, 0 fused `Nýjǫrð` left.

## ☠️ CRITICAL: FULLNAMES LIVE ONLY IN THE *GENERATED* es_systems.cfg
The bilingual `<fullname>`s are in **`.es_cache/RK356X/es_systems.cfg`** and **NOWHERE in source** — I grepped all of `projects/` for `Nýjǫrð`/`Draumkast`/`Turboteikn`: zero hits. `add_es_system arcade` passes only the id; the fullname is not a parameter there. **A clean build regenerates es_systems.cfg and would DROP every Norse name**, and any hand-edit to the cache does not survive. This is a real fragility separate from the ES patch's 1898 translated strings (those are menu text, a different path).

## ✅ THE REPRODUCIBLE FIX — a rename sed in the ES package post-install
Added to `packages/ui/emulationstation/package.mk` (just before the Asian-text purge): a `sed -i` on `${INSTALL}/usr/config/emulationstation/es_systems.cfg` that rewrites the 4 `Nýjǫrð...` → `Nýr Jǫrð...`. Post-install runs on the INSTALLED file every build, so it is reproducible. **This is the correct place to add ANY future system-name correction** — do not edit the generated cache. Test any new sed with `rehearsal/test_rename.sh` first: a sed that matches nothing is silent.

Related: [[ragnarok-norse-lexicon]] · [[ragnarok-carousel-nordic-names]] · [[ragnarok-menus-COMPLETE-SPEC]]
