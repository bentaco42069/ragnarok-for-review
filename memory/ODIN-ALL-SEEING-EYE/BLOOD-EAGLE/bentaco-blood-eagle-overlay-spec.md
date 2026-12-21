---
name: bentaco-blood-eagle-overlay-spec
description: "Blood Eagle (section in Odin's All-Seeing Eye) = a REAL trackable paint overlay with PER-ELEMENT any-color pickers changeable ANYTIME — NOT a few toggles. The 3-toggle version I built is REJECTED. Cole's spec 2026-08-30 (STILL RECEIVING — append more)."
metadata: 
  node_type: memory
  type: project
  originSessionId: 2dd20f5d-0220-4391-907e-735cbcfe3f3c
  modified: 2026-09-02T00:15:43.964Z
---

# Blood Eagle overlay — Cole's REAL spec (2026-08-30)

⛔ **STATUS: Cole is STILL SENDING this spec. He told me to read + STOP + wait + SAVE everything so I don't forget. APPEND each new message here.**

## What I built = REJECTED as hollow (his screenshot 2026-08-30)
Section titled "Blood Eagle — desktop & in-game paint overlay" with ONLY toggles:
Enable Blood Eagle overlay · Paint desktop icons and labels · Paint in-game text · Black outline on painted text · Track each item live (zero-lag) · one Overlay-opacity slider.
**NO color options at all.** Cole: *"fake and lame and stupid… you gave me three options… you literally didn't even put in a color… doesn't even say what color or give you the option to do the colors."*
(The blood-eagle art DOES render as the section background — that part is fine.)

## What he ACTUALLY wants
1. **A REAL trackable overlay system** — tracks EVERYTHING no matter where you put it (not a handful of toggles). *"a real overlay system that tracks everything no matter where you put it."*
2. **PER-ELEMENT COLOR CHOICE = the core miss.** EVERY paint target gets its OWN user-selectable color, **ANY color, changeable ANYTIME**, each independent:
   - **Desktop icons** → any color
   - **Labels** → any color (separate from icons)
   - **Paint in-game text** → any color
   - **Outline** → any color (not hardcoded black)
   - *"all of it supposed to be an optional color… whatever color they want for each one of them… none of it, none of it"* (currently NONE have a color option).
3. The chosen color must PERSIST / show which color is set. Right now nothing lets you pick or remembers a color.

## Notes
- Plan `plans\rippling-rolling-island.md` §3 Blood Eagle already said "any-color picker (gold default)" — I UNDER-BUILT it (shipped toggles, skipped the pickers). Fix = add a real color picker per element + the true tracking overlay engine.
- Config today: `Configuration\BloodEagleConfiguration.cs` has ONE `PaintColor`. Needs a color PER element (icons / labels / in-game / outline), each bound to a real picker in `BloodEagleSettingsView.xaml`.
- Related: [[bentaco-retrorok-master-build-plan]] [[bentaco-boobies-volva-of-truth]] [[bentaco-per-game-database-and-single-overlay]].

## UPDATE (2026-08-30, batch 2) — the color picker ALREADY EXISTS; reuse it + FULL overlay options
⭐ **DON'T build a new color picker — the app HAS one.** Cole found it in the **Appearance** section (Window color / Font color → full color window: hue square + rainbow spectrum + Apply). VERIFIED in `MVVM\Views\AppearanceSettingsView.xaml`:
- swatch = a **`Button Style="{StaticResource RoundPrimaryButton}"`** whose `Background` is a `SolidColorBrush` bound to the model color; `Click` + `Command="{Binding ChangeFontColorClickedCommand}"` (or `ChangeBackColorClickedCommand`), `CommandParameter="{Binding RelativeSource={RelativeSource Self}}"`.
- the picker panel = **`controls:ColorSelectionControl`** (`xmlns:controls="clr-namespace:OdinsAllSeeingEye.Controls"`), shown when `ColorPickerIsOpened`, bound `SelectedColor` (TwoWay) + `ColorPickedCommand="{Binding ColorIsPickedCommand}"`.
- VM side (AppearanceSettingsViewModel): `ChangeFontColorClickedCommand` / `ChangeBackColorClickedCommand` / `ColorIsPickedCommand` / `SelectedColor` / `ColorPickerIsOpened` — mirror these for Blood Eagle.
**Blood Eagle REUSES this exact control for EVERY colorable element** — desktop-icons color, labels color, in-game-text color, outline color — each its own RoundPrimaryButton swatch → ColorSelectionControl, persisted.
**Blood Eagle = FULL overlay styling system, every option** (mirror Appearance + overlay extras): color per element · **outline/line THICKNESS** (pick how thick) · **color BRIGHTNESS** (how bright) · font size · line spacing · bold · opacity — *"it's an overlay system, it should have every option you would want when coloring different items inside of Blood Eagle."*

