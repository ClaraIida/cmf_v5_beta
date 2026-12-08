# Record 25 — evidence: rerun with 8 threads, 2026-12-07

Raw terminal output from the second Step 3.3 run, with `OMP_NUM_THREADS=8` (record 24), by the AI as Agent AI, 2026-12-07 17:15–17:30 JST. This run started with `design/reference/tutorial03_reset.sh`. Report: record 26.

| File | Command or check |
| --- | --- |
| `environment.txt` | date, Git revision, `nproc`, the thread setting |
| `00_reset.log` | `bash design/reference/tutorial03_reset.sh` |
| `01_s01_before_edit.log`, `02_s01_after_edit.log` | `python s01_prepare_map.py` before and after the edit to 3.0 |
| `03_copy_and_diff.log` | copy, two edits, `diff`, comparison with the reference solution |
| `04_s02_run_control.log`, `05_s03_run_deep_channel.log` | the two runs, with `time` |
| `06_namelist_diff.log` | `diff` of the two `input_cmf.nam` |
| `07_…` to `09_…` | `a01`, `s04`, `v01`, with `time` |
| `10_compare_with_4_threads.log` | analysis values compared with the 4-thread run (record 22, `14_rerun_reproduces.log`) |
