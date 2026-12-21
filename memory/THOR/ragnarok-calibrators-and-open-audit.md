---
name: ragnarok-calibrators-and-open-audit
description: "8/6 running master list of the audit items Cole surfaced + their state, so nothing is lost. TV Calibrator = baked+functional. BT-controller calibrator = main-menu 'Configure Input' + bt-takeover ARE baked, but confirm on-device WHICH button Cole means + whether a separate auto-cal-on-connect is device-only (DEFER — credits). Plus the full fixed/open ledger."
metadata:
  node_type: memory
  type: project
  originSessionId: d27cf547-25b0-4c0f-a0a2-65a62ec42bcb
  modified: 2026-08-07T03:56:29.366Z
---

# 🧾 8/6 AUDIT LEDGER — save-everything so Cole stops finding gaps I missed
Cole (frustrated, correctly) kept surfacing items I hadn't audited. He said: "I was just telling you about all of them so you can SAVE them and figure them out." Also: **.54 is ON but he's low on usage credits — do NOT burn credits reboot-testing / live-poking the device; defer on-device work.** This is the running list.

## ✅ FIXED + BAKED this session (survive flash)
- **ES pinned** to commit 524b6991 (was floating `master` = the drift-revert root cause). All 35 ES patchers verified LAND on it (patches-first order). [[ragnarok-es-pinned-patchers-land]]
- **Version footer** (words/size/outline/color) — 7 patchers, all confirmed landing. Not broken.
- **Archive Downloader** — rewritten (size-cap, relevance sort, type-to-filter, collection-drill), verified vs live API, baked. [[ragnarok-game-downloaders]]
- **Boot trim** — bt-takeover/perf-persist/report-stats `oneshot→simple` (baked); ~47s→~10s expected. [[ragnarok-boot-trim-sub10]]
- **TV Calibrator** (`Stilla Sjónvarp (TV Calibrate).sh`, misc/modules) — VERIFIED complete + functional + baked: detects HDMI, reads the TV's real modes, sets `system.hdmimode` + `system.overscan`, 4 choices. Nothing to fix.

## 🎮 BT CONTROLLER CALIBRATOR (Cole: button is on his MAIN MENU) — CONFIRM ON-DEVICE (deferred, credits)
What IS baked in source (so at least these survive flash):
- Main-menu **"Stilla Inntak / Configure Input"** (`openConfigInput`) — added by baked `0102-ragnarok-rage-window.patch`. Standard ES controller button-mapping.
- **`ragnarok-bt-takeover.service`** — auto-trusts already-paired BT pads so they reconnect without a menu (baked; now Type=simple for boot).
- Stock ES `GuiBluetoothPair`/`GuiBluetoothDevices` + "CONTROLLER & BLUETOOTH" menu.
⚠️ NOT found in source: a distinct "BT controller CALIBRATOR" that auto-calibrates analog sticks / auto-configures a pad ON bluetooth-connect. If Cole's button is a SEPARATE feature we made, it may be DEVICE-ONLY = will revert on flash. **NEXT (when on credits):** look at .54's actual main menu, identify the exact button + what it runs, and if it's device-only, pull it from .54 + bake it. Do NOT invent it — find what he made [[dont-dismiss-what-cole-sends]].

## ⏳ STILL OPEN (figure out; some need device = defer for credits)
- **RGE box** = Batocera Content Downloader (`GuiBatoceraStore`) — compiled into ES, HIDDEN because `/usr/bin/batocera-store` helper is missing; build the helper to activate. [[ragnarok-game-downloaders]]
- **Kodi tile** — 21.3 port baked but invisible: no `ports` system in es_systems.cfg. Register a `ports` system in whatever generates it. [[ragnarok-kodi-plan]]
- **BIOS check-DB** (`ragnarok-systems`) — demands non-standard MD5s → red check even when games run; reconcile to standard hashes. [[ragnarok-bios-6systems-fix]]
- **RAGE tier popups** — tiers apply silently (no GUI/consent popup); extend FileData intercept. [[ragnarok-0804-vpro-source-bakes]]
- **Remove ._ Files** / **Install-over-eMMC** tool scripts — reported dead/not-working (baked, logic broken).
- **Auto-Sorter** — verify baked (memory said SD-only). [[ragnarok-game-transfer-and-store]]
- **Thor benchmark_stage** — device-gated no-op; needs on-device launch-and-measure. [[ragnarok-auto-calibrator]]
- **Translator / Babel Fish** — unbuilt (handheld + PC). [[ragnarok-autotranslate-REAL-SPEC]]
- **Charge current** bump (his GO) + **battery capacity** 2906→4000 (real pack) — DTB battery/charge edit pending.

Full written audit: `E:\Files\Ragnarok-FULL-AUDIT-20260806\RAGNAROK-FULL-AUDIT.md`.
