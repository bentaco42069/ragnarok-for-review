# Bentacos Ragnarök OS — Developer Handoff

**A custom retro-gaming handheld OS (an AURKNIX / ROCKNIX fork for Rockchip RK356X / RK3562 devices).**
This document is a complete technical handoff so an incoming developer can pick the project up, build it, and finish the open work. Everything below is grounded in the actual source tree, not description.

> Naming: the OS is **Bentacos Ragnarök** (spelled with the **ö**). "AURKNIX" is the internal fork name of the ROCKNIX base.

---

## 1. What this is

- A **ROCKNIX-based Linux distribution** (ROCKNIX is the community successor to 351ELEC/JELOS) heavily customized into **Bentacos Ragnarök** — a Norse-themed retro-gaming OS for RK3562 handhelds.
- **Target hardware (RK356X / RK3562 SoC):** RG43H, RG43V (v1 + v2), RG52-Mini. The tree also carries stock ROCKNIX RK3566 devices (Powkiddy, Radxa, etc.) and had SM8250 / SDM845 device support (being removed — see §6).
- **What makes it "Ragnarök" and not stock ROCKNIX:** a melded EmulationStation + RetroArch front end, a custom Norse theme/boot/splash, a bespoke hotkey/daemon input system, per-device DTS tuning (overclock, charging), DDR retuning, and a custom cross-device DTB selector.

---

## 2. Where the source is + how to hand it over

- **Location:** inside **WSL2 (Ubuntu-24.04)** on the owner's Windows PC, at **`/home/builder/aurknix-build`**.
- **Size:** ~196 GB total — but **~123 GB of that is regenerable build output** (`build.ROCKNIX-RK356X.aarch64/`, plus `build.ROCKNIX-RK356X.arm/` and an `SM8250` build). The **actual source is small** (packages/projects/config/DTS/patchers).
- ⚠️ **CRITICAL — the work is UNCOMMITTED.** `git log` shows the **last commit is 2026-07-18**, and `git status` shows **838 uncommitted changes**. Much of the real, recent work (DTS edits, u-boot/DDR, ES patchers) is **modified or untracked and never committed**. A plain `git clone` of the upstream would **NOT** contain it.

**Recommended handover (pick one):**
1. **Commit + private repo (best):** commit the real changes (sorting genuine edits from `.bak` noise), then push the source to a private Git host. Small, versioned, clean.
2. **Source-only archive:** `tar`/`zip` `/home/builder/aurknix-build` **excluding** `build.ROCKNIX-*` (the ~123 GB build outputs regenerate). Result is a few hundred MB and contains everything the dev needs.

```bash
# Source-only bundle (run in WSL) — excludes the huge regenerable build dirs:
cd /home/builder
tar --exclude='aurknix-build/build.ROCKNIX-*' \
    --exclude='aurknix-build/.git' \
    -czf ragnarok-os-source.tar.gz aurknix-build
```

---

## 3. Build system + how to build

ROCKNIX/LibreELEC-style build (Docker or native). From `/home/builder/aurknix-build`:

