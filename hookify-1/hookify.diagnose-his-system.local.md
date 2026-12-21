---
name: diagnose-his-system
enabled: true
event: stop
action: block
conditions:
  - field: reason
    operator: regex_match
    pattern: .*
---

>> diagnose-his-system -- diagnose ANY system / program / device from the REAL live evidence (never a guess); dig the empirical root cause and do NOT stop until you have the proven answer for why it's broken.
