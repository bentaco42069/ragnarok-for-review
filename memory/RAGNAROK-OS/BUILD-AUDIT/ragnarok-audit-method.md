---
name: ragnarok-audit-method
description: "How to audit the Ragnarok image without lying to him — the false-alarm traps, the real breaks the 2026-07-16 audit found, and where to actually look"
metadata: 
  node_type: memory
  type: feedback
  originSessionId: 72c5f8ee-fc81-4bfd-a895-ff305aa0983b
---

# Auditing the image: verify where the thing ACTUALLY lives, or you will report garbage

**Why:** On 2026-07-16 he ordered a full audit before making another card. My first pass produced ~8 "FAILURES" — **half were my own script looking in the wrong folder.** If I had reported that list, I'd have sent him chasing phantoms *and* buried the real breaks. He has been burned repeatedly by me reporting a check I ran instead of the thing he cares about.

**How to apply: never report a FAIL until you have found where the thing really lives.** Re-check every failure with a second method before it reaches him.

## FALSE ALARMS — do not "fix" these again
- **pmic-poweroff "not enabled"** → it's `WantedBy=shutdown.target`, linked in `shutdown.target.wants/`. Not every service lives in `rocknix.target.wants/`.
- **"BT audio missing"** → this OS uses **PipeWire**, not PulseAudio. `usr/lib/spa-*/bluez5/` has libspa-bluez5 + SBC/AAC/aptX/LDAC. It's there.
- **"boot label wrong"** → it's `LABEL Ragnarok` (mkimage:73). My grep was case-sensitive for RAGNAROK. `DISTRO_BOOTLABEL="RAGNAROK"` is separate (distributions/ROCKNIX/options:205).
- **"Tools still in All Games"** → I grepped `sources/…/SystemData.cpp`, which is **pristine upstream by design**. Patches apply into `build.…/build/`. **Check the build copy or the patch, never `sources/`.**
- **"BIOS missing"** → they're at `usr/share/ragnarok/bios` (539 files), not `usr/config/bios`.
- **"splash missing"** → it installs to **`install_init/`** (the initramfs), not the rootfs. 985,224-byte ARM binary, 0 aurknix. My `find | head -1` grabbed the `.rocknix-package` stub.
- **"AURKNIX in the ES binary"** → internal only. `package.mk:202` seds the label to `Ragnarok 42042783691313 (ragnarok)`, and that sed **depends on** `ApiSystem::getApplicationName()` still returning `"AURKNIX"` (GuiMenu.cpp:842 `== "AURKNIX"`). **Changing ApiSystem.cpp breaks the Ragnarok version line.** Leave it.
- **`#if defined(ROCKNIX)`** = compile macros. Never touch. Only 4 of 40 GuiMenu ROCKNIX hits were user text.

## TWO PACKAGE ROOTS — this is why greps come back empty
`packages/` **and** `projects/ROCKNIX/packages/`. **The project one wins and is usually the real file.** `virtual/emulators`, `virtual/image`, `rocknix/sources/scripts/` all live under `projects/ROCKNIX/packages/`.

## READ THE DTB, NOT THE .dts.tmp
`.rk3562-rg43v-v1.dtb.dts.tmp` is **preprocessed source** — it shows SoC defaults like `status = "disabled"` *before* the board file overrides them. I nearly reported the USB PHY as disabled. **Decompile the built DTB** (`dtc -I dtb -O dts rk3562-rg43v-v1.dtb`) and read the resolved tree.

## REAL breaks the audit found (all fixed 2026-07-16)
- **gmu never shipped** → Music/Skalds launched nothing. `add_emu_core music gmu gmu true` **only writes the es_systems entry — it does NOT install the package.** gmu must be in `PKG_MULTIMEDIA` (projects/ROCKNIX/packages/virtual/image/package.mk:26). My earlier "no regression, verified install_pkg/gmu exists" checked that it **built**, not that it **shipped**. Built ≠ shipped.
- **12 cut systems were back** (ps2, wii, gamecube, x68000, pcfx, cdi, amiga, **amigacd32**, msx, **msx2**, intellivision, colecovision) — real cores shipping (dolphin 8.1MB, px68k, beetle_pcfx).
  **`add_emu_core` only registers CORES. `add_es_system <name>` is what actually puts the system in the menu.** I cut only `add_emu_core` first, rebuilt, and es_systems.cfg was **unchanged at 134 systems** — a wasted build cycle. **Cut BOTH functions.** Also cut ALL core lines for a system or the build fails on "only ONE core can be default". Don't forget the variants (amigacd32, msx2).
- **Lying sliders** — CPU promised 2500 (silicon does 2016), RAM slider promised 528–3120 on a controller with **one** operating point. See [[rg43v-overclock]].
- **4 bits of user-visible ROCKNIX text**: backup message named a `ROCKNIX_BACKUP.zip` that never existed (backuptool uses `${OS_NAME}_BACKUP.zip`), "ENABLE ROCKNIX SCREENSHOT", and a DTB warning pointing at a "ROCKNIX partition" when his is labelled **RAGNAROK** (that one would actively misdirect a recovery).

## The generator: `/home/builder/rag-finish.sh`
Edits GuiMenu.h/.cpp, MenuComponent.cpp, SystemData.cpp, main.cpp via `sub_once`/`rep_once` (both abort on ANCHOR FAIL), then `diff -ruN a b` → `patches/RK356X/0100-ragnarok-menu-bg.patch`. **Edits MUST be inserted before the `TMP = "/tmp/ragpatch"` staging** — I appended a block after it once and the edits silently never reached the diff. `M` is already bound to MenuComponent.cpp at line 119; don't rebind it. It also had the **`ls -t` delivery trap** (now `*RK3562*`).
See [[ragnarok-os-fixes-applied]], [[bentaco-do-not-say]].
