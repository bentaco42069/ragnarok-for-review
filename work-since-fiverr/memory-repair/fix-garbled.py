#!/usr/bin/env python3
"""Repair UTF-8 text that was re-saved as Windows-1252. Fixes ONLY the garbled sequences.
check = change nothing, show before/after.  write = save, only if the backup copy is identical.
Every plain character (letters, numbers, spaces, line ends) must stay the same or the file is skipped."""
import os, re, sys
BIBLE  = r"C:\Users\Benta\.claude\ragnarok-bible"
BACKUP = r"E:\Files\Claude-Memory-Archive\ragnarok-bible-backup-2026-12-16"
FILES = r"""
RAGNAROK-OS\DEVICES\custom-os-build-plan.md
RAGNAROK-OS\DEVICES\RG43V\rg43v-overclock.md
RAGNAROK-OS\DEVICES\RG43V\rg43v-ddr-speed.md
RAGNAROK-OS\DEVICES\RG43V\_INDEX.md
RAGNAROK-OS\BUILD-AUDIT\_INDEX.md
RAGNAROK-OS\BUILD-AUDIT\ragnarok-performance-modes.md
RAGNAROK-OS\BUILD-AUDIT\ragnarok-HIS-master-checklist.md
RAGNAROK-OS\BUILD-AUDIT\ragnarok-first-image-and-open-items.md
RAGNAROK-OS\BOOT\_INDEX.md
RAGNAROK-OS\BOOT\ragnarok-punchlist-boottest.md
RAGNAROK-OS\HARDWARE-POWER\ragnarok-max-clocks-2592-4266.md
""".split()
B = {}
for i in range(128, 256):
    try: B[bytes([i]).decode("cp1252")] = i
    except UnicodeDecodeError: pass
    B.setdefault(chr(i), i)
def cls(lo, hi): return "[" + "".join(re.escape(c) for c, b in B.items() if lo <= b <= hi) + "]"
T = cls(0x80, 0xBF)
SEQ = re.compile("%s%s{3}|%s%s{2}|%s%s" % (cls(0xF0,0xF4), T, cls(0xE0,0xEF), T, cls(0xC2,0xDF), T))
LEFT = re.compile("\u00c3|\u00c2|\u00e2\u20ac|\u00e2\u2020|\u00f0\u0178|\u00c7[\u00aa\u00ab]|\ufffd|[\u0080-\u009f]")
def one(m):
    try: return bytes(B[c] for c in m.group()).decode("utf-8")
    except UnicodeDecodeError: return m.group()
def plain(s): return "".join(c for c in s if ord(c) < 128)
def main():
    sys.stdout.reconfigure(encoding="utf-8", errors="backslashreplace")
    write = sys.argv[1:] == ["write"]; bad = 0
    if sys.argv[1:] not in (["check"], ["write"]): sys.exit("use: check  or  write")
    for rel in FILES:
        p = os.path.join(BIBLE, rel)
        if not os.path.isfile(p): print("MISSING", rel); bad += 1; continue
        raw = open(p, "rb").read()
        try: old = raw.decode("utf-8")
        except UnicodeDecodeError: print("SKIPPED not UTF-8", rel); bad += 1; continue
        new, n = SEQ.subn(one, old)
        if plain(old) != plain(new): print("SKIPPED plain text would change", rel); bad += 1; continue
        a, b = old.split("\n"), new.split("\n")
        ch = [i for i in range(len(a)) if a[i] != b[i]]; left = [i + 1 for i, s in enumerate(b) if LEFT.search(s)]
        print("\n%s: %d repairs on %d lines, still odd on lines: %s" % (rel, n, len(ch), left or "none"))
        if not write:
            for i in ch[:3]:
                k = next(j for j, (x, y) in enumerate(zip(a[i], b[i])) if x != y); s = max(0, k - 25)
                print("  line %d\n    before: %s\n    after:  %s" % (i + 1, a[i][s:s+80].strip(), b[i][s:s+70].strip()))
        elif new != old:
            q = os.path.join(BACKUP, rel)
            if not os.path.isfile(q) or open(q, "rb").read() != raw: print("  NOT SAVED: no identical backup"); bad += 1; continue
            open(p, "wb").write(new.encode("utf-8")); print("  saved")
    print("\nproblems:", bad); sys.exit(1 if bad else 0)
if __name__ == "__main__": main()
