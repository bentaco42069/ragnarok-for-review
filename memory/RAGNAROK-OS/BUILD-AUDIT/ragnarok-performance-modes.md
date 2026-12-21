---
name: ragnarok-performance-modes
description: "RagnarÇ«ks ReiÃ°i = 5 mode buttons at TRUE 25% steps (CPU 2016/2160/2304/2448/2592, GPU 900/950/1000/1050/1100, ZRAM 0/896/1792/2688/3584). Scaling ceilings, NEVER pinned. RAM SLIDER BUILT (dmc speed ladder 324-4266 + userspace set_freq + real UI slider, compiles) â€” needs on-device test; if the max blob is single-speed, rebuild a DVFS blob (never call it 'impossible'). Continuous CPU/GPU sliders via dense OPPs added to rk3562-rg43v-v1.dts. ALWAYS write 'Valhalla Mode'/'Ride of the Valkyries' IN FULL. Live in Performance Manager, never Tools."
metadata: 
  node_type: memory
  type: project
  originSessionId: 85451349-442f-4d68-98f9-9e7e07dcc28c
  modified: 2026-07-25T16:52:49.422Z
---

# âš¡ THE PERFORMANCE MODES  (â†’ becoming RAGNARÇªKS REIÃI, three tiers)

## âœ…âœ…âœ… FINAL BUILD 2026-07-25 (late) â€” TRUE 25% LADDER + CONTINUOUS SLIDERS + RAM AUTO-SCALE
He REJECTED the earlier mapping (CPU 2016 repeated across tiers, `performance` pinning, RAM shown "MAXIMUM"). "I want a TRUE 25% mode, a true 50%..." + "that's CPU GPU RAM and zRAM for each mode" + "sliders that go 0â†’max, slide to ANY number" + "no RAM ever sits maxed, that's how you burn out RAM." CORRECT design, BUILT + VERIFIED:

**5 MODE BUTTONS = true 25% of each knob's REAL range. Each = a scaling CEILING; governor rides UP under load + idles DOWN â€” NOTHING pinned (schedutil in menu, performance in-game but clamped to the tier cap).**
| % | button | CPU | GPU | ZRAM |
|---|---|---|---|---|
| 0 | ValhallarhÃ¡ttr\|Valhalla Mode | 2016 | 900 | 0 |
| 25 | Berserksgangr\|Viking Rage â€” **TOP FREE** | 2160 | 950 | 896 |
| 50 | ValkyrjureiÃ°\|Ride of the Valkyries â€” **CONSENT GATE** | 2304 | 1000 | 1792 |
| 75 | ÃžrumureiÃ°i ÃžÃ³rs\|Thor's Fury ðŸ”’ | 2448 | 1050 | 2688 |
| 100 | Surtalogi\|Surtr's Flame ðŸ”’ | 2592 | 1100 | 3584 |
Free = Valhalla + Viking Rage (â‰¤2160/950). Consent (Ride of the Valkyries typed "I UNDERSTAND THE RISKS" â†’ `valkyries-consented` flag) unlocks Thor + Surtr. L1+A climbs, skips gated until consented. ðŸ”´ CPU wall = **2592** (RK817 vdd_cpu rail HARD-caps 1.350V=2592; his "2232â†’2880" is impossible â€” no voltage exists above 2592, documented in his own dts). GPU wall = 1100 (vdd_gpu 1.100V).