## 🆕 UPDATE 2026-09-01 — REGISTRY TWEAKER direction (like Winaero Tweaker) + he did NOT want an overlay
Cole (annoyed we went overlay-first): he'd rather have a **native REGISTRY TWEAKER** (Winaero-Tweaker-style — edits `HKCU\Control Panel\Colors` etc. so WINDOWS renders the color natively) than a fake overlay — *"I don't like overlays 'cause they're fake."* He chose the overlay originally because it can TRACK things Windows won't. **DECISION (his):** Blood Eagle will likely have **BOTH — a TWEAKER and an OVERLAY** ("maybe we'll keep both… Blood Eagle have a tweaker and an overlay built"). The tweaker does the native/registry recoloring; the overlay stays for the trackable stuff Windows can't recolor.
- ⭐ **HARD REQUIREMENT for the tweaker:** a real **BACKUP BUTTON** that **actually backs up the exact registry keys it is about to edit** BEFORE editing — *"it needs a backup button… that actually backs up the registry files they're about to edit."* (I already do backup-first manually: `reg export "HKCU\Control Panel\Colors" E:\Files\registry-colors-backup.reg` before any change — the button automates exactly this.)
- **PROVEN LIVE 2026-09-01:** changed his text colors via terminal registry — `HKCU\Control Panel\Colors` WindowText + TitleText `0 0 0`→`255 224 102` (his gold #FFE066), backed up first, applied via `rundll32 USER32.DLL,UpdatePerUserSystemParameters`. His-eyes pending on WHAT actually recolored (Win11 honors these for classic/Win32 + title text; ignores them in many modern apps → tweaker will need the right keys/routes per element).
- ⏳ Still SAVED, not built: the font-chooser (all installed PC fonts) + "so much wrong with the overlay" changes he hasn't detailed. Registry tweaker = NOT yet built — awaiting his GO to start.

## 🔬 RESEARCHED 2026-09-01 (Google Pro AI Mode) — "gold + black outline on ALL text everywhere": what's actually possible
His ask: EVERY word in Windows gold WITH a black outline, everywhere, native (tweaker, not overlay). Definitive researched answer:
- ⛔ **CORRECTION (I was WRONG earlier this turn):** I first said "gold everywhere = a custom CONTRAST THEME." **That is OUT for Cole.** His OWN authoritative record ([[bentaco-pc-seethrough-windows]], Gemini Pro 8/5) already proved **High Contrast KILLS his wallpaper** — which destroys his whole see-through Viking look. NEVER propose High Contrast / contrast themes for his gold. (Google Pro AI Mode wasn't wrong that contrast mode forces gold broadly — it just ignored that it kills the wallpaper, which for Cole is disqualifying.)
- ✅ **THE DESIGNED GOLD-TEXT PATH (from his record) = SecureUxTheme + a custom `.msstyles`.** Only real way to gold ~60-70% of Windows (Win32 apps, File Explorer, dialogs, Task Manager) WHILE keeping the wallpaper + see-through. Modern XAML (Start/Settings/Action Center) stays white — hardcoded brushes, nobody can change them. ⚠️ SecureUxTheme = a THIRD-PARTY tool **COLE downloads himself** (I never fetch/run untrusted binaries — I build + wire the gold `.msstyles`). Set `WindowText`/`BtnText`/`CaptionText` + ItemsView TextColor + Taskbar TextColor to his gold. Base = a community "Windows 11 Stock" `.msstyles` (don't rip live `aero.msstyles` — it uses `.mun`, breaks).
- ✅ **ZERO-DEPENDENCY slice = registry `HKCU\Control Panel\Colors`** (WindowText/TitleText → gold `255 224 102`) = classic/Win32 apps only, keeps his look, no download. **This belongs as a REAL toggle in Bentacos Viking Gilded Age** (its "Gold text" checkbox is currently a HOLLOW STUB — `Apply-GoldText` just sets flag `HKCU\Software\BentacosVikingGildedAge\GoldTextOn=1` and says "engine still being built"). Cole's ask: make it real + a BACKUP + WARNING + REVERT button.
- **BLACK OUTLINE on ALL text = PROVEN IMPOSSIBLE by ANY method** (native, registry, Winaero, SecureUxTheme, OR overlay). WHY: Win11 has NO unified text engine — DirectWrite (modern/shell), GDI/GDI+ (classic Win32), and each Chromium/Electron app draw their OWN text → no master hook to force an outline. Winaero has ZERO outline feature. An overlay can only stroke SPECIFIC hooked elements (MSAA/UIA — desktop icon labels = what Blood Eagle does), never every dynamic app. ⇒ OUTLINE = overlay, ONLY on hookable elements. Do NOT promise "outline everything."
- ▶ NEXT (awaiting his A/B GO): **A)** make the Viking-Gilded-Age Gold-text toggle REAL = registry Control Panel\Colors gold + backup + warning + one-click revert (zero-dep, classic apps). **B)** fuller 60-70% = he grabs SecureUxTheme, I build the gold `.msstyles`. High Contrast = OFF the table.
