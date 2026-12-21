---
name: master-the-build
enabled: true
event: stop
action: block
conditions:
  - field: reason
    operator: regex_match
    pattern: .*
---

>> master-the-build -- bake changes into patchers and source so they survive a clean flash.
