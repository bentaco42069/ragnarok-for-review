---
name: rg43v-ddr-speed
description: "RG43V RAM ran 1840 while DTB claimed 3120 â€” the blob wins. Retune to 1560 baked in 7/16; 3120 BLACK-SCREENS â€” the 1560 blob was 1392+freq only; now signal-tuned via ddrbin_tool (7/20)."
metadata: 
  node_type: memory
  type: project
  originSessionId: 72c5f8ee-fc81-4bfd-a895-ff305aa0983b
  modified: 2026-07-25T08:32:00.054Z
---

# ðŸ”´ðŸ”´ SUPERSEDED 2026-07-21 â€” RAM MAX IS 4266 MT/s (4266 MT/s), NOT 3120.
Everything in this file about "3120 is the ceiling / black-screens / nothing above 1560 has firmware" is HISTORY. On 7/21 he said "max it out" and we built `his 4266 eyescan DDR blob` from Rockchip's real LP4X **eyescan** firmware = **4266 MT/s = the chip's full rated speed** (in `devices/RK356X/packages/u-boot-RK3562/prebuilt/`, 2000MHz eyescan fallback beside it). **3120 is dead. RAM = 4266.** ([[ragnarok-max-clocks-2592-4266]]) The `ragnarok-ram-oc` package (a 3120/1560 flasher) was **DELETED 2026-07-25** â€” removed from `devices/RK356X/options` ADDITIONAL_PACKAGES and the dir nuked (it was shipped as a manual tool but would've downclocked 4266â†’3120 if ever run). It's GONE; do not recreate it. Old notes below kept only for the PHY-signal-integrity technique history.

# âš¡ 2026-07-20 UPDATE (OLD) â€” 3120 BLACK-SCREENS; the real fight is the SoC PHY, not the RAM

The retuned 1560MHz/3120 image **boots to a black screen** (blank â†’ self-reset â†’ black). Verified it's not the flash (re-flashed a hash-verified image, same result) and not the sector-64 bug (RKNS present). What I found digging in:

- **The 1560 blob was NEVER tuned for 1560.** `ddrbin_tool.py -g` on `rk3562_ddr_1560MHz_v1.07.bin` vs `rk3562_ddr_1392MHz_v1.07.bin` â†’ **byte-identical except the 3 frequency numbers.** Rockchip took the 1392 config and typed a higher clock in. Every drive strength / ODT / Vref is the 1392 value run 168MHz faster â†’ tight edges â†’ CA training fails.
- **His RAM is the innocent party.** Samsung K4U8E304FE LPDDR4X rated **4266 MT/s** â€” 3120 is trivial for it. The limit is the **RK3562 DDR PHY**, not the RAM. So the lever is signal integrity (drive/ODT/Vref), tunable per below.
- **CORRECTION to my old claim below** ("3120 well inside spec"): Rockchip's `ddrbin_tool_user_guide.txt` documents the RK3562 supported DDR max as **1392MHz (2784 MT/s) for LP4/LP4X/DDR4**. 1560 is the highest blob that EXISTS but it's **past Rockchip's documented-supported ceiling** â€” a real overclock. Nothing higher than 1560 has firmware, so 3120 genuinely IS the max reachable IF the PHY trains it.

## THE TOOL â€” `rkbin/tools/ddrbin_tool.py` (v1.24, python3) + `ddrbin_param.txt` + user guide
For **RK3562** it CAN rewrite: **ddr freq, drive strength, ODT, Vref, DDR-2T, SR/PD, dis-train-print** (uart info = X, can't change; already ttyS2). `-g out.txt blob` dumps current config; `chip param.txt blob` writes it in place, same 58064 size.

## HIS TARGET = 4000 MT/s (2000MHz), NOT 4266. (7/20) "4000 is more than enough for this little system; don't overheat it."
He rejected my 3120 "wall" â€” same refusal as the CPU 2016 cap. Chip rated 4266, we own the tree, so we build our OWN higher-target DDR firmware. He chose **4000** (2000MHz), not full 4266.

## WIRED BLOB (2026-07-20) â€” 4000 MT/s target, CA/CLK-tuned, BUILT + VERIFIED, UNTESTED
`ddrbin_tool` writes ANY freq field (no clamp â€” took 2000, even 4266). Built from genuine 1560 v1.07 blob (real training code) retargeted to 2000MHz + CA/CLK drive tuned (>800MHz ODT ON so `_when_odten_` live; DQ left strong):
- freq ddr4/lp4/lp4x = **2000** (=4000 MT/s), re-extract verified; size 58064.
- LP4 `phy_lp4_ca/clk_drv` 39â†’**36**; LP4X (his RAM) `phy_lp4x_ca/clk_drv` 37â†’**34**.
- `u-boot-RK3562/prebuilt/rk3562_ddr_2000MHz_tuned.bin`; `package.mk` retune 3rd arg â†’ this file. Fallbacks on disk: stock `_920`, stock `_1560`, `_1560_tuned`.
- **IMAGE BUILT + DELIVERED 2026-07-20** (he was furious I kept asking instead of building â€” build when he's said it, don't re-ask). `make image` MUST run as user `builder` not root (root â†’ "Building as root NOT supported"). Byte-PROVED the built RK3562 image carries ONLY the 2000/4000 blob in both idbloader copies (freq=2000, ca/clk=34). Delivered to `F:\Files\RG43V-V.072915061518\RG43V-V.072915061518.img` (3.05GB) via **Windows \\wsl$ copy + GZipStream extract** (NOT drvfs) â€” hash cross-checked WSL-decompress == Win-extract = `EF9399B3â€¦5990E00`, bit-perfect. Overwrote the OLD black-screening image that was still sitting there. âš ï¸ Build still names output `Ragnarok-BT-OS-â€¦-RK3562` NOT `RG43V-V.*` â€” the scripts/image rename isn't taking; delivered with clean name manually. AWAITING his flash test of 4000.
- **MAXED PASS (7/20 late):** he rejected ANY lowering ("nothing but Max is acceptable... rewrite, rebreak, I don't care"). Pulled every remaining lever on the 2000 blob: **`eye_2d_scan_en` 0â†’1** (2D eye scan = the big robustness lever, was OFF), rd/wr_vref_scan ON, DQ drive odtoff 41â†’38, CA/CLK kept 34. Rebuilt + byte-verified (both idbloader copies = maxed blob, freq 2000, eye-scan 1). Delivered to `F:\Files\Ragnarok-BT-OS-RG43V-V.072915061518\Ragnarok-BT-OS-RG43V-V.072915061518.img` (3.05GB, SHA256 `D5D21D91â€¦E0644`, hash cross-verified bit-perfect). **VOLTAGE lever is walled:** u-boot is his BINARY chargefix dump (PKG_URL="", no source) â€” can't raise vdd_logic without risking his charge-while-off feature; only touch it if serial proves 2000 fails on voltage.
- âš ï¸ **GAMBLE:** 2000 = 43% over Rockchip's documented 1392 max; even 1560 didn't lock untuned. This is the strongest 4000 the blob can be tuned to. Whether the PHY physically locks it = unknown until flashed. Do NOT tell him to lower it â€” he's adamant. If it black-screens, next levers = serial-guided tuning or the risky u-boot voltage surgery.

## HOW TO STOP GUESSING â€” serial log (verified config)
Cmdline ships `console=ttyS2,1500000 ... systemd.debug_shell=ttyS2`; the DDR blob prints its training log out the same UART. On failure it prints one of the strings inside the blob: **`cal ddrfg err`**, **`addrmap fail`**, **`Tag is overflow`**. One capture tells us CA vs DQ vs which stage â†’ targeted tune instead of flash-roulette. (Physical UART pad location on the RG43V board = NOT yet identified; don't guess pins.) If no adapter: iterate blind â€” each new blob is a genuinely different attempt (stronger DQ, tighter ODT, Vref shift), one variable at a time.

---
# (original 7/16 note below â€” see CORRECTION above re "inside spec")

# The DTB's "3120 MT/s" was fiction for weeks. The DDR blob decides, and it said 920MHz.

**THE RULE:** the DDR clock is programmed by the **DDR init blob inside the idbloader, before the kernel exists**. The kernel's `dmc-opp-table` only describes what the kernel *thinks* it can ask for. **The blob always wins.** Editing the DTB alone changes NOTHING â€” that is why checklist item "#38 RAM 3120 MT/s" read as done while the RAM ran at **1840 MT/s (920MHz)**, ~59% of the advertised figure.

## Proof (2026-07-16, from the tree)
- `bootloader_area.img` (the idbloader, 8MB, downloaded by `u-boot-RK3562/unpack()` from **bmdhacks/aislpc-bootloader-tool** `devices/rg52mini/stock` â€” someone else's stock EmuELEC dump) contains **`rk3562_ddr_920MHz_v1.07.bin` as a WHOLE-FILE exact match**.
- Boot-log string inside it: `DDR 6e9ae14bbb typ 24/10/28-14:36:06,fwver: v1.07`.
- His `MiniLoaderAll.bin` carries the **byte-identical** 920 blob â†’ using his loader instead would change nothing.
- Shipping DTB `dmc-opp-table`: **one** opp, 1560MHz = 3120 MT/s, `status = okay`. Pure fiction against a 920MHz blob (whose setpoints are 324/528/780/920 â€” 1560 isn't even reachable at runtime).

## THE FIX â€” baked in 2026-07-16 (`u-boot-RK3562/ddr-retune.py`, called from `makeinstall_target`)
Rockchip's qualified **`rk3562_ddr_1560MHz_v1.07.bin` is the SAME SIZE (58064)** and differs by only **~20 bytes** (frequency setpoints â€” same firmware, not different code), so it swaps **in place**: no header, offset or size changes. The `RKNS` header carries **no signature and no SHA-256 over the blob** (checked explicitly).
- âš ï¸ **The idbloader is written TWICE for redundancy** â€” RKNS headers at **0x8000 and 0x88000**, DDR blob at **+0x800** in each (disk sectors ~132 and ~1156). **BOTH must be patched** or the BootROM can load a stale copy. My first splice script caught this by refusing when the blob appeared more than once â€” keep that guard.
- The script **refuses** (non-zero exit) if sizes differ, if the 920 blob isn't found, or if any 920 copy survives â€” so an upstream change fails the build loudly instead of silently shipping the wrong RAM speed.
- Both blobs are **vendored** into `u-boot-RK3562/prebuilt/` (the 920 is the search key, the 1560 the replacement) so this doesn't depend on rkbin being unpacked.
- The pre-retune loader ships as **`/usr/share/bootloader/chargefix/bootloader_area.STOCK-920MHz.img`** = the documented undo, same pattern as `rocknix-uboot-REVERT.img`.

**Gain: 1840 â†’ 3120 MT/s = +70% memory bandwidth.** His RAM is Samsung **K4U8E304FE-EGCE LPDDR4X** (rated 4266 MT/s), so 3120 is well inside spec and is the **highest blob Rockchip publishes** for RK3562 â€” 4000/3800 MT/s have NO firmware and are impossible. He chose 3120 on 7/14.

## âš ï¸ UNVERIFIED UNTIL IT BOOTS
DDR retraining happens at power-on. If the board can't train at 1560, it **won't boot** (recoverable: reflash, or MASKROM with his kit). **Memtest/soak before trusting it** â€” RAM failure is silent data corruption, not a clean crash.

## A false alarm I raised â€” don't repeat it
I claimed the boot chain was "mismatched" because sector 64 gets bmdhacks' RG52-Mini loader while sector 16384 gets **his** RG43V uboot.img. **Wrong.** Both are stock EmuELEC and carry the identical DDR blob; `bootloader_area.img` is the written-out idbloader (U-Boot SPL) while `MiniLoaderAll.bin` is the MASKROM download tool â€” **different artifacts by design**. His README's two-piece warning was about mixing *ROCKNIX's* loader with stock u-boot. Charging is unaffected. See [[ragnarok-chargefix-bootloader]].

## The Performance Manager readout self-corrects
It reads `/sys/class/devfreq/*dmc*/cur_freq` Ã· 500000. With the retune in, that finally reports the truth (3120). Before it, my "RAM SPEED: 3120 MT/s (MAXIMUM)" readout was itself a lie sourced from the lying DTB â€” I replaced a fake slider with a confident wrong number. See [[rg43v-overclock]].
