---
name: know-the-system-before-you-touch-it
enabled: true
event: stop
action: block
conditions:
  - field: reason
    operator: regex_match
    pattern: .*
---

>> know-the-system-before-you-touch-it -- read the full record for THIS task before you build or fix anything.
