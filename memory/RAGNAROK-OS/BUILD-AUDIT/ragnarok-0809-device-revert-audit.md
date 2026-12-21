---
name: ragnarok-0809-device-revert-audit
description: "Cole's 8/9 live-.54 photo audit of RECURRING reverts on the Ragnarok OS device (Odin's Blessings/Ragnarok's Rage folder art, perf-mode order, dupe battery entries, control-area name, full-window tier dialog, keyboard highlighter, battery drain). He sent it to the wrong (PC/Firefox) session by mistake - it belongs to the device-OS work."
metadata:
  node_type: memory
  type: project
  originSessionId: ee8ebb79-eb82-4687-b72a-2c8277aab304
  modified: 2026-08-09T15:14:51.535Z
---

# 8/9 ~03:31-03:41 AM — Cole's live .54 photo audit (RECURRING REVERTS)

He walked the device on camera and documented what keeps reverting. He was
FURIOUS ("all this shit changed"). ⚠️ He accidentally sent these to the PC/Firefox
session; they belong to the **device / Ragnarok OS** work. DO NOT fix from memory —
verify each against the live system + survives-flash SOURCE, then his go.
Root theme: these die because they're NOT baked to a patcher/committed asset (build-
tree edits vanish → look like reverts). See [[ragnarok-blackbar-folderart-BAKED]]
[[ragnarok-0802-revert-hunt-state]] [[ragnarok-odins-blessings]].

⚠️ **SCOPE Cole reinforced 8/9 (verbatim intent):** the audit is of BOTH the **build
AND the handheld** — "every single file means every single file... a REAL full-on
whole-ass scan for any type of error, anything we ever fixed or are gonna fix." NOT
a half-ass scan. Enumerate EVERY file/component FROM THE SYSTEM (not memory), every
one gets a verdict (works / baked / reverts). This IS the [[ragnarok-SUNDAY-full-system-audit-MANDATE]]
+ [[audit-means-full-audit]] applied to build+device; the 15 items below are inputs
to that complete audit, not the whole of it.

⚠️ **ORDER + WHY-IT-REVERTS (Cole 8/9, ADAMANT, later same day):** this device revert-audit
happens AFTER the source work and BEFORE ANY colors/gold — *"you are gonna figure out why shit
keeps reverting and we are gonna fix it, I'm really tired of it."* Go INTO the handheld (SSH),
read the LIVE data on EVERY reverted item, audit each properly. Re-named boot items: **no-screen-
on-boot**, the **~35s BLACK screen until the double-axes ES logo**. **The "why" has TWO cases and
the audit MUST classify each item:** (1) fix IS a real committed patcher, device just runs an OLD
image → a fresh build+flash lands it; (2) fix was only a BUILD-TREE edit, NEVER a real patcher →
vanishes on a clean build, so even a reflash misses it → **THIS is the recurring reverter** — find
these and convert them to real committed patchers. ⛔ Colors/gold are DEAD LAST, only after every
revert item is answered + fixed. Needs the handheld powered on + SSH (IP drifts: was .54→.101).

