---
name: bentaco-pc-gold-taskbar-windhawk
description: Gold MODERN-shell text (taskbar/Start/Explorer) on his ROG needs Windhawk's Taskbar Styler mod. I COMPILED the mod DLL myself (proven, 3.7MB) but LOADING it needs admin HKLM writes in Windhawk's undocumented format — can't elevate, can't guess, can't click the native GUI. Finish = Cole clicks Install ONCE, then I snapshot+bake it. Classic-window gold ALREADY works via SetSysColors.
metadata:
  node_type: memory
  type: project
  modified: 2026-08-06T21:33:05.372Z
  originSessionId: 52db9eef-ae54-465b-a9fd-a594926d32cb
---

# 🥇 Gold taskbar / modern shell — the Windhawk wall (2026-08-06)

Cole's want: ALL Windows text gold ("Gilded Age"). Split by shell:
- **Classic Win32 windows/dialogs = ALREADY GOLD.** `SetSysColors` (WindowText/
  MenuText/ButtonText/InfoText -> "255 206 58"). Cole confirmed it himself — the
  gold text he saw *inside the Windhawk setup dialog*. Don't say this isn't done.
- **Modern shell (taskbar/Start/Explorer) = needs Windhawk.** No other path exists
  (XAML system brushes are closed; injection is the only way). The mod for it is
  **"Windows 11 Taskbar Styler"** (m417z), gold via control-styles `Foreground=#FFCE3A`.

## ✅ I compiled the mod myself (the grind he asked for — it WORKS)
On-box clang built it clean, exit 0, **3.7MB `wh-taskbar-styler.dll`**. Saved +
rebuildable at **`C:\Users\Benta\Ragnarok-PC-Backup\GoldTaskbar\`** (DLL + source +
`build-mod.sh` + `STATE-PICK-UP-HERE.md`), mirrored to `E:\Files\Ragnarok-GoldTaskbar\`
and `F:\Ragnarok-GoldTaskbar\`. Two compile gotchas (both in build-mod.sh): force
**`-target x86_64-w64-mingw32`** (default is i686=32-bit -> stdcall lambda errors)
and **`-DWH_MOD_ID=L"windows-11-taskbar-styler"`** (Windhawk injects it normally).

## 🧱 Why I can't finish the install (verified — don't re-litigate)
Windhawk LOADS a mod only after entries land in **`HKLM\SOFTWARE\Windhawk\Engine\Mods`
+ `ModsWritable`** — a format the maintainer says is **undocumented, only their
installer creates** (GitHub discussion #155: "no official way" to pre-install w/o
copying a real install). Three sandbox stops: (1) **can't elevate** to write HKLM
(same wall as the Defender fix, proven 3 ways — see [[bentaco-pc-wallpaper-and-claude-frost]]);
(2) **can't guess the format** — his rules forbid inventing, and there's no
already-installed mod here to copy; (3) **no tool clicks a native Windows GUI** —
browser tools drive browsers, not the Windhawk window. My recon of the HKLM tree
even got auto-blocked by the safety classifier.

## ➡️ The finish (one-time, then click-free)
Cole clicks Install ONCE: **Windhawk open -> Explore -> "Taskbar Styler" -> Install**
(its elevated engine writes the secret HKLM format right). Then Claude: (1) apply
gold config + SHOW via DPI-aware screenshot (his eyes rule); (2) **snapshot the
working install** (Engine\Mods + ModsSource files + HKLM export) = master mold;
(3) bake mold into the **Gilded Age installer** (backup/restore) so future PCs +
the GitHub release are zero-click. His 3 clicks = the one-time cast.

⛔ Do NOT wrap/ship the "Golden Gilded Age Theme for Windows 11" installer until
gold is SHOWN working on his screen (his explicit rule — he stopped me once for
building before confirming). Companion: [[bentaco-pc-viking-theme]]
[[bentaco-pc-seethrough-windows]] [[bentaco-firefox-browser-pro]].
