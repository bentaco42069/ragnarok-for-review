---
name: no-hollow-builds
enabled: true
event: stop
action: block
conditions:
  - field: reason
    operator: regex_match
    pattern: .*
---

>> no-hollow-builds -- never say done until you RAN it and SAW it work; name what is IN vs OUT.
