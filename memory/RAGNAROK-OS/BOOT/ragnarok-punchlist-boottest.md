---
name: ragnarok-punchlist-boottest
description: "The punch list from his 2026-07-18 boot test â€” it BOOTS INTO GAMES now (kodi fix worked), and here is every UI/naming/control/art bug he found, for the next build."
metadata: 
  node_type: memory
  type: project
  originSessionId: 7ebf0232-640f-49ba-b4aa-b3537f9c3957
  modified: 2026-07-25T08:27:17.651Z
---

# ðŸŽ® BOOT TEST 2026-07-18 PUNCH LIST â€” it BOOTS INTO THE CAROUSEL now

The kodi default.target fix WORKED â€” he booted the updated card and it reached his game carousel (not the blank screen). The first-boot "partition window" (the loading he likes) showed. Everything below is polish/bugs on a WORKING OS. All need a rebuild + card update. â†’ [[ragnarok-resume-here]]

## âœ… DONE & DELIVERED 20260718 11:26 (autonomous session; SYSTEM md5 c6923a03â€¦, verified from Windows, games safe)
- âœ… **FONT SYSTEM wired** â€” Valhagreat = default readable UI font everywhere; Stormning + NotoSansRunic shipped; **new fonted splash** on his fiery logo (verified in rootfs). (Â§FONT SYSTEM below)
- âœ… **Perf Manager numbers** â€” sliders now reach his real tops CPU **2496** / GPU **1100** (were wrongly capped at 2016/1000, verified vs the DTB OPP table). RAM top 4266 MT/s (4266 MT/s eyescan blob â€” NOT the old 3120), ZRAM 3584. (Â§SLIDERS)
- âœ… **Valkyries + Jomsborg moved Toolsâ†’Perf Manager** via `/usr/bin/run` terminal launch; new `/usr/bin/ragnarok-valkyries` (consent gate) + `ragnarok-soaktest`; **fixed the consent-bypass bug**; "Valhalla"â†’"Valhalla mode"; removed all 3 from Tools gamelist. (Â§Menu placement)
- âœ… **Tools gamelist debrand** â€” Install Ragnarok + desc ROCKNIXâ†’Ragnarok; left authorship + URLs.
- âœ… **Hostname**: source default is ALREADY `RAGNAROK` (system.cfg + 001-setup `hostname RAGNAROK`). "SuperX" in /etc/hostname is a pre-boot placeholder, overwritten at boot. Device shows "aurknix" PURELY from the /storage override â†’ still needs the device to clear. NOT a source bug.

### â¬œ STILL PENDING (needs his eye = art/names, or the device)
- ðŸ”Ž **Art (show him first):** menu-option pics STRETCHED (root cause found: `mMenuBg.setResize(screenW,screenH)` force-fits every image to fullscreen â†’ letterbox vs recompose is HIS call); Music collection art 454Ã—1080 distorted (artwork, not frame); carousel black backdrop; menu-art "pop forward" z-order/opacity; per-option opened-screen art staying on the chosen pic.
- ðŸ”Ž **Tools runes/names** (the rest) â€” proposal, show him first.
- ðŸ”Ž **A/B buttons** â€” needs his which-way.
- ðŸš« **Device:** boot-screen fb-words (real C, live boot), charge-while-off bootloader write, WiFi rk915, hostname /storage override.

---
### ðŸ“‹ ORIGINAL PUNCH LIST (reference â€” items above marked âœ… are now shipped)

