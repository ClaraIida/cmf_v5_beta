# `input/map/`

**Purpose:** The Deep Channel river-depth map that the learner's edit produces.
**Tutorial:** `tutorial03_river_depth_sensitivity`
**In the learner package:** README only
**Used in:** Sections 3–4

## Contents

| File or folder | What it is | Created by | Learner edits it? |
| --- | --- | --- | --- |
| `rivhgt_deep.nc` | the shared river-depth map with 3.0 m added to every river cell; not present at the start | `s01_prepare_map.py`, after the learner's edit | no |

## Rules for this folder

- `rivhgt_deep.nc` is the learner's answer: it is listed in `../../.gitignore` as `/input/map/rivhgt_deep.nc`.
- The shared map `map/mekong_15min/netcdf/rivhgt.nc` is never copied here.
