# Record 11 — prompt: implementation

| Field | Value |
| --- | --- |
| Tutorial | `tutorial03_deepen_river_channels` |
| Phase | 3 |
| Date | 2026-12-03 |
| Kind | prompt |
| Who | Agent AI |
| Related files | record 04 |

## Content

Adapt the Tutorial03 scripts to the guide's layout without changing what they calculate: `s01_prepare_map.py` writes `input/map/rivhgt_deep.nc`; `s02_run_control.sh` is the full Control runner (learners copy it to `s03_run_deep_channel.sh` and change lines 19–20); `a01_analyze_outputs.py` writes `out/analysis/`; `a02_downscale_event.sh` calls the helper `prepare_downscale_input.py`; `v01_plot_results.py` writes `out/figures/tutorial03_fig0N_<topic>.png`. Add `design/reference/` solutions and `tutorial03_reset.sh`; list learner-created files in `.gitignore`. Do not run the workflow; give the commands.