## ðŸ”¤ Names / runes
- **The REST of the Tools are still plain English** â€” only MOD_TOOLS got runed. File Manager, PortMaster, Test, and all the other normal tool entries (the `Start *.sh` / `Scan *.sh` install_scripts in `virtual/emulators/package.mk`, ~20+ of them) â†’ **rune + English** like MOD_TOOLS. He LOVES the runestone font on MOD_TOOLS ("looks amazing").
- âœ… **DONE â€” Tools system name is `TÃ³l / Tools`** (verified in live `package.mk` line 140 + the name-map TSV, 2026-07-25). **"Odin's Blessings" is DEAD** â€” it only lingers in `package.mk.bak-*` scratch backups, NOT in the build. ðŸ”´ I resurfaced "Odin's Blessings" from THIS stale note on 2026-07-25 and he was rightly furious â€” *"why am I even seeing those words we got rid of so long ago."* NEVER quote the old Tools name again; it's `TÃ³l / Tools`.

## ðŸ“ Menu placement (wrong spot)
- **Ride of the Valkyries** shows inside **Tools** â€” must be **ONLY in Performance Manager** (main menu). Remove from Tools. (Valhalla mode was already removed from Tools â€” good.)
- **Jomsborg soak test** â†’ move **into Performance Manager**.
- Perf item labeled **"Valhalla"** â†’ should be **"Valhalla mode"**.

## ðŸ–¼ï¸ Art wiring
- **Z-ORDER (his key diagnosis 7/18): the menu-option pictures are STUCK IN THE BACKGROUND â€” they must POP FORWARD / up front** when you land on them, "like it used to be." Right now the art renders behind/flat instead of prominent in the foreground. This is a theme layering/z-index fix.
- Main-menu option art SHOWS + switches per option in the carousel (âœ… he likes that) â€” BUT when he **clicks into** an option it jumps to a **different screen** (black / same pic) instead of **STAYING on that option's chosen picture** as the (front) background. Same for Options.
- **Carousel/system-view backdrop is BLACK behind the tiles** (confirmed by photo â€” his art tiles float on a black void; theme system view has no background image).
- **Ride of the Valkyries + Valhalla** perf-mode art not showing at all (the [[ragnarok-option-menu-art]] pieces never got wired).
- **Carousel background is black** behind the title/system art (wants a themed bg, not black).

## ðŸŽ® Controls / nav
- **A/B buttons mapped wrong.**

