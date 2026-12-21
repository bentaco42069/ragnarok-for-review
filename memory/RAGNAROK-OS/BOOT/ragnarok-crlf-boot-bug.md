---
name: ragnarok-crlf-boot-bug
description: "The CRLF bug in my Dtbselect.ps1 that black-screened his RG43V, and the rule it implies for any Windows script touching boot files"
metadata: 
  node_type: memory
  type: project
  originSessionId: 72c5f8ee-fc81-4bfd-a895-ff305aa0983b
---

**2026-07-16: I bricked his boot.** I replaced the Chinese `DtbselectWin64.exe` with a PowerShell selector I wrote and never tested. It used `Set-Content`, which writes **CRLF**. U-Boot then read the device-tree path as `rk3562-rg43v-v1.dtb\r` — trailing carriage return, file not found, no DTB, **black screen**. He flashed, ran the selector exactly as told, and the unit stopped booting. Symptom looked like a dead/wrong image; the selector had actually picked the right DTB.

Diagnosed by reading the raw bytes of `E:\extlinux\extlinux.conf`: `0D 0A` ×4, zero bare LF. Fixed his card in place with `[System.IO.File]::WriteAllText($conf, $fixed, (New-Object System.Text.UTF8Encoding $false))`.

**RULES:**
- **Any Windows/PowerShell script that writes a file Linux or U-Boot parses MUST write LF and no BOM.** Never `Set-Content` / `Out-File` (CRLF + UTF-16 BOM by default). Use `[System.IO.File]::WriteAllText` with `UTF8Encoding $false`.
- The on-device python selector was always correct — `atomic_write_text` has `newline="\n"`. Only my Windows script was broken.
- **Check line endings by reading raw bytes**, not by eyeballing the text — CRLF is invisible in `Get-Content` output.
- I made it undiagnosable for him: I had also removed `console=tty0` and set `loglevel=0` (#15 boot-spam fix), so a failed boot shows NOTHING. **If he ever reports a black screen, suspect that combination first** and consider restoring `console=tty0` temporarily to see the failure.

**Also fixed then:** `projects/ROCKNIX/config.xml:126` default FDT was `rk3562-rg52mini-v1.dtb` (wrong device!) → changed to **`rk3562-rg43v-v1.dtb`** so a fresh flash boots his RG43V with NO selector run at all. The selector now only matters for other people's units.

**Lesson that keeps repeating:** I replaced a working thing (the exe) with an untested thing and shipped it. Compile-checking/`bash -n` is not the same as running it. See [[ragnarok-asian-text-hunt]] and [[ragnarok-os-fixes-applied]].
