---
name: ragnarok-os-fixes-applied
description: "Bentaco's Ragnarok BT OS — build tree, everything shipping in the 2026-07-16 image, and the build gotchas that cost real time"
metadata: 
  node_type: memory
  type: project
  originSessionId: 72c5f8ee-fc81-4bfd-a895-ff305aa0983b
---

# SHIPPED: `F:\Files\Ragnarok-BT-OS-COMPLETE-20260716.img.gz` (1,947,956,306 bytes, RK3562, gzip verified, **14:55 rebuild**)

**2026-07-16 AUDIT REBUILD** — he ordered a full audit before another card. 7 real breaks found+fixed: **gmu never shipped** (music player launched nothing) · **12 cut systems were back** (134→122) · **GPU 1000 rung added** (the only real OC this device has) · **CPU slider 2500→2016** · **RAM slider was fiction → readout** · 4 bits of visible ROCKNIX text · the `ls -t` delivery trap killed in the generator. **CPU >2016 is impossible — closed, see [[rg43v-overclock]].** Method + false-alarm list: [[ragnarok-audit-method]].

Tree: `/home/builder/aurknix-build` (WSL Ubuntu-24.04). **Default WSL user is root; the build MUST run as builder.** Build: `PROJECT=ROCKNIX DEVICE=RK356X ARCH=aarch64 make image`. After editing package SOURCES you must `PROJECT=ROCKNIX DEVICE=RK356X ARCH=aarch64 ./scripts/clean <pkg>` — **plain `./scripts/clean` defaults to SM8250 and silently cleans the WRONG tree.** Patches only apply on a fresh unpack.