**RAM SLIDER â€” BUILT 2026-07-25, needs ON-DEVICE test (do NOT call it "impossible").** He pushed back hard on my "impossible" framing and he was RIGHT â€” same story as the 2016-CPU and 3120-RAM "walls" that all fell. The REAL blocker was NOT "blob wins so nothing works" â€” it was that the kernel `dmc-opp-table` listed ONE stale freq (1560) mismatched to the 4266 blob, so devfreq had nothing to switch to. **BUILT + COMPILES:** (1) added the RK356x DDR ladder 324/528/780/1056/1560/4266 to `dmc_opp_table` via `rg43v-v1.dts` (`add_dmc_opps.py`; DTB compiles, 96775 B); (2) ES RAM readout â†’ real `SliderComponent` 648â†’4266 MT/s calling `ragnarok-perfmode ram <MT/s>` (patch 655 hunks + native ES compile clean); (3) perfmode `ram` = set `userspace` governor + `set_freq`, MT/sÃ—500000=Hz; (4) perfmode `restore` sets dmc `userspace` at boot = BOOT-SAFE (won't auto-switch to an untrained freq). **TEST on device:** move the RAM slider, watch `/sys/class/devfreq/*dmc*/cur_freq`. Moves â†’ WORKS. If the 4266 eyescan blob is genuinely single-speed (won't switch) â†’ build a DVFS blob with `ddrbin_tool` (same firmware-rebuild playbook as the 2496 armclk + 4266 eyescan â€” no wall, just the next blob). SD-reflash = recovery net if a freq hangs. âš ï¸ 4266 = the RAM's RATED spec (not burnout); the SoC DDR PHY is what's pushed. Note `auto-freq-en=1` may still let firmware scale â€” the test tells us.

**CONTINUOUS SLIDERS = real now.** A CPU/GPU slider only lands on frequencies that EXIST as OPPs. Added **19 CPU OPPs (24MHz grid 2040â†’2472) + 2 GPU (950/1050)** to `devices/RK356X/linux/dts/rockchip/rk3562-rg43v-v1.dts` (persistent, appended `&cpu0_opp_table`/`&gpu_opp_table` blocks). Voltages interpolated from real anchors (2016@1.150V, 2496@1.300V, 2592@1.350V; GPU 900@1.000/1000@1.075/1100@1.100V), rounded UP to 12.5mV, â‰¤ rail. Generator `rehearsal/gen_opps.py`, appender `append_opps.sh`. **DTB compiles (system dtc OK, 95503 bytes)** via `rehearsal/verify_dtb.sh`. CPU slider step 24MHz truly glides 2016â†’2592; GPU 50MHz in OC range. Gate constants RAG_CPU_SAFEâ†’2160, RAG_GPU_SAFEâ†’950.

**VERIFIED:** perfmode `bash -n` OK; ES patch 655/655 hunks; native ES `[100%] Built target emulationstation`. All ES edits line-count-neutral (patch stayed valid, no rehunk). âš ï¸ watch trailing-space drops on string-literal edits (`arm "`â†’`arm"` concatenates wrong â€” caught+fixed twice). Charging mods (power_dc2otg, charge-animation/uboot-charge-on, u2phy_otg, ChargeFix u-boot) are in DIFFERENT nodes â€” untouched, confirmed. âš ï¸ Boot still restores STOCK Valhalla (`restore) apply_mode valhalla quiet`) â†’ no black-screen at boot; the new OPPs are runtime-selectable rungs only. **NOTE: this design DOES edit the OPP table now (superseding the old "NO OPP edits" claim) â€” but only ADDS runtime rungs; boot clock unchanged.** Mirrored into native `$S/GuiMenu.cpp` via `apply_my_es_edits.py` for the compile-test.

