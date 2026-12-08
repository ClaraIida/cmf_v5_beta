# Record 26 — report: rerun with 8 threads, 2026-12-07

| Field | Value |
| --- | --- |
| Tutorial | `tutorial03_river_depth_sensitivity` |
| Phase | 3 (Step 3.3, repeated) |
| Date | 2026-12-07 |
| Kind | report |
| Who | Agent AI |
| Related files | evidence record 25; decision record 24; first run: records 22–23 |

## Content

Same revision and environment as record 23, with `OMP_NUM_THREADS=8`. The run started from `tutorial03_reset.sh` (it got a permission verdict this time). Every command finished; `s01` stopped before the edit as designed; the copy is identical to the reference solution.

| Command | 4 threads (record 23) | 8 threads (this run) |
| --- | --- | --- |
| `bash s02_run_control.sh` | 389 s (6 min 31 s wall; 21 min processor time) | 449 s (7 min 31 s wall; 51 min processor time) |
| `bash s03_run_deep_channel.sh` | 171 s; 88 s when rerun | 307 s (5 min 9 s wall) |
| `python a01_analyze_outputs.py` | 53 s | 18 s |
| `bash s04_downscale_event.sh` | 29 s | 12 s |
| `python v01_plot_results.py` | 37 s | 24 s |

- **More threads did not shorten the model runs**: both took longer with 8 threads. During the Control run `MAIN_cmf` was the only busy program (`ps`: about 720 % processor use; load average 9.5 on 8 processors). The map is 80 × 120 cells, of which 3453 are routed.
- The run times vary between identical runs (Deep Channel 171 s and 88 s with 4 threads), so one run per setting cannot give a reliable timing.
- **Results unchanged**: the analysis values (sums of absolute values of every variable in the three `out/analysis/` files) are identical to the 4-thread run; flood day 21 September 2000 in both.
- The six figures were redrawn from this run and are in `out/figures/`.
- Not done: timing with 2 or 6 threads; repeated runs per setting.
