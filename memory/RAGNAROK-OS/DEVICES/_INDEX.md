# RAGNAROK-OS/DEVICES

## Sub-folders
- 📁 **[R36](R36/_INDEX.md)**
- 📁 **[R40XX](R40XX/_INDEX.md)**
- 📁 **[RG43V](RG43V/_INDEX.md)**
- 📁 **[RG52-MINI](RG52-MINI/_INDEX.md)**

## Files (6)
- **[custom-os-build-plan.md](custom-os-build-plan.md)** — Plan to build Bentaco's own custom OS for RK3562 (RG43V) + RK3326 (R40XX), with the master bug/fix checklist to bake in
- **[ragnarok-device-ssh.md](ragnarok-device-ssh.md)** — SSH access to Bentaco's RG43V and the live-device findings that only SSH could reveal
- **[ragnarok-drivers-audit.md](ragnarok-drivers-audit.md)** — Every device in the RG43V and whether we have the best driver — GPU blob IS the newest (g24p0); the \"missing driver\" list was all my method. Don't r
- **[ragnarok-multidevice-plan.md](ragnarok-multidevice-plan.md)** — His 7/25 marching orders for after the first image lands: (1) PURGE all Qualcomm device support from the fork (he's pissed at chipset lock-in / 'Qualc
- **[ragnarok-static-ip-per-device.md](ragnarok-static-ip-per-device.md)** — ⛔ Cole (8/9, repeated): his handheld IP must be STATIC — when DHCP hands it a fresh IP, that IP LOCKS and never changes again (his .54 kept drifting t
- **[ragnarok-subdevices-multichip.md](ragnarok-subdevices-multichip.md)** — How ROCKNIX ships multiple boards per image (SUBDEVICES + dtb-select), why it's chip-family-bounded, and the RK356X rk3566 dead-weight trim (2026-07-2
