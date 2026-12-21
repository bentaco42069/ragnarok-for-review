---
name: bentaco-firefox-theme-proper-build-plan
description: "THE MASTER-BUILDER plan for Cole's Firefox Viking theme, built the RIGHT way (into the theme, not coated) — researched 8/20. A real installable THEME ADD-ON (manifest.json) carries the COLORS (so they propagate + it's shareable, his END GOAL); userChrome/userContent carry ONLY the font + scoped web-text. Read before building the theme."
metadata:
  node_type: memory
  type: project
  originSessionId: a2022ba7-b8dd-4692-988f-14d5486d3a28
  modified: 2026-08-20T15:05:08.833Z
---

# 🏗️🦊 PROPER Firefox theme build plan (researched 8/20 — the master-builder way)

**WHY:** the whole theme kept breaking because I COATED colors/fonts on with blanket `*{!important}` ([[bentaco-dont-coat-build-into-theme]]). The RIGHT way = build colors INTO Firefox's own theme system so they flow, propagate on theme-change, and don't smear over Canva/UI. Cole wants it on EVERY website + installable/shareable.

## THE 3-LAYER ARCHITECTURE
1. **THEME ADD-ON (`manifest.json` `theme` key) = ALL THE COLORS + the header image.** This is a real, INSTALLABLE, SHAREABLE Firefox theme (his end goal). Colors set here flow through Firefox's system (no !important) and change-propagate. Signed via AMO for sharing (temp-load unsigned via about:debugging for testing).
2. **userChrome.css = the FONT on the browser frame** (Valhagreat) + any structure the manifest can't reach. Keep window min/max/close on Segoe icon font.
3. **userContent.css = newtab TEXT color (ntp_text bug workaround) + font/gold on WEBSITES — SCOPED, never blanket `*`** (exclude Canva/design tools/functional elements) so it never smears over site content again.

## THEME MANIFEST `colors` KEYS (verified from MDN) — set his palette HERE, not by coating:
- `frame` / `frame_inactive` = the top/header background (behind the header image)
- `theme` `images.theme_frame` or `images.additional_backgrounds` = HIS HEADER IMAGE (ships now / his splash later). Anchored upper-right, ~200px high = matches ships 3000x200. `properties.additional_backgrounds_alignment/tiling/size` control fit.
- `toolbar` = navbar + bookmarks bar + selected tab bg
- `toolbar_text` (alias `bookmark_text`) = toolbar/bookmark text  → his gold #FFE066
- `toolbar_field` / `toolbar_field_text` = address bar bg / text
- `toolbar_field_focus` / `toolbar_field_text_focus` = FOCUSED address bar bg/text
- **`toolbar_field_border_focus` = THE ADDRESS-BAR FOCUS OUTLINE** (the cyan/blue he hated) → set gold HERE, properly, no coating
- `toolbar_field_border` = address bar border (unfocused)
- `tab_selected` / `tab_text` / `tab_background_text` / `tab_line`
- `popup` / `popup_text` / `popup_border` / `popup_highlight` = dropdowns (urlbar results, panels)
- `ntp_background` = NEWTAB background → his gold #D4B23E
- `ntp_text` = newtab text ⚠️ KNOWN BUG (bugzilla 1713778: stays black, var not mirrored) → may need userContent for newtab text
- `ntp_card_background` = newtab card bg
- `icons` / `icons_attention` = toolbar icon color → gold
- `button_background_hover` / `button_background_active`
- `color_scheme` / `content_color_scheme` = light/dark/system
- Color format: hex/named/rgb/rgba string, OR rgb array.

## `--lwt-*` VARIABLES (the manifest colors map to these; userChrome can also set them directly):
`--lwt-accent-color` (frame), `--lwt-text-color`, `--lwt-toolbar-field-background-color`, `--lwt-toolbar-field-color`, `--lwt-toolbar-field-border-color`, `--lwt-toolbar-field-focus`, `--lwt-toolbarbutton-icon-fill`, `--lwt-sidebar-*`. Toolbar/tab: `--toolbar-bgcolor`, `--toolbar-color`, `--tab-line-color`, `--tabs-border-color`.

## LIMITS a theme add-on CANNOT do (so these go in userChrome/userContent, SCOPED):
- Custom FONTS (Valhagreat) — not a theme property.
- Styling web-page CONTENT (outside websites) — theme only touches browser UI + newtab colors.
- The newtab search box / context-menu buttons fine detail — userContent, scoped.

## STILL TO RESEARCH (Cole: research EVERY section, don't stop): newtab search-box/menu-button proper selectors; the ntp_text-bug workaround; signing/self-distribution of the theme add-on; scoped web-content font method that doesn't hit Canva. [[bentaco-firefox-theme-state-0819]] [[bentaco-dont-coat-build-into-theme]]