## IN THIS IMAGE (all verified by reading them back out of the built artefacts)
- **CHARGE-WHILE-OFF** — his own kit baked in. See [[ragnarok-chargefix-bootloader]]. Verified in the .img: 10 charging strings + 6 booting strings in the same bootloader. Also kills auto-power-on (his drain complaint).
- **KODI 22 Piers** — 50MB ARM binary + Odin art. See [[ragnarok-kodi-plan]].
- **Performance Manager** (ES C++, `GuiMenu::openPerformanceManager`, row under Sound Settings in BOTH menu branches): 4 SliderComponents showing FULL range so headroom is visible — CPU 1200–2500 (safe 2000), GPU 300–1100 (**safe 900**), RAM 528–3120 MT/s (safe 2112), ZRAM 0–3584 (safe 2048). Past a cap → GuiMsgBox telling him to run Ride of the Valkyries, then snaps back (guarded by a shared_ptr<bool> against setValue recursion). Group headers show "EFFECTIVE RAM: X.X GB" and a **battery line** (%, volts, state, 2906mAh design). Valhalla/Valkyries toggle + Soak Test inside. Backed by `ragnarok-perfmode set <cpu> <gpu> <zram>` and `ram <mts>` arms.
- **Per-option menu backgrounds** — full-screen art at opacity 90/255 behind the menu, swapped on cursor-change via `mMenu.getList()->setCursorChangedCallback`, keyed by iconName ("iconGames"→games.png). **16 PNGs** in `/usr/share/ragnarok/menu-bg/`, falls back to his splash.
- **SEE-THROUGH MENU BOX** — `MenuComponent.cpp` after `setZIndex(2)`: `mBackground.setEdgeColor((theme->Background.color & 0xFFFFFF00) | 0x66)` + same for CenterColor. **Fixes BOTH complaints at once**: the black settings area, AND art vanishing when you click into a submenu (every menu screen shares MenuComponent). **0x66 (~40%) is a GUESS — never seen rendered; tune on-device.**
- **Tools OUT of All Games** — `SystemData.cpp:227` `mIsGameSystem = (name != "retropie" && name != "retrobat" && name != "tools")`. All Games only sweeps isGameSystem() systems; tools was flagged as one. Also removes the duplicate Valkyries/Valhalla buttons he saw inside All Games.
- **Carousel Norse names** — the theme draws logo SVGs and falls back to `<text name="logoText">` only when a system has NO logo. Deleting his systems' logos (music/tools/ebook/auto-allgames/auto-favorites/auto-lastplayed) in the theme package's makeinstall lets the compiled names show: Skalds / Music, Mead Hall / All Games, Einherjar / Favorites, Skalds / Songs, Jomsborg / Main Menu.
- **Boot splash = his fire-Viking** — upstream splash was an SVG-path renderer literally drawing A-U-R-K-N-I-X. Kept their fbsplash.c/dt_rotation.c, replaced main.c with a raster blitter; his 1024x768 PNG embedded at 640x480 RGB in the initramfs binary. Verified: 985,224 bytes, AURKNIX letter paths GONE.
- **Zero Asian text** anywhere he can see. See [[ragnarok-asian-text-hunt]].
- **DTB Selector.exe** — real Windows program with the old tool's icon, English, no Python. Default FDT is now **rk3562-rg43v-v1.dtb** so a fresh flash boots his device with NO selector run.
- Branding: `LABEL Ragnarok` (bootloader/mkimage:73), hostname **RAGNAROK**, ES version string `Ragnarok 42042783691313 (ragnarok)`, root password **ragnarok**.
- Boot spam killed: `console=tty0` removed, `loglevel=0 vt.global_cursor_default=0` (devices/RK356X/options:36). **Proven by extracting extlinux.conf from the .img.**
- 12 brcm BT firmware .hcd (Kinivo 0a5c-21e8, ASUS BT400 0b05-17cb/17e8, +3). They live in `linux-firmware/kernel-firmware/extra-firmware/brcm/` and install to `kernel-firmware-*/usr/lib/kernel-overlays/base/lib/firmware/brcm/`.
- All 4 cores forced online — `ragnarok-perf-persist` (`onlinethreads all 1`), enabled via `enable_service`. **`systemctl is-enabled` reports "disabled" because this OS uses `WantedBy=rocknix.target` — that is normal, it DOES run.**
- Art refitted to **454x1080** (the theme's real system-art slot) so his BTOS "BT OS" text is not cropped.

## ALREADY-CORRECT (don't "fix" these)
- **#33 A/B**: `Settings.cpp:204 mBoolMap["InvertButtons"]=true` is the shipped default. The real bug was a DOUBLE swap — see [[ragnarok-device-ssh]].
- **#54 one music player**: gmu only. **gmu is NOT broken** by the PKG_MULTIMEDIA removal — `virtual/emulators` still pulls it.
- **#20d ES OC toggles**: MOOT — `DEVICE_TURBO_MODE`/`DEVICE_GPU_OVERCLOCK` unset for RK356X, they never render.
- **L1/R1 ARE mapped** — es_input.cfg has leftshoulder=btn4, rightshoulder=btn5.
- **Battery capacity is right** — 2906mAh design, matches his measurement. The 4000mAh label is a lie (honest 804068 ≈ 2500mAh).

## DELIVERY TRAP (bit me 3+ times)
`make image` emits **THREE** images — RK3562, RK3566-Specific, RK3566-Generic — and **RK3566-Generic is the NEWEST**, so `ls -t target/*.img.gz | head -1` grabs the WRONG CHIP. **ALWAYS deliver `target/*-RK3562.img.gz` BY NAME** (`/home/builder/rag-deliver2.sh` does it right).

## STILL OPEN
- **AI translation server** + **online updater URL** → [[ragnarok-ai-server-and-updater]]
- Charge-while-hosting HW test (needs the powered OTG splitter; code side is IN)
- Standalone emulator controls (their cfgs are generated at runtime, not in the tree)
- File Manager blink · PortMaster crash · tiny text — need the device
- **Eyeball on HW**: menu-bg opacity 90/255, menu box alpha 0x66, Performance Manager layout, splash orientation, slider→clock wiring

Helper scripts live in `/home/builder/rag-*.sh` and `rag_*.py`.
See [[bentaco-do-not-say]], [[wsl-no-approval-prompts]], [[wsl-write-root-owned]], [[ragnarok-crlf-boot-bug]].
