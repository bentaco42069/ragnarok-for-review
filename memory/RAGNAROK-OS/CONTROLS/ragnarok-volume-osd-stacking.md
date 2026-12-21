---
name: ragnarok-volume-osd-stacking
description: "Volume OSD bug 7/21: ES's own bar vanished, the mako bar showed two bars in one box, and every press stacked a NEW box down the screen. His call: use ES's BUILT-IN control."
metadata: 
  node_type: memory
  type: project
  originSessionId: 0f1e52c0-89b8-48c0-a25d-0e942df75929
  modified: 2026-07-22T05:33:01.694Z
---

# ✅ ALL THREE ROOT-CAUSED AND FIXED IN SOURCE 2026-07-22 (compiles clean; not yet on hardware)
All three lived in `packages/apps/mako-osd/mako-notify/mako-notify.cpp`:
1. **Stacking a new box per press** = `uint32_t replaces_id = 0`. Zero means "brand new notification", so every press asked mako for another box. The daemon RETURNS the id it assigned in the D-Bus reply and that reply was being **discarded**. Now the id is parsed, saved to `/var/run/mako-notify.id`, and passed back as `replaces_id` — one box, updated in place. Also added `max-visible=1` to the **enforce list** (it was only in the create-new branch, so his `/storage` config, which survives re-imaging, never got it).
2. **Two bars in one box** = `summary` AND `body` were both `argv[1]`. Body is now `""`, so it cannot double regardless of what `format=` says in a config on /storage.
3. **`-no-es` never suppressing** = the jq query emitted **one line per focused node** (containers print `null`), then the caller compared that whole multi-line blob to the single word `emulationstation` — it could never match, so the flag was silently a no-op. Now takes `.app_id // .window_properties.class`, drops nulls, and matches **per line** via `focus_is()`.

**2026-07-21, from his boot test:** *"every time I press the volume button there were two different volume control displays but then it would make a new box that goes down the screen, multiple boxes, all volume with two sets of volume bars in it."* Then: *"EmulationStation volume bar is gone completely. There are two underneath each other in one box."*

## HIS INSTRUCTION — do this, don't argue it
> *"Isn't there a built in volume control? Why don't you use that instead. Just make usable for all of the emulators and all of the cores."*

I started explaining why the custom overlay existed instead of doing what he said, and he cut me off: *"That's not what I said."* **He has also already given the mechanism once** ([[ragnarok-volume-display]]): *set every emulator's audio to system default*, then ONE control governs everything. Use ES's built-in; make emulators follow system audio. Don't re-derive a custom OSD.

## What is actually there
- **ES ships its own volume popup**: `IMPLEMENT_STATIC_BOOL_SETTING(VolumePopup, true)` in `es-core/src/Settings.cpp`. It renders natively, so it CANNOT stack or duplicate. **Pinned `<bool name="VolumePopup" value="true" />`** in the shipped `es_settings.cfg` (he reported it had vanished entirely).
- **A second, custom overlay** exists: `sysutils/system-utils/sources/scripts/volume-osd` builds a 20-cell block bar and pipes it to `/usr/bin/mako-notify` (a custom C++ binary in `apps/mako-osd/mako-notify/`). It exists because ES's popup cannot draw over a running emulator; mako runs `layer=overlay` so it can.
- **Trigger**: `sysutils/system-utils/sources/scripts/input_sense` **line ~393** calls `/usr/bin/volume-osd` on a volume key press (separate from `start_volume_repeat()` which calls `volume <dir>`).

## The two faults, unfixed as of this writing
1. **STACKING** — every press creates a NEW mako notification; mako stacks them down the screen. Needs a replace/notification id, or `max-visible=1`/grouping in mako's config. **No mako config file was found shipped** — check `apps/mako-osd/package.mk` and `config.kiosk` (sway does `exec_always mako`).
2. **TWO BARS IN ONE BOX** — `volume-osd` itself only builds ONE bar (`VOL NN%` newline, then the bar), so a second draw is coming from elsewhere. Not yet located. Suspect a duplicate call path in `input_sense` (there are separate up/down branches around lines 381 and 401) or mako-notify rendering the message twice.
3. The `-no-es` flag on `mako-notify` is meant to suppress the overlay while EmulationStation is focused (its focus test shells out to `swaymsg` and needs `SWAYSOCK`). Given he saw duplicates *in ES*, **`-no-es` is not working** — verify it before assuming it does.

## ⚠️ XML comments cannot contain `--`
Adding these keys I broke `es_settings.cfg` **twice** by writing `word -- word` inside `<!-- -->`. A malformed es_settings takes ES down completely. Always finish with:
`python3 -c "import xml.dom.minidom; xml.dom.minidom.parse('<file>')"`

Related: [[ragnarok-volume-display]] (his original ask + his mechanism), [[ragnarok-chinese-ui-root-cause]] (same boot test), [[ragnarok-hotkey-scheme]].
