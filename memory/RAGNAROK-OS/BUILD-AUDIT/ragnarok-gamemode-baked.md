---
name: ragnarok-gamemode-baked
description: "FeralInteractive GameMode: package was built 8/2 but never wired in (Cole asked 8/4 if it was ever installed — it was NOT). BAKED into the image 8/4: rocknix-meta pulls it + gamemoded.service enabled on boot. Comes with the NEXT flash; NOT on the live device (read-only /usr). It's an invisible daemon."
metadata:
  node_type: memory
  type: project
  originSessionId: 2e232711-cb2c-43d1-89d8-6bfffb2dce69
  modified: 2026-08-04T06:24:27.296Z
---

# 🎮 GameMode — BAKED into the image (2026-08-04)

Cole wanted GameMode "installed and on at first boot." The package built 8/2 (rc=0) but was left
on the shelf — never wired into the image, never on the device (he asked 8/4, I verified: gamemoded
MISSING, no service, not running). Now baked:
- `packages/oem/rocknix-meta/package.mk` PKG_DEPENDS_TARGET += `gamemode` → pulls it into the image.
- `packages/sysutils/gamemode/package.mk` post_makeinstall now calls `enable_service gamemoded.service`
  (Type=dbus, BusName=com.feralinteractive.GameMode, WantedBy=multi-user.target) → ON at boot.
- Built artifacts verified present: gamemoded/gamemoderun/gamemodelist + libgamemode*.so + dbus policy
  (usr/share/dbus-1) + helpers (cpugovctl/gpuclockctl/procsysctl). Config: desiredgov=performance.
## ✅ LIVE ON THE DEVICE 8/4 (Cole wanted it ON, not just baked) — WORKS
Installed to **/storage/gamemode/** (/usr is read-only squashfs): bin/{gamemoded,gamemoderun,gamemodelist}
+ lib/{libgamemode*.so*, cpugovctl,gpuclockctl,cpucorectl,procsysctl} + gamemode.ini. **PROVEN WORKING:**
`gamemoded -s` = "inactive" idle → **"active"** when a game requests it (demo: LD_PRELOAD=libgamemodeauto
on a process → gamemode went active). Registered on dbus as `com.feralinteractive.GameMode`.
- 🔑 **THE UNLOCK — it needs the SESSION bus, not the system bus.** gamemode is desktop software; the
  system bus rejects it owning its name (and /etc,/usr are read-only so no policy can be added). The
  device DOES have a graphical **session bus at `/var/run/0-runtime-dir/bus`** — run gamemoded with
  `DBUS_SESSION_BUS_ADDRESS=unix:path=/var/run/0-runtime-dir/bus` + `LD_LIBRARY_PATH=/storage/gamemode/lib`
  and it runs fine.
- **Persistent:** `/storage/.config/autostart/ragnarok-gamemode.sh` waits for the session bus then starts
  gamemoded. Survives reboot (NOT a clean flash — /storage).
- ⚠️ **Governor stays schedutil** (doesn't flip to performance) — the cpugovctl helper is at a path
  gamemode can't reach on ro /usr. **That's FINE/desired:** the perf-modes already own the governor;
  gamemode overriding it would CONFLICT. So gamemode flags "active"; perf-modes do the real clock work.
- ⚠️ To make games actually flip it active, launch them via `gamemoderun` or LD_PRELOAD=libgamemodeauto
  (runemu.sh wiring — separate task); nothing wraps them yet, so it stays "inactive" in normal use.

## ⛔ THE EARLIER SOURCE BAKE IS WRONG — enable_service gamemoded.service = SYSTEM bus = FAILS
`packages/sysutils/gamemode/package.mk` `enable_service gamemoded.service` (Type=dbus, system bus,
WantedBy=multi-user.target) will **fail on a clean flash exactly like it failed live** (system bus rejects
the name). rocknix-meta pulling gamemode into the image is fine (binaries land in /usr). 🔧 TODO before
relying on a flash: replace the system-bus service with a **session-bus autostart** (ship the
ragnarok-gamemode.sh equivalent into the image's autostart, using /usr/bin/gamemoded on the session bus).
See [[ragnarok-punchlist-boottest]] [[ragnarok-performance-modes]] [[bake-and-save]].
