---
name: ragnarok-charge-led-red-dot
description: "HARD REQ (Cole, stated repeatedly): the RED charge LED must light ANY time the device is charging — ON or OFF — exactly like the stock OS did. Currently DARK in all cases. LED = red gpio3-1 / green gpio3-0, rk817,battery driver."
metadata: 
  node_type: memory
  type: project
  originSessionId: 8e429598-b6f8-4270-962a-758383b9f079
  modified: 2026-07-30T19:31:28.514Z
---

# 🔴 CHARGE LED = RED DOT ANY TIME CHARGING (on OR off) — Cole's hard requirement

Cole: on the stock/other OS, **any time it was charging there was a red dot**. He has told me this before and was angry it wasn't saved. It must light whenever charging — device **on or off**. Right now it is **DARK in every case** on the Ragnarök OS.

## The hardware (from rk3562-rg43v DTB, `&rk817 { battery { ... } }`)
- **`charge_red_gpio = <&gpio3 1 0>`** (RED = charging)
- **`charge_green_gpio = <&gpio3 0 0>`** (GREEN = full)
- `pinctrl-0 = <&charge_led_gpio>`; driver `compatible = "rk817,battery"`.
- Also `moto_gpio=<&gpio3 7>` / `moto_r_gpio=<&gpio3 8>` (rumble) on the same bank.
- These are **SoC GPIOs (gpio3)** → the SoC must be powered to drive them.

## Two cases
1. **Charging while ON (Linux running):** the `rk817_battery` driver SHOULD drive gpio3-1 red. It's dark → driver isn't lighting it (LED logic missing/gated/polarity, or a pinctrl/gpio conflict). **This is the fixable part** — verify/fix when device is on: check `gpioget`/`gpioset` on gpiochip3 lines 0/1, and how `rk817_battery.c` uses charge_red_gpio.
2. **Charging while OFF:** SoC is fully off (esp. after the [[ragnarok-fullshutdown-charger-restart-FIXED]] fix) → gpio3 is dead → LED can't light. Stock lit it via **u-boot charge-screen mode** (`rockchip,uboot-charge`, uboot-charge-on=1 in DTB) — SoC stays barely awake, shows battery animation + LED, does NOT boot the OS. Need that charge-screen mode to drive the LED. Harder (u-boot).

## TODO when device is back ON (it's off now, charge-testing)
- gpiochip for gpio3: `gpiodetect`; test `gpioset` red line → does the dot light? confirms wiring + polarity.
- Read `drivers/power/supply/rk817_battery.c` in the kernel build tree for charge_red_gpio handling; if the LED code is absent/broken, patch it so red=charging, green=full, and rebuild the kernel/dtb.
- For OFF charging: investigate u-boot `rockchip,uboot-charge` so plugging in while off enters charge-screen mode (LED + animation) instead of fully-off/PMIC-only.

Links: [[ragnarok-fullshutdown-charger-restart-FIXED]] [[ragnarok-power-charge-BROKEN]].
