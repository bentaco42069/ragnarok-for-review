---
name: ragnarok-bilingual-complete
description: "The whole EmulationStation frontend is bilingual — 1898 strings, zero English left; how it's structured and what's deliberately untouched"
metadata: 
  node_type: memory
  type: project
  originSessionId: 537df2e9-0e0f-499e-9c9c-ba9a9d3a8c5a
  modified: 2026-07-20T05:49:29.316Z
---

As of 2026-07-20 the entire frontend is Norse + English. **1898 strings, zero left.**
It started that session at 16.

**Two formats, both intentional:**
- Short things use the divider: `Hljóðstillingar | Sound Settings`. The two-font row code
  in `MenuComponent::addEntry` splits on `" | "` and renders Norse in Valhagreat, English
  in NorseBold.
- Long messages use a block instead: Norse paragraph, blank line, English paragraph. A
  divider mid-paragraph reads as a broken line.

**16 strings are English on purpose** — HTTP, SOCKS5, CEC, SHIFT, ALT GR, `%d%% (%d of %d)`,
NFC, DMD, SCREENSCRAPER, IGDB, ZeroTier One, Emulator, KEYBOARDTOPADS, OK, YES, NO.
Protocol names, standards, words physically printed on keys, and upstream config keys.

**Traps that cost real time, do not repeat:**
- The per-row art table in `GuiMenu.cpp` matches rows by their **English** name. Renaming a
  row to `Norse | English` broke all 14 lookups and would have wiped every menu picture.
  Fixed to compare the English half; **mask that table out before any bulk rename.**
- `subprocess(..., text=True)` strips CR from captured `diff` output, so the regenerated
  patch stops matching CRLF sources — nine hunks rejected twice. **Capture bytes.**
- Reading/writing sources as text flattens CRLF the same way. **Bytes in, bytes out.**
- `.title()` uppercases after any non-letter, so `\n` became `\N` and broke the compiler,
  and `GAME'S` became `GAME'S`. Guard escapes and apostrophes.

Verify with `strings`? No — it splits on non-ASCII and reports Icelandic names as absent.
Use `grep -a` on the binary. See [[mockups-must-be-verified]], [[ragnarok-norse-lexicon]].