## ðŸ”´ DMC / RAM SLIDER â€” RESOLVED: **IMPOSSIBLE** (blob wins â€” see the FIXED-at-4266 note above). Section kept for the investigation trail, but its "firmware auto-scales / boot-loop if we add OPPs" premises are **SUPERSEDED**: the DDR blob sets one speed and the kernel dmc-opp-table does nothing, so no OPP edits can boot-loop AND no kernel slider can work. Only a blob-swap (boot-time) changes RAM speed.
### (superseded investigation trail below)
He picked "build the RAM slider, we'll test it" â€” THEN I surfaced a risk he didn't have when he chose, so it's PAUSED for his call. **Do NOT build the DMC change without confirming with him.** Findings:
- **DMC is ALREADY enabled** â€” `rk3562-darkos.dtsi` (pulled into the RG43V chain via `rk3562-rg43h.dts:13`) sets `&dmc { status="okay"; center-supply=<&vdd_logic>; }`. Governor = `dmc_ondemand` (`drivers/devfreq/rockchip_dmc.c` ~line 3114).
- **RAM scaling is FIRMWARE-owned, not kernel.** dmc node has `auto-freq-en=1` + `auto-min-freq=324000` â†’ DDR firmware auto-scales 324â†’4266 MT/s (4266 MT/s) itself. The kernel `dmc_opp_table` (rk3562.dtsi:584) has ONE stale entry (1560MHz = the old 3120) that doesn't even match the 4266 blob. So RAM never sits pinned (his burnout concern is ALREADY solved) but there's no real kernel knob to slide.
- **A true manual slider = take control from firmware:** disable auto-freq + rebuild the kernel OPP table with the ACTUAL firmware-TRAINED freqs + userspace/ondemand governor + the slider already writes DMC `max_freq` (perfmode `ram` cmd).
- **ðŸ”´ THE RISK (why it's paused):** you can only switch to firmware-TRAINED DDR freqs; that list is inside the prebuilt blob `his 4266 eyescan DDR blob` â€” **can't read it from the sandbox.** A wrong freq HANGS memory, and unlike CPU/GPU (runtime hang, power-cycle fixes) a bad `dmc_opp_table` can hang right AFTER BOOT every time = **boot-loop**. Also possible the blob only supports firmware auto-freq (no kernel-initiated switching) â†’ slider wouldn't move the real speed â†’ revert.
- **RECOVERY (I over-scared him with "serial console" first, then corrected):** it's an **SD-card OS**, so recovery = pull card â†’ reflash last-good image on PC â†’ reinsert. Serial (ttyS2@1.5M) is OPTIONAL, only to READ which freq hung. NOT needed to recover. He asked "what do you mean serial console" â€” he may not have a UART adapter; the SD reflash is the real net.
- **NEXT when he's back:** build a CONSERVATIVE first version â€” dmc_opp_table with ONLY freqs I'm confident are trained (**4266-MTps Hz** max [confirmed: readout math MT/s = Hz/500000, 4266 = 4266 MT/s], **324000000 Hz** floor [= auto-min]), userspace or careful governor, keep boot on a trained freq. He tests with last-good `.img` as fallback; expand the freq list only as each proves out on-device. **Never ship a multi-freq dmc table blind (boot-loop). Confirm his go first.**

## ðŸš§ (superseded) BUILD STATUS 2026-07-25 (started building):
- âœ… **ENGINE DONE** â€” `ragnarok-perfmode` rewritten to the 5-mode ladder (`mode_preset()` table + `apply_mode` pins CPU `scaling_max_freq` + GPU `max_freq` per tier; dispatch gates thor+surtalogi via `gate_valkyries`; `toggle`/L1+A cycles all 5, skipping gated ones until consented). Clocks = REAL rungs: Valhalla schedutil/2016/auto Â· Viking Rage perf/2016/900 Â· Ride of the Valkyries perf/2016/1000 Â· Thor perf/2496/1100 ðŸ”’ Â· Surtr's Flame perf/2592/1100 ðŸ”’. RAM fixed 4266 by boot blob. `bash -n` OK.
- âœ… **RENAME DONE** â€” ES patch: menu entries (both branches) + Manager title â†’ `RagnarÇ«ks ReiÃ°i | Ragnarok's Rage`; Valhalla label â†’ `ValhallarhÃ¡ttr | Valhalla Mode`. Same-line edits, patch verified 655/655 hunks well-formed.
- â³ **LEFT:** add the 3 new mode ROWS to the ES UI (`openPerformanceManager`, currently only Valhalla + Ride of the Valkyries `addWithDescription` rows ~line 8376) â€” Viking Rage, Thor, Surtr's Flame, each with onSelectâ†’`ragnarok-perfmode <mode>` (+consent prompt for the gated two) + its own perf-bg picture. **PICS:** perf-bg art lives in `ui/emulationstation/sources/ragnarok-perf-bg/` (1024Ã—768; `valhalla.png`, `valkyries.jpg`), each row wired via `ragSetRowArtAt(row, "/usr/share/ragnarok/perf-bg/<f>")` (patch ~8450). âœ… **Viking Rage â†’ `vikingrage.jpg`, Surtr's Flame â†’ `surtalogi.jpg` PLACED 2026-07-25** (color-verified, 1024Ã—768). â³ **Thor pic still pending** â†’ save as `thor.jpg`. Then add the 3 rows (vikingrage/thor/surtalogi) with onSelectâ†’`ragnarok-perfmode <mode>` (+consent for thor/surtalogi) + ragSetRowArtAt. Adding rows = line additions â†’ recompute that hunk header (rehunk) + re-validate.

## ðŸ”´ðŸ”´ 2026-07-25 DECISION â€” RENAME + GO TO 5 MODES + OLD NORSE FOR ALL
He killed "Performance Manager" ("we're most assuredly not leaving Performance Manager"). New plan, all bilingual **Old Norse Ç€ English**:
- **Manager: `RagnarÇ«ks ReiÃ°i Ç€ Ragnarok's Rage`** (reiÃ°i = wrath). Replaces "Performance Manager" everywhere.
- **Three modes, low â†’ high:**
  1. **`ValhÇ«ll Ç€ Valhalla`** â€” MELLOW, unchanged (ValhÇ«ll already IS the Old Norse for Valhalla).
  2. **`ValkyrjureiÃ° Ç€ Ride of the Valkyries`** (= "Viking Rage") â€” **50% boost = the gate line** (FINAL â€” I briefly wrote 25% and he corrected me hard: "Ride of the Valkyries is 50% bro I thought we already said this"). It's the top of the free/no-consent zone. **`ValhÇ«ll Ç€ Valhalla Mode`** = **stock/0%** ("just straight stock"), efficient/battery, schedutil. ðŸ”´ ALWAYS write "**Valhalla Mode**" and "**Ride of the Valkyries**" IN FULL â€” never "Valhalla"/"Valkyries" (he gets angry; see rule above).
  - **THE FINAL 5-MODE LADDER (2026-07-25) â€” Viking Rage & Ride of the Valkyries are SEPARATE tiers now (NOT the same thing anymore):**
    - 0% â€” **ValhallarhÃ¡ttr Ç€ Valhalla Mode** (hÃ¡ttr = "mode"; he caught that "mode" must be Old Norse too. Stock/efficient.)
    - 25% â€” **Berserksgangr Ç€ Viking Rage** (or VÃ­kingamÃ³Ã°r)
    - 50% â€” **ValkyrjureiÃ° Ç€ Ride of the Valkyries** â€” the lock/consent lives here (top of free zone)
    - 75% â€” **ÃžrumureiÃ°i ÃžÃ³rs Ç€ Thor's Thunderous Fury** (Ã¾ruma thunder + reiÃ°i FURY + ÃžÃ³rs Thor's â€” the "fury" MUST be in the Norse, not just "Thor's Thunder"/ÃžÃ³rsÃ¾ruma. Thor at 75% = his idea) ðŸ”’
    - 100% â€” **Surtalogi Ç€ Surtr's Flame** ðŸ”’
    - Heatsink typed consent gates everything ABOVE 50% (75 + 100). Caveat: snap each % to a REAL OPP rung; if two collide, trim tiers. ðŸ”´ **HEATSINK RECOMMENDATION STAYS WITH Ride of the Valkyries** (he reaffirmed 2026-07-25 "heat sink stays with" it) â€” a recommendation/warning because his tables run hot even at 60%, NOT the hard typed gate. So: ValhÇ«ll = nothing; ValkyrjureiÃ° = "heatsink recommended" warning; Surtalogi = hard typed heatsink gate. **Snap ~60% to the nearest REAL OPP rung in the clock table â€” never a made-up number (black-screen trap).** ðŸ”´ðŸ”´ **SIMPLE APPROACH he chose 2026-07-25 (saves time + avoids re-architecting the overclock code): DON'T untie it â€” leave it wired to ALL the existing machinery (consent flow, slider unlock, heatsink gate) exactly as-is, just CHANGE ITS CLOCK NUMBERS to the ~25%-under tier.** Keep its heatsink note too (his tables run hotter than stock even here). So: ValhÇ«ll = no heatsink; ValkyrjureiÃ° = keeps its heatsink warning; Surtalogi = hard heatsink gate.
  3. **`Surtalogi Ç€ Surtr's Flame`** â€” NEW **max** tier = HIS locked ceiling (CPU 2592 / GPU 1100 / **RAM 4266**, see [[ragnarok-never-substitute-his-numbers]] [[ragnarok-max-clocks-2592-4266]]), behind the **heatsink gate** (the typed-consent flow that currently guards Ride of the Valkyries â€” move it here; he floated typing `SURTR` to arm it).
