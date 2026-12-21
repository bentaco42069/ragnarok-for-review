---
name: ragnarok-gz-stored-filename
description: Renaming a .gz does NOT change what it unzips to — gzip stores the original name inside. Fixed in scripts/mkimage so the build emits HIS name.
metadata: 
  node_type: memory
  type: project
  originSessionId: 0f1e52c0-89b8-48c0-a25d-0e942df75929
  modified: 2026-07-22T02:59:08.636Z
---

**2026-07-21. He unzipped a correctly-named archive and got the BUILD's name back out. He was right; I argued the wrong cause twice before finding it.**

## The mechanism
`gzip`/`pigz` record the original filename in the header (FNAME flag `0x08`) at compression time and **restore THAT on extract.** So `mv build-name.img.gz his-name.img.gz` changes the folder listing and nothing else — it still expands to `build-name.img`. I had been hand-renaming the delivered file after every build for days: the folder looked right, the thing inside never was.

## The real cause in the tree
`scripts/image` already had the clean-name rule (~line 99):
```sh
if [ "${UBOOT_SYSTEM}" = "RK3562" ]; then CUSTOM_IMAGE_NAME="Ragnarok-BT-OS-RG43V-V.${OS_VERSION}"; fi
```
**It never fires — `UBOOT_SYSTEM` is EMPTY on the outer pass.** The name falls through to `DISTRONAME-DISTRO_ARCH-OS_VERSION`, and the SoC suffix (`-RK3562`, `-RK3566-Generic`) is appended later, per sub-device.

## THE FIX — `scripts/mkimage`, the `DISK_BASENAME` block (~line 24)
That is the only place that knows `SUBDEVICE`, and `${DISK}` is what `pigz --best --force "${DISK}"` compresses at the bottom of the same script. So one edit fixes **all three**: the `.img` name, the `.img.gz` name, and the name stored inside.
```sh
if [ "${SUBDEVICE}" = "RK3562" ]; then
  DISK_BASENAME="${TARGET_IMG}/Ragnarok-BT-OS-RG43V-V.${IMAGE_NAME##*-}"
elif [ -n "${SUBDEVICE}" ]; then
  DISK_BASENAME="${DISK_BASENAME}-${SUBDEVICE}"
fi
```
(`OS_VERSION` is NOT passed into mkimage; `${IMAGE_NAME##*-}` yields the version. RK3566 variants keep standard names — wrong chip, he never uses them.) **Verified: build emitted `Ragnarok-BT-OS-RG43V-V.072915061518.img.gz` with no rename, and the raw header of the DELIVERED copy on F: reads `Ragnarok-BT-OS-RG43V-V.072915061518.img`.**

## ⚠️ THE RENAME BROKE THE PREFLIGHT — check this after ANY naming change
`ragnarok-preflight.sh` found the image with `ls -t target/*RK3562.img.gz`. The new name doesn't match, so it silently fell back to a **stale July-18 image** and reported ITS 2 stale hashes as failures on a good build. Fixed to prefer `Ragnarok-BT-OS-RG43V-V.*.img.gz` with the old glob as fallback. **A preflight checking the wrong file is worse than no preflight** — it fails on good builds and would pass a bad one.

## How to verify, always
```sh
gzip -l -v <file>.gz        # 'uncompressed_name' column = what it extracts to
gzip -t  <file>.gz          # integrity
```
Or read the header directly: 10 fixed bytes, optional EXTRA if flag `0x04`, then the NUL-terminated name. **Check the DELIVERED copy, not the build output.**

## What I got wrong on the way
- Told him Explorer can't extract `.gz` and blamed his tool — he had already extracted with something that worked and correctly saw the wrong name inside.
- **Rewrote the .gz header WHILE his extraction had the file open**, then inspected the folder afterwards. Look at the target BEFORE modifying it, not after.
- Patched the delivered file instead of the build — a one-file fix for a bug that would recur on every build. He said it plainly: *"I didn't ask you to just go change the name, I asked you to make sure it didn't come out wrong ever again."*

Related: [[ragnarok-image-filename]] (the OS name must stay in the filename — stripping it made him livid 7/20), [[NEVER-GUESS-verify-or-dont]].
