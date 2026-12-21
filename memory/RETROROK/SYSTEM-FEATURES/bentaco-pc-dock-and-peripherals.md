---
name: bentaco-pc-dock-and-peripherals
description: "Cole's PC dock + peripherals: JSAUX HB1201S dock (firmware SUPPORT-gated, don't hunt it), Saramonic mic iAP yellow-bang is BENIGN, dock ethernet updated 8/9."
metadata: 
  node_type: memory
  type: reference
  originSessionId: 5156fc91-5cdc-4a32-bdf2-a57e292c377b
  modified: 2026-08-09T22:06:14.535Z
---

**Cole's PC + its dock/peripherals (checked 8/9/2026).** PC = AMD Radeon 8060S iGPU (Ryzen AI Max class), MediaTek Wi-Fi 7 MT7925, Windows 11 24H2 (build 26100).

**🔌 Dock = JSAUX RGB Docking Station HB1201S** (12-in-1 Pro, transparent black, USB4/USB-C). ⛔ **Its firmware is SUPPORT-GATED — NOT publicly downloadable.** JSAUX only sends it by email ([EMAIL REMOVED]); there is NO download center, and the XDA/GBAtemp threads for this exact dock are people asking with ZERO answers. The only public JSAUX firmware tool is for the HB0602/HB0603 (Chrontel CH7217) — a DIFFERENT chipset that would BRICK the HB1201S. **Do NOT send Cole hunting for HB1201S firmware; it isn't out there.** That firmware only fixes 4K60Hz blue/green-screen + HDR-gray bugs, so it's not needed unless he hits those. (He does NOT want to "draft an email to support" — offered, rejected hard.)

**🎤 Saramonic Air SE wireless mic — the "iAP Interface" yellow-bang is BENIGN.** In Device Manager it shows Error (problem code 28 = no driver) on its **"iAP Interface"** = the Apple/iOS-only accessory port (USB\VID_2F05&PID_003B&MI_01). **Windows has no driver for an iAP interface and needs none — there is NO file to install.** The mic itself works fine (live as "Microphone (Saramonic Air SE)"). ⛔ **Do NOT try to "install the missing driver" for it — that dead-end "missing file" runaround is exactly what annoyed Cole (a prior instance did it too).** Leave it.

**✅ Dock ethernet updated 8/9/2026.** Realtek USB GbE (RTL8153, VID_0BDA&PID_8153): 1153.15.20.327 (2024-03) → **WHQL 1153.22.20.113 (2026-01)**. Windows Update offered nothing (said current); got it from the **Microsoft Update Catalog**. METHOD to reuse for driver updates: catalog `DownloadDialog.aspx` POST with the updateID → `.cab` from `catalog.s.download.windowsupdate.com` → `expand.exe cab -F:* dir` → **verify the `.cat` Authenticode = Valid + signer "Microsoft Windows Hardware Compatibility Publisher" (WHQL)** → `pnputil /add-driver <inf> /install` (silent-elevated via [[windows-silent-elevation]], no UAC prompt shown). Everything else (AMD GPU 2026-07, Wi-Fi 7 2025-12, Realtek/Cirrus/AMD audio, SanDisk SDDR-B751 card reader + 238GB card) was already current. The "2006"-dated NIC entries are Microsoft built-in virtual adapters — normal, NOT stale.
