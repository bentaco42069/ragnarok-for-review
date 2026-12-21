---
name: ragnarok-everything-universal
description: "⛔ STANDING RULE (Cole 8/6, emphatic): EVERYTHING is UNIVERSAL — every setting, every feature, every fix must be set up for ALL his handhelds (RG43V, RG43H, RG52 Mini + v1 variants), NEVER just one model. Default to universal; he shouldn't have to tell me. Shared config → darkos.dtsi / shared patchers; hardware-specific (battery capacity, Type-C chip) → configured correctly PER-DEVICE for EACH device, not only the RG43V."
metadata:
  node_type: memory
  type: feedback
  originSessionId: d27cf547-25b0-4c0f-a0a2-65a62ec42bcb
  modified: 2026-08-07T05:59:21.241Z
---

# ⛔ EVERYTHING UNIVERSAL — the default for this OS (Cole 8/6)

**His words:** "My battery stuff has to be set up for ALL of the handhelds not just one model — I don't know why I have to tell you this. Everything we're doing should be Universal. Every last setting, every last everything should be universal for all of [the handhelds]."

**⛔ "EVERYTHING" MEANS EVERYTHING — and it's the DEFAULT, not something he should have to say.** When Cole says *everything / all / every / complete / the whole thing / universal*, interpret it LITERALLY and COMPREHENSIVELY — never partial, never "the main ones," never one model, never "most of it." Cole 8/6: *"Everything means everything. That should be a default when I say those."* This is the ROOT of today's repeated failures (partial audits, one-model battery, half-done lists). If he says everything, do EVERYTHING; if scope is unclear, assume the WIDEST. Applies to features, settings, saving, auditing — all of it.

**The rule (its #1 application — hardware):** This is a MULTI-DEVICE OS (one RK3562 image, dtbselect per card — RG43V, RG43H, RG52 Mini + v1). EVERY fix defaults to covering ALL of them. Never silo a setting to one model. If I catch myself putting something in `rk3562-rg43v.dts` (or any single leaf), STOP and ask: does this belong to ALL devices?

**HOW to apply (the mechanics):**
- **Shared / identical across devices** (clocks/OC, ES patchers, theme, UI, boot services, governors) → put in the SHARED place: `rk3562-darkos.dtsi` (included by rg43h + rg52mini, and rg43v via rg43h) or a shared patcher/package. This is how the OC was universalized [[ragnarok-dtb-pass-consolidated-0806]] and the ES patchers ship RK356X-wide [[ragnarok-es-pinned-patchers-land]].
- **Hardware-specific but present on all** (battery capacity, charge tuning) → set the CORRECT value for EACH device, in each device's file — not just the RG43V. Battery lives in `rk3562-rg43h.dts` (covers RG43V+RG43H, same board) + `rk3562-rg52mini.dts` (Mini). Fast-charge current can be universal if safe for the smallest pack.
- **Chip only some devices have** (HUSB311 Type-C) → per-device where it physically exists (RG43V ✓ via rg43v.dts, Mini ✓ via rg52mini.dts, RG43H ✗ no chip). "Universal for every device that CAN do it" [[ragnarok-rg43v-husb311-done]] [[ragnarok-philosophy-freedom-not-lockdown]].
- ⛔ CLOCKS/settings NEVER cross CHIP families — RK3562 numbers never go to RK3326 (R40XX/R36 = separate family, own DTS) [[ragnarok-multidevice-plan]].

**8/6 battery fix redone universal:** capacity 2906→4000 + fast-charge 2500mA/3000mA moved from the rg43v leaf UP to `rk3562-rg43h.dts` (RG43V+RG43H, same board per Cole) + Mini's charge current bumped in `rk3562-rg52mini.dts` (keeps its own 4654mAh). See [[ragnarok-google-answers-analysis-0806]].
