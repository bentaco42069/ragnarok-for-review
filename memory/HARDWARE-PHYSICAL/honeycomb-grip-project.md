---
name: honeycomb-grip-project
description: "Bentaco's 3D-printable honeycomb grip for the R40XX Pro Max — design spec, workflow rules, and where the files live"
metadata: 
  node_type: memory
  type: project
  originSessionId: 72c5f8ee-fc81-4bfd-a895-ff305aa0983b
---

Bentaco is building a **3D-printable honeycomb controller grip for his R40XX Pro Max** (145×75×23mm), reverse-engineered from his physical "SUMMERROCKS R36S V4 GRIP" (honeycomb remix of drbaph's R36S grip, Thingiverse thing:6441539), scaled up ~12% (145/129.5). Project folder: `C:\Claude`. Full history in the transcript at [[frozen-session-recovery]].

**Mandatory workflow he demands:** fix ONE thing at a time → show a 3D preview EVERY time → get his explicit OK → then next. No batch rewrites. Build in NEW files so previous good STLs stay as backups.

**Design spec (accumulated, approved piece by piece):**
- Bottom port hole: 90×30mm window through the floor (he loves this size — keep it).
- Front lip: front wall carried straight up, flush, no overhang into the handheld pocket/tray.
- Smooth curved "sexy" bottom (not a flat slab); smooth back cradle slab, no hex there.
- Honeycomb ONLY on the handle bulbs, wrapping all around and up the back of the handles.
- Handles are hollow ~2mm shells with hex cookie-cutter cutouts (empty inside, NOT solid with tubes).
- Front/back hex staggered so you see INTO the hollow, not straight through.
- Side hexes must be real enclosed hexagons, not stretched slots. Both handles mirror-identical.
- Measured SummerRocks hex pitch ~5.3mm.
- NOT YET DONE: engraving "Bentaco's / R40XX PRO MAX / V420 GRIP" on the back slab (capital B, lowercase t); optional locking kickstand.

**Tooling:** OpenSCAD at `F:/Claude/tools/OpenSCAD-2026.07.04-x86-64/openscad.exe` with `--backend=manifold` (CGAL fails on the imported mesh). Minkowski shelling fails; per-slice offset shelling works (projection cut per Z slice, offset(delta=-wall), restack, subtract).
