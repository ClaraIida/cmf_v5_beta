# Record 24 — decision: more threads to shorten the run

| Field | Value |
| --- | --- |
| Tutorial | `tutorial03_river_depth_sensitivity` |
| Phase | 3 |
| Date | 2026-12-07 |
| Kind | decision |
| Who | researcher (Clara) |
| Related files | record 23 (run time over the 5-minute limit); `s02_run_control.sh`, `design/reference/s03_run_deep_channel.sh`; tutorial design A.2 #7 |

## Content

> use more threads to shorten the run time

- `OMP_NUM_THREADS` changed from 4 to 8 (this machine's `nproc`) in `s02_run_control.sh` and `design/reference/s03_run_deep_channel.sh`, with the comment "at most the number of processors (nproc)". No other setting changed.
- The workflow was rerun from a clean start (evidence record 25; report record 26).
