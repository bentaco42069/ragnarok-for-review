---
name: ragnarok-bt-charge-typec-husb311-diff
description: "WHY the RG52 Mini does BT-dongle + charge together and the RG43V can't — the Mini's DTS wires a USB-C controller (HUSB311 TCPC) + usb-role-switch + USB-PD; the RG43V uses the legacy usb2phy path where charge XOR host. Fix = port the Type-C DTS block IF the RG43V board has the chip."
metadata: 
  node_type: memory
  type: project
  originSessionId: 2e232711-cb2c-43d1-89d8-6bfffb2dce69
  modified: 2026-08-05T11:20:43.987Z
---

# 🔌📶 BT dongle + charge-while-hosting — root cause (8/3), NOT yet fixed

## 🧊 8/5 — OTG INSTANT-RESET is HARDWARE-BOUND, NO software fix (device + driver + RK817-datasheet VERIFIED; SUPERSEDES the boost-software-knob leads #20/#25/#30 and every round-5/6/7 DT idea)
The "**ANY OTG adapter → instant hard reset**" bug = RK817 boost inrush → VSYS UVLO, and there is **NO software lever**. Proven cold, three ways:
- **Driver:** `rk817_boost_ops` (drivers/regulator/rk808-regulator.c, linux-0c1ad27) = `{list_voltage,map_voltage,get/set_voltage_sel,enable,disable,is_enabled,set_suspend_en/dis}` — **NO `.set_current_limit`**, and the driver **never parses `rockchip,boost-soft-start`**. So `regulator-min/max-microamp` + `boost-soft-start` on ANY node (BOOST or OTG_SWITCH) are a **silent no-op** — the framework has no callback to apply them.
- **Register `0xDE` (RK817_BOOST_OTG_CFG):** bits **[2:0] = VOLTAGE select** (`RK817_BOOST_VSEL_MASK=0x7`, 4700–5400 mV); bits **[7:3] reserved/read-only**. **NO ILIM / soft-start bits** in 0xDE, the charger block, or anywhere in RK817 silicon (Google-Pro round-7 vs the datasheet). `BOOST_ILMIN_MASK` in rk808.h is a **generic RK808 define, UNUSED** by the RK817 path.
- **LIVE READ (.54, read-only `i2cget -f -y 0 0x20 0xDE`) = `0x08`** → VSEL=0 = boost **already at its 4.7 V floor** (bit3 set = a boost/OTG function bit, not ILIM). So even Pro's one marginal lever ("drop boost to 4.7 V") is **ALREADY pulled → zero headroom**.
- Fixed HW boost peak ~3.5 A ≫ what a 1S pack tolerates on a 0 V-cap hotplug → VSYS UVLO → instant reset. `WARN core.c:2861` = crash-cleanup **symptom**, not cause.
- **Charge-XOR-Host CONFIRMED** (Pro round-7): RK817 shares ONE inductor for buck(charge)/boost(OTG) → charge + OTG at once is **physically impossible on this PMIC**. Settles the "meld" for the RG43V's OWN PMIC; the Mini does it only via the separate **HUSB311 TCPC** path (below).
**⇒ Fixable ONLY in hardware: a ~100 µF cap on VBUS, or a current-limiting OTG adapter / load-switch (e.g. SGM2553). STOP chasing 0xDE writes / boost DT props / a `.set_current_limit` patch — the bits do not exist.** Read-only i2cget is fine; never WRITE PMIC boost regs expecting a current cap. Q&A: `F:\Files\Ragnarok-GOOGLE-FOLLOWUPS-round5/6/7-OTG.md`. [[ragnarok-never-substitute-his-numbers]]

## 🧩 THE THREE PIECES (Cole's framing 8/3 — CRUCIAL, do not mangle; he stressed it)
All the capability already exists, split across setups → reverse-engineer all THREE into ONE config
so the RG43V does charge + BT together on the Y-splitter:
1. **RG52 mini + chunky/plain OTG adapter** → Bluetooth works properly.
2. **RG52 mini + Y-SPLITTER OTG adapter** → CHARGES the unit, but NO Bluetooth.
3. **RG43V + Y-SPLITTER OTG adapter** → turns the Bluetooth adapter ON, but does NOT charge.
So: BT works (1,3), Y-splitter charging works (2), BT-over-Y-splitter works (3) — never all at once on
the RG43V. Piece-2 charging half ≈ the RG52's HUSB311 USB-C controller (below). ⚠️ Note this differs from
my earlier single live extcon read (I saw charge+no-BT on RG43V+splitter); TRUST COLE'S THREE PIECES,
re-verify on device during the BT phase, don't contradict him. ⛔ BT work FROZEN until I read every archive.