- **Build tree naming:** `build.ROCKNIX-RK356X.aarch64` is the primary target (RK3562, 64-bit).
- **Device is selected by `DEVICE`/`PROJECT`** env when invoking the build (ROCKNIX convention: `PROJECT=ROCKNIX DEVICE=RK356X ARCH=aarch64 make image`). Confirm exact invocation from `Makefile` + `Dockerfile` at the tree root and `distributions/ROCKNIX/`.
- **Patchers vs build tree — READ THIS:** edits made directly in `build.ROCKNIX-*/build/...` survive a `ninja` recompile but are **wiped by a clean rebuild/flash**. Only **package patchers** (the `sources/*.py` scripts wired into a package's `package.mk`) survive clean. So any change that must persist has to live in a **patcher**, not the build tree.

---

## 4. Device-tree (DTB) work — `projects/ROCKNIX/devices/RK356X/linux/dts/rockchip/`

Per-device device trees (RK3562):
- `rk3562-rg43h.dts`, `rk3562-rg43h-v1.dts`
- `rk3562-rg43v.dts`, `rk3562-rg43v-v1.dts`
- `rk3562-rg52mini.dts`, `rk3562-rg52mini-v1.dts`
- `rk3562-darkos.dtsi` — shared include carrying the tuning (overclock OPPs, etc.); a `.bak-2496` backup indicates a **2496 MHz CPU OC** was applied here.

**Uncommitted DTS edits (from `git status`):** `rk3562-darkos.dtsi` (M), `rk3562-rg43h.dts` (M), `rk3562-rg43v-v1.dts` (M), `rk3562-rg43v.dts` (M), `rk3562-rg52mini.dts` (M). These are real, on-disk, not committed.

### 4a. ⭐ THE #1 OPEN DTB PROBLEM — cross-boot / auto-DTB selection
- **Symptom:** a **stock** RK356X chip/image **cross-boots** any RK356X device (e.g. the RG43V-Pro chip dropped into the RG52-Mini boots perfectly, both directions) with **no DTB edits**. **Our Ragnarök build does NOT cross-boot** — one built image is locked to one device.
- **Why:** the stock unified RK356X image does **boot-time automatic device detection → DTB auto-selection** (reads a board/hardware ID every boot — u-boot ADC / board-id resistor / EEPROM — and loads the matching DTB from a set shipped on the boot partition). Ours uses a **manual, install-time selector** (`packages/rk356x-dtb-select/dtb_selector.py`) that bakes ONE DTB → locked to one device.
- **The task:** locate the stock image's **runtime hardware-ID→DTB pick** mechanism and port it in, and **ship ALL RK356X device DTBs** on the boot partition, so one Ragnarök image cross-boots the same as stock.
- **Existing selector package:** `projects/ROCKNIX/devices/RK356X/packages/rk356x-dtb-select/` (`dtb_selector.py`, `scripts/rk356x-dtb-select.in`, `scripts/dtb-select-flash.in`, a prebuilt Windows launcher `Dtbselect.ps1/.bat/.ico` + `dtbselect_launcher.c`).

---

## 5. Kernel / u-boot / DDR / charging — `projects/ROCKNIX/devices/RK356X/`

- **Kernel:** `linux/` holds the kernel config + the DTS above. The OC lives in the DTS/`darkos.dtsi` (OPP tables: reference figures CPU 2496 MHz / GPU 1100 MHz).
- **u-boot:** `packages/u-boot-RK3562/`
  - `ddr-retune.py` (M, uncommitted) — **DDR retuning** logic wired via `package.mk`.
  - `package.mk` (M) — the u-boot package (backups `.bak-ddr`, `.bak-idb` were deleted, indicating IDB / DDR blob work).
  - `chargefix-uboot.img` / `rg43v-uboot-chargefix.img` — a **charging fix** baked into u-boot (relates to the HUSB311 USB-C PD controller on the RG52-Mini/RG43V for charge-while-BT; DTS backups named `.bak-pre-husb311move` / `.bak-pre-charge` / `.bak-pre-chrg3000` confirm charging-path work).
- **Boot flow:** `projects/ROCKNIX/devices/RK356X/bootloader/` + the DTB selector above.

---

## 6. Device cleanup (in progress)
`git status` shows large **deletions** of `devices/SDM845/` and `devices/SM8250/` (Odin / Retroid device support: u-boot, patches, gamepad drivers, firmware). These are being **removed** (not used in Ragnarök) — a device-tree trim. An incoming dev should treat these deletions as intentional unless told otherwise.

---

## 7. EmulationStation front-end customizations — `projects/ROCKNIX/packages/ui/emulationstation/sources/`

The Ragnarök UI is a set of **idempotent Python patchers** applied against pristine EmulationStation source at build time (wired in that package's `package.mk`). ~40 of them, including:
- **Theme/branding:** `apply-glossy-text.py`, `ragnarok-gold-outline-patcher.py`, `apply-norse-names.py`, `ragnarok-footer-final.py`, `ragnarok-inline-header.py`, `ragnarok-folder-art.py`, `ragnarok-splash/`, `ragnarok-font-fallback.py`, fonts/emblems/menu-bg asset dirs.
- **Menus/UX:** `ragnarok-main-menu-fix.py`, `ragnarok-menu-moves.py`, `ragnarok-remove-mainmenu-rage.py`, `ragnarok-rage-tier-consent.py`, `ragnarok-game-menu-footer.py`, `ragnarok-subwindow-footer.py`, `ragnarok-helpbar-fit.py`, `ragnarok-helpbar-pairs.py`, `ragnarok-infopopup-center.py`, `ragnarok-popup-translucent.py`, `ragnarok-window-glue.py`, `ragnarok-viewoptions-art.py`, `ragnarok-keyboard-selector.py`.
- **Battery / wifi / status:** `ragnarok-battery-in-sliders.py`, `wifi-signal-tiers.py`, `ragnarok-ssh-live-icon.py`, `ragnarok-performance-sliders.py`.
- **Scraper:** `ragnarok-scraper-mainmenu.py`/`.cpp`, `ragnarok-scraper-skyscraper.py`, `ragnarok-scraper-keyless.py`, `ragnarok-scrape-notify.py`.
- **Bilingual / i18n:** `ragnarok-bilingual-desc.py`, `ragnarok-show-ai-translation.py`, `ragnarok-ogonek-fix.py`, `ragnarok-system-names.tsv`, `apply-norse-names.py`.
- **Big one:** `ragnarok-fix-everything.py`. Also `start_es.sh`, `es_settings/`, `serial_number_check/`.

⚠️ Several of these are **untracked** in git (never `git add`-ed) — they exist on disk only. They MUST be included in the handover archive/commit or they're lost.

**The "meld":** on this OS, EmulationStation and RetroArch behave as one persistent system — settings/theme/hotkeys set once and never revert. The input side (hotkeys, idle-off, tier combos) is driven by an **`input_sense`** daemon + **gptokeyb** + the OS **`retroarch.cfg`**, not by per-launch stamping. Preserving that persistence model is central to the project's identity.

---

## 8. Current state — done vs open

**Working / built (on the handheld):** the melded ES+RetroArch UI, Norse theme + boot splash, per-device DTS + OC, DDR retune, u-boot charge fix, the ES patcher set, the on-device auto-calibrator ("Þórr Stillir"), netplay-on-by-default, Archive.org downloader + format-card tools.

**Open / needs finishing:**
1. ⭐ **Cross-boot auto-DTB** (§4a) — the headline unfinished item.
2. **Commit the 838 uncommitted changes** so the work is versioned and can't be lost on a clean build (§2).
3. **De-dupe the doubled build** (`build.ROCKNIX-RK356X.aarch64` + `.arm`) if the `.arm` build isn't needed.
4. Finish the **SDM845/SM8250 device removal** cleanly (§6).
5. Verify each **untracked ES patcher** applies clean against pristine source + is idempotent, then commit.

---

## 9. Quick-start for the incoming dev

1. Get the **source-only archive** (§2) or a committed repo — confirm the 838 changes are included.
2. Stand up the ROCKNIX build env (Docker per the root `Dockerfile`), build `RK356X aarch64` (§3), flash to an RG43V/RG43H/RG52-Mini.
3. First real task: **cross-boot auto-DTB** (§4a) — study a stock RK356X image's boot-time DTB pick (u-boot board-ID/ADC), replicate it, ship all RK356X DTBs.
4. Keep every change in a **patcher/package** so a clean flash never loses it (§3).

*Prepared as a project handoff. Contains no credentials or personal data — device SSH access and any accounts are provided separately by the owner.*
