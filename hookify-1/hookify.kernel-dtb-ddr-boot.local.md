---
name: kernel-dtb-ddr-boot
enabled: true
event: stop
action: block
conditions:
  - field: reason
    operator: regex_match
    pattern: .*
---

>> kernel-dtb-ddr-boot -- ground any boot, kernel, DTB, or DDR change in the real source and system.
