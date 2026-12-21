---
name: bentaco-odin-spec-0830-corrections
description: "Cole's Odin's All-Seeing Eye settings corrections 2026-08-30 (STILL RECEIVING). Ivannah popup = first-open of Völva section (NOT OCR); games picker needs NESTED folder browsing (New roms fails); MOVE the ad into the purple bottom-left nav area; no auto-aim; no games in C:\\RetroBat\\roms."
metadata: 
  node_type: memory
  type: project
  originSessionId: 2dd20f5d-0220-4391-907e-735cbcfe3f3c
  modified: 2026-08-30T15:52:19.061Z
---

# Odin's All-Seeing Eye — Cole's corrections, 2026-08-30

⛔ **STATUS: Cole is STILL SENDING (said "please hold, I have other things to say, save everything, don't lose it"). APPEND new items. DON'T build yet — HOLD until he's done.** Companion to [[bentaco-blood-eagle-overlay-spec]].

## 1. Miss Ivannah popup — TRIGGER CORRECTION (current toggle is wrong)
- Fires when the user **clicks the "Boobies Völva of Truth" nav item in the purple nav area** and that overlay/section opens **inside the window** — the **FIRST time** they open it, **each time the app is opened** (once per app session). *"when they click boobies Völva of truth right there in that purple area it opens up with the message pop up."*
- ⛔ NOT "when OCR turns on." The current toggle label "Miss Ivannah intro popup when OCR turns on" is WRONG — retrigger it to first-open-of-the-Völva-section.
- The exact quote (4-line Mallrats exchange) + Caption "Miss Ivannah" is already saved in [[ODIN-EYE-SETTINGS-HANDOFF]] + `plans\rippling-rolling-island.md`. Reuse `SimpleDialogViewModel.Create(...) + DialogService.ShowDialogAsync`.

## 2. Games picker — NESTED FOLDER BROWSING (the "New roms" bug)
- The picker points at `E:\roms` correctly and shows top-level systems + their games — that part WORKS (his words: "seem to be pointing at the right spot").
- ❌ BUT it fails for folders that contain MORE folders. Clicking **`New roms`** (a subfolder of E:\roms that itself holds system subfolders → games) shows nothing, because games are nested one level deeper and the picker only looks for files directly inside the picked "system."
- ✅ FIX: behave like a **real file/folder finder** — when the selected "system" is itself a folder-of-folders, open a **SECONDARY "System" dropdown next to the first** (a secondary/nested selector) so you can drill into the sub-system, then its games. Support arbitrary nesting (drill down until you hit the games). *"just like a normal goddamn file folder finder… it should open up like a specifically second window next to system… secondary system."*

## 3. AD — destroyed AGAIN → MOVE it into the PURPLE bottom-left nav area
- The wide games-picker box widened the bottom row and **destroyed the ad again** (it's currently in the light bottom footer, and the picker keeps busting it).
- ⛔ STOP putting it in that footer. **MOVE it OUT.**
- ✅ Put it in the **PURPLE nav column (bottom-left)** — the big empty purple space **below the language selector** (the EN · RU · ZH row + the info "i" button, at the very bottom-left).
- Make a **dedicated ad area** there: from the **golden box outline / from just above the EN·RU·ZH + info button**, from the bottom of that, **all the way down** — so the **raid picture fits properly** and looks right.
- Put his **GitHub web address (github.com/bentaco42069)** UNDER the picture, sized to fit.

## 4. Carried-over corrections (from his message just before this batch)
- ⛔ **No auto-aim.** The picker must NOT auto-point at any default folder — the user points it themselves with the **Browse** button. (Remember/persist his last-picked folder; blank until he browses.)
- ⛔ **No games in `C:\RetroBat\roms`** — he didn't put them there and doesn't want them; NEVER default the picker there, and NEVER touch/move/delete his ROMs.

## Files in play
`Configuration\LibraryConfiguration.cs` · `Services\GameIdentificationService.cs` (ListSystems/ListGames — needs nesting) · `MVVM\ViewModels\{LanguagesSettingsViewModel,VolvaSettingsViewModel}.cs` + their Views · `MVVM\Views\SettingsView.xaml` (ad footer → move to nav column) · Ivannah fire hook in the Völva section open. Related: [[bentaco-boobies-volva-of-truth]] [[bentaco-per-game-database-and-single-overlay]] [[bentaco-blood-eagle-overlay-spec]].

## 5. SHRINK + TIGHTEN the ORIGINAL windows (Appearance / Text recognition) — 2026-08-30
- Cole: the words are STILL too big and too spaced apart in the ORIGINAL (Translumo) windows — *"the original windows are the ones that haven't been font-size'd inside the app."* He's glad I lifted them to the top; now **shrink the lettering + reduce the spacing** (not so far apart).
- Cause (from `AppearanceSettingsView.xaml`): rows are fixed **Height="70"** (very tall/spaced) + `mde:OversizedNumberSpinner Height="70"` + `ControlCaptionLabel` (already 16→13, still reads big). FIX = tighten row heights/margins + shrink labels/spinners on the original section views (Appearance, Text recognition, etc.).
- ✅ **BLESSED — leave the content alone:** the **Text recognition / OCR window is FINE** and **Tesseract stays ON** (Cole: "fantastic") — only shrink + tighten spacing, don't change what's in it. [[leave-what-works-alone]]

## 6. DELETE all the BOXES on the Odin main window — Proxy box, Games box, AND the gold button-boxes (2026-08-30)
- ⛔ **DELETE the bordered/shadowed BOX around the Proxy section AND the box around the Games section.** The proxy controls + game controls sit **directly on the screen like the other options** (Source/Translation language, Translator, TTS have NO box). No container border, no shadow. *"get rid of the whole entire box for the proxy section and get rid of the whole entire box for the game section… I don't need a shadowed box on top of anything."*
- ⛔ **REMOVE the GOLD BOXES from the three buttons too** — "Configure proxy", "Browse…", "Detect running game". Cole does NOT want the gold box behind them — **just the WORD sitting on the screen** (plain text, transparent background, no gold button-box). He liked the gold effort but explicitly does NOT want these boxed. *"I don't want the color on the boxes for configure proxy, browse, or detect games… I only want the word sitting on the screen."*
- ⛔ **MY ERROR (corrected):** I said "keep the gold buttons" — he NEVER said that. He said get rid of ALL those boxes including the button gold-boxes. Believe his words: the buttons become plain words, no gold box.
- Rest of this Odin main section is FINE (picker shows E:\roms → SNES → Game) — only the boxes + button-boxes are the problem.
