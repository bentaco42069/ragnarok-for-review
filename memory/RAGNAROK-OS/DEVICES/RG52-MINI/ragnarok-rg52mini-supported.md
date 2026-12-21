---
name: ragnarok-rg52mini-supported
description: "CORRECTION (8/4): the RG52 Mini is a fully-supported RK3562 target of our Ragnarök build — same chipset as RG43V. dtbselect has TWO Mini entries (AIC8800 + RK915 v1). Ragnarök goes on the Mini. Device map fixed: .54 = grayish-black V Pro (main), .70 = Purple V Pro (test). NO IP is 'the Mini'."
metadata:
  node_type: memory
  type: project
  originSessionId: 2e232711-cb2c-43d1-89d8-6bfffb2dce69
  modified: 2026-09-02T03:36:28.046Z
---

# 🎮 RG52 Mini IS a supported RK3562 target (Cole was right — 8/4)

I repeatedly dismissed the Mini. Cole was right on every point. Verified against OUR build source + AISLPC's site + the AURKNIX release page.

## The facts (all verified)
- **RG52 Mini = RK3562**, the SAME chipset as RG43V Pro / RG43H Pro. AISLPC ships all three under ONE unified **RK356X** image.
- **Our Ragnarök build already fully supports the Mini.** In `devices/RK356X/packages/rk356x-dtb-select/dtb_selector.py`:
  - `("AISLPC RG52 Mini", "device_trees/rk3562-rg52mini.dtb")` — **AIC8800 WiFi**
  - `("AISLPC RG52 Mini v1 (RK915 WiFi)", "device_trees/rk3562-rg52mini-v1.dtb")` — **RK915 WiFi**
  - (also RG43H, RG43H v1, RG43V, RG43V v1 — same default/v1 WiFi split)
  - **This is the "two versions of Mini built into the DTB loader" Cole kept telling me.**
- Full Mini quirks dir `packages/hardware/quirks/devices/AISLPC RG52 Mini/`: `ledcontrol` (dual-GPIO power LED gpio96/97), `fancontrol` (chassis fan), `hdmi-speaker` (mute rk817 on HDMI), `battery_led_status`, `010-wifi` (handles BOTH `rk915` and `aic8800D80` — Rev A = rk915, Rev B = AIC8800D80). Plus `aic8800-firmware` package ("AIC8800D80 SDIO WiFi/BT firmware for RG52 Mini").

## Why his chip "didn't work" on the Mini (the real cause)
Almost certainly the **dtbselect WiFi variant mismatch** (or an OLD Ragnarök image predating the Mini dtb). To run Ragnarök on the Mini: flash the current Ragnarök RK356X image → run `/flash/dtbselect` (or DtbselectWin64.exe) on the boot partition → pick the RG52 Mini entry matching the Mini's WiFi chip (**try v1/RK915 first**, else the default AIC8800 entry). NOT stuck on 4.7 — it just needs the right DTB entry.

## Base OS = AURKNIX (AveyondFly fork of ROCKNIX)
- Our build is `aurknix-build`; base = **AURKNIX** = `github.com/AveyondFly/distribution_rocknix` (fork of ROCKNIX/distribution). AISLPC lists AURKNIX on the RG52 Mini download page.
- **Newest base = `20260710`** (Jul 10 2026). RK3562 support ADDED in `20260623`. 20260710 adds Vulkan for RK356X + RK3566-in-RK356X (BSP 5.10 kernel, better sleep battery drain).
- **Downloaded + sha256-verified:** `C:\Users\Benta\Downloads\AURKNIX-RK356X.aarch64-20260710-RK3562.img.gz` (1,838,725,861 B, sha256 `4f3596db…30089c`). Kept for rebasing/comparison to get Ragnarök on the Mini.

## ⛔ DEVICE MAP — corrected (I had this WRONG)
- **`.54` (192.168.68.54) = grayish-black V Pro = HIS MAIN** (hands-off risky tests).
- **`.70` (192.168.68.70) = Purple V Pro = disposable test device** (I knocked its SSH off with an `ip link` test; power-cycle restores it — Ragnarök card, ssh.enabled=1).
- **NO IP is "the Mini."** Earlier memory ([[ragnarok-bt-charge-typec-husb311-diff]]) wrongly called .70 "the Mini" — that is WRONG; ignore it. The Mini is a separate physical RG52 Mini unit, not yet running Ragnarök.

