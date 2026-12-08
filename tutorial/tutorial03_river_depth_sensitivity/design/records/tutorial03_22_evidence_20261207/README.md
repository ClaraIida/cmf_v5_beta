# Record 22 — evidence: Phase 3 run, 2026-12-07

Raw terminal output from the Step 3.3 run of `tutorial/tutorial03_river_depth_sensitivity/`, by the AI as Agent AI, 2026-12-07 16:44–17:10 JST. The run report is record 23. Model output stays in `out/`; only logs and small summaries are here.

| File | Command or check |
| --- | --- |
| `environment.txt` | Git revision, Python and package versions, compiler, `MAIN_cmf` date |
| `shared_inputs_sha256_before.txt` | checksums of four shared inputs before the run |
| `00_start_state.log` | learner starting state, checked read-only (the reset script could not be run at this point; see record 23) |
| `01_s01_before_edit.log` | `python s01_prepare_map.py` with `RIVHGT_INCREMENT_M = 0.0` |
| `02_s01_after_edit.log` | the same after the edit to 3.0 |
| `03_copy_and_diff.log` | `cp s02_run_control.sh s03_run_deep_channel.sh`, two edits, `diff`, comparison with the reference solution |
| `04_s02_run_control.log` | `bash s02_run_control.sh` (with `time`) |
| `05_s03_run_deep_channel.log` | `bash s03_run_deep_channel.sh` (with `time`) |
| `06_namelist_diff.log` | `diff` of the two `input_cmf.nam`; `ls -lhF out/control` |
| `07_a01_analyze_outputs.log` | `python a01_analyze_outputs.py` |
| `08_s04_downscale_event.log` | `bash s04_downscale_event.sh` (includes compiler warnings) |
| `09_v01_plot_results.log` | `python v01_plot_results.py` |
| `10_output_checks.log` | variables, units, time coordinates, missing values of every model output and analysis file |
| `11_shared_inputs_after.log` | checksums of the shared inputs after the run |
| `12_files_written.log` | files written during the run outside `out/` and `design/records/` |
| `13_isolation_check.log` | Deep Channel rerun without and with `--force`; Control outputs and an unrelated file checked |
| `14_rerun_reproduces.log` | analysis recomputed after the rerun, compared with before |
| `15_reset_check_in_copy.log` | `tutorial03_reset.sh` in a temporary copy of the folder, with two unrelated files added |
