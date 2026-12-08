# `input/`

**Purpose:** Inputs that are not shared repository data.
**Tutorial:** `tutorial03_river_depth_sensitivity`
**In the learner package:** provided files only
**Used in:** Sections 3–4 (the Deep Channel river-depth map)

## Contents

| File or folder | What it is | Created by | Learner edits it? |
| --- | --- | --- | --- |
| `map/` | the Deep Channel river-depth map, made by `s01_prepare_map.py` | learner (via `s01`) | no |

## Rules for this folder

- Never copy shared data (`map/`, `inp/`) here; scripts read it from its shared location.
- Each `input/<type>/` subfolder gets its own README.md: copy this one and edit it in the same change that adds the folder.
- A script writes here only a file that is the learner's task.
- Files the learner creates are listed in `../.gitignore` by their path, starting with `/` (for example `/input/map/<file>`).
