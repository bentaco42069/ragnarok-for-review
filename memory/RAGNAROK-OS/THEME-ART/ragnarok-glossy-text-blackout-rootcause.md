---
name: ragnarok-glossy-text-blackout-rootcause
description: "ROOT CAUSE of \"blacked-out text everywhere, independent of the bar, we didn't have the gradient before\" — the custom glossy-metallic text effect darkened every glyph's bottom toward black"
metadata: 
  node_type: memory
  type: project
  originSessionId: 8e429598-b6f8-4270-962a-758383b9f079
  modified: 2026-07-30T01:44:04.967Z
---

**The "blacked-out text all over the system" that survived the font fix = the custom glossy text effect.**

`Font::renderGlossyTextCache` (a RAGNAROK custom addition, injected by `projects/ROCKNIX/packages/ui/emulationstation/sources/apply-glossy-text.py`) runs on EVERY line of text in the UI — `renderTextCacheEx` always calls it. For each glyph it lightened the TOP verts and **darkened the BOTTOM verts toward pure black** (`bot = mixColors(base, 0xFF000000, 0.40f)`). That per-letter light→dark gradient IS the "gradient we didn't have before." On gold text the lower half went muddy; on any darker base it went flat black → **"blacked-out text."** It is painted on the glyph vertices, so it's totally **independent of the selector bar** and hits every system/menu/list at once — exactly Cole's description.

This is a SEPARATE root from [[ragnarok-font4g-valhagreat-rootcause]]: font4g=Valhagreat was the RUNIC look; the glossy darken was the BLACKED-OUT look. Both had to be fixed. font4g fixed first (didn't clear the black → proved black was a different cause → the glossy darken).

**FIX (7/29):** `bot = base` (no darken), `top = mixColors(base, white, 0.22f)` (whisper of sheen only). Applied in:
- Build source Font.cpp: `build.ROCKNIX-RK356X.aarch64/build/emulationstation-master/es-core/src/resources/Font.cpp` (renderGlossyTextCache ~line 639-640)
- Source PATCHER (survives clean rebuild): `projects/ROCKNIX/.../emulationstation/sources/apply-glossy-text.py` FUNC string
- Rebuilt ES binary via `toolchain/bin/ninja emulationstation` (ninja NOT on PATH — use full path), deployed to device `/storage/es-newbuild` (9.9MB unstripped), bind-mounted over `/usr/bin/emulationstation`, md5 verified matching, ES restarted.

**Deploy gotcha:** ES binary is bind-mounted from /storage/es-newbuild. To swap: `systemctl stop essway.service`, `pkill -9 emulationstation`, `umount -l /usr/bin/emulationstation`, cp new→/storage/es-newbuild, `mount --bind`, verify md5 match, `systemctl start`. Can't overwrite a running binary (ETXTBSY) — stop first.

Also this session: the /storage theme overrides (sel-*.xml colors) were NOT auto-mounted — a big part of why fixes felt "reverted." Selector bar set solid gold FFCE3AFF + dark selected text 1A1A1A (readable now that glossy no longer darkens). Bind-mounts are fragile → the ONLY durable answer is a complete bake + one clean flash. [[ragnarok-es-clean-build-debt]]