- **ðŸ”´ CONSENT / SLIDER LOGIC he locked 2026-07-25 (minimal-change approach):** the existing consent machinery stays â€” it just now gates **Surtalogi** instead of Ride of the Valkyries. **Slider un-consented cap = 50% (the ValkyrjureiÃ° ceiling)** â€” free to ride up to there; **only the Surtalogi typed heatsink consent unlocks the slider past 50% â†’ 100% max**; no consent = can't exceed 50% boost. His words: "if they wanna go past 50% boost I don't think we should allow it unless they heat sink it." Net effect = the CURRENT max-mode+consent essentially becomes Surtalogi (rename + keep max clocks + `ragValkUnlocked()` flag now = Surtalogi-consented), and a new ValkyrjureiÃ° preset drops in at ~75% below the gate. Minimal code churn, no re-architecting.
- **Build reality:** naming = easy/safe. The clock retune (demote Valkyries, make Surtalogi the gated max, untie the slider-max binding `ragValkUnlocked()`) touches the OVERCLOCK code where a wrong number black-screens â€” READ `ragnarok-perfmode` / `ragnarok-valkyries` / the slider-unlock logic first, do NOT guess clocks. He gave an out: "unless that's too hard, I don't wanna fuck with it too much." So: names first, restructure only after scoping it safely.
- Archived to `F:\Files\` decisions 2026-07-25.

# ðŸ”§ IMPLEMENTATION FACTS (read the code 2026-07-25 â€” build the 5 modes on THIS, no table surgery)
`rocknix/sources/scripts/ragnarok-perfmode` is the whole engine, and it's **100% RUNTIME sysfs** â€” NO device-tree/OPP-table edits, so **zero black-screen path** (boot always restores STOCK, line 125 `restore) apply_mode valhalla quiet`). Modes set governor + `scaling_max_freq` / GPU `max_freq` / DMC `max_freq` live. **The gate already exists**: flag `/storage/.config/ragnarok/valkyries-consented`, `valk_unlocked()`; **un-consented caps CPU 2016 / GPU 1000 / RAM 3120** (lines 132-164 clamp to these without consent) â€” but **RAM MAX â‰ˆ 4266 (~4300), NOT 3120** (3120 is only the free cap; he corrected me 2026-07-25 "we are at like almost 4300"). Full max = **CPU 2592 / GPU 1100 / RAM 4266** ([[ragnarok-max-clocks-2592-4266]]). RAM has the biggest boost spread (3120â†’4266 â‰ˆ37%), CPU 2016â†’2592, GPU 1000â†’1100 tiny. The `set <cpu> <gpu> <zram>` + `ram <mts>` subcommands are what the ES Performance Manager sliders already call. **So the 5-mode build = add presets + relabel + point the free-cap at the 50% tier; the consent machinery is already there.** GPU headroom is tiny (1000â†’1100 â‰ˆ10%) so GPU barely moves between tiers â€” physics. Files to touch: `ragnarok-perfmode`, `ragnarok-valkyries`, the ES patch `ui/emulationstation/patches/RK356X/0100-ragnarok-menu-bg.patch` (the Manager UI + labels). NOT the .dts/OPP table.
ðŸ”´ **2026-07-25 3120â†’4266 PURGE (done):** the ES patch had `RAG_RAM_SAFE`/`RAG_RAM_MAX = 3120.0f` (RAM readout showed "3120 MT/s MAXIMUM" â€” the slider/readout literally couldn't show his real max) â€” **fixed to 4266.0f** + comment to "4266 MT/s = 4266 MT/s". perfmode RAM gate 3120â†’4266. Edits were SAME-LENGTH so the patch stayed well-formed (verified 655/655 hunks). The 3120 `ragnarok-ram-oc` package was DELETED + removed from `devices/RK356X/options`. Slider bounds now all correct: CPU 2016â†’2592, GPU 1000â†’1100, RAM readout 4266, ZRAM 0â†’3584. **NO 3120 left as a RAM value anywhere active.**

# âš¡ CURRENT STATE â€” THE TWO PERFORMANCE MODES (what's built today)

## ðŸ”´ WRITE THE NAMES IN FULL, EVERY TIME
**"Valhalla mode"** and **"Ride of the Valkyries"** â€” never "Valhalla", never "Valkyries".
His words: *"Please stop showing me Valhalla and show me Valhalla mode â€¦ and don't show me
Valkyries show me Ride of the Valkyries every single fucking time so I know you haven't
somehow fucking forgot what you were doing."* Also in the record 7/18: *"Valhalla" â†’ "Valhalla mode"*.
When he said *"those aren't the names I chose"* he meant **I kept shortening them** â€” the
names themselves were right.

## ðŸ›¡ï¸ Valhalla mode = MELLOW. It does NOT max anything.
Cool, battery-smart, quiet. **Bug found + fixed 2026-07-19:** `ragnarok-perfmode` line 60 set
`perfmode.valhalla.emugov` to **performance**, so launching a game pinned the CPU to max â€”
the exact opposite of the mode. Idle was already `schedutil`; the *emulation* governor undid it.
Now `schedutil` for both. His words: *"Valhalla mode is not supposed to snap anything to Maxâ€¦
Does mellow sound like maxed out to you."*
The on-screen label said **"GAMES SNAP TO MAX"** â€” that was describing the bug. Now reads
"MELLOW - COOL AND BATTERY SMART".

## âš¡ Ride of the Valkyries = **VIKING RAGE** (NEVER "Feral")
ðŸ”´ He has told me repeatedly the mode is **Viking Rage**, not Feral. On 2026-07-25 I called it "Feral" from this stale note and he was furious. **VERIFIED in live source: the build already says "VIKING RAGE" everywhere** (`ragnarok-perfmode`, `ragnarok-valkyries`, the ES patch, the Tools gamelist "Ride of the Valkyries (Viking Rage)"). "Feral" survives ONLY as an internal command alias (`valkyries|feral|rage`) never shown on screen. His OS is correct â€” the mistake was mine. **Always write Viking Rage.**
CPU pinned `performance`, GPU pinned to the 1100MHz max OPP @1.100V, heatsink warning.
Gated behind typed consent ("I UNDERSTAND") which writes
`/storage/.config/ragnarok/valkyries-consented` â€” the exact flag `ragValkUnlocked()` reads to
unlock the CPU slider past 2016 â†’ 2496. Toggle between modes: **L1+A**.

## ðŸ“ THEY LIVE IN THE PERFORMANCE MANAGER â€” NOWHERE ELSE
Along with the **soak test**, the **sliders** (CPU/GPU/ZRAM), the **battery knob**, and the
live readouts. He has said this at least three times:
- 7/16: *"there's another set of buttons for Ride of the Valkyries and Valhalla mode inside of
  all games â€” get rid of both of those sets, we don't need those if we have it in the
  performance manager"*
- 7/18: *"Ride of the Valkyries OUT of Tools â†’ only Perf Manager; Jomsborg soak test â†’ Perf Manager"*
- 7/19: *"it's supposed to fucking be in the God damn mother fucking performance manager along
  with the soak test The knob The sliders and everything else â€¦ and nowhere else"*

Both are already in the Performance Manager (ES patch `0100-ragnarok-menu-bg.patch`).
âœ… **2026-07-25: the Tools-gamelist duplicates were REMOVED** (`rehearsal/remove_perf_dupes.py` deleted the `Valhalla.sh` + `Ride of the Valkyries.sh` `<game>` blocks from `misc/modules/sources/gamelist.xml`). They now live ONLY in the Performance Manager â€” no redundancies, as he demanded. Tools gamelist = 48 clean bilingual entries.

Links: [[ragnarok-master-verified-list]] [[ragnarok-never-substitute-his-numbers]] [[NEVER-GUESS-verify-or-dont]].
