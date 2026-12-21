---
name: ragnarok-first-image-and-open-items
description: "The FIRST complete RagnarÃ¶k image (built 2026-07-25 night, 7 build rounds), how it was verified by MOUNTING it, and the 4 REAL open items left on the 146-green preflight board â€” including the black-streak boot bar that is enabled in the shipped image."
metadata:
  node_type: memory
  type: project
  originSessionId: 8e429598-b6f8-4270-962a-758383b9f079
  modified: 2026-07-27T13:23:58.337Z
---

# ðŸ‘ï¸ HE CAUGHT A FAKE SCREENSHOT BY EYE (7/26) â€” the walk-everything rule, again
I sent a 37-system contact sheet rendered from the finished image. Every automated check passed them (bright, no error text, gold present). He looked once and said **"what the fuck are my axes doing there"** â€” and he was right: `snesh.png` and `tg16.png` weren't carousels at all, they were his **BOOT SPLASH** (the axe emblem screen), captured before ES finished loading. Splash-difference 0.2 = pixel-identical to `resources/ragnarok-boot.png`.
**Fix:** render wait 18sâ†’32s, and `rehearsal/tour_all_used.sh` now compares every shot against the splash art and REJECTS matches (<25 difference) instead of passing them. Re-rendered: 101.5 and 93.0 = real carousels.
**Lesson:** "bright + no error text + gold" is NOT proof a render is the right screen. Compare against known wrong screens too. His eyeball beat my three-signal check â€” this is the 6th real find from his walk-everything rule.

# ðŸ† THE FIRST COMPLETE IMAGE â€” `Ragnarok-BT-OS-RG43V-V.072915061518.img.gz`
1.7GB + .sha256 in `/home/builder/aurknix-build/target/`. Built after **7 rounds** of build failures (all upstream/stale-state, none from his work). **NOT flashed â€” his call, sober, spare card.**
Verified by **MOUNTING the delivered .img.gz** (`rehearsal/audit_delivered_image.sh`, 16/18): 188 gold pop-ups Â· 626 tiles Â· wifi tier icons Â· slash divider Â· maxLogoOpacity Â· NorseBold game-count Â· help-bar slashes + name-splitter + opacity knob + wifi code compiled into the ES binary Â· Odin's Blessings folder/art/name Â· eMMC self-delete + smart verify Â· Valkyries gate Â· **RAM 4266 blob matched at sector 125**.
âš ï¸ THEME LIVES AT `/usr/share/themes/`, not /usr/share/emulationstation/themes.

# ðŸŽšï¸ THE RAM SLIDER WAS ALREADY BUILT (big discovery 7/26)
In the ES patch: `SliderComponent(648.0f, RAG_RAM_MAX=4266.0f, 6.0f, "MT/s")` â†’ `ragnarok-perfmode ram <v>`. DTB ladder confirmed in the SHIPPED dtb: **324/528/780/1056/1560/4266 MT/s** (648â†’4266 MT/s). It slides, it's wired, it ships.
- **NEW: progressive boost** written into `perfmode ram)` â€” picks `dmc_ondemand`/`simple_ondemand`, max=slider ceiling, min=lowest rung READ OFF THE DEVICE; falls back to pinned userspace if no boost governor. Dress-rehearsed on a fake DMC. **Needs one on-device test.** His words: "max that shit out without making it maxed out at all times."
- ðŸ”´ **`/home/builder/rag-finish.sh` is a GENERATOR, not part of the build** â€” it DELETES and regenerates the 0100/0101 ES patches. **NEVER RUN IT** or tonight's CRLF + tab patch fixes are lost. Its stale `RAG_RAM_MAX 3120` was the "lie"; the shipping patch always said 4266.

# ðŸš¦ PREFLIGHT: 128 â†’ 146 PASS, and every remaining FAIL is REAL
Root cause of a whole cluster: line 20 hunted `*RK3562.img.gz` but our naming fix renames his image `*RG43V*` â†’ `$IMG` empty â†’ every image-level check failed by default.
Also repointed: eMMC checks (bilingual filename), updater service (any `*.target.wants`), Valkyries gate (`ragnarok-valkyries`), RAM checks (**were enforcing SUPERSEDED 3120 â€” would have DOWNGRADED his RAM**), name checks (**`strings` SPLITS multi-byte UTF-8 â€” Ã°/Ç«/Ã¦ â€” so "AÃ°alvalmynd" arrives as "alvalmynd"; grep the binary with `grep -a` instead**).

## ðŸ”´ THE 4 REAL OPEN ITEMS (need HIM, sober)
1-2. **RAM label vs DTB**: hardware runs 4266 (blob, verified) and the UI now says 4266, but the DTB dmc table still declares 1560/3120. Cosmetic mismatch â€” but fixing the DTB touches memory numbers = brick zone. HIS call.
3-4. **BLACK STREAKS â€” RESOLVED (verified in code 2026-07-27).** The `\033[2J` screen-clear is GONE from `ragnarok-boot-progress`; the current script calls `/usr/bin/ragnarok-splash <pct> "<status>"` which re-blits the fire logo + draws status (Old Norse | English) + a fire progress bar as anti-aliased Valhagreat glyphs, **"no black boxes."** i.e. the "Option C / real fix" (progress drawn ON the splash instead of console dumped over it) ALREADY LANDED. Service stays ENABLED â€” that's correct now. The old conflict is moot: he confirmed 7/27 the streaks were NEVER wanted and he's glad they're gone; the "files loading window" he liked is preserved as the clean on-splash progress. **Only open: eyeball it on a real boot (hardware, like volume) â€” no code left.** Old raw-console left-side boot text stays suppressed (quiet boot) by design. See [[ragnarok-black-streaks-rootcause]], [[ragnarok-splash-handoff-and-font]].

## âš ï¸ MY OWN SCREWUP TO NOT REPEAT
I inverted both boot checks off ONE memory file without reading the dated technical rationale sitting in the preflight itself â€” which turned both branches into `pass` and would have BURIED the live black-streak finding. Reverted (`rehearsal/revert_my_boot_edits.py`). **When a check disagrees with memory, READ THE CHECK'S OWN COMMENT FIRST â€” it may hold a later, better-reasoned decision.**

Handoff written: `F:\Files\Ragnarok-HANDOFF-20260726.md`.
