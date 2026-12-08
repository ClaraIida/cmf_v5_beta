# `design/records/tutorial03_13_evidence_20261207/`

**Purpose:** Logs and printed values behind the manual's expected output and numbers.
**Tutorial:** `tutorial03_deepen_river_channels`
**In the learner package:** no
**Used in:** development only

## Contents

| File | What it is | Produced by |
| --- | --- | --- |
| `earlier_run_*.txt` | terminal output of the same scripts, run earlier in another folder (`tutorial03-rivhgt_modification_v1`), copied unchanged; paths and two figure-file names differ | the earlier run |
| `sec2_channel_depth.txt` | output of the Section 2 command | run by the agent on 2026-12-07 on the shared map (read-only) |
| `sec4_diff.txt` | `diff` of `s02_run_control.sh` and the reference `s03_run_deep_channel.sh` | run by the agent on 2026-12-07 |
| `fig3_yearly_means.txt`, `fig4_flood_day_area.txt`, `fig5_cells.txt` | output of the "Check the numbers" commands in Sections 9–11 | run by the agent on 2026-12-07 on the earlier run's saved `analysis/` files |

## Rules for this folder

- Logs only; model output stays in `out/`.
- The earlier-run logs show old paths and file names. The manual replaces those parts with `...` or the new names; a run in this folder (Phase 3.3) must confirm them.
