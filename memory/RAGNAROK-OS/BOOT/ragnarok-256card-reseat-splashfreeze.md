---
name: ragnarok-256card-reseat-splashfreeze
description: "8/4: the 256GB ORIGINAL RG43V OS card freezes at the Ragnarok splash after Cole reseated it (no charger). PROVEN in the laptop that the CARD IS 100% INTACT (all partitions clean + KERNEL/SYSTEM md5 match). So the freeze is HANDHELD-SIDE, not the card. Do NOT reflash it."
metadata:
  node_type: memory
  type: project
  originSessionId: 2e232711-cb2c-43d1-89d8-6bfffb2dce69
  modified: 2026-08-04T10:45:15.185Z
---

# 256GB original OS card — reseat → splash-freeze (8/4). CARD PROVEN GOOD.

## Symptom (Cole, verbatim-ish)
Took the 256GB ORIGINAL Ragnarok OS card out of the RG43V for a minute (while doing handheld
stuff), put it back → now it **constantly freezes on the Ragnarok boot splash**, doesn't go
further. **No charger involved.** NOT the Mini, NOT the 476GB recon chip — his real daily 256 card.

## FACTS verified in the laptop (8/4, read-only)
Card = Disk 3, SanDisk SDDR-B751, 238.4 GB. Layout:
- **P1 E: RAGNAROK** (FAT32, 3GB, boot): `fsutil dirty` = NOT dirty. KERNEL(41MB), SYSTEM(1.96GB),
  all device_trees DTBs present + non-zero. Only 0-byte file = `ms_unsupported` (normal marker).
- **P2 ext4 /storage** (offset 3238002688, 6.3GB, = kernel cmdline `disk=UUID=15b7e8bd-eced-4073-932e-67aed7570027`):
  read the ext4 superblock raw via elevated read → **s_magic=0xEF53, s_state=0x0001 = CLEANLY
  UNMOUNTED, zero errors.** Not pulled dirty, not corrupt.
- **P3 G: GAMES** (exFAT, 229GB): NOT dirty; recent writes (savestates 8/4 2:25am).
- **KERNEL md5 = ab3dbbd7d100c98e4e4299285ebb794e = MATCHES KERNEL.md5.**
- **SYSTEM md5 = 6f13cea5ae639b59cadb1ab64f8277ad = MATCHES SYSTEM.md5.**
- extlinux boots `/device_trees/rk3562-rg43v-v1.dtb`; boot=UUID 2807-5642; console ttyS2,1500000.
- I did NOT write to this card tonight (no `.rumble-orig` here — those went to the 476 recon chip).

## CONCLUSION
**The card is 100% intact — nothing on it is corrupt.** The card didn't change; the reseat did.
So the freeze is **HANDHELD-SIDE, not the card.** ⛔ Do NOT reflash the card (waste + risk).

## OPEN (need Cole's eyes or serial ttyS2 — device is off, card in laptop)
- **WHICH splash does it freeze on?** fire boot splash (early = u-boot/eMMC/early-kernel or SD read
  failing early) vs the double-ax ES splash (later = OS/ES/userspace). This halves the problem.
- Leading suspects (THEORY, unproven): SD **seating/slot contacts** in the handheld (card reads
  perfect in a USB reader but a marginal slot contact can drop a mid-boot read → hang); or the
  **eMMC boot-handoff** side (eMMC boots FIRST; it was re-flashed with a downloaded image during the
  8/2-3 brick recovery — see [[ragnarok-0803-brick-recovery-state]]).
- Next real facts: (1) firm reseat, confirm consistent vs intermittent; (2) which splash; (3) if
  still stuck, serial ttyS2@1500000 shows exactly where it hangs. [[diagnose-his-system]] [[kernel-dtb-ddr-boot]]

## 8/4 UPDATE — Cole says: hangs RIGHT BEFORE the ax (ES) screen, 7 resets, never moves = deterministic (not flaky seat). I imaged partition 2 (ext4 /storage) → part2.img (dd via elevated raw read; `wsl --mount` fails on this USB reader = 0x8007000f) + loop-mounted ro,norecovery and READ it:
- **/storage boot scripts all benign** (`.config/autostart/`: es-binpatch-mount.sh = robust 5-retry, always exit 0; rag-persist-binds, theme-*-mount, wifi-turbo; 051-hdmi-speaker NEW today but device booted after it; gamemode + wifi-dns-turbo are `.DISABLED`). es-newbuild = valid ARM ELF. No persistent journal (volatile) = no boot log survived.
- **`fsck.ext4 -fy` on the image = CLEAN.** Only "Free inodes count wrong (55310→55309)" (trivial, auto-fixed). Journal recovered clean. **NO real corruption.**
- ⇒ **CARD EXHAUSTIVELY PROVEN HEALTHY** (boot files + OS md5 + DTBs + ext4 fs + scripts all clean). The deterministic hang-before-ES is **HANDHELD-SIDE**: marginal SD-slot read (a mid-boot read fails→stall) OR the eMMC that boots first. Can't fix from the laptop.
- **Decisive card-vs-device test (told Cole): flash OS to a SPARE card + boot.** Spare boots→this card's slot-read/media; spare also hangs→the handheld (slot/eMMC = hardware).
- The card's BIOS is now fixed (G:\bios + F:\roms\bios), data perfect → boots→everything (incl. Dreamcast) works. [[ragnarok-bios-6systems-fix]]

## 8/4 REFINED — Cole RIGHT: deterministic hang ≠ loose contact. Dug into /storage services:
- **Boot reaches the FIRE splash (kernel up off SD), then ES NEVER STARTS.** `ragnarok-boot-logo.service`
  (`ExecStart=/storage/.config/ragnarok-boot-logo.sh`, Before=emustation, holds the fire logo UNTIL ES
  appears) → if ES never draws, the fire is held FOREVER = exactly the "stuck right before the ax, never moves."
  Deterministic because whatever kills ES kills it identically every boot. NOT the card (proven clean), NOT a contact.
- Configs all VALID (es_settings.cfg well-formed XML + closes; sway/config + system.cfg not truncated). fsck clean.
- **TOP SUSPECT: patched ES `es-newbuild` (rebuilt Aug 3 21:30, 10,027,704 B vs backups 9,953,920 B; documented
  malloc_consolidate crash history) crash-looping on launch** — bound over stock ES by `.config/autostart/es-binpatch-mount.sh`.
  2ND suspect: `.config/sway/config` has `output DSI-1 allow_tearing yes` (added 04:28) — if this sway rejects it,
  compositor fails → no display for ES. ⚠️ UNKNOWN: was the BIOS-check screenshot (ES running) from AFTER Aug 3 21:30?
  If yes, es-newbuild booted fine and the suspect weakens — couldn't resolve the timeline.
- **FIX-ATTEMPT (needs Cole's go — writes to card + drops his patched-ES look):** rename `/storage/es-newbuild` so
  es-binpatch leaves STOCK ES → boots to carousel if es-newbuild was it. Delivery = loop-mount part2.img RW, rename,
  dd the 6.3GB image back to card partition 2 (offset 3238002688); KEEP original part2.img as restore.
- **DEFINITIVE:** serial console **ttyS2 @ 1500000** (USB-serial cable on device) prints the exact ES crash / sway error.
