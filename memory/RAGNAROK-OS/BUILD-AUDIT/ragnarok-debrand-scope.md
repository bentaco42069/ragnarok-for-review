---
name: ragnarok-debrand-scope
description: "The rocknix→Ragnarok purge: agreed scope is EVERY user-visible OS-identity string → Ragnarok, but LEAVE upstream emulator authors' copyright lines. What's done vs. the pending deep rename."
metadata:
  node_type: memory
  type: project
  originSessionId: 15f4aa7d-205d-4d82-83ad-a579568a4e39
---

# 🔥 ROCKNIX → RAGNAROK PURGE — scope he agreed to (2026-07-17)

He wants the old OS name GONE everywhere he can see it — it's HIS OS, built from source, his name belongs on it. **Agreed rule:**
- **Anything that says "this OS is ___" → Ragnarok:** OS name, password, boot text, menus, About/Info, hostname, service/binary names.
- **LEAVE the credit line on someone else's emulator core** — that's another dev's signature on their own work; erasing it isn't putting his name on HIS work. He explicitly agreed with this.

## DONE (in source, needs the next rebuild to appear)
- `distributions/ROCKNIX/options`: **OSNAME "rocknix"→"ragnarok"** (this is OS_BUILD in /etc/os-release), **ROOT_PASSWORD "rocknix"→"ragnarok"** (SSH/login). DISTRONAME was already "Ragnarok-BT-OS". Backup: `options.bak-debrand`.
- Every boot-line **Description=** rebranded to Ragnarok (rocknix-automount/-autostart/-memory-manager/-report-stats/.target/.timer) — see the 5.10 kernel session earlier.
- **hostname** now defaults to **ragnarok**: added `else echo "ragnarok"` to `packages/sysutils/systemd/scripts/network-base-setup` (the "SuperX" I saw was just the /etc/hostname symlink resolving on the BUILD PC — not what the device shows). Backup: `network-base-setup.bak-ragnarok`.

## ✅ DEVICE-FACING PURGE DONE — 2026-07-17 (committed, rebuild running to prove it)
He escalated hard ("ALL traces gone... change kernels/data codes/rewrite the whole system... that Rock Nix code that pops up at boot"). Census: **1531 "rocknix" hits / 893 files; 646 are copyright/URL (LEAVE), 885 non-attribution.** Purged in verified tiers (each: rename file+ALL refs+fix symlinks+VERIFY zero dangling), committed on branch `next`:
- **Tier 2** (commit 67747f8): boot-visible service/target/binary NAMES → ragnarok. `rocknix.target`→`ragnarok.target` (it's the `default.target`!), all `WantedBy=`, the `.wants` symlink, rocknix-config/update/systems/screenshot/memory-manager/report-stats/automount/autostart. **The boot "rocknix" he saw = systemd printing `Starting rocknix-xxx.service` by filename** — gone now.
- **Tier 3**: device scripts (bluetooth/settings/info/scraper/keyboard/fake-suspend/es-thebezelproject/retroachievements-info — glob-installed from rocknix/sources/scripts via `cp scripts/* /usr/bin`) + runtime paths **/run/rocknix,/usr/lib/rocknix,/tmp/rocknix** (producers+consumers ALL flip together) + configs.
- **Apps** (commit 4358c8e): renamed own-packages folder+PKG_NAME+boot-chain: **ragnarok-screenshot, ragnarok-splash** (upstream Makefile TARGET=rocknix-splash → post_makeinstall mv; init@473 + initramfs dep updated), **ragnarok-touchscreen-keyboard**.
- Non-issues verified: `rocknixSettings.py` (no file, only comments), `rocknix_dtbo.py` (not his device), `OS_NAME` (derives from OSNAME=ragnarok → ragnarok_BACKUP.zip), the ROCKNIX_BACKUP.zip in menu-bg patch is only on the `-` removed line.

## ⚠️ THE TRAPS (cost me time, don't repeat)
- **TWO package roots.** All the real device files are under `projects/ROCKNIX/packages/...` NOT top-level `packages/`. My first search of only `packages/` screamed "work is GONE" — false alarm, [[ragnarok-audit-method]] warned me. Always search BOTH.
- **PKG_NAME must == folder name.** Renaming a binary+PKG_NAME but not the folder = build can't resolve the dep = break. Fix screenshot proved this (fixed by `mv` folder).
- **The rebuild caught a REAL pre-existing bug the greps couldn't:** empty `if [ RK3566||RK356X ]; then / fi` in `virtual/emulators/package.mk` (leftover from removing the power-tool install_scripts) = bash syntax error = `emulators` package unsourceable = "Invalid package reference" at dep-resolution. Fixed (commit 6481b4c). **ALWAYS `bash -n` sweep every edited package.mk before declaring done.**
- Own-package binaries that are PURE spine (installed name ≠ pkg name): `rocknix-hotkey` installs **gptokeyb** (3 dependents), `rocknix-abl` is Android bootloader (not RK3562), `rocknix-meta` downloads AveyondFly's `rocknix_meta.tar.gz`. LEFT — invisible on device.

## STILL LEFT (invisible on device — his call whether worth the brick-risk)
- **Build spine:** `PROJECT=ROCKNIX`, `distributions/ROCKNIX/`, `projects/ROCKNIX/`, `packages/rocknix/` folder name, `scripts/build`, build dir `build.ROCKNIX-RK356X`. Never ships to device; renaming = huge coordinated from-scratch rebuild.
- **rocknix-joypad kernel driver** — name MUST match the DTB `compatible=` or the CONTROLLER DIES. Deliberately excluded; needs its own DTS+driver+boot-test sync.
- Upstream `Copyright/URL github.com/ROCKNIX` lines (build download + attribution).

See [[ragnarok-preflight-script]] (add a "no user-visible rocknix" check), [[bentaco-do-not-say]] (never claim it's all gone without verifying — the rebuild is the proof).

See [[ragnarok-preflight-script]] (add a "no user-visible rocknix" check), [[bentaco-do-not-say]] (never claim it's all gone without verifying).
