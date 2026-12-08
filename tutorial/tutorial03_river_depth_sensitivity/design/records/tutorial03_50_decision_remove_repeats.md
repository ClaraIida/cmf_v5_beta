# Record 50 — decision: remove steps and exercises that only repeat

| Field | Value |
| --- | --- |
| Tutorial | `tutorial03_river_depth_sensitivity` |
| Phase | 4 (Step 4.3) |
| Date | 2026-12-08 |
| Kind | decision |
| Who | researcher (Clara) |
| Related files | `tutorial03_manual.md`; guide Section 5 ("Keep only what is needed", "Exercises"); Template B |

## Content

> For this, please make sure others are removed that aren't relevent: 5 Namelist comparison adds nothing … After this is fixed and applied to the tutorial guidleine you may move on

Removed from the manual, because each only showed again what the learner had just seen:

| Section | Removed | Already shown by |
| --- | --- | --- |
| 2 | Step "find the shared map in the script" | the path the script prints when it runs |
| 3 | Check the result — `ls -lhF input/map` | the `[SUCCESS] Wrote …/rivhgt_deep.nc` line |
| 4 | `ls -lhF out` (kept `ls -lhF out/control`, which names the output files) | the two `[SUCCESS]` lines |
| 6 | Check the numbers — the deepest channels | the `[MAP]` lines of Section 2 and the discussion |
| 6 | panel-by-panel reading (kept one sentence: every river cell has a channel) | the figure itself |
| 9 | Check the numbers — the delta study area on the flood day | the discussion's two numbers |
| 9 | Check the numbers — the deepest pixel, and the Section 5 note to keep that output | the discussion |

Kept because each adds something: the three-points check (adds the −3.00 m + 2.38 m calculation), the discharge check (adds the colour cap), the whole-map check (answers the opening question).

Guide: the "no repeated check" rule widened to any step, listing, or exercise that only shows again what was just seen, with examples; the exercise minimum relaxed to one per section (two only when the second adds something), so no exercise is added to reach a count. Template B's exercise line matches. The manual design's Exercises lines still list the removed exercises; the manual is the current text.
