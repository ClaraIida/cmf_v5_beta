# Record 27 — decision: back to 4 threads; run time accepted

| Field | Value |
| --- | --- |
| Tutorial | `tutorial03_river_depth_sensitivity` |
| Phase | 3 |
| Date | 2026-12-08 |
| Kind | decision |
| Who | researcher (Clara) |
| Related files | records 23, 24, 26; tutorial design A.2 #7; `s02_run_control.sh`, `design/reference/s03_run_deep_channel.sh` |

## Content

> ok lets continue, just go back to the old thread count

- `OMP_NUM_THREADS` back to 4 (the line is again exactly as in record 20) in `s02_run_control.sh`, `design/reference/s03_run_deep_channel.sh`, and the learner copy `s03_run_deep_channel.sh` left from the run.
- Tutorial design A.2 #7 decided: 4 threads, the fastest setting measured; the workflow takes about 11.5 min on this machine (record 23), over the 5-minute limit of record 03. The manual says how long the runs take (from the evidence), not a fixed promise.
- No rerun: the analysis values were identical with 4 and 8 threads (record 26), and the 4-thread run from a clean start is record 23. The figures in `out/figures/` come from the 8-thread run and are identical in content.
