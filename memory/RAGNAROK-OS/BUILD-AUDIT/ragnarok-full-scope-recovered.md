---
name: ragnarok-full-scope-recovered
description: "The COMPLETE scope of Bentaco's Ragnarok/Valhalla BT OS — deep-dived from the full transcript after the working checklist was badly incomplete. Source of truth = F:\\Files\\Ragnarok-Master-Checklist.md."
metadata: 
  node_type: memory
  type: project
  originSessionId: 72c5f8ee-fc81-4bfd-a895-ff305aa0983b
---

On 2026-07-16 Bentaco (rightly) blew up because the working checklist kept missing things he'd asked for. I deep-dived the FULL 19,153-message transcript. **The complete master list now lives at `F:\Files\Ragnarok-Master-Checklist.md` (sections A–Q) — treat it as the source of truth; do NOT work from compaction summaries alone, the full history has far more.** See [[apply-fixes-be-proactive]], [[bentaco-user-profile]]: believe him and LOOK; he's been right essentially every time.

## The biggest subsystems I had NOT been tracking (now in the checklist):
- **BLUETOOTH + CHARGE-WHILE-HOSTING = the whole POINT of the OS** (console+handheld: docked to a TV it must CHARGE *and* run BT controllers via an OTG splitter, or the battery dies). Full blueprint exists: `reference_bluetooth_dongle_bridge.md` + `F:\Claude\BT_archive`. Bake in: btusb/btrtl/btbcm/btintel/hci_vhci; **Broadcom `/lib/firmware/brcm/BCM20702A1-0b05-17cb.hcd`** (winterheart repo) → Kinivo BTD-400 / ASUS USB-BT400 = THE good dongle; Realtek + others = cheap-to-good coverage; **btbridge.py** userspace HCI bridge (fallback for counterfeit CSR 0a12:0001 clones); USB autosuspend OFF (stops controller drop/timeout); BT-audio PulseAudio (secondary — TV does audio when docked).
- **Charge-while-hosting ROOT CAUSE**: a BT/OTG service was FORCING otg_mode=host at boot → broke charging AND WiFi; and bringing up hci0 makes **ConnMan reset the network → WiFi/SSH drop**. Fix: udev-driven bridge (not boot-forced) + stop ConnMan managing BT + the RK817 charger DTB properties (`power_dc2otg` etc). Charge-while-OFF also wanted.
- **STABILITY bugs**: constant sleep-mode (won't stay on), plugging power while OFF auto-boots, shutdown-reboots (FixShutdown.sh / RK817), WiFi probe race (wifi-selfheal.service reloads rk915).
- **PERF/OC**: governor = "beautiful idle + INSTANT snap-to-max on game launch" (NOT schedutil — made Crazy Taxi sluggish); CPU OC target ~2300–2500 (firmware-capped 2016 today; RG43V physical RAM = 1GB); **3–4 GB effective RAM via ZRAM**; all 4 cores on. Two-tier gate: safe→stock free, past-stock needs Ride-of-the-Valkyries consent (see checklist 20b–20e).
- **Two editions**: **Ragnarök BT** (maxed + heat-sink guide) and **Valhalla BT** (balanced). Command center = **"Bentaco's Performance Manager"** with a live "Effective RAM: X.X GB" readout.
- **Definitive controls (he says STILL wrong)**: A=back / B=confirm; Brake=L1 / Gas=R1; Save=D-pad DOWN / Load=D-pad UP; Exit=Select+Start ×2; Menu=Select+X.
- **BIOS**: from `F:\Files\RetroarchSystemFiles` (unzipped), non-destructive, leave out huge source-port data, link = archive.org/details/RetroarchSystemFiles.
- **GitHub listing** must name the dongles + links, say it removes the AISLPC eMMC-4.7 locked bootloader (multi-panel: all AISLPC 4.7 handhelds), and list baked-in BIOS.

Related: [[ragnarok-os-fixes-applied]] (what IS done in the tree), [[ragnarok-art-inventory]] (his art), [[custom-os-build-plan]], [[rg43v-charging-diagnosis]].
