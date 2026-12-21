---
name: ragnarok-rg52mini-bt-charge-3pieces
description: "8/6 read Aug 3-5 SUPERX archives. RG52 Mini = same RK3562 as RG43V Pro. The BT+charge goal = THREE SEPARATE STAGED proofs (by adapter) that each capability works ALONE — NO config does charge+BT TOGETHER yet; that's the GOAL, not something any device already does (Cole corrected me twice: 'in stages, not at the same time'). Not hardware-bound (each piece works). Root cause of the no-combine: Mini DTB wires a HUSB311 USB-C controller; RG43V's doesn't. Open: does RG43V physically have HUSB311 (I2C2 disabled)."
metadata: 
  node_type: memory
  type: project
  originSessionId: d27cf547-25b0-4c0f-a0a2-65a62ec42bcb
  modified: 2026-08-06T17:43:47.806Z
---

# 🎮🔌 RG52 MINI = the BT+charge answer, IN STAGES (read Aug 3-5 archives, 2026-08-06)
Cole's Aug 3-5 remote-control sessions (SUPERX backup: 2e232711 / 6d761b86 / e5327669). NOT a "boot Ragnarök on the Mini" job. ⛔ Corrects TWO overstatements (mine 8/6 AND the earlier instance's): the Mini does **NOT** do charge+host+BT all at once. It does them in **STAGES, by adapter.** Cole: *"It does it in different stages remember please read properly... that's crucial as fuck, don't fuck up the info."*

## THE THREE PIECES (each a SEPARATE stage — NONE combines charge+BT)
1. **RG52 Mini + plain/chunky OTG adapter → Bluetooth WORKS** (host only; not charging in this config).
2. **RG52 Mini + Y-splitter OTG → CHARGES, but Bluetooth DROPS.**
3. **RG43V Pro + Y-splitter → Bluetooth turns ON, but WON'T charge.**
Three proofs that each capability exists somewhere; **NO config does charge + BT together yet.** THE GOAL = one config so the **POWERED Y-splitter** does **charge + Bluetooth together** — first on the RG43V, then baked into the OS for **EVERY AISLPC handheld it runs on that's physically capable** (RG43V / RG43H / RG52 Mini / etc). = "the whole point of my OS." ⛔ Do NOT claim any device already does both at once. ⛔ Do NOT contradict Cole's physical testing with old bench readings — his adapter-by-adapter results are ground truth (RG43V + Y-splitter = BT-on / no-charge).

## ⚡ THE POWERED SPLITTER = the crux (Cole: "the only way to do it right")
The Y-splitter is **POWERED**: wall power in → splits to (1) **CHARGE the handheld battery** + (2) **POWER the USB dongle SEPARATELY** (dongle runs off the WALL, never the handheld battery → no battery drain, no "dongle-power" toggle needed — see [[custom-os-build-plan]]). **Why this is the ONLY way:** a single handheld port can't be a charge-INPUT and also source VBUS OUT to a dongle at once — but if the splitter powers the dongle externally, the port only has to do TWO things together: **accept charge + act as USB HOST for the dongle's DATA.** It never powers the dongle. That "host-data-while-charging" IS the whole fix. 🔬 Aug-5 evidence: the Kinivo had power (blue light, from the splitter) but the RG43V port stayed in charge/device mode, never went host → `lsusb` was **EMPTY** = dongle powered but not enumerated. The HUSB311 Type-C controller is what lets the port be host (data) while charging.

## Why it's NOT hardware-bound
Every individual piece works on this silicon (BT works; Y-splitter charging works; BT-over-Y-splitter works) — so the blocker is COMBINING them = a config/DTB problem, not a hardware wall. Corrects [[ragnarok-bt-charge-typec-husb311-diff]] ("hardware-bound, no software fix" = WRONG).

## ROOT CAUSE of the no-combine (found Aug 5, by diffing the DTS — both are in the build tree)
- **Mini DTS** (`rk3562-rg52mini.dts`) wires a real **USB-C controller: HUSB311 (Hynetek TCPC) on I²C2 @ 0x4e** + `usb-role-switch` on dwc3 + `rockchip,vbus-always-on` + **USB-PD** (`usb-c-connector`, PDO_FIXED) + RK817 charger extcon → the TCPC. The TCPC arbitrates host-vs-device from the Type-C CC pins & negotiates power — the path that could let host + charge coexist.
- **RG43V DTS** (`rk3562-rg43v.dts`) wires NONE of it → legacy `usb2phy` extcon, charge-detect vs host **mutually exclusive** (charger wins → device mode). The DTS diff = the candidate fix. (Also in tree: `chargefix-uboot.img.RG52MINI-BROKEN-BAK` in u-boot-RK3562/prebuilt.)

## ✅ DECIDING QUESTION ANSWERED (8/6, from the DOWNLOADED stock eMMC — no handheld)
**Does the RG43V physically HAVE the HUSB311 chip? YES — confirmed.** The RG43V's OWN stock eMMC (`E:\Files\RG43V_Pro_Cbro_e63cec_20260723_EMMC_update\...img`) device tree declares **`husb311@4e` (4× node) on `i2c@ffa10000` — bus status "okay", node status "okay", + `usb-c-connector`** — same wiring as the Mini. Ragnarök's `rk3562-rg43v.dts` wires NONE of it (just `dr_mode="otg"`). So the chip IS on the board; Ragnarök strips its config. **⇒ the BT+charge fix is pure SOFTWARE (DTB), no hardware wall.** (Method: a `husb311@` node-name only exists in a DTB, never the kernel driver's match table — so its presence in the stock image = the board DTB declares the chip. dtc = `build.ROCKNIX-RK356X.*/build/linux-*/scripts/dtc/dtc`.)
### FIX (needs Cole's GO + build/flash to prove live)
Port the Type-C block into Ragnarök's `rk3562-rg43v.dts` — `husb311@4e` node + `i2c@ffa10000` enabled + `usb-role-switch` + `vbus-always-on` + `usb-c-connector` + RK817 charger extcon → the TCPC — copied from `rk3562-rg52mini.dts` (or the RG43V's own stock DTB; same wiring). Expected: port hosts the dongle's DATA while charging = charge+BT together on the Y-splitter.
### SCOPE (per-device — matches "all AISLPC that CAN")
RG43V ✓ has the chip; RG52 Mini ✓ has it; **RG43H stock had NO `husb311@` node** → not every AISLPC board has it. OS enables the feature per-board where the chip physically exists.
Sources on E:: `RG43V_Pro_Cbro_...EMMC_update` (stock), `AURKNIX-RK356X.aarch64-20260710-RK3562.img[.gz]` (ROCKNIX base), `Ragnarok-CardUpdate/device_trees/rk3562-*.dtb`, `Ragnarok-source-snapshot-20260718.tar.gz` (source). Cole's directive: stay on V Pro; Mini "together" later; don't drag back unprompted. [[ragnarok-otg-aca-software-path]] [[bentaco-remote-control-phone]]