## The goal (Cole)
On the RG43V Pro, plug a USB **Bluetooth dongle (Kinivo)** through an **OTG Y-splitter** and have
it **connect BT AND charge at the same time** ("the meld"). The **RG52 Mini** (same AISLPC RK3562
board, just landscape+bigger screen) **does this already** — proven by Cole. BT itself is NOT the
problem: with a **plain stubby OTG adapter** the RG43V's Bluetooth already works (scans TV/handhelds,
controller connects) — the **full BT stack is present** (`btusb.ko` + friends, BlueZ
`bluetoothctl`/`hciconfig`, `bluetooth.service`). The ONLY gap is **charge + host simultaneously**.

## Live diagnosis on RG43V (.73)
- OTG port `fe500000.usb`, `dr_mode=otg`, sits in **device mode** (`/sys/kernel/debug/usb/fe500000.usb/mode=device`; active UDC).
- With the Y-splitter: extcon0 (`ff740000.usb2-phy`) = `USB=1 USB-HOST=0 USB_VBUS_EN=0 CDP=1` → it
  detects a **charger**, not a host cable → stays device/charge. `otg_switch` regulator = **disabled**
  (no VBUS to the dongle) → dongle powers (blue light) but **never enumerates** (`lsusb` empty).
- Forcing host (`echo host > .../mode`) briefly spins up the xHCI root hub then the role machine
  **yanks it back to device** (charger detection wins) and otg_switch stays off. Software-force alone loses.

