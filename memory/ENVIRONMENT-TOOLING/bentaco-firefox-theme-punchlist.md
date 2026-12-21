---
name: bentaco-firefox-theme-punchlist
description: "Cole's Firefox VIKING theme — current state + the DEFINITIVE root causes I dug out of Firefox's own files (8/19). Covers the new-tab page, the every-website font, and the top banner image. Do it on the browser (userChrome.css / userContent.css / installed font), NEVER by breaking web-page rendering. Read before touching the Firefox theme."
metadata:
  node_type: memory
  type: project
  originSessionId: a3c93f0a-8f24-4e92-86fc-d4681ac71ef1
  modified: 2026-08-20T13:58:40.018Z
---

Cole's Firefox theme. Font everywhere = **Valhagreat** (his art font; it IS installed system-wide — confirmed 8/19, so web pages can use it). Two files, both in `C:\Users\Benta\AppData\Roaming\Mozilla\Firefox\Profiles\5bpoh18m.default-release\chrome\`: **userChrome.css** (browser frame) + **userContent.css** (about:newtab + all web pages). `toolkit.legacyUserProfileCustomizations.stylesheets=true`.

## 🎨 COLORS (his picks, by his eyes)
- New-tab background = **#D4B23E** (bright old gold — he picked it from a swatch board I rendered; earlier tries black/brown/olive/bronze all rejected). Text = his gold **#FFE066**. He wanted a **black outline** on all the gold words → `text-shadow:-1px -1px 0 #000, 1px -1px 0 #000, -1px 1px 0 #000, 1px 1px 0 #000, 0 0 2px #000`. He LIKED sending him visual swatches — reuse `mcp__visualize__show_widget` for color/where-something-goes decisions.
- He wants gold + outline EVERYWHERE (every website), his FONT everywhere, but does NOT want other sites' backgrounds/window colors changed — just his text.

## 🔬 DEFINITIVE ROOT CAUSES (dug out of Firefox's own extracted files — do NOT re-guess these)
Extract Firefox CSS to read it (no Firefox opening, no connector — connector shares his profile and throws "already running" on his screen [[bentaco-connector-not-while-firefox-open]]):
`unzip "C:\Program Files\Mozilla Firefox\browser\omni.ja"` → newtab CSS at `chrome/browser/builtin-addons/newtab/data/css/`. **His Firefox uses the `nova/activity-stream.css` variant** (NOT the plain one — I wasted time reading the wrong file). moz-button widget CSS is in the TOOLKIT omni: `C:\Program Files\Mozilla Firefox\omni.ja` → `chrome/toolkit/content/global/elements/moz-button.css`.
- **The blue/purple** on the `+`, `...`, pencil = **`--color-accent-primary`**, defined in nova as `AccentColor` (Windows system accent — ⚠️CORRECTION 8/20: his real accent is **ORANGE**, NOT blue; "= blue" here was my WRONG guess that misled me for a full session) / `light-dark(violet-50, violet-30)` (purple). Override it to `#FFE066` on `:root` in the newtab block — custom properties inherit INTO the moz-button shadow DOM, which is how you kill the circle without reaching `::part`. ⚠️ But per 8/20 [[bentaco-firefox-theme-state-0819]]: these problems are INHERITED from a downloaded BASE theme; decision is to REBUILD from a clean base, not keep patching this.
- **The gray boxes** = `--newtab-button-static-background` / `-static-hover-background` / `-static-active-background` (= `light-dark(#F0F0F4/#E0E0E6/#CFCFD8, …)`) and `--button-background-color-ghost*`. Must override ALL of them to transparent/gold — overriding only `--newtab-button-static-background` misses the hover/active grays.
- **The missing `...` icon** = MY OWN BUG: the `...` is a plain `<button class="context-menu-button">` whose icon is a `background-image: url("chrome://global/skin/icons/more.svg")`. My rule used the `background:transparent` **shorthand**, which resets background-image to none → icon erased. FIX: use `background-color:transparent` only, KEEP `background-image: url(more.svg)`, `-moz-context-properties:fill; fill:#FFE066`.
- The `+` follow + pencil are `<moz-button>`; gold BOX = a border on the host (works from userContent); the inner fill = the accent var above.
- **The navy `@-moz-document url-prefix("about:")` block at the top of userContent.css bleeds `#0B1524` onto about:newtab buttons** — the newtab block (later + !important + specific) overrides it, but watch it.

## 🈺 FONT ON EVERY WEBSITE (applied 8/19, pending his eyes)
- userContent.css `@-moz-document url-prefix("http")`: forces `font-family:Valhagreat` (excluding `i/svg/[class*=icon]/.fa/material-icons/glyph/symbol` so icon fonts don't tofu) + `color:#FFE066` + the black-outline text-shadow on text elements. Backgrounds untouched.
- **Canva is deliberately excluded** via `@-moz-document domain("canva.com"){ *{ font-family/color/text-shadow: revert/none } }` so his active design tool keeps working (forcing his font/color historically broke Canva's rendering [[bentaco-retrorok-splash-from-google-pro]]).
- Changes show on **page reload / Firefox restart** — needs HIS EYES to confirm.

## 🖼️ THE TOP BANNER IMAGE (in progress, his active task)
- Current banner = `retrorok_ships_header.png` (**3000 × 200**, ~15:1 strip) via userChrome `#navigator-toolbox{ background-image; background-position:right top; no-repeat }` (natural size).
- He wants to REPLACE the ships with his neon Viking splash **`C:\Users\Benta\Pictures\Bentacos RETROROK Splash 2.png`** — RULE: only swap **if it fits** (his words); NEVER crop/cut his picture; only make it WIDER. He keeps re-cropping it himself and asks me to MEASURE each version and say yes/no on fit. Measure with PowerShell `System.Drawing` (Pillow install is blocked by his gate — don't fight it; use built-in .NET or Canva).
- His crop was 1376×387 (right height ≈200-ish region, too NARROW). I made a widened copy `Bentacos RETROROK Splash 2 WIDE.png` (3000×387) by extending edges; he's also making his own in Canva ("Photo Edit Troubleshoot.png" was 688×194 = too narrow). **NOT wired into the theme yet** — waiting for a version he blesses.

## ✅ CONFIRMED by his eyes earlier: address-bar gold outline; window min/max/close icons; the `+`/`...`/pencil PURPLE→GOLD ("that's grand"). ⏳ PENDING his eyes: the #D4B23E bg, black outline, the `...` icon restore + gray-kill, font-on-every-site.
## ❌ NEVER: force fonts/colors in a way that breaks a site's own rendering; touch the connector while his FF is open; tell him his file "isn't saved" (enraged him 8/19).
