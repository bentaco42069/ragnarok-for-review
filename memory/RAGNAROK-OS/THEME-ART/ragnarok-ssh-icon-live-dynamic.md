---
name: ragnarok-ssh-icon-live-dynamic
description: "DONE 8/1 (Cole-confirmed): status-bar SSH icon is TRULY live (3 bars idle / arrows connected) AND the Bluetooth icon swaps normal-gold<->darker-bronze on BT enable/off. One ES engine patch. How + why."
metadata: 
  node_type: memory
  type: project
  originSessionId: d2bc4a71-19ba-4ab7-b95c-2597da401dd8
  modified: 2026-08-01T08:05:20.291Z
---

**The SSH status-bar icon is now genuinely dynamic (Cole watched arrows turn on when I connected, vanish when I disconnected).** 3 horizontal bars = idle, up/down arrows = a live SSH session.

**Why the old shell-only approach could never work:** a plain `<image name="ssh_icon">` is loaded ONCE and its texture is cached BY PATH. The `ssh-status-watch` shell script swapped the *content* of `art/ssh-bars.svg` (bind-mounted from `live.svg`), but ES never re-read it → frozen on whatever it loaded at ES-startup (which, because ES kept getting restarted while I was connected, was the arrows). Same-path `setImage` reload does NOT help — `TextureResource` serves the cached texture. The clock/battery/wifi update live because they're ENGINE components (watchers), not plain images.

**The fix = an ES engine patch** in `es-core/src/components/ImageComponent.{cpp,h}` (`ImageComponent::update`): detect the ssh icon (its themed path contains `ssh-bars`), then ~1×/sec read the real SSH state from `/proc/net/tcp` + `/proc/net/tcp6` (ESTABLISHED = state `01` on local port 22 = hex `0016`) and `setImage()` to one of TWO DISTINCT files — `ssh-active.svg` (arrows) or `ssh-idle.svg` (bars). **Distinct paths dodge the texture cache.** Prefers the theme's `art/ssh-active.svg`/`art/ssh-idle.svg`, falls back to `/storage/.config/ssh-status/` (device squashfs can't hold the theme siblings, so it uses the fallback there).

**Baked into the build:** patcher `projects/ROCKNIX/packages/ui/emulationstation/sources/ragnarok-ssh-live-icon.py` (idempotent, brace-matches `update()`), wired in `emulationstation/package.mk` right after the glossy-text patcher. The two svgs are shipped in the theme: `.../es-theme-alekfull-nx/theme/art/ssh-active.svg` + `ssh-idle.svg`. See [[ragnarok-es-clean-build-debt]].

**Live-deploy procedure for a rebuilt ES binary** (device `/usr` is squashfs RO): `toolchain/bin/ninja -C build/emulationstation-master/.aarch64-rocknix-linux-gnu emulationstation` → scp binary to `/storage/es-newbuild.new` → on device: `systemctl stop essway; pkill -9 emulationstation; sleep 2; nsenter -t 1 -m -- umount /usr/bin/emulationstation; cp es-newbuild.new es-newbuild; nsenter -t 1 -m -- mount -o bind /storage/es-newbuild /usr/bin/emulationstation; systemctl start essway`. ⚠️ **The bind is NOT automatic on a live swap** — you MUST re-`nsenter mount` it or ES runs the stock squashfs binary (I lost an hour to this: `strings /usr/bin/emulationstation | grep -c ssh-bars` must be 1). At BOOT, `/storage/.config/autostart/es-binpatch-mount.sh` re-binds `/storage/es-newbuild` automatically → reboot-safe.

**Bluetooth icon (same patch, added 8/1, Cole-confirmed "it went dark... it's working"):** the BT `<image name="bluetooth_icon">` (`art/bluetooth.svg`, bright gold gradient `#FFE9A6`→`#8A6E1F`) now swaps to `art/bluetooth-active.svg` (darker bronze `#B8820E`→`#5C4308`, the darkness-3 feel) when BT is ON. It reads the EXISTING engine state `SystemConf::getInstance()->getBool("controllers.bluetooth.enabled")` (SystemConf.h is in es-core) — NO new watcher (his rule: "Bluetooth already has shit like this built, mod what's there"). Signal = BT enabled ON/OFF (the cheap built-in bool), NOT true device-connected (that needs the heavier bluez query he said not to build). `bluetooth-active.svg` ships in the theme art (clean build) + staged at `/storage/.config/ssh-status/bluetooth-active.svg` (device fallback). getBool reads in-memory SystemConf, which updates live when the user toggles BT in the UI. To test via cfg: edit `controllers.bluetooth.enabled` in `/storage/.config/system/configs/system.cfg` + restart essway (SystemConf reloads on ES start).

**Verify without a persistent connection** (my own SSH forces arrows): detached `/storage/ssh-test.sh` sleeps ~12s until my session drops, then grims the idle status bar → prove it shows BARS. See [[ragnarok-glossy-text-blackout-rootcause]] for the ES rebuild/deploy gotchas, [[ragnarok-device-ssh]].
