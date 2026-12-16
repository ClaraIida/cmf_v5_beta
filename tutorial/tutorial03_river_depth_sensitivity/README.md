# `tutorial03_river_depth_sensitivity/`

**Purpose:** Learners make every river channel of the Mekong 3 m deeper in a copy of the river-depth map, run Original Channel and Deep Channel for 2000, and compare the river and the floods.
**Tutorial:** `tutorial03_river_depth_sensitivity`
**In the learner package:** yes
**Used in:** all sections

## Contents

| File or folder | What it is | Created by | Learner edits it? |
| --- | --- | --- | --- |
| `README.md` | this file | agent | no |
| `.gitignore` | what Git must not track | agent | no |
| `tutorial03_manual.md` | the learner manual | agent | no |
| `appendices/` | look-up pages the manual links to | agent | no |
| `input/` | inputs that are not shared repository data | agent | no |
| `out/` | everything scripts write | scripts | no |
| `design/` | developer-only designs, records, and the reset script | agent | no |
| `s01_prepare_map.py` | prints values of the shared river-depth map; with `RIVHGT_INCREMENT_M = 3.0`, writes `input/map/rivhgt_deep.nc` | agent | yes: `RIVHGT_INCREMENT_M` 0.0 → 3.0 |
| `s02_run_control.sh` | runs the Original Channel experiment (`PROJ="control"`) into `out/control/` | agent | no (learners copy it) |
| `s03_run_deep_channel.sh` | runs Deep Channel into `out/deep_channel/`; not provided: learners make it from `s02_run_control.sh` | learner | yes |
| `a01_analyze_outputs.py` | compares the two runs; writes `out/analysis/` | agent | no |
| `s04_downscale_event.sh` | redraws flood depth on the flood day at 1-minute resolution into `out/downscaling/` | agent | no |
| `a02_prepare_downscale_input.py` | helper, not run directly: called by `s04_downscale_event.sh` | agent | no |
| `v01_plot_results.py` | draws the six figures into `out/figures/` | agent | no |

## Rules for this folder

- Learner scripts sit at the top of this folder with `s01_`, `a01_`, or `v01_` prefixes, in run order. Helper files have no prefix and are marked "helper, not run directly".
- Solutions and the reset script go in `design/solutions/`, never here.
