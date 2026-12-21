# MEMORY CLEANUP - PART 1

You get: your memory backed up, scrambled letters fixed, and the main index right.
1. Back up all your memory to E: and check every file. If the check fails, stop.
2. Fix the scrambled letters in 11 notes. Your words, numbers and Norse stay yours.
3. Fix the wrong note counts in MEMORY.md.
Nothing gets deleted. Your OS, games, hooks and skills aren't touched.

STATUS: ACTIVE
ALLOWED:
- C:\Users\Benta\.claude\ragnarok-bible\MEMORY.md
- C:\Users\Benta\.claude\plans\fix-garbled.py
OFF-LIMITS:
- C:\Users\Benta\.claude\hooks\
- C:\Users\Benta\.claude\skills\
- C:\Users\Benta\.claude\settings.json
- C:\RetroBat\
- E:\roms\
- F:\roms\
COMMANDS:
- Copy-Item -Path "C:\Users\Benta\.claude\ragnarok-bible" -Destination "E:\Files\Claude-Memory-Archive\ragnarok-bible-backup-2026-12-16" -Recurse -Force
- Copy-Item -Path "C:\Users\Benta\.claude\projects\C--Users-Benta--claude\memory" -Destination "E:\Files\Claude-Memory-Archive\memory-backup-2026-12-16" -Recurse -Force
- Compare-Object -ReferenceObject (Get-ChildItem -LiteralPath "C:\Users\Benta\.claude\ragnarok-bible" -Recurse -File | Get-FileHash -Algorithm SHA256 | ForEach-Object { $_.Path.Replace("C:\Users\Benta\.claude\ragnarok-bible","") + " " + $_.Hash } | Sort-Object) -DifferenceObject (Get-ChildItem -LiteralPath "E:\Files\Claude-Memory-Archive\ragnarok-bible-backup-2026-12-16" -Recurse -File | Get-FileHash -Algorithm SHA256 | ForEach-Object { $_.Path.Replace("E:\Files\Claude-Memory-Archive\ragnarok-bible-backup-2026-12-16","") + " " + $_.Hash } | Sort-Object)
- Compare-Object -ReferenceObject (Get-ChildItem -LiteralPath "C:\Users\Benta\.claude\projects\C--Users-Benta--claude\memory" -Recurse -File | Get-FileHash -Algorithm SHA256 | ForEach-Object { $_.Path.Replace("C:\Users\Benta\.claude\projects\C--Users-Benta--claude\memory","") + " " + $_.Hash } | Sort-Object) -DifferenceObject (Get-ChildItem -LiteralPath "E:\Files\Claude-Memory-Archive\memory-backup-2026-12-16" -Recurse -File | Get-FileHash -Algorithm SHA256 | ForEach-Object { $_.Path.Replace("E:\Files\Claude-Memory-Archive\memory-backup-2026-12-16","") + " " + $_.Hash } | Sort-Object)
- & "C:\Program Files\Python312\python3.exe" -I "C:\Users\Benta\.claude\plans\fix-garbled.py" check
- & "C:\Program Files\Python312\python3.exe" -I "C:\Users\Benta\.claude\plans\fix-garbled.py" write
