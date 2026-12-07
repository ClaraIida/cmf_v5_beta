# `design/records/tutorial03_13_evidence_20261203/`

**Purpose:** Logs and printed values behind the manual's expected output and numbers.
**Tutorial:** `tutorial03_deepen_river_channels`
**In the learner package:** no
**Used in:** development only

## Contents

| File | What it is | Produced by |
| --- | --- | --- |
| `earlier_run_*.txt` | terminal output of the same scripts, run before they were renamed and moved to this layout (earlier folder names in paths) | an earlier run, copied unchanged |
| `sec2_formula.txt`, `sec2_summary.txt` | output of the Section 2 commands | run by the agent on 2026-12-03 (read-only, shared map) |
| `sec8_yearly.txt`, `sec9_area.txt` | output of the Section 8 and 9 "Check the numbers" commands | run by the agent on 2026-12-03 on the earlier run's saved analysis data |

## Rules for this folder

- Logs only; model output stays in `out/`.
- The earlier-run logs show old paths and file names. The manual replaces those parts with `...` or the new names; a run of this folder (Phase 3.3) must confirm them.
