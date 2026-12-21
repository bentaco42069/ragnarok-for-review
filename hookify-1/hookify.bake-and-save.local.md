---
name: bake-and-save
enabled: true
event: stop
action: block
conditions:
  - field: reason
    operator: regex_match
    pattern: .*
---

>> bake-and-save -- the instant it works, make it permanent: source + memory + daily log.
