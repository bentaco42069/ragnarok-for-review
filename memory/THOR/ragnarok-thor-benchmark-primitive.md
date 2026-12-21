---
name: ragnarok-thor-benchmark-primitive
description: "Thor the Calibrator — the PROVEN on-device benchmark primitive (8/3). Headless, silent, unthrottled RetroArch run that measures a core's real fps headroom on a game in seconds. This is the engine the real benchmark-driven calibrator builds on."
metadata: 
  node_type: memory
  type: project
  originSessionId: 2e232711-cb2c-43d1-89d8-6bfffb2dce69
  modified: 2026-08-05T10:11:58.133Z
---

# 🎯 THOR — benchmark primitive PROVEN on device (2026-08-03)

Cole's demand: Thor must be a REAL calibrator — open each game briefly, TEST it, set the right
in-game AND out-game settings, close it, next game, across the WHOLE library. See
[[ragnarok-auto-calibrator]] for the full design; the engine (`ragnarok-calibrate`) had the
benchmark as a no-op stub AND never wrote the ES emulator/core. This is the benchmark half, now real.

## The working benchmark call (verified on RG43V)
```
retroarch -L /tmp/cores/<core>_libretro.so --max-frames=<N> --appendconfig /tmp/bench.cfg "<rom>"
```
`/tmp/bench.cfg` (the magic — silent + unthrottled + headless, coexists with running ES):
```
video_driver = "null"
audio_driver = "null"
audio_device = "null"      # ← routes ALSA to null PCM = NO SOUND (audio_enable/mute alone leaked!)
audio_enable = "false"
audio_mute_enable = "true"
audio_sync = "false"       # ← THIS unthrottles (else it runs real-time 60fps = slow + noisy)
menu_driver = "null"
video_threaded = "false"
fastforward_ratio = "0.000000"
video_vsync = "false"
```
- Time wall-clock for N frames; **achieved_fps = N/elapsed**; **headroom = achieved/native_fps**.
  Native fps parse: `grep -oE "FPS: [0-9.]+" log` (RA logs `Geometry: ... FPS: 59.92`).
- Silent check: NO `[ALSA] Period|Buffer size` lines in log = device never opened = silent.
- Proof: `2020 Super Baseball` on `snes9x2002` → exit 0, **376 fps, 6.3× headroom**, ES stayed up, no sound.
- ⚠️ audio_device="null" is load-bearing — audio_enable=false + mute alone still opened ALSA and leaked
  sound out the handheld speaker (spooked Cole twice). Cores live at `/tmp/cores/*_libretro.so`.
  Launch reference: `runemu.sh:248` = `retroarch -L /tmp/cores/${CORE}_libretro.so --config ... --appendconfig ... "${ROM}"`.
- Headroom<1.0 = the core can't keep up = chug → try alternate core / lower settings. NOTE: null-video
  = measures CPU emulation only (no GPU render/upscale load); fine for 2D systems, add render caveat for 3D.

## ⚠️ 8/3 late — engine v2 written, benchmark NOT reliable yet (do NOT run live)
- **Engine v2** written (scratchpad `ragnarok-calibrate`, NOT yet in source/`/usr/bin`): real
  `benchmark_stage` + `write_gamelist_core` (the missing ES `<emulator>`/`<core>` write, backs up
  gamelist to `.rag-bak`) + `--dry-run`/`--system`/`--limit`/`--all`. Ran on device, `--dry-run`
  correctly wrote NOTHING (safety proven). Pushed to `/tmp/rag-cal-v2`.
- 🔴 **Benchmark unreliable across cores:** headless+silent kills audio → NO throttle source, so
  cores behave differently: snes9x2002 runs unthrottled (measurable, 376fps) but full **snes9x
  stays ~real-time** → max-frames can't finish in the window → false **0.00×** → would trigger a
  WRONG core switch. `audio_driver=null` AND `alsa`+`audio_device=null` BOTH `failed_to_start_audio`.
  → **Headless timing is not trustworthy. Do NOT run a live library pass — it would mis-tune games.**
- 🔑 **The right approach = what Cole described:** launch each game FOR REAL (real video+audio, visible,
  a few seconds), read the ACHIEVED fps (RA fps counter/log), then kill it. Accurate (real render +
  throttle) and matches his vision. Needs display/ES handoff (game takes the screen like a normal
  launch, hands back to Thor). Cole's spook earlier was sound-with-NO-picture; a visible real launch is fine/expected.
- Also fix: profile core names must match device cores (profiles say `snes9x`, device has many:
  snes9x2002/2005/2010/bsnes*). `CORE_DIRNAME` names are still guesses.

## 🆕 8/5 DEVICE-VERIFIED PATH (Google round-2 + checked on .54) — headless is dead, use visible-launch + UDP
- ❌ **Headless measurement is a dead end.** RetroArch has NO `--benchmark` flag and prints NO `Average FPS`/`Total frames` summary on `--max-frames` exit (grepped the binary: 0 hits each — Google hallucinated that line twice). Only `--max-frames=N` (exit after N) exists → wall-clock timing only, which the throttle-inconsistency across cores makes unreliable. Don't build on headless.
- ✅ **THE REAL WAY (all verified present in `/usr/bin/retroarch`):** launch the game FOR REAL (visible) with `network_cmd_enable="true"`, `network_cmd_port=55435`, `fps_show="true"`, then poll live telemetry over UDP: `echo "GET_STATUS" | nc -u -w1 127.0.0.1 55435` (`GET_STATUS`=3 hits, `network_cmd_enable`=1, `fps` strings present). Sample ~1/sec for a few sec into gameplay, average the fps, then `echo "QUIT" | nc -u -w1 ...`. Matches Cole's vision exactly.
- ✅ **GPU bottleneck (3D):** poll `/sys/class/devfreq/ff320000.gpu/load` — ⚠️ format is `90@950000000Hz` (percent@freq), NOT a bare int, so parse `cut -d@ -f1`. `cur_freq` also there.
- ✅ **Per-game CORE assignment that survives a scraper:** write to `/storage/.config/system/configs/system.cfg` with the bracket syntax `snes["/storage/roms/snes/Game.sfc"].core=snes9x2005` (+ `.emulator=libretro`) — runemu/configgen reads system.cfg; scrapers only touch gamelist.xml. This is the Q4 win (confirms the missing "write the core" piece).
- ✅ **Failure ledger:** exit 139=SIGSEGV (corrupt ROM/mem violation), 134=SIGABRT (bad header/missing dep), `timeout --signal=SIGKILL 15s ...` fires = HANG. Real core names on device: snes9x2002/2005/2010, bsnes*, mupen64plus_next, etc. (not the generic guesses). Round-2 docs on F: `Ragnarok-GOOGLE-Thor-ROUND2-device-verified.md`.

## ⏭️ STILL TO BUILD (the brain + the write)
- Decision: benchmark default core; if headroom<1, try the system's alternate cores (es_systems `<cores>`), pick fastest that holds full speed.
- WRITE **out-game**: `<emulator>retroarch</emulator><core><chosen></core>` into `/storage/roms/<system>/gamelist.xml` per game (real format confirmed from genesis list). This is the piece Thor NEVER did → why it "only confirmed auto." CPS2 default=fbneoplus; 1944→fbneo.
- WRITE **in-game**: RA per-game `.cfg` (engine already does, fix CORE_DIRNAME to real names).
- Loop whole library + manifest (skip done); Tools button = `--new` only.
Engine: `projects/ROCKNIX/packages/ragnarok/ragnarok-autocalibrate/sources/ragnarok-calibrate` + `calibration-profiles.json` (per-system baselines + ~22 game_overrides).
