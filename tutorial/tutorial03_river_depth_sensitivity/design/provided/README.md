# `design/provided/`

**Purpose:** Scripts and figures the researcher provided as starting material for this tutorial, copied unchanged.
**Tutorial:** `tutorial03_river_depth_sensitivity`
**In the learner package:** no
**Used in:** development only (Phases 1–3)

Copied byte-identical on 2026-12-07 from `tutorial/archive/guide01_workflow_example/` at the researcher's request (record 05). Only the learner scripts and the six sample figures were copied; that folder's manual, designs, and reference solutions were not. The source folder is unchanged.

## Contents

| File or folder | What it is | Created by | Learner edits it? |
| --- | --- | --- | --- |
| `scripts/s01-prepare_map.py` | makes the deepened river-depth map | provided | no (copy) |
| `scripts/run-experiment.sh` | run script for one experiment | provided | no (copy) |
| `scripts/s02-run_control.sh` | runs the Control experiment | provided | no (copy) |
| `scripts/a01-analyze_outputs.py` | compares the two experiments' outputs | provided | no (copy) |
| `scripts/a02-prepare_downscale_input.py` | prepares input for the high-resolution flood map | provided | no (copy) |
| `scripts/s04-downscale_event.sh` | makes the high-resolution flood map | provided | no (copy) |
| `scripts/v01-plot_results.py` | draws the six figures | provided | no (copy) |
| `figures/f01-rivhgt_map_change.png` … `f06-one_minute_inundation.png` | the six figures these scripts make | provided | no (copy) |

## Rules for this folder

- Files here are not edited. In Phase 3 the agent adapts them into the tutorial's own scripts at the top of the folder (guide, Section 2: names with `_`, map written to `input/map/`, outputs to `out/`), and the six figures are remade from this tutorial's run.
- What the scripts actually do is checked in Step 1.3, not assumed from their names.
