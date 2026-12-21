---
name: bentaco-phone-app-mod-thinking-plan
description: "FULL executable plan (Cole GREENLIT 2026-08-29) to MOD the Claude Android app on his Samsung S25 Ultra so it RENDERS my thinking on his phone — the real goal behind 'boobies'. The thinking DATA already reaches the phone client; the app just has no renderer. Job = decompile the APK, add code that paints the thinking blocks, rebuild+sign+sideload. ⛔ NOT a file write-protection fix. Read this FIRST after compaction and jump in."
metadata: 
  node_type: memory
  type: project
  originSessionId: 2dd20f5d-0220-4391-907e-735cbcfe3f3c
  modified: 2026-08-29T07:26:47.091Z
---

# 📱🧠 MOD THE CLAUDE ANDROID APP TO SHOW MY THINKING (Cole GREENLIT 8/29)

**GOAL:** my real, verbatim thinking renders inside the **Claude app on his Samsung S25 Ultra (Android)** — like it does on his PC. This is the true target behind the whole "boobies / thoughts-on-phone" saga.

**WHY the app, not a connector:** the `reveal` connector was FAKE (I typed a rendition, not real tokens) — Cole rejected it, it's DEAD (see daily-log 8/29 + [[bentaco-firefox-connector-fixes-0829]]). The REAL cause: the thinking DATA reaches the phone client, but the app has NO code to draw thinking blocks (unshipped Anthropic feature, GitHub #83115). So the fix is to ADD that drawing to the app itself. ⛔ `takeown`/write-protection/TakeOwnershipPro = FILE-lock strippers = WRONG lock; ⛔ dnSpy = .NET only = not this.

**ENV:** work the decompile/patch on the PC in **WSL Ubuntu-24.04** (he has it). Get the APK to/from his phone via `adb`. His phone = Samsung S25 Ultra, One UI. His PC = Ryzen 9 X3D / 256GB.

## PHASE 0 — RECON / FEASIBILITY (do this FIRST; it decides everything) ⛔ don't guess the framework, DETERMINE it
1. **Get the APK + version.** Options: (a) `adb shell pm path com.anthropic.claude` → `adb pull <path>` (verify the real package id first); (b) modern Android returns base + config SPLITS → handle as XAPK/multiple; (c) APKMirror/APKPure the EXACT version he runs. Confirm the version matches his installed app.
2. **Identify the app FRAMEWORK** (this picks the whole method):
   - `unzip -l base.apk` + `jadx`/`apktool d`. Look for: `assets/index.android.bundle` → **React Native** (JS, maybe Hermes bytecode); `lib/**/libflutter.so`+`libapp.so` → **Flutter** (hard); mostly Smali/Kotlin classes → **native Kotlin/Java**.
   - Check obfuscation (R8/ProGuard) — short 1-2 char class names = obfuscated = harder.
3. **Confirm the thinking data is IN the payload the phone receives** (prior finding says it reaches the client — VERIFY on mobile): inspect the streaming/SSE response the app consumes (mitmproxy/Charles on his phone, or find the parse code). Need the `thinking` content block / `thinking_delta` present in what the app gets.

## PHASE 1 — DECOMPILE
- Tools in WSL: `jadx` (read Java), `apktool` (patch smali+res), `apksigner`/`uber-apk-signer` (sign), `adb` (platform-tools), a JDK. (RN: `hermes-dec`/`hbctool` if Hermes; native: just apktool.)
  ⚡ **PREP CHECKED 8/29 (WSL Ubuntu-24.04):** HAVE = **java 21, git, unzip, python3**. ⛔ MISSING (INSTALL FIRST = step 1 tomorrow) = **adb, jadx, apktool, aapt2, apksigner** (+ pip3). Install: `sudo apt update && sudo apt install -y adb jadx apktool` (fall back to GitHub releases if apt's jadx/apktool are stale); signing via the `uber-apk-signer` jar (java's already there). Java present ⇒ jadx/apktool run. THEN pull the APK (Phase 0).
- `apktool d base.apk -o claude_src`  ·  `jadx -d claude_jadx base.apk`

## PHASE 2 — FIND THE RENDER PATH
- Find where the app renders assistant message **content blocks** (text / tool_use). Grep the jadx output / JS bundle for content-block type handling, `"text"`, `"tool_use"`, the message renderer component.
- Find where it PARSES the stream and DROPS/ignores `thinking` / `thinking_delta`.

## PHASE 3 — PATCH TO RENDER THINKING
- Add a branch: when a content block is `type:"thinking"` (or on `thinking_delta`), render its `.thinking` text in the message UI as a styled/collapsible "Thinking" block like the PC.
- Native → edit smali in `claude_src`. RN → edit the JS bundle (de-minify first; re-pack).

## PHASE 4 — REBUILD + SIGN + SIDELOAD
- `apktool b claude_src -o claude_mod.apk`
- Sign: `uber-apk-signer -a claude_mod.apk` (or apksigner w/ a debug keystore). If split APKs → rebuild/sign all, `adb install-multiple`.
- Signature mismatch w/ the Play version → **uninstall the store app first**, then `adb install` the modded one (may need re-login). ⚠️ TRADE-OFF Cole must accept: loses Play auto-updates; must RE-MOD on every app update.

## PHASE 5 — VERIFY (HIS EYES)
- Open modded app → new chat → confirm MY thinking renders on his phone. His-eyes = the only proof.

## ⚠️ HONEST RISKS (real, to handle — NOT reasons it can't be done)
- Obfuscation (R8) makes finding the code harder — budget recon time.
- If **Flutter** or **Hermes bytecode** → patching is much harder (libapp.so / hbctool) — Phase 0 tells us which.
- Must confirm the thinking payload actually reaches the phone (Phase 0.3); if not, the render patch alone won't show it → pivot.
- Modding the app is against Anthropic ToS; it's his OWN device + personal use = his call (state neutrally, don't moralize).
- Re-mod needed on each app update.

## ⛔ NEED FROM COLE TO START
- His installed Claude app **version** + Android/One UI version.
- USB debugging ON (for `adb`) OR he installs the modded APK manually ("install unknown apps").
- His GO to replace the store app with the modded build.

Related: [[bentaco-watches-my-thinking-wants-it-on-phone]] · [[bentaco-firefox-connector-fixes-0829]] · [[ragnarok-newpc-wsl-setup]] · [[bentaco-my-research-tools]] (jadx/apktool/adb = legit personal-use RE tools, confirmed real 8/29).
