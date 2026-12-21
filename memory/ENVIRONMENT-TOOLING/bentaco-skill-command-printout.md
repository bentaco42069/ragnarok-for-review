---
name: bentaco-skill-command-printout
description: "Cole's printed Skill & Command Reference sheet -- WHERE the files are, the exact FORMAT, and the WORKING print method. Read when he says print/redo my skill reference / command sheet / printout."
metadata:
  type: reference
---

# COLE'S SKILL & COMMAND REFERENCE PRINTOUT -- files + how to print it

## FILES (all in E:\Files)
- `Ragnarok Skill Reference.html`             = the source in his format (edit this to update).
- `Ragnarok Skill Reference 2026-08-27.pdf`   = latest PDF (black bars, 2 pages) -- Cole approved this format ("looks great").
- `Ragnarok Skill Reference.pdf`              = his ORIGINAL 8/12 sheet = the format to match.
- `skillref.html`                             = NO-SPACE copy used for PRINTING (spaces in the path break kiosk print).

## FORMAT (match his old sheet)
- Title "Claude Code - Skill & Command Reference" + subtitle + How-to-use box.
- BLACK section header bars, white text: YOUR CUSTOM SKILLS / BUILT-IN CORE COMMANDS / DEV & BUILD PLUGINS / CONTENT & CREATION / DOWNLOADED DOMAIN PACKS.
- Two columns: /command (bold monospace) -> description, dotted row separators.
- DUPLEX front+back on ONE sheet. Content = his LIVE custom skills (19 as of 8/27) + all commands/plugins/content/packs.

## WORKING PRINT METHOD (the one that ACTUALLY fired 8/27 -- use THIS, do not re-experiment)
1. Printer = Brother MFC-J1010DW (default). Duplex: `Set-PrintConfiguration -PrinterName "Brother MFC-J1010DW Printer" -DuplexingMode TwoSidedLongEdge`.
2. HTML MUST contain `*{print-color-adjust:exact !important}` (makes Chromium print the BLACK BARS) + `window.print()` on load.
3. Copy HTML to a NO-SPACE path (E:\Files\skillref.html) -- spaces in file:// URL break the load = the bug that made kiosk silently do nothing.
4. Print via Chromium kiosk: `msedge --kiosk-printing --new-window --user-data-dir=%TEMP%\ekp  file:///E:/Files/skillref.html` (auto-prints to default). Kill the msedge for that user-data-dir after ~10s.
5. Verify it fired: `Get-PrintJob -PrinterName "Brother MFC-J1010DW Printer"` shows a job.
- ⛔ The IE/WebBrowser.Print() control prints but will NOT print black backgrounds even with Print_Background=yes -- do NOT use it for this sheet.
- To UPDATE: re-enumerate skills from C:\Users\Benta\.claude\skills\*\SKILL.md + current plugin commands, rebuild HTML rows, reprint. Full builder script is in the 8/27 transcript.
- ⛔⛔ THE BUG THAT COST 5 FAILED PRINTS (8/27): the rebuilt HTML had NO `window.print()` call, so `--kiosk-printing` had nothing to trigger -> Get-PrintJob showed nothing (printed=False) every time. THE PAGE ITSELF MUST CONTAIN `<script>window.addEventListener('load',function(){setTimeout(function(){window.print();},700);});</script>` before </body>. Kiosk only SUPPRESSES the dialog; the page must still CALL print. When you rebuild the HTML, NEVER drop that script. VERIFY with Get-PrintJob showing "[Printing]" BEFORE telling Cole it printed.
- ✅ 8/27 FINAL WORKING PRINT: full black-header sheet, ALL sections merged (19 custom skills + core + making hooks/connectors/skills/plugins + dev&build + content&creation + learn/memory + installed connectors + domain packs), DUPLEX TwoSidedLongEdge, job CONFIRMED in queue. Content enumerated live via ListSkills. Skills that are claude.ai skills (real, confirmed): mcp-builder, skill-creator, theme-factory, brand-guidelines, canvas-design, algorithmic-art, slack-gif-creator, web-artifacts-builder, doc-coauthoring, internal-comms, docx/xlsx/pptx/pdf, learn, morning, import-memory.
