# Decision: design review (blocking items)

**Record:** 08 · decision · Phase 1, Step 1.4 · 2026-12-07
**Decided by:** the researcher (Clara). Answers quoted word for word. Refers to Appendix A.2 of `design/tutorial03_tutorial_design.md` and report record 07.

## Decisions

| A.2 # | Decision | Choice | Researcher's words | Reason |
| --- | --- | --- | --- | --- |
| 1 | Named points | Vientiane (102.625°E, 17.875°N), Phnom Penh (104.875°E, 11.625°N), Can Tho (105.875°E, 10.125°N): the nearest routed cells to the provided coordinates | "yes i approve the three points" | Proposed by the AI as delegated (record 03); upstream, middle, and near the mouth on one main-stem path (record 07) |
| 2 | Flood day | The day of the highest Control water surface at Phnom Penh, picked by `a01` | "and the flood day" | As in the provided script |
| 3 | Analysis areas | Two boxes, as in Guide 01: 104–108°E, 8–13°N for the flooded-area sum (Figure 4); 102–108°E, 9–15°N for the high-resolution map (Figure 6). Each gets its own name in the manual design (guide, Section 5) | "Run settings and boxes" (to match Guide 01) | Researcher: match Guide 01, "as that was written by Dai and he probably knows best" |
| 4 | River network | `nextxy_noedge.nc`: 3,453 routed cells; the Mekong's 1,079 cells are identical in both files (record 07 and this step's check) | "Run settings and boxes" | Same as Guide 01 and Tutorial 02's `mek_default.sh` line 110, which learners have used |
| 5 | Time step | `DT = 600` s with adaptive stepping | "Run settings and boxes" | Same as Guide 01 and Tutorial 02's `mek_default.sh` line 16 |

## Answers this record replaces

Before choosing to match Guide 01, the researcher first answered: "nextxy, 3600 s, and the 104–108°E, 8–13°N box" (and earlier "lets do one box for delta study"). Then: "actually match this part to the guideline 01 as that was written by Dai and he probably knows best", and in reply to the AI's question about which parts: "Run settings and boxes". The choices in the table above are the final ones.

## Departure from the guide

Section 6 of the guide says a tutorial's own GOSH script "must give the same results as the maintained sample". With `nextxy_noedge` and 600 s, the tutorial's run script differs from the maintained `gosh_test/mek02-2year_netcdf.sh` (which uses `nextxy.nc` and 3600 s) in two settings that can change results. The researcher chose consistency with Guide 01 and Tutorial 02 instead. The tutorial design names this departure in Section 2.

## Consequences

- Figure 1 shows +3 m in all 6,566 cells of the river-depth map, but only the 3,453 routed cells are simulated. The manual must say what the blank cells in the result maps are.
- Two analysis areas need two names, fixed in Phase 2 ("Names used throughout").

## Still open (non-blocking)

- A.2 #6: how briefly to show the depth rule — proposed: one sentence with the rule and Figure 1. Researcher approval in Step 1.4 or Phase 2.
- A.2 #7: run time over 5 minutes — settled by the Phase 3 run.
- A.2 #8: colour map (`cmf_colormap` missing) — settled in Phase 3, before reference figures are approved.
