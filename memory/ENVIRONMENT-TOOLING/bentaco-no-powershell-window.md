---
name: bentaco-no-powershell-window
description: "Cole HATES the PowerShell console window popping up on his screen constantly — reads as 'that black window opening, not doing anything.' Avoid the PowerShell tool. Use the Bash tool: Git Bash (/e/, /f/, /c/) for the GAME CARD and Windows files, `wsl -e bash` for Linux/Skyscraper."
metadata: 
  node_type: memory
  type: feedback
  originSessionId: 63f2f105-8866-4765-a92f-e8b0b77ceb67
  modified: 2026-08-04T17:41:04.185Z
---

# 🚫⬛ NEVER pop the PowerShell window at him

Cole (8/4, ~30h no sleep, furious): *"stop opening up that black fucking window constantly that's not doing
anything... I am tired of the power shell opening not doing anything."* The **PowerShell tool visibly opens a
console window on his screen every call** — disruptive, and diagnostic-only PS calls read to him as "doing nothing."

**Why:** it's his machine, he's watching it, the flashing enrages him — especially when the call is a check/hash
and not visible progress.

**How to apply:**
- **Default to the Bash tool, not PowerShell.** The Bash tool is **Git Bash** (native Windows) — it reaches the
  GAME CARD and all Windows drives as `/e/`, `/f/`, `/c/` (unlike WSL, whose `/mnt/e` is a phantom mount). So
  **card work (E:) can go through Git Bash `/e/` — no PowerShell needed.** Writes work; deletes may be
  harness-blocked (same as before).
- Use `wsl -e bash -lc '…'` for Linux tooling (Skyscraper, the scrape, build_all.sh).
- If PowerShell is truly unavoidable, **batch everything into ONE call**, never a rapid series of windows.
- Prefer actions that produce visible progress over diagnostic pokes when he's watching/frustrated.
Related: [[wsl-no-approval-prompts]] [[ragnarok-settings-deploy-via-gamecard]] [[bentaco-do-not-say]]
