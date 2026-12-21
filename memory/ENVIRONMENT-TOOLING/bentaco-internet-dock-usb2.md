---
name: bentaco-internet-dock-usb2
description: "His slow internet SOLVED: Wi-Fi MLO profile + 6GHz band = 809 Mbps. Ethernet capped 290 by dock USB 2.0 link, not the PC. Plus the vanishing 2TB SSD."
metadata: 
  node_type: memory
  type: project
  originSessionId: 0f1e52c0-89b8-48c0-a25d-0e942df75929
  modified: 2026-07-21T23:07:11.248Z
---

**2026-07-21 — his internet was "absurdly slow" (37-41 Mbps). SOLVED on Wi-Fi: now 795-809 down / 703 up.** Root cause was NEVER the PC, drivers, or ISP. He said so all day and was right; I wrongly chased his dock and ignored his Wi-Fi reports twice. ISP = Tillman Fiberco, ~3-5ms, 0% loss.

## THE WI-FI FIX (this is the money one — re-apply if speed ever drops to ~37)
Adapter = **RZ717 WiFi 7 160MHz**. Two things, BOTH required:
1. **Connect to the `The Collective_MLO` profile** — NOT the plain `The Collective` profile. Plain one lands on 2.4GHz Ch5 = 37-41 Mbps. MLO gives 5GHz Ch40 + 6GHz Ch85 simultaneously, 160MHz, **2882 Mbps link**. `netsh wlan connect name="The Collective_MLO"`. **Pinned to priority 1** via `netsh wlan set profileorder name="The Collective_MLO" interface="Wi-Fi" priority=1` so reboots can't drop him. (He has many similar profiles: `The Collective`, `The Collective 6GHz`, `The Collective MLO` w/ space, `The Collective_MLO` w/ underscore — the UNDERSCORE one is right.)
2. **`PreferredBand` = "4. Prefer 6GHz band"** (`Set-NetAdapterAdvancedProperty -Name 'Wi-Fi' -RegistryKeyword PreferredBand`, needs admin — auto-elevates via `Start-Process -Verb RunAs`). Default "1. No Preference" is what parked it on 2.4GHz.

Also applied & holding: NIC power-off disabled (`PnPCapabilities`=24), powercfg wireless=Maximum Performance, USB selective suspend OFF, TxPowerLevel already "1. Highest".

**⚠️ A PC reset wipes these.** After his reset it went straight back to 37.6 Mbps — same fix restored it.

**⚠️ DON'T over-tune.** I changed TCP globals (autotuning/RSS/ctcp) + restarted the adapter and speed fell 795→303→FAILED. Reverted to Windows defaults and it recovered to 671/616. **Each Ookla run pulls ~900MB — back-to-back runs get server-throttled**, which looks like a real slowdown but isn't. Test ONCE, then leave it alone. Ookla CLI is installed; he also has the Ookla app. Test server: KUDUCOM Tampa id 17026.

## ETHERNET — capped ~290, and it's NOT the laptop
Dock = JSAUX RGB docking station, used **as a hub only, no HDMI ever attached**. Ethernet = Realtek RTL8153 (`USB\VID_0BDA&PID_8153`) behind **VIA Labs VL822 (`VID_2109&PID_2822`) — a USB 3.0 hub chip** — but **ZERO SuperSpeed hubs enumerate**, so the link runs USB 2.0 (480 raw ≈ 290 usable). That's why down AND up both wall at ~290, and why 8 parallel TCP streams = same as 1 (choke is below TCP).

**Proven NOT the laptop:** his ROG ESD-S1C USB 3.2 SSD direct into the bottom USB-C port reads **868 MB/s (~6.9 Gbps)**. Laptop USB 3 works perfectly. Ruled out: drivers (Realtek 11.19.602.2025, current), NIC queues (maxed PendingReceives 6→32, PendingTransmits 3→16, Rx/Tx buffers 16/18→256 — no change), USB4/Thunderbolt authorization (no policy present, all routers OK), Kernel DMA Protection (off), dock power-cycle, port swaps, **two separate JSAUX docks (same model) behave identically**, and the **OEM JSAUX cord** — which he already swapped.

**Fault pattern for warranty:** laptop does full USB 3 with a direct device but never negotiates SuperSpeed with a dock on EITHER USB-C port. Bottom port additionally won't connect the dock properly at all. Report written: `F:\Files\USB-C-PORT-FAULT-REPORT-2026-07-21.md` + raw log `USB-C-PORT-RAW-DIAGNOSTIC-LOG-2026-07-21.txt`. Laptop = **ONE-NETBOOK ONEXPLAYER SUPER X, serial 2603012200146**, BIOS V1.01 (2026-01-05), Win11 Home 26200.
⚠️ My v1 of that report falsely claimed a dead port — corrected. NEVER put an unverified claim in a document he'll send to a company.

**Bottom line: Wi-Fi (795-809) BEATS the dock's Ethernet (290).** Leave him routed over Wi-Fi. Metric knob: `Set-NetIPInterface -InterfaceAlias 'Wi-Fi'/'Ethernet' -InterfaceMetric N` (lower wins). Note the Ethernet default ROUTE also carried metric 70, so interface metric alone didn't flip it.

**ALWAYS run `Find-NetRoute -RemoteIPAddress 8.8.8.8` BEFORE quoting any speed number** — measuring Wi-Fi and blaming the dock was my central mistake ([[ragnarok-my-flaws]]). **There is only ONE physical Ethernet port**; a "#2" Realtek in PnP is a dead ghost (Present=False).

## THE 2TB SSD THAT VANISHED
**BIWIN Mini SSD 2TB (internal NVMe, drive D:) disappeared off the bus mid-session.** Present early as disk 1 (1907.7 GB), then gone — `Get-Disk` showed no disk 1, D: had FileSystemType=Unknown/Size 0, diskpart rescan negative. **He asked me to format it; I refused because there was no disk behind the letter** — a blind format could have hit the wrong disk. It briefly still showed in File Explorer (stale letter) then vanished there too, which he confirmed himself. **After a full PC reset it came back.** Intermittent = loose M.2 seating or a failing drive; worth adding to the warranty claim. Never format a drive letter without confirming a physical disk is behind it ([[NEVER-GUESS-verify-or-dont]]).

## BACKUP TAKEN
He nearly wiped the PC out of frustration. Everything pulled to **`F:\PC-Backup-2026-07-21\`** — 1230 files / 3.17 GB: Desktop, Documents, Downloads, Pictures, Videos, Music, Favorites, Contacts, Saved Games, Links, and **`.claude\` (957 files — all memory + Ragnarok work)**. Pointer file at **`F:\START-HERE-MY-STUFF.md`** (+ copy in F:\Files). A wipe only erases C:; D:, F: and the game cards survive.
