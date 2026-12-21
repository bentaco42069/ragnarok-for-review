---
name: ragnarok-0806-reaudit-complete
description: "8/6 full 16-item re-audit of the whole OS through the build tree + new tools (Cole: 'recheck everything'). CAUGHT+FIXED: OC universalized to all RK3562 boards, 2 unwired slider patchers, charger u-boot mechanism (my own wrong answer). VERIFIED solid: DDR/clocks/perf/WiFi/controls/bilingual/theme-patchers/scraper/BIOS/Kodi/netplay. OPEN (real work): calendar stale-date, Thor benchmark, translator/Babel Fish build, BT+charge DTB, eMMC kill-4.7, frost-reboot."
metadata: 
  node_type: memory
  type: project
  originSessionId: d27cf547-25b0-4c0f-a0a2-65a62ec42bcb
  modified: 2026-08-06T20:31:52.809Z
---

# 🛡️ 8/6 RE-AUDIT — all 16 subsystems swept (Cole "recheck every last thing through the new databases")
Full sweep of the build tree + spec + images + research. Tracker = [[ragnarok-dtb-pass-consolidated-0806]].

## 🔧 CAUGHT + FIXED (baked into source this session)
1. **OC universalized** — 2496/2592/1100 (+full ladder + `&cpu0..3 clocks=<&cru ARMCLK>`) was ONLY in `rk3562-rg43v-v1.dts`; byte-copied into shared `rk3562-darkos.dtsi` → RG43H + RG52 Mini now inherit it. **Compile-verified** (rg43h/rg52mini/rg43v-v1 all build, opps 3/3). Backup `darkos.dtsi.bak-pre-oc`. [[ragnarok-dtb-pass-consolidated-0806]]
2. **2 slider patchers WIRED** — `ragnarok-battery-in-sliders.py` + `ragnarok-performance-sliders.py` were present in ES `sources/` but NOT invoked in package.mk (= silent revert on flash). Wired + test-applied clean. Backup `package.mk.bak-slidersfix`. (`ragnarok-scraper-skyscraper.py` was the 3rd unwired = SUPERSEDED by scraper-mainmenu, not a gap.)
3. **Charger u-boot mechanism CORRECTED** (my own 8/6 answer was wrong) — RG43V does NOT build u-boot from source; it dd's prebuilt `chargefix-uboot.img` which ALREADY has not-save-power-en + charge-anim CODE but the RG52-Mini's WRONG board config. Fix = ship an RG43V-config u-boot; `rg43v-uboot-chargefix.img` already sits in the tree unused. [[ragnarok-charger-boot-freeze-answer]]
4. **Netplay-private** confirmed baked (`002-ragnarok-identity`: `netplay_public_announce false`) — closes the Firefox-session task.
5. Stale notes corrected: analog-stick invert (DONE per rk3562-joystick.c; RG43V un-inverted, Mini swap+invert for rotation), DDR-4266 (Samsung K4U8E304FE datasheet + 2133 blob wired).

## ✅ VERIFIED SOLID (matches spec, survives clean flash)
DDR 4266 (blob wired) · CPU 2496/2592 + GPU 1100 (kernel PLL patch + DTS OPP) · perf modes/sliders/governors · WiFi RK915 v6-heal + 45s watchdog (rocknix source, universal) · controls (custom rk3562-joystick.c, per-board stick config) · bilingual (8 patchers wired + names.tsv) · theme patchers (gold-outline/folder-art/carousel/footer/popups all wired) · scraper (ragnarok-scrape + patchers + creds baked) · card art (every system) · BIOS (ragnarok-systems + ragnarok-bios-check) · Kodi 21.3 port · PC-side ROG suite (vs Microsoft Learn: SystemParametersInfo/SetLayeredWindowAttributes/IDesktopWallpaper all textbook).

## 🔴 GENUINELY OPEN (real work; mostly device-gated)
- **Calendar stale-date** — `050-ragnarok-date-fill` writes `date_var.xml` ONCE at boot → status-bar date frozen on boot-day. FIX = live `<datetime>` theme element (model on the working live clock). Small, device-verify. [[ragnarok-calendar-stale-date-fix]]
- **Thor `benchmark_stage()`** = no-op stub; + broken-ROM ledger. Needs on-device launch/measure/tune. [[ragnarok-auto-calibrator]]
- **Translator → Babel Fish** — the correct UNIVERSAL daemon (grim/OCR/wlr-layer-shell) was never built (RetroArch-AI version was wrong+unhooked). + cross-OS `.sh` installer + Google Live Translation backend + GitHub repo "Bentacos Babel Fish Live Translator for Retro Gaming Handhelds". [[ragnarok-autotranslate-REAL-SPEC]]
- **BT+charge Type-C block** — RG43V HAS the husb311 chip (stock eMMC proof); port the husb311 DTB block. [[ragnarok-rg52mini-bt-charge-3pieces]]
- **eMMC kill-4.7** — run the installer (fix SD u-boot FIRST). [[ragnarok-emmc-diagnosis-solved]]
- **Claude-frost reboot** — one Go Gold click (Defender exclusion). [[ragnarok-0806-sessions-read-completions]]

## 🎯 THE UNLOCK
Most device-side opens = ONE fresh flash of the corrected build (DTB pass + RG43V-config u-boot), Cole's GO. Buildable-now (no device): the calendar fix + the Babel Fish/translator build.
