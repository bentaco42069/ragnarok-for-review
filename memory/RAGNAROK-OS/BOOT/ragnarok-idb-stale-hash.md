---
name: ragnarok-idb-stale-hash
description: "THE black-screen root cause: ddr-retune.py spliced the DDR blob but never rehashed the IDB-v2 SHA-256. Every image since 7/16 shipped a stale hash."
metadata: 
  node_type: memory
  type: project
  originSessionId: 0f1e52c0-89b8-48c0-a25d-0e942df75929
  modified: 2026-07-21T23:54:14.531Z
---

# 🩸 THE BLACK SCREEN WAS A STALE SHA-256, NOT THE RAM SPEED

**2026-07-21.** Every DDR attempt black-screened identically (blank → self-reset → blank) no matter the frequency — 3120, 4000, tuned, maxed. Because the frequency was never what failed.

**The IDB-v2 header is signed.** Layout, verified by reproducing every stock hash before touching anything:
- RKNS header at file offset `0x8000`, **second redundant copy at `0x88000`** — BOTH must be patched AND rehashed.
- image_entry table at `hdr+0x78`, `88` bytes per entry, 4 entries.
- Entry word0 = `(len_sectors << 16) | off_sectors`; payload at `hdr + off*512`, length `len*512`.
- **Each entry stores a SHA-256 of its payload at `entry+24` (32 bytes).**
- **The header stores a SHA-256 of itself at `hdr + (u32(hdr+0x08) & 0xffff)*4`** (= `0x600`).

`ddr-retune.py` (the path that builds the SHIPPING image) spliced the blob and **never rehashed**. `ragnarok-ram-oc/idb_ddr_oc.py` always did — its own package.mk even says "*ALREADY retuned … with a stale entry0 hash*". Two paths, only one correct, and the wrong one shipped.

**PROOF** (`/home/builder/ddr-eyescan/check_hashes.py`, run on the image he flashed):
```
RKNS @ 0x8000    image0 (DDR blob) hash STALE   image1 OK   header OK
RKNS @ 0x88000   image0 (DDR blob) hash STALE   image1 OK   header OK
```
Only image0 stale, in both copies — the exact fingerprint of "modified the DDR blob, never re-signed". After the fix: **ALL HASHES VALID**.

**FIXED:** rewrote `projects/ROCKNIX/devices/RK356X/packages/u-boot-RK3562/ddr-retune.py` to self-check every stock hash first (abort if the format doesn't reproduce), splice, rehash entries + header in **both** copies, then re-verify its own output. Never ship an idbloader whose hashes we can't reproduce.

# 🔬 SECOND BUG: `eye_2d_scan_en=1` was a DEAD FLAG

`rk3562_ddr_2000MHz_tuned.bin` was built from the 1560 blob (itself the 1392 config with bigger numbers typed in). We set `eye_2d_scan_en=1` on it — but **that firmware contains no eye-scan code**. Proof: `strings | grep -cE "eye:|Unit:tx|max_eye"` = **0** in the old blob, **3** in the eyescan build. It was training blind at 43% over Rockchip's documented 1392MHz max.

**FIX — new blob built from Rockchip's real eyescan firmware:**
`rk3562_ddr_1332MHz_D4_LP4_4x_eyescan_v1.07.bin` (LP4/LP4X-specific, actually performs 2D eye scanning to FIND the timing window) → retargeted to **2000MHz (4000 MT/s — HIS number, never lower it)**, `eye_2d_scan_en=1`, rd/wr vref scan on, `ddr_2t=1`, LP4X CA/CLK drive 37→34, DQ odtoff 41→38. Shipped as `prebuilt/rk3562_ddr_2000MHz_eyescan.bin`. Work dir `/home/builder/ddr-eyescan/` (param.txt, analyze_idb.py, hdr_probe.py, check_hashes.py).

**SIZE IS FINE — no header edit needed.** Eyescan blob is 59208 vs the 920 blob's 58064. The entry at `+0x78` = `04 00 74 00` declares **116 sectors = 59392 bytes**, so the old blob was followed by exactly **1328 bytes of zero padding** (59392−58064 ✓ matched the measurement). New blob leaves 184 bytes slack. The retune script reads that region size from the header and refuses unless the growth lands only on zeros.

# 📡 WHY SERIAL CAPTURE NEVER WORKED
The blob shipped `uart id=0` / `uart_addr=0x0` — **the DDR training log went nowhere**, so a serial adapter would have captured silence. Now set to **`uart id=2`, 1500000 baud**, matching `console=ttyS2` in extlinux. On failure the blob prints `cal ddrfg err` / `addrmap fail` / `Tag is overflow`. Physical UART pad location on the RG43V board is still NOT identified — don't guess pins.

# ⚙️ BUILD FACTS
`cd /home/builder/aurknix-build && PROJECT=ROCKNIX DEVICE=RK356X ARCH=aarch64 make image`, **as user `builder`** (root → "Building as root NOT supported"). Clear `build.ROCKNIX-RK356X.aarch64/.stamps/u-boot-RK3562/*` + `image/.stamps/...` + `install_pkg/u-boot-1.0` or the retune won't re-run. Only ONE u-boot-RK3562 package root — no two-roots trap here. `bash -n` the package.mk after every edit.

⚠️ **WSL gotchas that cost real time:** `$VARS` get eaten passing through `wsl -d ... bash -lc '…'` — **use literal paths**, an empty/odd result means suspect my own command first ([[NEVER-GUESS-verify-or-dont]]). Heredocs hang it — write a .py file and run that. `/tmp` is wiped when the distro stops, so generate-and-read in the SAME invocation. losetup on `/mnt/f` (drvfs) fails — mount with `mount -t vfat -o loop,offset=…`. Distro name is **`Ubuntu-24.04`**, not `Ubuntu`.

**Image structure verifies clean otherwise** (checked 7/21 on `F:\Files\Ragnarok-BT-OS-RG43V-V.072915061518\`): MBR 55AA, sector 64 = `RKNS`, sector 16384 = `d00dfeed`, p1 FAT32 label RAGNAROK serial `2007-5443`, p2 ext4 UUID `8348727a-9797-46ac-8e77-5d5181a9ae0d` label STORAGE — **both match extlinux.conf exactly**, KERNEL + SYSTEM md5s match their sidecars, DTB `rk3562-rg43v-v1.dtb` present, `console=tty0` gone. So "image is intact" ≠ "image boots" — I made that mistake and he corrected me. See [[rg43v-ddr-speed]], [[ragnarok-idbloader-sector64]].
