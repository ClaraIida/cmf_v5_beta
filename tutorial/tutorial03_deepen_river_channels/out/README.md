# `out/`

**Purpose:** Everything scripts write.
**Tutorial:** `tutorial03_deepen_river_channels`
**In the learner package:** README only
**Used in:** Sections 4–11

## Contents

| Folder | Created by | What it holds |
| --- | --- | --- |
| `control/`, `deep_channel/` | the run scripts, one per experiment (`PROJ`) | model output, namelists, logs, restart files |
| `analysis/` | `a01_analyze_outputs.py` | sites, flood day, time series, flooded area, flood-day differences |
| `bin/` | `a02_downscale_event.sh` | the compiled downscaler |
| `downscaling/` | `a02_downscale_event.sh` | one-minute flood depth for each run |
| `figures/` | `v01_plot_results.py` | the learner's figures; compare with `appendices/reference_figures/` |

## Rules for this folder

- Only this README is tracked in Git; everything else is generated.
- Nothing here is edited by hand. Deleting `out/` and rerunning the scripts must recreate it.