**✅ ROOT-CAUSE VERIFIED 8/9 (source scan of ES package.mk + DTB): EVERY fix is ALREADY
BAKED as a WIRED patcher / committed DTB in the CURRENT source. They reverted ONLY because
his device runs an OLD image built BEFORE these landed. A FRESH BUILD lands ALL of them.**
Per-item → the patcher that fixes it (all wired in `packages/ui/emulationstation/package.mk`,
survive clean build + flash):
- Items 1-4 folder art → `ragnarok-folder-art.py`
- Items 5,10 dupe battery entries + control-area battery → `ragnarok-battery-in-sliders.py` + `ragnarok-performance-sliders.py` + `ragnarok-menu-moves.py`
- Items 6,7 perf-tier order + tier-consent popup → `ragnarok-rage-tier-consent.py` + `ragnarok-infopopup-center.py` + `ragnarok-popup-translucent.py`
- Item 8 keyboard highlighter → `ragnarok-keyboard-selector.py`
- Items 11,15 control-area name + eBooks name → `apply-norse-names.py` + `slash-divider.py`
- Item 12 Rage-out-of-main-menu → `ragnarok-remove-mainmenu-rage.py` (working ✓)
- Item 17 SSH + WiFi status icons → `ragnarok-ssh-live-icon.py` + `wifi-signal-tiers.py`; gold = `ragnarok-gold-outline-patcher.py`
- Items 9,16 battery gauge params → `rk3562-rg43h.dts` (4000mAh/qmax4400); Item 14 wifi → self-heal svc + rk915 fw.
**PATH: make the NEW build (w/ kernel + DTB work) → flash → SUNDAY verify each RENDERS right
on device** (patcher wired ≠ proven to render: still confirm folder art shows, perf-tier ORDER
correct #6, tier dialog is a BOUNDED popup #7, boot splash covers the black gap #13 = NOT an ES
patcher, separate splash config, and the calendar/clock/battery status icons #17).

## The list (his exact complaints)
1. **Odin's Blessings — CLOSED-folder picture missing.** Folder shows only a folder
   icon, no Odin image. "once the fuck again... it keeps doing this."
2. **Ragnarok's Rage — closed-folder art reverted** (in TOOLS gamelist).
3. **Odin's Blessings — OPEN folder background = shieldmaiden (generic TOOLS art)
   instead of Odin.** "at least it's not the tile like it used to be" (tile is right
   now; only the open-folder bg reverted).
4. **Ragnarok's Rage — OPEN folder (its own folder) shows wrong bg art** (Odin, not
   Ragnarok's Rage art).
5. **Ragnarok's Rage list has DUPLICATE/wrong entries:** Battery Calibration, Battery
   Size, and "Handvirk Stjórn (Sliders and manual control)" appear loose here as
   dupes. The control-button selector is correct w/ right picture; these 3 should NOT
   be duplicated at this level.
6. **Performance modes OUT OF ORDER.** Ragnarok's Rage = "THE FIVE TIERS OF THE RAGE";
   tiers (Berserksgangr/Viking Rage, Surtr's Flame, Valhalla Mode, Ride of the
   Valkyries, Thor's Thunderous Fury) are scrambled — must be his correct tier order.
   See [[ragnarok-performance-modes]].
7. **Tier-consent = FULL WINDOW not a popup, overflows screen.** Clicking "Ride of the
   Valkyries" opens a full-screen dialog (50%-tier heat-sink consent, "CPU 2304, GPU
   1000"); title clipped at top, bottom footer runes DOUBLED/overlapping. Must be a
   bounded popup that fits (top+bottom visible, no overlap). See
   [[ragnarok-popups-highres-regen]] [[ragnarok-0804-vpro-source-bakes]] (tier-consent).
8. **On-screen keyboard wrong color + broken highlighter.** "TYPE EXACTLY: I UNDERSTAND
   THE RISKS" consent keyboard: keys dim gray/gold, selection = faint GRAY OUTLINE,
   near-invisible — can't tell which key is picked. Needs gold highlighter + readable
   keys. See [[ragnarok-keyboard-selector-fix]] [[ragnarok-gamelist-highlighter-darkness3]].
9. **Battery drains way too fast** (brief unplug → big drop; 0-3% while plugged/charging,
   4.12V). Still-open power drain. [[ragnarok-0804-power-drain-measured]].
10. **Battery Calibration + Battery Size MISSING from the control area** (Sliders/Manual
    Control / Handvirk Stjörn screen). They belong INSIDE this area, not loose in
    Ragnarok's Rage (issue 5). Area currently: RAM+ZRAM, Battery line, CPU Max Freq
    (2016MHz), GPU Max Freq (900MHz), RAM Max Speed (1596MT/s), ZRAM Size (1024MB),
    Testing, Soak Test, Save & Go Back — no calibration/size entries.
11. **Control-area NAME reverted — dropped "batteries".** Selector in Ragnarok's Rage
    correctly reads `AFKASTASLEÐAR, RAFHLAÐA OG HANDVIRK STJÓRN / Performance..., BATTERY
    and Manual Control`, but the area's own title reverted to just `Handvirk Stjörn /
    SLIDERS AND MANUAL CONTROL`. Restore the full name (with battery). "Look up exactly
    what it needs to be because we just had it done."
12. **Main menu OK (not a revert).** Correct items; wants bigger text + black outline
    (future polish). POSITIVE: Ragnarok's Rage did NOT leak into the main menu.
13. **BOOT was INSANELY LONG — screen BLACK the whole time until the EmulationStation
    double-axes splash.** Fresh re-image (8/9): very long boot, screen black with boot-
    output text scrolling, NOTHING visual until the ES double-axes logo finally appeared —
    the black gap before ES is WAY too long. (Cole told the device session directly; it
    belongs with this device audit.) Ties to the boot-splash handoff
    [[ragnarok-boot-blackgap-splash-handoff]] [[ragnarok-splash-handoff-and-font]] — the
    early boot splash should cover that black gap; never disable boot-progress. Likely the
    OLD image (fixes not built+flashed yet) — verify on a CURRENT build.
14. **WiFi did NOT come up on the fresh flash** (no networks/internet/SSH). Self-heal +
    rk915 firmware/driver are baked in SOURCE, but that old image never had them — verify
    on a CURRENT build. [[ragnarok-wifi-heal-v6-watchdog]]
15. **eBooks carousel NAME reverted** — showed Norse-only / slash on the side instead of
    `Bókasafn / Library` (slash in the MIDDLE). Source tsv is correct + wired via
    apply-norse-names.py + slash-divider.py → lands on a fresh build. ⛔ do NOT touch the
    eBooks TILE, only the name above it.

16. **Battery % reading is UNRELIABLE / jumpy — a FUEL-GAUGE calibration fault, and likely
    the real cause of #9's "fast drain."** 8/9: gauge showed near-nothing then JUMPED to
    **81%** on its own; earlier read **0-3% at 4.12V** — 4.12V is a healthy ~70-80% charge,
    NOT empty, so the gauge's state-of-charge is wrong, the cell is fine. ROOT CAUSE: the
    rk817 gauge computes SOC from the battery **capacity params**; his device (OLD image)
    still has the WRONG params (`design_capacity=2906`, `design_qmax=3197`) vs the real
    ~4000mAh cell → SOC math is garbage → wrong/jumpy %, reads like a fast drain. CORRECTED
    params (`design_capacity=4000`, `design_qmax=4400`, `max_chrg_current=2500`,
    `max_input_current=3000`) are BAKED in source `rk3562-rg43h.dts` → land on the NEW
    build; then a full charge→100→discharge lets the gauge RELEARN (= the Battery
    Calibration tool, items 5/10). Bad long first-boot may have left the gauge mid-reset.
    ⚠️ VERIFY on a current build: does % track voltage sanely. Re-frames #9 (the "drain"
    may be the gauge lying, not real). [[ragnarok-rg43v-husb311-done]]
    [[ragnarok-0804-power-drain-measured]]

17. **STATUS-BAR ICONS — audit EVERY one, verify BAKED so they NEVER revert again (Cole 8/9).**
    This time the **calendar/date did NOT revert** (good), BUT it has reverted SEVERAL times
    before — and once **even after a fresh disk image** (so at that point it was NOT baked
    into the image, only a build-tree edit). Cole: get EVERY status-bar icon into the audit
    and confirm each survives a NEW image. Enumerate ALL of them FROM THE SOURCE (the theme /
    ES status bar), not memory — known: date/calendar, clock/time, WiFi, battery, SSH icon;
    find the rest. For EACH: baked in a patcher / committed asset (survives clean build +
    fresh flash) or a build-tree edit that vanishes? [[ragnarok-statusbar-calendar-SOLVED]]
    [[ragnarok-statusbar-date-and-grim]] [[ragnarok-ssh-icon-live-dynamic]]

Full working copy w/ verbatim quotes + screen dumps this session:
`scratchpad/device-audit-20260809.md` (session-local, will vanish — this memory is the durable record).
