---
name: ragnarok-uboot-charge-port-config
description: "EXTRACTED (2026-07-29) the complete RG43V rk817 charge config needed to build a charging u-boot from source. The buried piece is now found. Port target = /home/builder/rk-uboot (rk3562, has CHARGE_ANIMATION + FG_RK817 + DSI video)."
metadata: 
  node_type: memory
  type: project
  originSessionId: 8e429598-b6f8-4270-962a-758383b9f079
  modified: 2026-07-29T09:36:25.803Z
---

**GOAL: build a source rk3562 u-boot that charges-while-off on the SD card (fixing [[ragnarok-power-charge-BROKEN]]). The source tree already has the FEATURES; it was missing the RG43V-specific config. That config is now extracted (below).**

**Source u-boot:** `/home/builder/rk-uboot` (rockchip-linux u-boot next-dev, git). `configs/rk3562_defconfig` already has `CONFIG_CHARGE_ANIMATION=y`, `CONFIG_POWER_FG_RK817=y`, `CONFIG_DM_CHARGE_DISPLAY=y`, `CONFIG_DM_VIDEO=y`, `DRM_ROCKCHIP` + `DW_MIPI_DSI`. The `not_save_power_en` support is ALREADY in `drivers/power/pmic/rk8xx.c` (lines ~708/939) — activated by a DT prop. Built artifacts exist (spl/u-boot-spl 2.9M, u-boot.bin 1.22M from 7/16). Build/pack via `./make.sh` + rkbin (`/home/builder/rkbin/RKBOOT/RK3562MINIALL.ini`). ⚠️ that ini ships the WRONG slow default DDR — must swap in HIS **4266 MT/s** eyescan DDR blob (his real, locked number — see [[ragnarok-max-clocks-2592-4266]]). NEVER lower his 4266.

**⚠️ u-boot default DTS is `rk3562-evb` — has NO rk817/battery/panel.** Must add these. rk817 sits on **i2c0 (i2c@ff200000), pmic@20**.

**EXTRACTED from kernel resolved tree `.rk3562-rg43v-v1.dtb.dts.tmp` — port these into a u-boot rk3562-rg43v DTS:**

battery (rk817,battery — the gauge profile):
```
compatible = "rk817,battery";
ocv_table = <3500 3529 3570 3605 3644 3687 3738 3789 3823 3847 3871 3903 3926 3957 3999 4027 4036 4041 4054 4090 4175>;
design_capacity = <2906>; design_qmax = <3197>; bat_res = <102>;
sleep_enter_current = <300>; sleep_exit_current = <300>; sleep_filter_current = <100>;
power_off_thresd = <3500>; zero_algorithm_vol = <3850>; max_soc_offset = <60>;
monitor_sec = <5>; sample_res = <10>; virtual_power = <0>;
charge_red_gpio=<&gpio3 1 0>; charge_green_gpio=<&gpio3 0 0>; moto_gpio=<&gpio3 7 0>; moto_r_gpio=<&gpio3 8 0>;
```
charger (rk817,charger):
```
compatible = "rk817,charger";
min_input_voltage=<4400>; max_input_current=<2000>; max_chrg_current=<1500>; max_chrg_voltage=<4280>;
chrg_term_mode=<0>; chrg_finish_cur=<300>; power_dc2otg=<1>; dc_det_adc=<0>; otg5v_suspend_enable=<1>;
extcon=<&u2phy>; gate_function_disable=<1>; virtual_power=<0>;
```
charge-animation (from rk3562-darkos.dtsi:283):
```
compatible = "rockchip,uboot-charge"; rockchip,uboot-charge-on=<1>; rockchip,android-charge-on=<0>;
rockchip,uboot-low-power-voltage=<3450>; rockchip,screen-on-voltage=<3500>; status="okay";
```
Plus `not-save-power-en;` on the rk817 pmic node, the full rk817 regulator set (from kernel `rk3562-rk817.dtsi`, i2c0), and the RG43V panel (1024x768 @ 61.152MHz, from `rk3562-rg43h.dts`) so the charge screen can display.

**REMAINING (real work, hardware-gated — do NOT claim fixed until it charges in his hand):** write the u-boot rk3562-rg43v DTS with the above, build (`./make.sh` + HIS 4266 eyescan DDR blob), pack loader/itb, splice into ROCKNIX `chargefix-uboot.img`, flash ONLY with the revert kit staged (`/usr/share/bootloader/chargefix/` has MiniLoaderAll + rocknix-uboot-REVERT.img), then HARDWARE A/B: charge-while-off, drain-while-off, card-in-charges, plug/unplug. ⚠️ un-safely-reflashable chip — MASKROM+RKDevTool only recovery.

**AISLPC (the manufacturer) has this exact working u-boot** and offered to help ([EMAIL REMOVED]). Their firmware is the proven shortcut — the honest fastest path — but he wants it built. [[ragnarok-power-charge-BROKEN]] [[ragnarok-uboot-charge-plan]] [[ragnarok-emmc-never-wipe]] [[ragnarok-boot-and-retroarch-fixes]]
