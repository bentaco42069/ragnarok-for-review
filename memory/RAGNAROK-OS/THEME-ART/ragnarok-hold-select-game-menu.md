---
name: ragnarok-hold-select-game-menu
description: He LOVES the 4.7 press-and-hold-Select-on-a-game menu and wants it (asked 7/19). It already exists in ES as GuiGameOptions — it was just bound to hold-A while hold-Select did the favourites filter. Patch 0101 moves it. Per-game EMULATOR/CORE choice lives inside it.
metadata: 
  node_type: memory
  type: project
  originSessionId: 6e8e753a-0422-435a-beac-91d1d2e8c480
  modified: 2026-07-19T22:37:34.221Z
---

# 🎮 HOLD SELECT ON A GAME → THAT GAME'S MENU (his 7/19 ask)

His words: *"press and hold the select button on a game and it pull up a menu just like in 4.7
… they have that and I love it I want it so bad … including like setting the emulator for every
game which might be helpful when we configure everything."*

## It was already built — just bound to the wrong button
ES has **`GuiGameOptions`** (the per-game menu) opened by `showSelectedGameOptions()`.
In `es-app/src/views/gamelist/ISimpleGameListView.cpp::update()`:
- **hold A (`mOKButton.isLongPressed`)** → `showSelectedGameOptions()` ← the menu he wants
- **hold SELECT (`mSelectButton.isLongPressed`)** → `toggleFavoritesFilter()` ← not what he wants
- short-press SELECT → `showGamelistOptions()` (the *list* menu: sort/filter/jump/metadata)

**Fix shipped:** `packages/ui/emulationstation/patches/RK356X/0101-ragnarok-hold-select-game-options.patch`
moves hold-SELECT onto `showSelectedGameOptions()` and adds the on-screen hint. Verified with
`patch -p1 --dry-run` against pristine source, then applied. Hold-A still works too — both routes open it.
Nothing lost: the favourites filter is still under short-press SELECT → FILTER GAMELIST BY.

## What's inside that menu (why he wants it)
Save states · Launch · Netplay host/join · Scrape · Edit metadata · padtokey profiles ·
Find similar games · Delete game · **ADVANCED GAME OPTIONS** →
`GuiMenu::popGameConfigurationGui()` = **the per-game EMULATOR and CORE picker.**

That entry only appears when `srcSystem->hasEmulatorSelection()` is true —
**verified: 118 of 121 systems in es_systems.cfg declare `<emulators>`/`<cores>`**, so it populates.

This is the manual counterpart to the PC auto-config tool ([[ragnarok-autoconfig-tool]]):
the tool sets the best core per *system*, this lets him override per *game*.

🔬 Still device-gated: whether the chosen core actually sticks after a real launch.

Links: [[ragnarok-master-verified-list]] [[ragnarok-autoconfig-tool]] [[ragnarok-hotkey-scheme]].
