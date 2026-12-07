# `tutorial03_deepen_river_channels/`

**Purpose:** Learners deepen every river channel in the Mekong map by 3 m and compare a run with and without it.
**Tutorial:** `tutorial03_deepen_river_channels`
**In the learner package:** yes
**Used in:** all sections

## Contents

| File or folder | What it is | Created by | Learner edits it? |
| --- | --- | --- | --- |
| `README.md` | this file | agent | no |
| `.gitignore` | what Git must not track | agent | no |
| `tutorial03_manual.md` | the learner manual | agent | no |
| `s01_prepare_map.py` | makes the Deep Channel map (Section 3) | provided | yes, line 19 |
| `s02_run_control.sh` | runs Control (Section 4) | provided | no |
| `s03_run_deep_channel.sh` | runs Deep Channel; absent at the start | learner | yes, created by copying `s02_run_control.sh` |
| `a01_analyze_outputs.py` | analysis data (Section 5) | provided | no |
| `a02_downscale_event.sh` | one-minute flood depth (Section 5) | provided | no |
| `prepare_downscale_input.py` | helper, not run directly; called by `a02_downscale_event.sh` | provided | no |
| `v01_plot_results.py` | Figures 1–6 (Section 5) | provided | no |
| `appendices/` | look-up pages the manual links to | agent | no |
| `input/` | inputs that are not shared repository data | learner | no |
| `out/` | everything scripts write | scripts | no |
| `design/` | developer-only designs, records, and solutions | agent | no |

## Rules for this folder

- Learner scripts sit at the top of this folder with `s01_`, `a01_`, or `v01_` prefixes, in run order. Helper files have no prefix and are marked "helper, not run directly".
- Solutions and the reset script go in `design/reference/`, never here.