## SSH on 4.7 (the actual answer, from the 7/12 archive)
Stock 4.7 ships `ssh.enabled=0` (firstboot re-forces 0) → SSH BLOCKED. We never enabled it on 4.7 itself — we ran the **Ragnarök/ROCKNIX card** (our build seds `ssh.enabled=0→1`, so SSH is ON) in the same hardware. On a Ragnarök card SSH is on by default (or Main Menu → Network Settings → Enable SSH). [[ragnarok-device-ssh]] [[ragnarok-subdevices-multichip]]

## ⏳ STATUS 8/6 — NOT yet verified-booted on the real Mini (Cole asked "did you solve it")
Honest: DIAGNOSED, not confirmed. The Mini has never actually run Ragnarök — the fix PATH is known (right image + right Mini DTB via dtbselect, try RK915/v1 first), but no confirmed boot. **The #1 missing datum is the actual boot SYMPTOM** (dead-black / garbled / splash-freeze / bootloop / boots-but-no-wifi) — that names the failing layer. Full paste-ready question set (split: only-Cole-can-answer vs Claude-verifies-in-build-tree vs Gemini-Pro) saved at **`E:\Files\Ragnarok-RG52Mini-BootQuestions-20260806.md`**. Claude-answerable next: confirm the baked image ships both rg52mini DTBs + whether the Mini's RAM needs its own DDR blob.

## 🔑🔑 2026-09-01 — CRUCIAL (Cole): STOCK chips CROSS-BOOT with NO DTB change; OUR chip does NOT → we missed BOOT-TIME auto-DTB selection
**Cole's live finding (believe him):** he took the **STOCK chip out of the RG43V Pro, put it into the RG52 Mini, and it booted PERFECTLY — no DTB changes, nothing** — and the same works the other direction with the stock chips. But **our OS-build chip does NOT cross-boot** like the stock one (the exact problem we kept hitting and couldn't figure out).
**⇒ REFRAMED DIAGNOSIS (SUPERSEDES the "just run dtbselect / WiFi-variant mismatch" theory above):** the stock unified RK356X image does **BOOT-TIME AUTOMATIC device-detection → DTB auto-selection** — it reads the board/hardware ID on EVERY boot and loads the matching DTB from a set shipped on the boot partition. That's why ONE stock chip runs on both the Mini and the V Pro with zero manual steps and zero DTB edits. **OUR build relies on a MANUAL/install-time selector** (`devices/RK356X/packages/rk356x-dtb-select/dtb_selector.py`) that bakes ONE DTB → our chip is locked to the device it was set for → doesn't cross-boot.
**⇒ THE MISSING PIECE TO LOCATE + PORT:** the stock image's **boot-time auto-DTB mechanism** = (a) the bootloader / early-init reading a hardware/board ID (u-boot ADC / board-id resistor / EEPROM) → picking the DTB, and (b) shipping ALL RK356X device DTBs on the boot partition. Port that into `aurknix-build` so our Ragnarök chip cross-boots the same. ✅ **LOCATED IN SOURCE 2026-09-01 (WSL `aurknix-build`, verified — this IS what we missed):**
- Our selector = `projects/ROCKNIX/devices/RK356X/packages/rk356x-dtb-select/dtb_selector.py` — docstring: *"Interactive menu to pick device vendor and model → auto-generate the extlinux.conf."* ⇒ **MANUAL, one-time pick → writes `extlinux.conf` to ONE DTB → chip locked to that device → no cross-boot.** (Also ships a Windows `DTB Selector.exe`/`.ps1`/`.bat` = manual PC-side picker.)
- **NO board-ID auto-detection exists in our RK356X build:** grep for `saradc`/board-id/auto-detect returns ONLY the DTS hardware nodes (the ADC is *defined in hardware*) — **no script reads it to auto-pick a DTB.** So our build has the sensing hardware but never uses it to choose the DTB.
- The stock AISLPC image auto-detects at boot (Cole's cross-boot proof). **⇒ THE MISSING PIECE = boot-time auto-detection: read the board-ID (the SARADC channel the stock uses) → auto-select/write the matching DTB at boot** (in u-boot or an early-boot hook), shipping all RK356X DTBs. That makes ONE Ragnarök chip cross-boot like the stock. 🔴 NEXT (needs Cole's GO — kernel/boot change): find the exact SARADC channel + per-device voltage/ID values the stock keys on (compare the downloaded stock image `C:\Users\Benta\Downloads\AURKNIX-RK356X...img.gz` boot partition vs ours), then add the auto-detect. ⛔ do NOT flash/build without his GO. [[kernel-dtb-ddr-boot]] ⭐ Cole: "I didn't even have to change any DTB shit — took the stock chip from the V Pro, put it in the Mini, it worked, no problem." This is the crucial datum we were missing.
