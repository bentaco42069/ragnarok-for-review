---
name: ragnarok-google-answers-analysis-0806
description: "8/6 analysis of Google Pro's answers to the 4 research questions (Translator, Thor benchmark, Charge/RK817, BIOS hashes). Key catches: Charge = right VALUES but WRONG (mainline) DT property names — use our Rockchip vendor names. BIOS = Google HALLUCINATED hashes (gave 2 different values for the same file across answers) — use libretro system.dat + md5 the card files, NOT Google. Thor + Translator = solid designs to build."
metadata:
  node_type: memory
  type: project
  originSessionId: d27cf547-25b0-4c0f-a0a2-65a62ec42bcb
  modified: 2026-08-07T06:06:55.316Z
---

# 🔬 Analysis of Google's 4 research answers (8/6). Verified against real source before any build.

## ⚡ CHARGE / RK817 — right values, WRONG property names (the catch)
Guidance CORRECT + matches my earlier take: **charge 2500mA (0.625C), input 3000mA, fix capacity 2906→4000mAh, do NOT touch the sense resistor** (sample_res=10 / 10mΩ — changing it mis-scales all current readings). Input must cover charge+system (RK817 power-path gives system first, rest to battery; driver caps ~3A input; USB-SDP detection can force 500mA — use a real charger). OCV table stays (capacity-independent).
⛔ **BUT Google gave MAINLINE bindings** (`constant-charge-current-max-microamp`, `input-current-limit-microamp`, `charge-full-design-microamp-hours`, `simple-battery`). Our kernel = **Rockchip VENDOR rk817_charger** driver, which reads `max_chrg_current`, `max_input_current`, `max_chrg_voltage`, `min_input_voltage`, `design_capacity`, `design_qmax` (the names already in rk3562-rg43h.dts). Pasting Google's block = driver ignores it. APPLY THE VALUES VIA OUR REAL PROPERTY NAMES. RG43V-specific → put in rk3562-rg43v.dts (RG43H battery may differ) [[ragnarok-rg43v-husb311-done]] [[ragnarok-never-substitute-his-numbers]].

## 💾 BIOS HASHES — ⚠️ GOOGLE HALLUCINATED. Do NOT feed its hashes to the check-DB.
PROOF: Google gave TWO DIFFERENT hashes for the same file across its two answers — dc_flash (0a93f794 vs 0a58272), mpr-17933 (…70984b vs …3394c8), panafz10 (58242c54 vs 58242cef), syscard3 (…39d72de vs …017db21), + DSi + Sega-CD-JP. Same prefix, fabricated tail = LLM guessing.
✅ TRUST (matched my independently-verified data): Neo Geo neogeo.zip **00dad01a**, DS bios7 **df692a80**, bios9 **a392174e**, Dreamcast dc_boot **e10c53c2f8b90bab96ead2d368858623**, PSX scph5501 **490f666e**, 5500 **8dd7d5296a…**. Sega CD conflict RESOLVED: US standard = **2efd74e3** (Model 2), NOT the check-DB's 854b9150 (so the DB was wrong; my earlier card deploy of 854b9150 needs re-check).
✅ **8/6 PARTIAL FIX DONE + BAKED** (`packages/rocknix/sources/scripts/ragnarok-systems`, backup `.bak-biosdbfix`, py_compile clean): neogeo.zip `dffb72f1`→**`00dad01a`** (FBNeo/Geolith); bios_CD_U.bin `854b9150`→**`2efd74e3`** (Model 2 US, fixed in segacd+msu-md); dsi_bios7/9 bogus→**presence-based `""`** (logic returns True when md5=="", same as dsi_firmware). Kills the red-screen on the Neo Geo / Sega CD / DSi that Cole actually hit. UNIVERSAL (one shared check-DB, all handhelds).
🔴 STILL TODO (needs the card mounted): md5 Cole's actual card bios (wasn't at d/e/f) → confirm/tighten neogeocd + saturn + 3do; and optionally refactor the check to accept a known-good ARRAY per file (currently one md5 or "" presence). Cross-ref libretro `system.dat`. [[ragnarok-bios-6systems-fix]]

## 🎯 THOR BENCHMARK — solid design (build it)
- Launch RetroArch with the core+rom, run a fixed window, read the log; the real "is it full speed" signal = **audio buffer UNDERRUNS** (grep log) + **1% LOW FPS** (NOT average — average hides stutters).
- ⚠️ VERIFY the exact RetroArch CLI flags myself (`--set-shader`, `--frames`/`--max-frames`, `--log-file`) — some look off.
- Standalone (ppsspp/flycast/drastic): mangohud if present, else stdout scrape; drastic is a closed blob → perf CPU-pin heuristic.
- Non-destructive config: per-game `/storage/.config/retroarch/config/<CORE>/<GAME>.cfg` + `.opt` (core options); core ASSIGNMENT via `<core>`/`<emulator>` in `/storage/roms/<sys>/gamelist.xml` (use xmlstarlet/ElementTree, not text-replace).
- 🔑 THE KEY INSIGHT (solves the title-screen trap): **SAVE-STATE ANCHOR** — can't tune on a 2D title screen; require a save state at a heavy area (e.g. slot 10), load with `-s`, benchmark THERE. Loop: high-profile → measure 1%-low → step quality down until it holds 59.5fps → save per-game cfg. [[ragnarok-auto-calibrator]]

## 🌐 TRANSLATOR / BABEL FISH — solid blueprint (build it)
- Overlay = wlr-layer-shell **OVERLAY** layer + **empty input region** = click-through/always-on-top. Build a minimal **C client (libwayland-client + cairo/pango)** — Python too heavy for 1GB. (mako+notify-send is a hacky fallback that may block input.)
- Perf on RK3562: **ROI capture** (grim -g bottom ~20%), **`OMP_THREAD_LIMIT=1`** (Tesseract 1 thread or it starves the emulator → audio crackle), `--psm 7` (single text line), pipe grim→tesseract→translate (no disk I/O), **single-flight** (no timer; restart only after prev finishes).
- Translate = keyless Google **gtx** endpoint (`translate.googleapis.com/translate_a/single?client=gtx&sl=auto&tl=en&dt=t&q=…`) — ⚠️ Google's pasted curl URL was MANGLED; use the real gtx endpoint. Latency guard: kill previous curl + `--max-time 2` (drop stale frames). [[ragnarok-autotranslate-REAL-SPEC]]
- 🔊 **TTS UPGRADE (Cole 8/6 — "hear it, not just read it" = true Babel Fish):** add Capture→OCR→Translate→**TTS→Play** to the loop. **DEFAULT = offline PicoTTS (`pico2wave`, libttspico-utils)** — no wifi for voice, near-zero latency, <5MB RAM (best for a portable handheld); **Google TTS (keyless `translate_tts?...&client=tw-ob` → mp3, play via mpg123/mpv)** as the online high-quality OPTION. ⚠️ Google's pasted TTS + translate URLs were MANGLED (`https://google.com(...)`) — use the REAL endpoints. Dedup on NEW text (skip repeats); `killall mpg123` to interrupt with the newest line (no stacked voices). ⛔ MAKE IT A TOGGLE (read-aloud on/off — [[ragnarok-philosophy-freedom-not-lockdown]]). Verify on-device: TTS mixes OVER game audio via pipewire (doesn't steal the sink) + duck game vol optionally (pactl).

**Net: no more Google questions — remaining work = verify vs real source/data (vendor DT names, RetroArch flags, libretro system.dat + card files) then build. Google gave shapes; exact numbers are mine.**
