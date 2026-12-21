---
name: ragnarok-carousel-description-outline
description: "The carousel/home system DESCRIPTION (the mid-left bilingual blurb per system) is <text name='description'> in 11/horizontal_details.xml — NOT theme.xml's shortdescription. Its glowColor was ${ctextglow}=transparent, so no outline."
metadata: 
  node_type: memory
  type: project
  originSessionId: 8e429598-b6f8-4270-962a-758383b9f079
  modified: 2026-07-30T09:57:17.160Z
---

# 🎠 CAROUSEL DESCRIPTION OUTLINE — where it actually lives (7/30 hunt)

The bilingual blurb shown mid-LEFT on the carousel/home per highlighted system (e.g. Favorites "…gathered into one collection", Last Played) is **`<text name="description" extra="true">`** in **`11/horizontal_details.xml`** (pos `.035 0.42`, `<visible>${homeinfo}</visible>`). It is pulled in via `config.xml` → the "home description" include chain (`./${ratset}/horizontal_details.xml`). The per-system text strings come from `lang/en.xml` (`<lastplayed>`, `<favorites>`, …).

**IT IS NOT** `theme.xml`'s `shortdescription` (that one is `forceUppercase`, bottom, and gated `ifHelpPrompts="false"` — inactive while the help bar shows). Editing shortdescription glow did NOTHING on screen — wasted a pass. Also not the gamelist `md_description`.

**Why it had no outline:** its `<glowColor>` was **`${ctextglow}` which resolves to TRANSPARENT** (00000000). Fix = solid **`000000FF`** + **glowSize 3**. (The `systemInfo` game-count line right below already uses 000000FF/2 — that's why the count was outlined but the description wasn't.)

**Deploy (7/30):** `scratchpad/push-desc-outline.sh` — copies live `11/horizontal_details.xml` → `/storage/ragnarok-horizontal_details.xml`, scopes the edit to the `name="description"` block, bind-mounts over the squashfs original, autostart `theme-hdetails-mount.sh`, `systemctl restart essway`. Verified on real screen (grim). ⚠️ Still needs baking into theme SOURCE for a clean rebuild ([[ragnarok-es-clean-build-debt]] / bake task).

Lesson repeat: `${ctextglow}` = transparent glow is a recurring "outline set but invisible" trap. When an outline won't show, check whether glowColor is a transparent var before touching glowSize. Links: [[ragnarok-version-footer]] [[ragnarok-carousel-code-and-render-verify]].
