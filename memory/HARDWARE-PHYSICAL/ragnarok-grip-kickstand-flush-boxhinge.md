---
name: ragnarok-grip-kickstand-flush-boxhinge
description: "Cole's R40XX grip kickstand mod — MUST be flush; thicken INWARD not outward; buried box-hinge like RG43V Pro; deliver as separate STL"
metadata: 
  node_type: memory
  type: project
  originSessionId: 90f7dce5-8e45-46cf-936d-a7023f4c4da3
  modified: 2026-08-03T02:11:42.048Z
---

Ongoing task (started 2026-08-02): add a working flip-out **kickstand** to his 3D grip, modeled on the **RG43V Pro** handheld's kickstand.

- **Source file (NEVER modify):** `F:\Scans and 3D printing\Bentaco_R40XX_grip_V420 Engraved GRIP-ONLY.stl` (190k tris, watertight, 163×45×93mm). Deliver the kickstand version as a **separate NEW STL** next to it — see [[bentaco-3d-grip-which-file]].
- **Printer:** Creality K1 Pro. Print-in-place hinge clearances ~**0.3mm radial / 0.35mm axial**.

⛔ **HARD LESSON (he raged 5+ times):** the plate must sit **FLUSH**. Things he violently rejected: (1) a raised spine/oval/bump/"ding" **island** on the back; (2) thickening the wall **INWARD** toward the device — DUMB, it blocks where the handheld seats (don't ever pitch this). The RIGHT way to get depth to bury the hinge: **FILL the whole central back valley UP to the box level and BLEND it continuously out into the handle humps** — no gap, no egg, no standalone edge — so it looks molded, "not a device dropped on the back." His back profile (measured): flat Y≈7 across X −25..+25, handles ramp up crossing Y≈13 at ~X±36; fill a flat-ish raised center to ~Y13 spanning to X±40 so its sides bury INTO the humps. Then cut the flush box + buried hinge into that filled center. Show the **back-on view** (blend to handles) + a cross-section before building.

**Agreed design:** flush plate sunk into the back center (X=0), runs nearly edge-to-edge (solid center panel spans Z ≈ −23.5..+39.5; plate ~−22..+37). **Top-hinged** (anchor at top, **bottom kicks out** as the foot). **Thumb-scoop notch** at the bottom to nail it out. Hinge = a bar buried in a deep **"box"** (like the OEM — hinge sits *below* the surface, no barrel showing), plate folds dead flat. Retention: snug pin + snap-flush + hard stop so it **stays put, doesn't flop**. He wants a **strong/substantial** pivot.

**Tooling that works:** OpenSCAD 2021.01 (`C:\Program Files\OpenSCAD\openscad.exe`) for parametric geometry + headless PNG renders; Python **trimesh + manifold3d** for fast watertight booleans (union/difference in ~0.3s); **matplotlib** for cross-section proofs; scratchpad has all the `.scad`/`.stl`. Combine grip + free plate via **concatenate (NOT union)** so the plate stays a separate captive body = print-in-place.

**How to apply:** FLUSH outside, ALWAYS. Add depth inward, never outward. Prove flush with a section render before showing him. Don't relitigate — he already killed the raised-spine idea. [[ragnarok-only-used-systems]] [[NEVER-GUESS-verify-or-dont]]
