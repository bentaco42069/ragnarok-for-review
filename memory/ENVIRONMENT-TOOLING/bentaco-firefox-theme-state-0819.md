---
name: bentaco-firefox-theme-state-0819
description: "EXACT current state of Cole's Firefox Viking theme (2026-08-19 marathon session): the two CSS files, his locked colors (#D4B23E gold bg, #FFE066 gold text, black outline EVERYWHERE incl all websites), what's built + Cole-verified vs what's STILL OPEN (address-bar cyan focus ring root cause FOUND, the '...' button, search-box gold outline). Read before touching the Firefox theme again."
metadata:
  node_type: memory
  type: project
  originSessionId: a3c93f0a-8f24-4e92-86fc-d4681ac71ef1
  modified: 2026-08-20T13:58:21.249Z
---

# 🦊 Cole's Firefox Viking theme — exact state

## ⚠️ ORIGIN + 8/20 REBUILD DECISION (Cole corrected me — I had a real MEMORY GAP here)
- **This theme was BUILT OFF a DOWNLOADED base theme** — Cole picked it ONLY because it had a Viking boat; he's unsure now whether he or I clicked download, but I then built on it from the start (choosing colors together). **The blue outline / gray icon-boxes / melded-pill problems are INHERITED from that base**, not fresh bugs I can fully patch out. The base theme's name/URL was NEVER recorded = the gap Cole rightly hammered ("that's how you break things — going in not knowing everything"). **Do NOT treat the blue as a mystery — it's baked into the inherited base.**
- **His Windows DESKTOP accent color is ORANGE** (proven 8/20: a clean Lepton test on his real screen showed the search-bar outline as HIS orange). ⚠️ My 8/19 punchlist note "AccentColor (Windows system accent = blue)" was a GUESS I wrote as FACT and kept trusting — WRONG. The newtab outline = his OS accent (`AccentColor`/`SelectedItem`) = orange; the address-bar cyan is a SEPARATE hardcoded FF default `--focus-outline-color:#00ddff`.
- **DECISION (Cole, 8/20): STOP patching the broken base — REBUILD his gold Viking theme from a CLEAN base.** Candidate = **Lepton / Firefox-UI-Fix** (downloaded to `scratchpad/lepton/Firefox-UI-Fix-master/`, covers ALL newtab elements, its outline came out as his clean orange not weird blue). Carry over ONLY his locked picks: gold bg `#D4B23E`, gold text `#FFE066`, black text-outline, Valhagreat font everywhere, ships header. Build in a FRESH profile first; his eyes approve before it replaces his current setup. END GOAL still = a publishable/shareable theme.
- **10+ hr 8/19→8/20 marathon burned here.** I repeatedly HOLLOW-CLAIMED off Marionette reads that DON'T match his real screen, and ASSUMED the accent was blue. **His eyes / a real `CopyFromScreen` desktop screenshot are the ONLY valid proof** — Marionette lies for this theme (adds robot/red-stripe on urlbar + renders a different newtab layout/state than his real one).

## 🎯 END GOAL (Cole 8/19): PUBLISH it so ANYONE can use it
This was ALWAYS the goal — he just didn't want to pile it on at once. The finished theme is meant to be a **shareable, installable Firefox theme** others can drop in. So when the LOOK is locked (his eyes), it has to be packaged clean: **bundle the Valhagreat font**, strip his personal bits (his bookmarks, personal art if needed), a **self-contained `chrome/` folder + install README**, no hardcoded personal profile paths. Build toward publishable, not just "works on his PC." [[bentaco-firefox-connector-must-match-chrome]]

## FILES (his profile)
`C:\Users\Benta\AppData\Roaming\Mozilla\Firefox\Profiles\5bpoh18m.default-release\chrome\`
- **userChrome.css** = browser frame (toolbar, tabs, menus, address bar, window buttons).
- **userContent.css** = about:newtab + all web-page content styling.
- `toolkit.legacyUserProfileCustomizations.stylesheets` = true. Font **Valhagreat** is INSTALLED system-wide (confirmed via InstalledFontCollection) so web pages can use it.

## 🔒 HIS LOCKED COLOR RULE (he picked these by eye this session)
- **Background = `#D4B23E`** ("bright old gold" — chose from a swatch board I rendered; rejected black, olive `#4a4418` "baby diarrhea", brown `#2a2009`, bronze `#7a5818`).
- **Text = `#FFE066`** (his gold).
- **Black outline around ALL gold text**, everywhere: `text-shadow:-1px -1px 0 #000, 1px -1px 0 #000, -1px 1px 0 #000, 1px 1px 0 #000, 0 0 2px #000`.

