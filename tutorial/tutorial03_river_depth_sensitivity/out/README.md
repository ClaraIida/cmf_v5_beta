# `out/`

**Purpose:** Everything scripts write.
**Tutorial:** `tutorial03_river_depth_sensitivity`
**In the learner package:** README only
**Used in:** Sections 4–10

## Contents

| Folder | Created by | What it holds |
| --- | --- | --- |
| `control/`, `deep_channel/` | `s02_run_control.sh`, `s03_run_deep_channel.sh` (one per `PROJ`) | model output `o_<var>2000.nc`, namelists, logs, restart files |
| `analysis/` | `a01_analyze_outputs.py` | `three_points.nc`, `flooded_area.nc`, `flood_day_differences.nc`: the data the figures plot |
| `downscaling/` | `s04_downscale_event.sh` | per experiment: the flood-day input, a work folder linking to the shared map, and `flddph_1min.bin` |
| `bin/` | `s04_downscale_event.sh` | the compiled downscaler |
| `figures/` | `v01_plot_results.py` | the learner's six figures, `tutorial03_fig01_…` to `tutorial03_fig06_…` |

## Rules for this folder

- Only this README is tracked in Git; everything else is generated.
- Nothing here is edited by hand. Deleting `out/` and rerunning the scripts must recreate it.