## 🔑 ROOT CAUSE (the DTS diff, in our own source tree)
`projects/ROCKNIX/devices/RK356X/linux/dts/rockchip/` has BOTH boards:
- **`rk3562-rg52mini.dts` (WORKS)** wires a real **USB-C port controller: `usbc0: husb311@4e` on I2C2**
  (Hynetek HUSB311 TCPC) + `#include "dt-bindings/usb/pd.h"` + `usb-c-connector`/**USB-PD**
  (`PDO_FIXED(5000,3000…)`), `&usbdrd_dwc3 { /delete-property/ extcon; usb-role-switch;
  remote-endpoint=<&usbc0_role_sw>; }`, `&u2phy_otg { rockchip,vbus-always-on; }`, and the
  `rk817,charger` **extcon = <&usbc0>** (charger detection comes from the Type-C chip). The TCPC
  arbitrates host-vs-device via CC pins + negotiates power → **charge + host together.**
- **`rk3562-rg43v.dts` (OURS)** configures **NONE** of that → falls back to legacy `usb2phy` extcon
  where charge and host are mutually exclusive.

## ⚠️ OPEN QUESTION that decides the fix
**Does the RG43V board physically have the HUSB311 chip?** On the live RG43V, **I2C2 is not even
enabled** — buses are only `i2c-0`, `i2c-4`, `i2c-6`(HDMI); no `i2c-2`, no TCPC anywhere; existing
i2c clients only `0-0020`, `4-0050`. Can't probe 0x4e without enabling I2C2 = a **DTB change**.
Cole says "everything inside is the same" → likely present, but UNVERIFIED.

## Plan (careful — DTB changes = post-brick caution, do NOT do unsupervised)
1. Get the **Mini live over SSH** (Cole connects it via the **white cord** in RKDevTool/loader mode;
   enable its sshd; then it's wireless at **192.168.68.70** — it pings, port 22 currently refused,
   4.7/stock blocks SSH). Confirm the exact working Type-C/charger runtime config + same silicon.
2. **Port the Mini's Type-C DTS block** onto `rk3562-rg43v.dts` (enable I2C2 + husb311 + usb-role-switch
   + vbus-always-on + PD + charger extcon), rebuild **DTB only** (reversible swap, keep old DTB), reboot,
   check if the husb311 driver **binds** (chip present) and whether charge+host+BT then coexist.
Reference charger fix already in source: `devices/RK356X/patches/linux/005-rk817-charger-fix-plug-detection.patch`
(rewrites RK817 CHRG_IN=0xdb on unplug). Note stray `chargefix-uboot.img.RG52MINI-BROKEN-BAK` in the u-boot prebuilts.
## 🛠️ SOFTWARE-FORCE FALLBACK (kernel patch) — if the RG43V has NO HUSB311 chip (2 Google answers Cole shared 8/4; NEW, keep. Our kernel = 5.10)
If the board LACKS the TCPC, force simultaneous charge+host on the LEGACY usb2phy path by patching 3 kernel subsystems:
1. **USB PHY / controller** (`drivers/usb/phy/`, `drivers/usb/dwc3/` — or dwc2/musb): rewrite the **`id_gnd` state machine** — when the OTG ID pin grounds (adapter → normally host-ONLY), force a CONCURRENT Host+Charging profile instead of jumping host-only. (Our OTG port = `fe500000.usb`; find its role/extcon switch-case.)
2. **Power Supply class** (`drivers/power/supply/`, rk817 charger): make it report charging even while sending data out — `power_supply_is_system_supplied()` still returns **1** even when USB status = `USB_DIR_IN` (host/data-out).
3. **PMIC** (`drivers/mfd/` or `drivers/regulator/`, rk817): **directly write the charge-enable register / toggle the charging FETs** inside the **USB-connect event handler** — force `CHG_EN` on even when the role machine reads "Host," overriding single-port detection. This is the register-level lever the Mini's TCPC does for free.
**SPECIFIC CODE HOOKS (3rd Google answer 8/4 — exact functions, saves dig time when we build the patch):**
- **dwc3 controller:** override **`dwc3_set_mode`** — default toggles `DWC3_G_EXTERNAL` (host) / `DWC3_G_DEVICE` (peripheral); force a custom dual-role state so it does NOT shut down the charging regs while host is active. Also referenced: `dwc3_gadget_ep_queue`, `dwc3_vbus_over_current_enable`. (Our USB-C = `&usbdrd_dwc3` in the Mini DTS → dwc3 IS in play; confirm which controller `fe500000.usb` is.)
- **extcon:** patch the notifier in **`drivers/extcon/extcon-usb-gpio.c`** (or our chipset's extcon driver) so a Y-splitter detect broadcasts **BOTH `EXTCON_USB_HOST` + `EXTCON_CHG_USB_PD` at the same instant** — fakes charger+device on two virtual ports so battery-mgmt allows both.
- **PMIC/regulator:** hook the USB-init routine to directly call **`regulator_enable()`** on the charging loop (vbus/chg regulator) — bypass the battery charging state machine, force it regardless of USB state. The chg circuit maps to a specific regulator in the .dts. (`regulator_set_voltage` / `regulator_enable`.)

Google framing (matches ours): kernel reads the OTG **ID pin** → host vs peripheral; the Y-splitter sticks it in host (BT on, charge off); fix = a hybrid **DRP (dual-role data+power)** state + a **power-supply DTS property linking the charger AND host controller**. It's a **kernel/DTS patch, NOT a userspace daemon.** So: HUSB311 present → port the Mini TCPC DTS block (clean); ABSENT → this 3-subsystem software-force is the fallback. Still ⛔ frozen until the archive read + Cole's go.

## ⚡ 4 EDGE CASES + HOOKS (4th Google answer 8/4 — most detailed; #1 & #2 EXPLAIN our own live symptoms)
1. **VBUS bounce → debounce.** Powered Y-splitter: power traces connect a hair before data → kernel sees charge first, then data-pins ground → drops charge + flips host → endless state loop, never both. **= OUR LIVE SYMPTOM** ("force host → xHCI spins up → role machine yanks it back to device"). Fix: `msleep(150)` debounce in the **usb_phy interrupt handler** before evaluating cable state (let power+data stabilize before locking dual-role).
2. **OVP/OCP false short → spoof current.** In host mode the driver expects NEGATIVE current (power out); splitter pushing power IN = "impossible" direction → OVP/OCP trips → **charge gate SHUTS.** = WHY otg_switch/charge dies in host mode. Fix: intercept **`power_supply_get_property`** for **`POWER_SUPPLY_PROP_CURRENT_NOW`** → when Y-splitter flag active, return fake safe value (0 or small +) so the safety check doesn't cut charging.
3. **dwc3 dual-init.** dr_mode="otg" + **bypass `dwc3_core_init_mode`** auto pin-assignment; force BOTH **`dwc3_host_init`** AND **`dwc3_gadget_init`** at once (host data + gadget/charge concurrently).
4. **PD source contract (fast charge).** Into a Type-C PD brick, a device that thinks it's only a host never negotiates PD → charger defaults to 5V/0.5A or nothing. Fix: patch **`tcpm.c`** (`tcpm_state_machine`) — on Y-splitter detect, inject transition to **`TCPM_STATE_READY`** for POWER while keeping DATA state independent → forces the brick's power gates open. (Mini's husb311 TCPC runs through tcpm — directly relevant.)
5. **Wake locks in sleep.** BT data poll / incoming charger current can trigger wake events → screen snaps back on / breaks standby. Fix: conditionally block **`pm_wakeup_event()`** in the USB subsystem (`drivers/base/power/wakeup.c` or peripheral IRQ handler) when the Y-splitter flag is set → sleep ignores USB-data wake but keeps the charge circuit.
6. **Runtime-PM auto-suspend drops BT.** Kernel auto-suspends idle USB host controllers; our bypassed ID-monitoring means it won't auto-wake on a button → random BT drops. Fix: **`pm_runtime_disable()`** + **`pm_runtime_get_noresume()`** on the dwc3 device struct during dual-mode init → data lanes always-on.
7. **IRQ storm (⚠️ MAY BE OUR RANDOM-RESET BUG).** Hybrid state can fire thousands of PHY VBUS/ID IRQs/sec (thinks plug/unplug) → 100% CPU core 0 → stutter. **Our documented random-hard-reset suspect = the USB host-controller flapping every ~5s ([[ragnarok-dtb-pass-tested-targets]]) — likely the same mechanism.** Fix: `disable_irq_nosync()` state-lock — once dual-role is locked, mask VBUS/ID change IRQs; re-enable ONLY when a total VBUS drop = physical unplug.
8. **Thermal cutoff kills charge.** charge + emulation + USB bus = heat → thermal framework throttles charging to ZERO. Fix: patch thermal-governor trip points / a custom `cooling_device` — scale CPU/GPU clocks down (or step charge 9V→5V trickle) FIRST, don't slam the charge gate off. (Our device runs cool ~18°C = real headroom.)
9. **USB→audio notifier dropout.** USB dual-role state changes broadcast on the `atomic_notifier_chain`; the audio driver hears it, assumes a device reset, tears down the audio ring buffers → ~1s sound stutter on charger connect/disconnect. Fix: filter inside the `usb_register_notifier` block — mask the event from the audio subsystem when Y-splitter state is locked. (⚠️ our BT audio = PipeWire/bluez on a USB dongle, so verify the path applies.)
10. **BC 1.2 DCP misdetect → 500mA trickle (NON-PD bricks).** BC 1.2 looks for a D+/D- short to ID a Dedicated Charging Port; the BT dongle occupies the data lines → check fails → useless 500mA. Fix: override **`power_supply_set_usb_type`** in `drivers/power/supply/power_supply_core.c` — Y-splitter active → SKIP pin detection + hard-register `POWER_SUPPLY_USB_TYPE_DCP`/`CDP` → draw 1.5-2A. (Non-PD-brick complement to the tcpm PD contract in #4.)
11. **DMA boundary crash.** dwc3 scatter-gather DMA + our PMIC register writes = bus-latency spikes; a DMA hit in that window reads a bad address → kernel page fault/crash. Fix: wrap PMIC register writes in a spinlock or use DMA barriers (`wmb()`/`rmb()`) to sync DMA queues around touching charge state.

⚠️ **ANDROID-vs-US mismatch to watch (recurring in these Google answers):** several assume ANDROID (lmkd, init.rc, /system//vendor//data, "Android/Linux kernels"). **Ragnarok = ROCKNIX = LINUX + systemd, NOT Android.** So: NO `lmkd`/`init.rc` — the "keep the translator un-killed" lever is **`OOMScoreAdjust=-1000` in its systemd unit** (or /proc/PID/oom_score_adj); that's a TRANSLATOR task not Y-splitter ([[ragnarok-autotranslate-REAL-SPEC]]). Take the CONCEPTS, translate the MECHANISMS to systemd/mainline.

12. **gpio_keys debounce noise during charge negotiation.** Plugging the Y-splitter dumps current → ground-plane noise → GPIO button pins false-trigger thousands of phantom taps in a ms = input stutter/lag right at plug-in. Fix: in `drivers/input/keyboard/gpio_keys.c`, dynamically scale the debounce interval 5ms → 15-20ms ONLY while the Y-splitter/charge-negotiation flag is engaged, then restore. (Legit mainline driver; `debounce-interval` DT prop exists. Directly our Y-splitter domain.)
13. ⚠️ **pm_qos UART clock lock (hci_uart.c) — MISMATCH for us.** Idea: when USB stays awake, PM drops the UART bus clock → BT lane choked → controller lag/drops; fix by `pm_qos_add_request()` for CPU/bus DMA latency in the BT serial driver. **BUT our BT = USB DONGLE (btusb), NOT a UART combo chip** ([[ragnarok-bt-rk915-no-internal-radio]]) — `hci_uart.c` isn't even in our path. The CONCEPT (hold a DMA/bus-latency QoS floor so BT doesn't lag when the USB controller is pinned awake) is valid, but the hook is **btusb / USB autosuspend + `cpu_latency_qos`**, not hci_uart.
14. **dma-buf async overlay for the translation bubble (TRANSLATOR task, not Y-splitter).** If the translate render is synced to the emulator's main graphics thread, a slow translate API call freezes the whole game screen. Fix: give the translation layer its own `dma-buf`/DRM overlay plane — game renders 60fps on the primary plane, translate writes async to the overlay; a slow translate just leaves the old bubble up, game never stutters. (Mainline DRM/KMS overlay planes — fits our Linux stack. Belongs to [[ragnarok-autotranslate-REAL-SPEC]].)
15. 🎯 **dwc3 VBUS_OVER_CURRENT mask — STRONG LEAD for our documented "ANY OTG adapter → INSTANT HARD RESET" bug.** Y-splitter feeds power back into the host lanes → controller reads unexpected current as a short → throws `VBUS_OVER_CURRENT` HW IRQ → safety routine RESETS the whole USB stack → BT drops instantly. Fix: patch the IRQ handler in `drivers/usb/dwc3/core.c` to mask/ignore the over-current status bit (catch the flag, skip the shutdown) WHEN the authenticated Y-splitter is active. **This is essentially our live symptom** (plug any OTG adapter → instant reset) described as a kernel mechanism — pairs with the regulator-brownout lead already in the CURRENT STATE notes. Prime candidate to test first when we open the OTG job.

16. **VBUS_VALID/B_VALID drop → data kill (usb-conn-gpio.c) — KEEPER, pairs with #4/#15.** Charger cycled while BT running → microscopic VBUS drop/spike → driver reads `VBUS_VALID`/`B_VALID` deassert → assumes cable ripped out → kills data → BT drops. Fix: in `drivers/usb/common/usb-conn-gpio.c` (modern connection-detect driver), intercept the vbus state transitions — when Y-splitter profile active, IGNORE raw VBUS drops and keep data lines open, trust the **ID pin** for real unplug. (Distinct file/angle from the msleep(150) debounce #4 and the over-current mask #15 — all three attack the same "BT drops when power changes" symptom from different layers.)
17. **hub.c power-up delay bypass — NEW but RISKY (flag).** The kernel's hardcoded ~100ms hub debounce/power-up loop (`hub_port_connect_change` in `drivers/usb/core/hub.c`) can stall PM threads → charge negotiation times out. Idea: patch it to bypass the generic delay + force async probe when the dual-role flag is set. ⚠️ That debounce exists for real electrical settling — gutting it risks flaky/failed enumeration of the BT dongle. Treat as LAST-RESORT, not a free win; if used, gate it hard behind the splitter flag and test enumeration reliability.
18. ⚠️ **"Dedicated DMA channel for dwc3 via dts dmas/dma-names" — likely MISMATCH.** Idea: give host mode an isolated `dmas`/`dma-names` channel so BT-input DMA and charge-metric traffic stop fighting. **BUT dwc3 is its own DMA master** (internal scatter-gather engine) — it does NOT consume a shared pl330/generic DMAC channel; `dmas`/`dma-names` props are for peripheral DMAC clients (UART/SPI/I2C), not dwc3. So this DT edit probably has no effect on dwc3. The CONCEPT (isolate host traffic from power-bus traffic) is fine, but the mechanism is wrong for our controller — the real lever is the DMA-barrier/spinlock approach in #11, not a DMAC channel alloc.
19. **Custom EXTCON_CABLE_RAGNAROK_DUAL token (extcon.c) — invasive variant of already-saved dual-broadcast.** Idea: invent a new `EXTCON_*` enum so the classifier locks to one state and skips the "host vs charge" contradiction loop. ⚠️ Adding an EXTCON enum touches the extcon core + every consumer's switch — invasive. The cleaner fix already saved above = **dual-broadcast both `EXTCON_USB_HOST` + `EXTCON_CHG_USB_PD` simultaneously** from `extcon-usb-gpio.c` (state machine stops flip-flopping without a new token). Keep the dual-broadcast; this is the heavier alternative.

20. **PMIC lock to PWM high-perf mode** — stop the PMIC dropping switching freq (PFM/auto) which ripples the rail + corrupts packets. Cleaner via **DT `regulator-initial-mode`=FAST** on the buck than patching `rk8xx_core.c`. Verify exact PMIC chip first. Connects to our regulator-brownout WARN.
21. **EP0 stall clear, not bus reset (dwc3/ep0.c)** — on an EP0 stall, `dwc3_ep0_stall_and_restart` + re-prime instead of full-controller reset. Fits the "don't nuke the stack" theme (#15/#16).
22. **cache barriers for translation fb** — TRANSLATOR task, not splitter; and mechanism mismatch: `smp_mb()`/`flush_dcache_page()` are kernel APIs, the translator's userspace → real lever = dma-buf sync ioctls / msync. File under [[ragnarok-autotranslate-REAL-SPEC]].
23. **enum retry 3→10 + 50ms backoff (hub.c)** — bump SET_ADDRESS/descriptor retries so a noisy splitter power-up doesn't permanently dead-port. SAFER than #17 (which guts the debounce). Targets our "OTG adapter → dead port" symptom.

--- CHARGER IC / BOOST REGULATOR layer (the brownout-WARN side — the NEW territory, not reset-overlap) ---
⚠️ Chip note for ALL of 24-27: the AI's examples say `bq2589x` (TI standalone charger). **Our device is a Rockchip integrated PMIC charger (RK817/RK818-class — VERIFY exact part on device).** Concepts port; the driver file is the Rockchip one (`drivers/power/supply/rk81x_*charger.c`), not bq2589x.
⚠️ Safety-class flag for ALL of 24-27: these DEFEAT real protection cutoffs (brownout/fault/current-limit exist to protect the cell). Right area, but the highest-risk class — test most carefully; wrong = possible cell damage/instability. Log-and-tolerate, don't blanket-disable.

24. **Dynamic ILIM step-down on load** — trace resistance → VBAT sag under emulation+BT+charge → charger reads it as failing-battery/brownout → HW shutdown. Fix: dynamic input-current-limit loop, step ILIM down ~100mA on a high-load spike to stop the false brownout.
25. 🎯 **Boost regulator PWM lock — our ACTUAL brownout culprit.** The 3.7V→5V OTG boost drops below VSYS min when the splitter spikes at adapter init = exactly our `core.c:2861 _regulator_disable` WARN on otg_switch/boost. Force the boost out of PFM → continuous PWM so it responds to spikes without the rail collapsing. Cleaner via DT `regulator-allowed-modes`/initial-mode on the boost node. (More targeted twin of #20.)
26. **Disable ICO / power-path supplement** — charger's SYS/BAT priority gate briefly cuts SYS to test battery-solo on a fractional input wobble → split-second rail drop → brownout. Lock input FETs open so SYS draws straight from USB, no load juggling. (ICO = bq naming; RK817 has its own path logic — find the equivalent.)
27. **Charger fault IRQ: log-not-shutdown** — charger-side twin of the dwc3 over-current mask (#15): on a minor brownout/sag INT, skip the cutoff gate, log it, let the rail settle a few ms. Patch the RK81x charger IRQ thread. Directly targets brownout-WARN→lockout.

28. 🎯 **VINDPM lower/disable — GEM, and it grounds to a knob WE ALREADY SHIP.** Splitter cable impedance dips the plug voltage → VINDPM (input-voltage DPM) panics → slashes charge current → brownout under load. Fix: lower the VINDPM floor. **Our built charger DTS already has `min_input_voltage=<4400>` (=the VINDPM setpoint!) + `max_input_current=<2000>`** ([[ragnarok-complete-image-bake]] / dtb-pass notes) — so the lever is just **drop `min_input_voltage` 4400→~3800 in the DT**, no driver hack. Most actionable charger item so far.
29. **JEITA thermal profile override — real, but likely NOT our trigger.** Heat >40-45°C → charger halves current → system pulls from sagged VBUS → brownout. ⚠️ Our device runs COOL (~18°C, see #8) so intermediate JEITA trips probably never fire in practice — low priority for us. Mechanism: don't blanket-defeat JEITA (protects the cell hot); at most raise intermediate thresholds, keep the critical cutoff.
30. **Fixed buck switching-freq lock — OVERLAP (3rd PWM-lock variant).** Same "stop the converter dropping to low-freq/PFM skip → phase noise → rail dip" idea as #20 (PMIC) and #25 (boost), now on the charge buck (CHG_CONFIG/SYS_CTRL). Noted, but it's the same mechanism a third time = we're near the edge on this theme.
31. **healthd/battery_monitor demotion bypass — Android-ism + OVERLAP.** ⚠️ `healthd` is ANDROID (we're Linux/systemd — no healthd; it's upower + the kernel power_supply class). AND the `power_supply_core.c` "force HEALTH_GOOD / block 500mA demotion" idea overlaps #10 (BC1.2 DCP override, same file). Take the concept (don't let a weird V/I ratio demote the port), drop the Android daemon name; it's a variant of #10.

(Batches 1-31 all Google/AI intel — READ-to-know, NONE built. If we open the OTG job we test on-device, we don't blind-apply. Real gate still = does the board physically have HUSB311 @ i2c-2 0x4e/0x4f. **Charger theme now well-mapped; VINDPM (#28) was the last big missing piece.**)

## 🔧 SHELL-DAY DIAGNOSTIC SCRIPTS (staged, READ-ONLY, bug-fixed) — `F:\Files\Ragnarok-OTG-diagnostics\`
Two verification tools to run the moment we get a device shell (both observe only, zero risk):
- **`i2c_probe.sh`** — auto-scans i2c buses (bus 2 first) for HUSB311 (0x4e/0x4f) + charger (0x6b). Answers THE gate question. Fixed vs the AI draft: `-r` read-probe (gentler near PMIC), i2c-tools presence check, dedup/order.
- **`power_telemetry.py`** — live VBUS/InLimit/VBAT/status from sysfs while the splitter's engaged; verifies rails after the VINDPM 4400→3800 DT change. Fixed vs the AI draft: (1) enumerate supplies by `type` instead of hardcoding `battery`/`usb` (Rockchip = `rk817-*`, would've read N/A); (2) only warn on `0 < vbus < 3.9V` (original spammed false brownouts when voltage_now=0).
⚠️ Both must be **LF line endings** to run (they went through Windows F: — `dos2unix` on device if needed). NOT run yet (device off).

See [[ragnarok-bt-rk915-no-internal-radio]] [[ragnarok-dtb-pass-tested-targets]] [[ragnarok-0803-brick-recovery-state]].