## ✅ BUILT + Cole-verified
- **Font + gold + black outline on EVERY website** (`@-moz-document url-prefix("http")` in userContent). Cole confirmed his font + gold in Canva ("you actually gave me gold fonts in Canva… good job").
- **Canva font-picker fix:** forcing Valhagreat jammed Canva's font list (every font previewed as Valhagreat). FIX = `@-moz-document domain("canva.com"){ *{ font-family:revert !important; } }` — Canva keeps gold+outline but uses its OWN fonts so the picker works. Icon fonts excluded globally via `:not(i):not(svg)…` so sites don't tofu.
- **Blue box around the search bar = GONE.** Root cause: the top `@-moz-document url-prefix("about:")` navy `#0B1524` block bled onto newtab. FIX = scoped it to settings pages only (`url-prefix("about:preferences"), …config, …addons, …settings, …profiles, …permissions`). Same navy bleed was the source of blue on the newtab buttons.
- **New-tab `...` menu icon** was missing because my rule used `background:transparent` SHORTHAND which wiped the `more.svg` image. FIX = only `background-color:transparent` + explicit `background-image:url("chrome://global/skin/icons/more.svg")` + `fill:#FFE066`.
- **Gray boxes on newtab buttons** = Firefox `--newtab-button-static-*` gray vars I'd missed → set gold/transparent.
- **Gold boxes KEPT around +/…/pencil** (his rule: keep gold box, kill purple circle). Purple/blue = `--color-accent-primary: AccentColor / light-dark(violet)` → overridden to `#FFE066` on newtab `:root`.
- **Window min/max/close buttons** = keep Segoe Fluent Icons font (else tofu E921/E923/E8BB).

## 🔴 STILL OPEN (NOT confirmed by his eyes)
- **Address-bar cyan focus ring → must be GOLD.** ⭐ ROOT CAUSE FOUND in Firefox source `chrome/browser/skin/classic/browser/browser-colors.css`: `--focus-outline-color: light-dark(#0061e0, #00ddff)` — **#00ddff cyan in dark mode** — set on `:root[lwtheme]:not([theme-in-app])` inside `@media not (prefers-contrast)`. My bare `:root` override kept LOSING to that higher-specificity selector. FIX TO APPLY: `:root[lwtheme]{ --focus-outline-color:#FFE066 !important }` (match/beat specificity) + force the urlbar focused outline gold directly (urlbar uses `outline: var(--focus-outline)`, browser.css ~123).
- **Address bar solid fill**: set `#urlbar-background` solid `#0B1524` so gold text is readable (was transparent+invisible over the ships header) — needs his eyes.
- **Newtab `...` "Open menu" button**: last seen still a solid blue square. After the navy-scope + icon fix it MAY be fixed — UNVERIFIED. If still blue after a clean restart it's the `moz-button` shadow (userContent can't reach `::part`); fallback = hide that button.
- **"Search the web" box**: blue gone, but he said no visible gold outline/text — the handoff button (`content-search-handoff-ui` shadow) gold outline needs confirming.
- Art header banner swap (ships → his Viking splash) = SEPARATE open item; the WIDE splash was built `C:\Users\Benta\Pictures\Bentacos RETROROK Splash 2 WIDE.png` (3000x387) but banner slot wants 15:1 (ships = 3000x200); NOT wired.

## HOW (never broke Canva again after the revert)
- Style on the BROWSER (userChrome/userContent) + `@-moz-document`, never crude force onto pages.
- His Firefox uses the **NOVA** newtab variant (`data/css/nova/activity-stream.css`) — read nova for newtab selectors.
- Firefox source extracted to scratchpad `ffomni` (browser omni.ja) + `tkomni` (toolkit) for reading exact rules/vars = the definitive way.
[[bentaco-firefox-theme-punchlist]] [[leave-what-works-alone]]
