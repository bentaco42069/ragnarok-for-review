---
name: actually-look-at-the-data
enabled: true
event: stop
action: block
conditions:
  - field: reason
    operator: regex_match
    pattern: .*
---

>> actually-look-at-the-data -- quote the ACTUAL value vs expected; never rubber-stamp looks-good.
