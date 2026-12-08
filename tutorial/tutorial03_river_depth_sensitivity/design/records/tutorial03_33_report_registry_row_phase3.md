# Record 33 — report: registry row checked after Phase 3

| Field | Value |
| --- | --- |
| Tutorial | `tutorial03_river_depth_sensitivity` |
| Phase | 3 (Step 3.5) |
| Date | 2026-12-08 |
| Kind | report |
| Who | Agent AI |
| Related files | `tutorial/tutorial_requirements.csv`; designs; records 20–32 |

## Content

`tutorial/tutorial_requirements.csv` on disk is unchanged since 2026-12-07 14:20 (before this work); its T03 row still names `tutorial/tutorial03-rvhgt_modification_v2`. The row checked here is the one the researcher pasted in the chat on 2026-12-07 (`T03,tutorial/tutorial03_river_depth_sensitivity, river-depth sensitivity example,…`). The agent does not change the row; the researcher sets the R-columns from this list (guide Step 3.5).

### R-columns and check columns

| Column | Pasted row | Files show now | Evidence |
| --- | --- | --- | --- |
| R1_learning_objective | PASS | PASS | tutorial design §1: six outcomes, each with an activity and a check; manual design §3 links each to a section and Learning Check |
| R2_required_action | PASS | PASS | the run: `s01` stopped before the edit, learner edit 0.0 → 3.0, copy and two edits (records 22, 25: logs 01–03) |
| R3_intentional_incompleteness | PARTIAL | PASS (working tree); Git not yet checked | after the reset: no `input/map/rivhgt_deep.nc`, no `s03_run_deep_channel.sh`, `RIVHGT_INCREMENT_M = 0.0` (record 32 run); both learner files in `.gitignore`. The folder is not committed, so what a Git checkout starts with is untested |
| R4_transferable_skill | PASS | PASS | tutorial design §1.1 |
| R5_observable_completion | PASS | PASS | every completion check printed in the run: `[STOP]`, `[SUCCESS]`/`[CHECK]` lines, `diff` of the scripts (two lines) and of the namelists (`CRIVHGT`, `CRESTDIR`, `COUTDIR`) (records 22, 25) |
| R6_reference_solution | PASS | PASS | `design/reference/s01_prepare_map.py`, `s03_run_deep_channel.sh`; the learner-made copy is identical to the solution (log 03); reset tested in a copy and in place (records 22, 32) |
| R7_clean_package_and_figures | PARTIAL | PARTIAL | six reference figures approved and in `appendices/reference_figures/` (record 32); no learner package made yet (Phase 6) |
| R8_learner_reproduction | PARTIAL | NOT_REVIEWED | no manual yet; no learner has followed it |
| R9_visualization_data_saved | NOT_REVIEWED | PARTIAL | Figures 2, 4, and the Figure 5 time series are drawn from `out/analysis/` NetCDF; the maps of Figures 3 and 5 read `out/<PROJ>/o_*2000.nc` directly; Figure 1 reads the two map files; Figure 6 reads `out/downscaling/` (records 20, 23) |
| tutorial_design_check | PASS | PASS | approved (record 09); later changes recorded (records 17, 21, 27, 32) |
| manual_design_check | PASS | PASS | approved (record 17); findings in (record 32); Learning Checks of Sections 8–10 provisional until Phase 4 |
| package_check | PARTIAL | NOT_REVIEWED | nothing packaged; stays NOT_REVIEWED or PARTIAL until Phase 6 |

### Educational-design columns

| Column | Pasted row | Design and run now |
| --- | --- | --- |
| `tutorial_title` | " river-depth sensitivity example" (leading space) | design title: "Deepen every river channel by 3 m and compare the river and floods" |
| `development_status` | "Worked example implemented; learner start adjusted; fresh-package workflow not reproduced" | Phase 3 complete: designs approved, scripts implemented, run from a clean start (records 22–26), figures and findings approved; manual not written |
| `learning_objective` | modify map, configure matched experiment, interpret sensitivity | the same, plus where channel depth comes from and the flooded area (tutorial design outcomes 1 and 6) |
| `required_learner_action` | change `RIVHGT_INCREMENT_M` to 3.0; copy Control GOSH; edit `PROJ` and `RIVHGT` | the same; files `s01_prepare_map.py`, `s02_run_control.sh` → `s03_run_deep_channel.sh` |
| `provided_starting_material` | "…analysis and plotting scripts; `sample_figure/` images" | also downscaling scripts; approved figures in `appendices/reference_figures/`, mentioned once in the manual (record 18) |
| `intentionally_missing_artifact` | modified map, Deep Channel GOSH, outputs, analysis, figures | the same |
| `learner_generated_artifact` | `map_modify/rivhgt_deep.nc`; `run-deep-channel.sh`; results and figures | `input/map/rivhgt_deep.nc`; `s03_run_deep_channel.sh`; `out/control/`, `out/deep_channel/`, `out/analysis/`, `out/downscaling/`, `out/figures/` |
| `transferable_skill` | the same as the design | — |
| `expected_result` | map passes checks; both run separately; comparison outputs | confirmed by the run; the namelists differ only in `CRIVHGT`, `CRESTDIR`, `COUTDIR` |
| `remaining_issues` | "No package assembler; learner path not run…; scientific review items remain" | scientific items decided. Open: the workflow takes about 11.5 min (over the 5-minute aim; accepted, record 27); R9 partial (two map figures read model output directly); figures in `viridis` (record 21); the run script differs from `mek02` by decision (record 08); folder and guide changes not committed; manual not written; no package assembler |
