---
name: ragnarok-0805-open-items-and-docs
description: "8/5: new bugs Cole flagged (File Manager never fixed; Remove-Files popups too small/confusing) + two Google plan-of-attack docs written for the eMMC-install and Thor-Calibrator problems + the PC->F: backup (his PC ships for repair tomorrow, build tree + .claude not yet copied)."
metadata:
  node_type: memory
  type: project
  originSessionId: 2e232711-cb2c-43d1-89d8-6bfffb2dce69
  modified: 2026-08-05T09:55:40.310Z
---

# 🗂️ 8/5 open items + Google docs + the shipping-PC backup

Running list also on F: `F:\Files\Ragnarok-OPEN-ITEMS-20260805.md`.

## 🐛 New bugs Cole reported 8/5 (NOT yet fixed)
1. **File Manager — never fixed.** He says it still was never done. ⚠️ I don't have the specifics of what's wrong — ASK him (won't open? crashes? wrong menu?) before touching it, don't guess.
2. **"Remove Files" popups unreadable + confusing.** In Tools → Remove Files: a popup appears in the RIGHT CORNER too small to read, then a second tiny popup says it's clearing files, then it closes itself and dumps back to Tools. Fix = make those notifications big/readable (same family as other popup-size fixes), confirm what it removes, don't silently vanish. Find which Tools entry/script drives "Remove Files" + its OSD/notification size.

## 📄 Two Google plan-of-attack docs WRITTEN (grounded, anti-hallucination, on F:)
- **eMMC install:** `F:\Files\Ragnarok-GOOGLE-eMMC-install-plan.md`. The stuck EmuELEC 4.7 on the eMMC; RK3562 BootROM runs the eMMC idbloader FIRST; on real HW the clone "doesn't seem to clear" the 4.7 (loop-sim says it does) → Q1/Q2 = what survives (eMMC HW boot partition `mmcblk0boot0/1`? end-of-device backup?). NO blanket wipe (charging lives on the signed-FIT charge u-boot). [[ragnarok-emmc-never-wipe]] [[ragnarok-idbloader-sector64]] [[ragnarok-maskrom-unbrickable-recovery]]
- **Thor Calibrator:** `F:\Files\Ragnarok-GOOGLE-Thor-calibrator-plan.md`. Blocker = `benchmark_stage()` no-op because headless-silent FPS is unreliable across cores (some free-run/measurable, some stay real-time → false 0.00× → wrong core switch). Need trustworthy on-device per-game FPS/headroom + real visible launch/handoff + failure-classification for the broken-ROM ledger + per-game core assignment that survives a scrape. [[ragnarok-auto-calibrator]] [[ragnarok-thor-benchmark-primitive]]

## 💾 PC → F: BACKUP (⏰ his PC ships for repair TOMORROW — must finish, everything to the external F:)
Cole: "everything, every spot, all to F:." Confirmed the 3: newest finished image + all memories/skills + the entire build environment.
- ✅ Finished image → `F:\Files\Ragnarok-BT-OS-RG43V-0805-EVERYTHING.img.gz` (moved off C:, single copy).
- ⏳ `.claude` (memories+skills+hook) = **2.6G** on C: → F:. PENDING.
- ⏳ WSL build tree `/home/builder/aurknix-build` = **191G** → F:. PENDING. **Tar it** (preserves symlinks/perms; a raw copy to NTFS/exFAT loses them). F: has 2.0T free.
- Also other .img.gz still on C:\Users\Benta\Downloads (AURKNIX base, ROCKNIX bases, older Ragnarok images) → move to F: (he wants C: empty; no multi-GB dupes).
