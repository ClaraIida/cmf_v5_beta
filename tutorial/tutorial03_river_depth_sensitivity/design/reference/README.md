# `design/reference/`

**Purpose:** Complete solutions to the learner tasks, and the reset script.
**Tutorial:** `tutorial03_river_depth_sensitivity`
**In the learner package:** no
**Used in:** development only

## Contents

| File or folder | What it is | Created by | Learner edits it? |
| --- | --- | --- | --- |
| `tutorial03_reset.sh` | returns the folder to the learner starting state | agent | no |
| `s01_prepare_map.py` | solution to activity 1: `RIVHGT_INCREMENT_M = 3.0`; otherwise the same as the learner's file | agent | no |
| `s03_run_deep_channel.sh` | solution to activity 2: `s02_run_control.sh` with `PROJ="deep_channel"` and `RIVHGT="$SCRIPT_DIR/input/map/rivhgt_deep.nc"` | agent | no |

## Rules for this folder

- Never move these files to the top of the tutorial folder; they would give learners the answers.
- The two answer files, `s01_prepare_map.py` and `s03_run_deep_channel.sh`, are listed in `../../.gitignore`: they stay on the developer's computer and are not in Git (researcher decision, 2026-12-08). Only `tutorial03_reset.sh` and this README are in Git.
- The solutions find their files from their own folder, so they work only when copied to the top of the tutorial folder (which the Phase 3 run does, then the reset script removes).
- `tutorial03_reset.sh` removes everything in `out/` except `out/README.md`, `input/map/rivhgt_deep.nc`, and `s03_run_deep_channel.sh`, and sets `RIVHGT_INCREMENT_M` back to 0.0.
