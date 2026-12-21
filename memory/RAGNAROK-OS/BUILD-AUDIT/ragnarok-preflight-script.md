---
name: ragnarok-preflight-script
description: THE SCRIPT he asked for — runs every bug we already fixed against a fresh build so none of it can come back. Run it before EVERY delivery.
metadata: 
  node_type: memory
  type: project
  originSessionId: 72c5f8ee-fc81-4bfd-a895-ff305aa0983b
  modified: 2026-08-05T00:46:23.683Z
---

# THE PREFLIGHT SCRIPT — run it before you ever hand him an image

## 🟢 2026-08-04 REFRESH — 10 stale checks + 1 WARN fixed, now 151 PASS / 0 FAIL / 0 WARN (CLEAN)
**Delivery WARN also fixed:** the wrong-chip trap (`case *RK3562*)`) now also accepts `*RG43V*|*RG43H*|*RG52*` — those ARE the RK3562 chip. Kept Cole's deliberate image name `Ragnarok-BT-OS-RG43V-V.<version>` (`scripts/image:100` CUSTOM_IMAGE_NAME; version = niece & nephew birthdays) — did NOT rename to RK3562. An RK3326 image (R36S/R40XX) still WARNs correctly.
Ran it against the current build; it reported 10 FAILs. **ALL 10 were the OS being CORRECT and the 18-day-old checks being STALE** (not reverts) — verified each, then updated the check to test the CURRENT implementation (backup: `ragnarok-preflight.sh.bak-pre10fix`; refreshed copy on F:):
- **Kodi** → check the **port** `usr/share/ragnarok/kodi-port.tar.gz` (not `usr/lib/kodi/kodi.bin` — it's a port now).
- **eMMC (5)** → the install script got Norse-renamed to `Innset Ragnarök á ᛖᛗᛗᚲ (Install Ragnarok Over EMMC).sh`; the `find` pattern missed it. It STILL has every safety guard (`GUARD_BOOTED_BASE` SAFETY ABORT, confirm prompt, `DD_COUNT=$(( (P1_END*512/1048576)+1 ))`, dd clone, UUID regen). Fixed find → all 5 pass.
- **RAM dmc** → read the table's **MAX** opp (2133MHz=4266) not `head -1` (grabbed 1560, a lower rung). The 2133 rung IS in `rk3562-rg43v-v1.dts:510`.
- **RAM UI** → was reading the BANNED nonexistent `rag-finish.sh` → now greps the shipped ES binary for `MB RAM` (the dynamic readout; 4266 is a numeric const, not a string).
- **console=tty0** → the visible boot is the `ragnarok-boot-progress.service` splash now (draws progress ON the logo), not console text. Check the service ships.
- **EFFECTIVE RAM** → reworded to `Vinnsluminni` in the ES readout.
The remaining **WARN** = the image is named `-RG43V-` but the delivery check wants `-RK3562-` in the name (it IS the RK3562 chip; filename-convention nag only). ⚠️ RULE HOLDS: a check that fails on a correct OS is a BROKEN check — fix the check to `find` the file + verify the real current impl, never force-pass.


`/home/builder/ragnarok-preflight.sh` (copy: `F:\Files\ragnarok-preflight.sh`)
```
wsl -d Ubuntu-24.04 -u builder bash -c "cd ~; bash ragnarok-preflight.sh"
```
**Exit 0 = clean. Exit 1 = a bug we already fixed is back → DO NOT DELIVER.**

His ask, 2026-07-16: *"take the script you're supposed to build. Make sure none of this shit we went through just now and all of the other shit doesn't go into the new disk image. Remember we've already went through this."*

## Why it exists
Every one of its ~40 checks is a bug that **actually shipped and that I had already marked "done."** A list I have to remember to read is worthless — this fails loudly instead. It is the antidote to [[ragnarok-my-flaws]].

## What it checks
0. **THE KERNEL vs the promises** — every check maps to a numbered item on his master list. BT core/btusb/BCM/RTL/**HIDP** (N1) · dwc2+dwc3+TYPEC (N8) · CHARGER_RK817 + BATTERY_RK817 + MFD_RK808 (43/45) · ZRAM (39/P3) · overlayfs · schedutil default (46) + performance gov (P1) · MALI_BIFROST + DRM_ROCKCHIP. **A driver that is not in the kernel is a feature that cannot work no matter what userspace says** — and userspace is where I kept "verifying" things.
1. **Boot** — sector 64 = RKNS, sector 16384 = d00dfeed, charge-while-off blob intact
2. **Built ≠ shipped** — gmu.bin, pause/exit scripts, Kodi, splash (splash lives in `install_init/`, NOT the rootfs)
3. **Only one of each** — one music player; DraStic A/B survived drastic_adv's clobber
4. **No lies about the silicon** — GPU 1000 rung, CPU tops at 2016, popups read their numbers FROM the caps
5. **Cut systems stay cut** — menu AND emulator; and every KEPT core still present (smsplus!)
6. **His names** — the 7 parenthesised Norse names, real UTF-8 ø, no slashes, **no invented "Sagas"/"Minni"**
7. **Controls** — Select+Start double-press exit, menu combo 0, nothing on dead buttons 6/7/10, PPSSPP Cross=10-188, screenshot off, RA's own pause off
8. **Nothing he must never see** — Chinese manuals (**filename check — no grep can see inside a PDF**), ROCKNIX branding, dead launchers
9. **The /storage trap** — updater migration service, core-info updater visible, eMMC install clones /storage+WiFi
10. **Delivery** — WARNs when the newest image is the wrong chip

## 🔴🔴 THE DELIVERY SCRIPT WAS SHIPPING A STALE IMAGE — found 2026-07-17
`rag-final17.sh` had **`SRC=.../Ragnarok-...-20260716-RK3562.img.gz` — the date HARDCODED.** Every build after 7/16 was compiled, verified in the rootfs, and then **not shipped**: the copy step kept handing him the old 7/16 file. The volume-bar fix was "delivered" and was never in the artefact.
Worse, its self-check compared **the copy's size to its own source's size** — so it printed `>>> MATCH` every time while shipping the wrong build. **A verification that compares a thing to itself always passes.**
**Fixed:** `SRC=$(ls -t $A/target/*RK3562.img.gz | head -1)` + **md5** both ends + assert SRC really is the newest in `target/`.
**RULE: verify the DELIVERED FILE, by content (md5), against the newest build — never a size, never against itself.** How to prove a fix reached him: `md5sum target/*RK3562.img.gz` == `md5sum /mnt/f/Files/<delivered>`.
(`strings` on the .img.gz proves NOTHING about rootfs contents — the rootfs is a compressed squashfs inside. Don't use it as "proof".)

## 🔴 THE RULE THE SCRIPT ITSELF TAUGHT ME AGAIN
Its first run **FAILed the eMMC check — falsely.** I had hardcoded `usr/config/modules/…`; the real home is **`usr/config/modules/MOD_TOOLS/`**. The fix was in the image the whole time.
**Never hardcode a path in a check — `find` the file, then read it.** → [[ragnarok-audit-method]]

## 🔴 THIS IS A 5.10 ROCKCHIP **VENDOR** TREE — mainline CONFIG names are WRONG here
| I checked | The real name | 
|---|---|
| `CONFIG_MFD_RK8XX` | **`CONFIG_MFD_RK808`** |
| `CONFIG_DRM_PANFROST` | **`CONFIG_MALI_BIFROST`** (+ `CONFIG_DRM_ROCKCHIP`) — panfrost is the mainline reverse-engineered driver; this tree uses ARM's vendor one |
| `CONFIG_BT_BNEP` "bluez expects it" | **false** — BNEP is network-tethering-over-BT only. **`CONFIG_BT_HIDP`** is what a BT gamepad speaks, and it is `=y`. |
All three FAILed while **the kernel was correct**. `ls drivers/<subsystem>/` and read the tree's own Kconfig before believing a missing symbol.

## And: my inline WSL calls eat variables
`wsl … bash -c '… $R …'` came back with `$R` **empty** → "nothing found" on files that exist. **Write a script FILE and run it.** Do not diagnose through inline `wsl bash -c` with variables. → [[wsl-no-approval-prompts]]
