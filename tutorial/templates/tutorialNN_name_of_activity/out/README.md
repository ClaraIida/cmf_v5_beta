# `out/`

**Purpose:** Everything scripts write.
**Tutorial:** `tutorialNN_<name_of_activity>`
**In the learner package:** README only
**Used in:** <manual section(s)>

## Contents

| Folder | Created by | What it holds |
| --- | --- | --- |
| `<runname>/` | the run script, one per experiment (`PROJ`) | model output, namelists, logs, restart files |
| `analysis/` | `a01_…` | calculated data, especially comparisons between runs |
| `figures/` | `v01_…` | the learner's figures; compare with `appendices/reference_figures/` |

## Rules for this folder

- Only this README is tracked in Git; everything else is generated.
- Nothing here is edited by hand. Deleting `out/` and rerunning the scripts must recreate it.
