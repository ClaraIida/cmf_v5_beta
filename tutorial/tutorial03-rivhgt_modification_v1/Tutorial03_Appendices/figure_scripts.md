# Figure scripts

Appendix to the [Tutorial03 manual](<../Tutorial_03_Manual (modified).md>). It lists the scripts that analyse the two runs and draw the figures, from [Section 7](<../Tutorial_03_Manual (modified).md#7-scripts-for-analysing-the-two-runs>).

All scripts are in the Tutorial03 folder and are run from there, with the Python environment switched on.

## Scripts

| Script | What it does | Reads | Writes | Section |
| --- | --- | --- | --- | --- |
| `a01-analyze_outputs.py --validate-only` | Checks that the two runs have the same days and grid | Both runs' outputs | Nothing | [9](<../Tutorial_03_Manual (modified).md#9-analyse-the-four-model-outputs-figure-2>) |
| `a01-analyze_outputs.py` | Picks the three sites, the flood day, and the region; saves the comparison data | Both runs' outputs; `map/mekong_15min/netcdf/ctmare.nc` | `analysis/provisional_sites.csv`, `provisional_timeseries.csv`, `event_selection.csv`, `provisional_flooded_area.csv`, `output_summary.csv`, `difference_at_event.nc` | [9](<../Tutorial_03_Manual (modified).md#9-analyse-the-four-model-outputs-figure-2>) |
| `s04-downscale_event.sh` | Builds the downscaling program the first time, then spreads the flood day's floodplain water over the one-minute terrain map for both runs; it calls `a02-prepare_downscale_input.py` | `analysis/event_selection.csv`; both runs' `o_rivdph2000.nc`; the two river-depth maps; `map/mekong_15min/1min/` | `out/bin/`, `out/downscaling/control/`, `out/downscaling/deep_channel/` | [13](<../Tutorial_03_Manual (modified).md#13-analyse-the-one-minute-flood-depth-figure-6>) |
| `v01-plot_results.py` | Holds the drawing steps for all six figures | The files above | `figure/f01`–`f06` | [8–13](<../Tutorial_03_Manual (modified).md#7-scripts-for-analysing-the-two-runs>) |

## Figures

Each section draws its own figure with a short command that loads `v01-plot_results.py` and calls one drawing step ([Section 7](<../Tutorial_03_Manual (modified).md#7-scripts-for-analysing-the-two-runs>)).

| Figure | File | Drawing step | Needs first | Section |
| --- | --- | --- | --- | --- |
| 1 | `figure/f01-rivhgt_map_change.png` | `plot_map_change()` | The Deep Channel map (Section 3) | [8](<../Tutorial_03_Manual (modified).md#8-analyse-the-river-depth-change-figure-1>) |
| 2 | `figure/f02-model_fields.png` | `plot_model_fields(load_event())` | `a01-analyze_outputs.py` | [9](<../Tutorial_03_Manual (modified).md#9-analyse-the-four-model-outputs-figure-2>) |
| 3 | `figure/f03-river_timeseries.png` | `plot_timeseries()` | `a01-analyze_outputs.py` | [10](<../Tutorial_03_Manual (modified).md#10-compare-the-river-through-time-figure-3>) |
| 4 | `figure/f04-flood_fraction_and_cell_area.png` | `plot_flooded_area(load_event())` | `a01-analyze_outputs.py` | [11](<../Tutorial_03_Manual (modified).md#11-turn-flooded-fraction-into-flooded-area-figure-4>) |
| 5 | `figure/f05-event_sensitivity.png` | `plot_sensitivity(load_event())` | `a01-analyze_outputs.py` | [12](<../Tutorial_03_Manual (modified).md#12-analyse-the-differences-between-the-two-runs-figure-5>) |
| 6 | `figure/f06-one_minute_inundation.png` | `plot_downscaling(load_event())` | `a01-analyze_outputs.py`, `s04-downscale_event.sh` | [13](<../Tutorial_03_Manual (modified).md#13-analyse-the-one-minute-flood-depth-figure-6>) |

## Drawing all six at once

Once `a01-analyze_outputs.py` and `s04-downscale_event.sh` have run, this redraws all six figures in one go:

```bash
python v01-plot_results.py
```

Run on its own before `s04-downscale_event.sh`, it draws Figures 1–5 and then stops at Figure 6 with `Run s04-downscale_event.sh first`.
