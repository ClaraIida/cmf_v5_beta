# Decision: manual design review and approval

**Record:** 17 · decision · Phase 2, Step 2.4 · 2026-12-07
**Decided by:** the researcher (Clara).

## Decisions on open items from Step 2.3 (record 16)

| Item | Choice | Researcher's words |
| --- | --- | --- |
| A.2 #6: how learners see values of the shared river-depth map | (b) `s01_prepare_map.py` prints a few values of the shared map, then stops until `RIVHGT_INCREMENT_M` is 3.0 (a Phase 3 change to the provided script) | "option b" |
| A.2 #5: figure numbers | Figures numbered in the manual's reading order; tutorial design 4.3 renumbered (old 1, 3, 2, 5, 4, 6 → new 1–6); reference files `tutorial03_fig01_…` to `tutorial03_fig06_…` in this order | "yes renumber figures" |

## Decisions on the Chat AI's Step 2.4 review

| Item | Choice | Reason |
| --- | --- | --- |
| A | The flood day is explained in Section 9, where it is first used; Section 6 only shows the date `a01` prints. The two areas are defined only in Section 10 | Explained long before use; one definition per area |
| B | Section 5's second Learning Check (`CRESTDIR`, `COUTDIR`) removed | Repeated Section 4's check on `PROJ` |
| C | Titles shortened: 8 "Follow the water surface at three points"; 9 "Map the water on the flood day"; 10 "Measure and map the flooding" | Guide rule: few, short headings (record 14) |

Researcher: "all yes, approved".

## Approval

`design/tutorial03_manual_design.md` status set to "approved for implementation, 2026-12-07, Clara".

## Design change carried into the tutorial design

`design/tutorial03_tutorial_design.md`: Section 4.3 figure table renumbered; Section 1.1 notes the `s01` change (Proposed); outcome checks 5 and 6 changed in record 18.
