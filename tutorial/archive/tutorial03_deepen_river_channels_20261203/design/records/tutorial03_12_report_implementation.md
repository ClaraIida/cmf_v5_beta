# Record 12 — report: implementation

| Field | Value |
| --- | --- |
| Tutorial | `tutorial03_deepen_river_channels` |
| Phase | 3 |
| Date | 2026-12-03 |
| Kind | report |
| Who | Agent AI |
| Related files | scripts at the top of the folder; `design/reference/` |

## Content

Changed only paths, names, and comments; calculations are unchanged. Syntax checked (`python -m py_compile`, `sh -n`); nothing run.

Commands to run from a clean start, from the Tutorial03 folder, after `source .venv/bin/activate` at the repository root:

1. `python s01_prepare_map.py` (stops), edit line 19, `python s01_prepare_map.py`: a few seconds
2. `sh s02_run_control.sh`: under 1 minute in the earlier run (43 s)
3. `cp s02_run_control.sh s03_run_deep_channel.sh`, edit lines 19–20, `sh s03_run_deep_channel.sh`: under 1 minute (50 s)
4. `python a01_analyze_outputs.py --validate-only`, then `python a01_analyze_outputs.py`
5. `sh a02_downscale_event.sh`
6. `python v01_plot_results.py`