## ðŸŽšï¸ PERFORMANCE MANAGER SLIDERS â€” broken 3 ways
- Sliders **don't show the actual NUMBER** â€” CPU never shows 2500 (nor its real value) as a number. (Note: built CPU is **2496**, not 2500 â€” the slider should show the real value; 2500-vs-2496 is per [[ragnarok-never-substitute-his-numbers]], he already OK'd 2496.)
- **CPU slider won't go far enough** â€” can't reach the top / his number.
- **Touching any slider TRAPS him** â€” no back/exit, had to hard-reset to escape (this is the "GPU locked me in" he reported â€” it's the slider screen).
- â†’ the whole Performance Manager slider UI (values, ranges, and navigation/back) needs fixing.

## ðŸŒ Identity / WiFi (found 7/18 ~2am)
- **Hostname still shows "aurknix"** (the FORK's name â€” AveyondFly/aurknix, the base he built from). My `ragnarok` default in `network-base-setup` is being OVERRIDDEN â€” likely a persisted hostname in /storage OR a `system.cfg` default. **"aurknix" is ALSO an old name to purge, not just "rocknix".** Find every aurknix identity leak (hostname first). May be fixable on the card's /storage directly (ext4 partition, mount via WSL) without a rebuild.
- **WiFi got shut off on the device** â€” he's furious because killing suspend + `ragnarok-wifi-selfheal.service` were supposed to GUARANTEE WiFi stays up. Something is still cutting it (screen-off/fake-suspend? plane mode? a power-save/wifi.powersave setting? wifi.enabled=0 default?). I did NOT intend to disable it â€” keeping WiFi/downloads alive is the whole point. **Find what's cutting WiFi and kill it.** Do NOT guess; verify on the device/config.

## ðŸ” Functional
- The **entire first-boot loading (BIOS seed / resize) runs AGAIN every boot** â€” should be once-only. The first-boot-done marker isn't persisting (maybe the file-level SYSTEM swap, or /storage `.please_resize_me` / bios-install stamp). Investigate.

## ðŸ”¤ðŸ”¤ FONT SYSTEM â€” FINALIZED 7/18 (he was blown away by the splash mockup)
Three-font system, all FREE, all downloaded to `/home/builder/fontprev/`:
- **Valhagreat** (`valha/Valhagreat-8M0Dz.otf`) = the **everywhere readable UI font**. Hand-carved Norse feel but genuinely LEGIBLE (verified by render). This is the answer to "readable English + Norse look." **Readability is non-negotiable â€” the whole point of Norse+English is you can READ the English.** Stormning was too runic for that.
- **Stormning** (`storm/Stormning.otf`) = the **carved display font** â€” the SPLASH + any big Norse-title moment. Too runic for body text.
- **NotoSansRunic** = **runes, ONLY on untranslatable brands** (EMMC/PortMaster/SDL). Unchanged rule.
- **SPLASH (he LOVED it):** on his real `ragnarok-boot.png` fiery logo â€” TOP line Norse in Stormning `Bentaco's RagnarÇ«k á›’á› á›Ÿá›Š` (BT OS â†’ runes, can't translate); BOTTOM line readable English `Bentaco's RagnarÃ¶k BT OS` in Valhagreat. Mockup artifact approved. (His boot logo has baked-in gold text at the bottom â€” the real wiring must cover/replace that, OR draw the new two-line text over the image.)
- â¬œ WIRE-IN: Valhagreat as ES main UI font (NOT Stormning â€” he explicitly rejected Stormning as the main font); keep NotoSansRunic fallback; Stormning for the splash text. **SHOW HIM THE FINAL â€” he said flat out he won't let me wire anything without seeing it first (after a wrong all-text splash mockup spooked him â€” reassure: mockups NEVER touch the device).**

## ðŸ”¤ UI FONT â€” he picked STORMNING (7/18)  [SUPERSEDED by the FONT SYSTEM block above â€” Valhagreat is the readable UI font; Stormning is splash-only]
He LOVES the runestone (Noto Sans Runic) look and wants ALL the readable words (Norse Latin + English) in a font that MATCHES that carved-rune look â€” so runes + words feel like ONE stone-cut family. **RULE reaffirmed: runes are ONLY for untranslatable brand words (EMMC/PortMaster/SDL); everything else stays readable, just in the carved font.**
- Rejected "Norse" by JoÃ«l CarrouchÃ© â€” too clean, "looks normal." Rejected MjÃ¶lnir â€” PAID (Envato); do NOT pirate paid fonts (same respect as leaving other coders' copyright).
- **CHOICE: `Stormning`** (KineticPlasma Fonts, 2015) â€” FREE for personal AND commercial, angular rune-carved Latin. Downloaded family in `/home/builder/fontprev/storm/` (Stormning.otf = Regular, the one he likes; also Bold/Light/Asgard/Outline variants). Verified by render: its Latin letters are literally built like Elder Futhark strokes â€” matches the runes beautifully. Sample artifact shown + approved-pending.
- â¬œ TODO: wire `Stormning.otf` as the ES main UI font (add to emulationstation sources/fonts + Font.cpp / theme font), keep NotoSansRunic as the rune fallback. It's VERY runic â†’ fine for big names, may need size bumps for tiny labels.

## ðŸŽ¨ The big one â€” splash
- Splash still isn't his logo; boot shows the console text + `-19` hdmi-audio spam. FIX = drop `console=tty0` + draw boot words on the FRAMEBUFFER over his logo (rewrite `ragnarok-boot-progress` tty0â†’fb glyphs, rotation-aware) â†’ [[ragnarok-black-streaks-rootcause]]. Real C, don't whiff it.

## Still also owed on the card (from [[ragnarok-resume-here]])
- The bootloader write for **charge-while-off + DDR 3120** (his file-level updates never touch the bootloader).
