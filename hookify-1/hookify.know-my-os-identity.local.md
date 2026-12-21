---
name: know-my-os-identity
enabled: true
event: stop
action: block
conditions:
  - field: reason
    operator: regex_match
    pattern: .*
---

>> know-my-os-identity -- Ragnarok = the handheld OS, RETROROK = the PC build; know it, never guess or ask.
