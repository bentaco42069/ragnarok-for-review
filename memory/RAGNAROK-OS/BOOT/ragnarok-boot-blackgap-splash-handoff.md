---
name: ragnarok-boot-blackgap-splash-handoff
description: "The ~2s BLACK GAP between the fire fb-splash and the ES double-ax splash on boot. It is NOT a config key (I misdiagnosed that 8/4 and briefly removed his double-ax). It's ES taking ~1.8s to bring up the screen + load before it paints its splash. His two boot windows: fire FIRST, then the double-ax, and he wants NO black between."
metadata:
  node_type: memory
  type: project
  originSessionId: 2e232711-cb2c-43d1-89d8-6bfffb2dce69
  modified: 2026-08-04T05:12:53.412Z
---

# 🖤 BOOT BLACK GAP — fire splash → [~2s black] → double-ax ES splash (2026-08-04)

Cole: *"you were supposed to have gotten rid of that black screen between my boot screen and
the emulationstation screen... a little bit of a black right in the middle... a couple of
seconds... make it both connect together."* He wants BOTH windows KEPT, just no black between.

## The two boot windows (both his, both wanted)
1. **Fire fb-splash** — `/usr/bin/ragnarok-splash` (C, blits `ragnarok_logo.h`, his fire-Viking).
   Driven by `ragnarok-boot-progress` (packages/ragnarok/ragnarok-bios/sources/). Holds the fire
   logo until `pidof emulationstation` succeeds (line ~73), then releases.
2. **Double-ax ES splash** — ES's `AlternateSplashScreen` = **`/usr/config/emulationstation/
   resources/es-boot.png`** (the crossed-axes emblem, 1423674B). Shows game-population progress
   → carousel. He LOVES this one.

## ✅ THE SWAY-BLACK IS ALREADY FIXED (7/29) — swaybg = axes — NOW BAKED IN SOURCE (8/4)
Per [[ragnarok-boot-and-retroarch-fixes]] (2026-07-29): the "black section before the axes" was
sway painting **solid black** during the handoff. FIX = swaybg = the AXES (`es-boot.png`), the SAME
image as ES's splash ON PURPOSE → sway shows axes through the whole handoff → ES's es-boot.png lands on
top = seamless. **"The AXES are what he loves — DON'T change them."** ⛔⛔ NEVER change swaybg away from
es-boot.png (I did 8/4 → swaybg→fire → reverted; see mistakes below).
- 🟢 **BAKED 8/4 at the SOURCE generator:** the black bg was WRITTEN each boot by
  `packages/wayland/compositor/sway/autostart/111-sway-init` **line 126**
  (`echo "${output} bg #000000 solid_color"`). Changed to
  `echo "${output} bg /usr/config/emulationstation/resources/es-boot.png fit"` (backup
  `111-sway-init.bak-preblackfix-bake`). So a **clean flash now ships the axes bg directly** — the
  live `/storage/.config/system.d/ragnarok-swaybg-fix.service` sed-hack is now redundant (harmless).
  DP-1/HDMI (L134) + secondary `${con}` (L186) left black on purpose. F: `Ragnarok-swaybg-axes-BAKED-20260804`.
- ⚠️ This bakes only the **solid-black-bg** half. The **separate remaining ~2s black** below is NOT fixed by this.

## 🔴 THE REMAINING ~2s BLACK (still reported 8/4, with the axes swaybg IN PLACE) — UNDIAGNOSED
So the swaybg-solid-black is fixed, yet Cole STILL sees ~2s black. That means the remaining black is a
**DIFFERENT, separate cause** — NOT the swaybg (already axes), NOT a config key. Real candidates, none
proven: (a) the **fb fire-splash → sway modeset** seam (brief hardware blank when sway grabs DRM);
(b) the **post-eMMC-wipe SLOWER boot** — Cole himself said boot "reverted a little / taking more time";
the new untuned bootloader brings the panel up later (bootloader-level, see [[ragnarok-0803-brick-recovery-state]]);
(c) sway's own draw-time after modeset. ⚠️ `systemd-analyze`: sway @14.5s, autostart 4.8→14.5s.
⛔ Do NOT theory-change the boot again — get a CLEAN reboot measurement (sway modeset ts vs swaybg first
draw ts) FIRST. The current-boot journal was polluted by pageflip spam from my ES restarts (see below).

## ⛔ MY 8/4 MISTAKES — TWO wrong boot changes, BOTH reverted, do NOT repeat
**Mistake #1 (es_settings splash keys):** I wrongly thought /storage es_settings.cfg having "no splash
keys" = ES showing black, and SET `SplashScreen/SplashScreenProgress=true` + `AlternateSplashScreen=<fire>`.
WRONG: (a) ES already shows the double-ax via its own default; (b) fire path **removed his double-ax
window** (boot #1 showed fire); ES **self-reset** it to es-boot.png on reboot (ES manages that setting).
REVERTED byte-clean from `es_settings.cfg.pre-splash-20260804-003308`. ⛔ Never touch AlternateSplashScreen.
**Mistake #2 (swaybg → fire):** I then changed `sway/config` + `ragnarok-swaybg-fix.service` swaybg
es-boot.png→ragnarok-boot.png (fire), theory = "match the fb splash." WRONG — that **reverted the
deliberate 7/29 axes fix** ("the axes he loves, don't change them") and INTRODUCED a swaybg↔ES mismatch
that wasn't there. Caught by /newest-info-wins. REVERTED from `sway/config.bak-firebg-20260804-005511`
+ the `.service` backup. ⛔⛔ swaybg STAYS es-boot.png (axes). Both mistakes = me theory-changing the boot
instead of measuring. STOP doing that.
**Also (8/4):** my repeated `systemctl restart emustation` left TWO ES processes both holding
/dev/dri/card0 → continuous `Could not queue pageflip: -22` spam (started uptime ~1426s, NOT boot). A
clean reboot clears it. Don't churn-restart ES.

## ▶️ THE ONLY SANE NEXT STEP (do NOT touch anything until this)
Boot is back to the known-good 7/29 state (swaybg=axes). Before ANY further change, get a **CLEAN
cold-boot measurement**: on the next real reboot, from a fresh journal, put the ACTUAL timestamps next
to each other — when the fb fire-splash last drew, when sway modeset (DRM), when swaybg FIRST drew,
when ES FIRST drew. That locates the remaining black to ONE seam. Only then, if there's a real,
locatable fix that does NOT touch the axes and does NOT touch the bootloader, propose it to Cole.
If the remaining black is just the post-eMMC-wipe slower bootloader bringing the panel up later, that's
bootloader-level = frozen post-brick, not a boot-script fix. ES SDL backend = **wayland client under sway**
(confirmed 8/4: wayland-1 socket live, sway running) — so swaybg IS what shows in the handoff window.
See [[ragnarok-boot-and-retroarch-fixes]] (the 7/29 axes fix — authoritative) [[ragnarok-splash-handoff-and-font]]
[[ragnarok-0803-brick-recovery-state]] [[newest-info-wins]] [[actually-look-at-the-data]].
