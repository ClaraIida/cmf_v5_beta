# Record 40 — report: manual written

| Field | Value |
| --- | --- |
| Tutorial | `tutorial03_river_depth_sensitivity` |
| Phase | 4 (Step 4.1, Step 4) |
| Date | 2026-12-08 |
| Kind | report |
| Who | Agent AI, answering record 39 |
| Related files | `tutorial03_manual.md`; `appendices/tutorial03_scripts.md`; `appendices/tutorial03_troubleshooting.md`; `tutorial/glossary.md`; READMEs; evidence records 22 and 25 |

## Content

### Files written or changed

- `tutorial03_manual.md` (new): 11 sections in the order of manual design Section 4.
- `appendices/tutorial03_scripts.md`, `appendices/tutorial03_troubleshooting.md` (new). Troubleshooting has only problems in the Phase 3 logs: the `[STOP]` message, the `[ERROR] Outputs already exist` message (isolation check), the compiler warnings, and the colour-map warning.
- `README.md` (manual row), `appendices/README.md` (two pages listed).
- `tutorial/glossary.md`: new term "Namelist". Existing terms reused after checking they fit: channel depth, water depth, water-surface elevation, discharge, flooded fraction, cold start, downscaling, map parameter.
- `design/tutorial03_manual_design.md`: Learning Checks of Sections 7–10 finalised from the approved findings (A.2 #4 decided):
  - Section 7: "along the main river" → "close to the river mouth" (finding 1).
  - Section 8: the check that used "the fixed water level at the river mouth" as a cause became "describe how the drop changes … using Figure 2"; the cause became an open question, because the run does not test it.
  - Section 9: "main river versus small rivers" (no finding) → "point to where the water surface drops by less than 3 m, using Figure 4".
  - Section 10: "what the deeper channels do with water that would otherwise spill" → "how long the delta study area stays flooded" (finding 2).

### Commands and expected output, with their evidence

Paths are shortened to `...` where they differ on each computer; `ls` user names and dates are shown as `...`. The `time` wrapper, `exit status` lines, and echoed `$ command` lines of the logs are not shown.

| Manual | Command | Evidence |
| --- | --- | --- |
| §1 | `pwd`; `cmf_root="$(pwd)"`; `source .venv/bin/activate` | no output shown; not logged (terminal set-up) |
| §2 Step 2 | `python s01_prepare_map.py` (0.0) | record 22 `01_s01_before_edit.log` (same in record 25) |
| §3 Step 2 | `python s01_prepare_map.py` (3.0) | record 22 `02_s01_after_edit.log`; `[MAP]` lines shortened to one line and `...` |
| §4 Steps 1–3 | `cp …`; edits; `diff s02_run_control.sh s03_run_deep_channel.sh` | record 22 `03_copy_and_diff.log` |
| §5 Step 1 | `bash s02_run_control.sh` | record 22 `04_s02_run_control.log` (389 s) |
| §5 Step 2 | `bash s03_run_deep_channel.sh` | record 22 `05_s03_run_deep_channel.log` (171 s) |
| §5 Step 3 | `ls -lhF out/control` | record 22 `06_namelist_diff.log` |
| §5 Step 4 | `diff out/control/input_cmf.nam out/deep_channel/input_cmf.nam` | record 22 `06_namelist_diff.log` |
| §6 Step 1 | `python a01_analyze_outputs.py` | record 22 `07_a01_analyze_outputs.log` |
| §6 Step 2 | `bash s04_downscale_event.sh` | record 22 `08_s04_downscale_event.log`; compiler lines and the downscaler's own `domain:` lines shortened to `...` |
| §6 Step 3 | `python v01_plot_results.py` | record 22 `09_v01_plot_results.log` |
| Troubleshooting | `[ERROR] Outputs already exist…` | record 22 `13_isolation_check.log` |
| Troubleshooting | compiler warning line | record 22 `08_s04_downscale_event.log` |
| §5 text | "between 171 s and 389 s" | record 22 logs 04, 05 |

Every number in the figure discussions, the summary table, and the exercise answers is from the approved findings (manual design Sections 7–10; record 28). The one calculation, −3.00 m + 2.38 m = −0.62 m (Section 8), uses finding 3 and the relation water surface = bed + water depth (record 07).

### Sections that needed more than the designs

- Section 1: the run-time sentence in Section 5 comes from the evidence, not the designs.
- Section 7: the panel-by-panel reading and the "blank cells" exercise use the run's 3,453 simulated cells (record 23) and the `CNEXTXY` line of `s02_run_control.sh`.
- Section 8: the open question's answer uses tutorial design Section 6 (no sea level; the level beyond the river mouth held at 0.0 m) and states that the run does not test the cause.
- Captions: written from `v01_plot_results.py` (colour-scale rules, colours, layout) and checked against Figures 2 and 5 as rendered in Phase 3.

### Findings needed but not available

- None for the discussions. The guide's summary asks for research "cited in plain words, with the reference in the summary"; the designs give no reference, so the summary has no "Further reading" line.

### Not done

- The manual was not followed from a clean start (Step 4.3, the researcher).
- No rendered preview of the Markdown; links and anchors were checked with a script (all resolve; no section links a reference figure).
