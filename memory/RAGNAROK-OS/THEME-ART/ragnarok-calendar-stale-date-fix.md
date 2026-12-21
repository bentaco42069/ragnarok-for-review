---
name: ragnarok-calendar-stale-date-fix
description: "8/6 double-check FOUND A REAL BUG (contra ragnarok-statusbar-calendar-SOLVED 'never broken'): date_var.xml is written ONCE at ES-start and never refreshes, so the calendar shows the BOOT DAY and goes stale. Device clock is CORRECT. Fix = live <datetime> element like the clock, not a static written var."
metadata: 
  node_type: memory
  type: project
  originSessionId: d27cf547-25b0-4c0f-a0a2-65a62ec42bcb
  modified: 2026-08-06T08:26:43.758Z
---

# 📅 CALENDAR SHOWS STALE (BOOT-DAY) DATE — double-checked on the live device 2026-08-06
Contra [[ragnarok-statusbar-calendar-SOLVED]] ("never broken"): re-checked on hardware and it IS wrong over time.
- Device `date` = **correct** (`Thu Aug 6 ... EDT 2026`). Clock/NTP is fine — NOT the issue.
- But `date_var.xml` (theme dir + `/storage/.config/ragnarok-theme-override/date_var.xml`) = **`04 Aug 2026`** = the BOOT DAY (uptime 1d21h, booted the 4th).
- No writer found in `/usr/bin/emulationstation.sh` (grep empty). The date is written ONCE at ES-start/boot and **never refreshed** -> frozen on boot day, drifts stale as days pass. The CLOCK renders live; the DATE is a static file.

## FIX
Make the date **LIVE like the clock**: use ES's `<datetime>` component with a date format (a `<datetime>` test was DELETED before — that was the right mechanism, wrongly removed). It renders the current date every frame like the clock -> self-updates, no writer/timer/ES-reload.
Alt (clunkier): a systemd timer (`OnCalendar=daily` + `OnBootSec`) rewrites date_var.xml — but ES caches the theme at start, so it needs an ES reload to show, which is why the live `<datetime>` is the real fix.
