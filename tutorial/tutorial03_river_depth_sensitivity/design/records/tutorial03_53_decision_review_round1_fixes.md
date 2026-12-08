# Record 53 — decision: review round 1 fixed

| Field | Value |
| --- | --- |
| Tutorial | `tutorial03_river_depth_sensitivity` |
| Phase | 5 (Steps 5.2–5.3) |
| Date | 2026-12-08 |
| Kind | decision |
| Who | researcher (Clara): "can you fix the list of problems."; changes by the AI |
| Related files | problem list: record 52; `tutorial03_manual.md`; `design/tutorial03_manual_design.md` (copy before the sync kept outside the repository) |

## Content

All seven problems of record 52 were fixed in one round, at the researcher's request (departure from Phase 5's one change at a time).

| # | Kind | Before | After |
| --- | --- | --- | --- |
| 1 | content | Manual design §4: old numbering, a merged-section note, seven removed exercises listed | Section plan rebuilt from the approved manual: ten blocks in the manual's order; findings, reasons, activities, and ideas carried over unchanged; questions, steps, exercises, and Learning Checks read from the manual; §6 and §4 "Ideas explained" brought up to date. The tutorial design has no references to manual sections and needed no change. |
| 2 | content | "Discharge changed the least, and the water surface and flooding the most, so …" | "Discharge changed the least, by 2 %, and the flooded area the most, by 30 %; the water surface dropped by 2.37 m, most of the 3 m the bed was lowered. So …" |
| 3 | content | "where the delta starts"; "just south of Prek Kdam, where the Tonle Sap river joins the Mekong" | "where the Tonle Sap river joins and the river first splits"; "in the model's river network, the Tonle Sap river at Prek Kdam flows into it, and a side channel leaves it towards the delta" (checked in `nextxy_noedge.bin` and `bifprm.txt`, record 52) |
| 4 | content | Yamazaki (2025) sentence unverified | Unchanged; the paper could not be read (login page). **Open for the researcher.** |
| 5 | wording | Discussion sentences of 40+ words in §6–§9 | Split into shorter sentences; the §8 discussion keeps one count per pair (the other is in its exercise) |
| 6 | wording | §6 repeated 5,031 of 6,566 cells and 10.83–10.85 m from §2 | "Most channels sit at the 1.0 m minimum (Section 2) …"; "The deepest lie close to the river mouth …" |
| 7 | wording | "the two values that make Control what it is" | "hold the experiment name, `PROJ`, … and the river-depth map, `RIVHGT`, …" |

No script, command, or output changed, so no rerun (Step 5.4).
