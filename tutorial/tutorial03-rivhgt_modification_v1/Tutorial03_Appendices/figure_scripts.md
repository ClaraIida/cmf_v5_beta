# Figure scripts

Appendix to the [Tutorial03 manual](<../Tutorial_03_Manual (modified).md>). It lists the scripts that analyse the two runs and draw the figures, run in [Section 7](<../Tutorial_03_Manual (modified).md#7-make-the-six-figures>).

All scripts are in the Tutorial03 folder and are run from there, with the Python environment switched on.

## Scripts

| Script | What it does | Reads | Writes | Section |
| --- | --- | --- | --- | --- |
| `a01-analyze_outputs.py --validate-only` | Checks that the two runs have the same days and grid | Both runs' outputs | Nothing | [7](<../Tutorial_03_Manual (modified).md#7-make-the-six-figures>) |
| `a01-analyze_outputs.py` | Picks the three sites, the flood day, and the region; saves the comparison data | Both runs' outputs; `map/mekong_15min/netcdf/ctmare.nc` | `analysis/provisional_sites.csv`, `provisional_timeseries.csv`, `event_selection.csv`, `provisional_flooded_area.csv`, `output_summary.csv`, `difference_at_event.nc` | [7](<../Tutorial_03_Manual (modified).md#7-make-the-six-figures>) |
| `s04-downscale_event.sh` | Builds the downscaling program the first time, then spreads the flood day's floodplain water over the one-minute terrain map for both runs; it calls `a02-prepare_downscale_input.py` | `analysis/event_selection.csv`; both runs' `o_rivdph2000.nc`; the two river-depth maps; `map/mekong_15min/1min/` | `out/bin/`, `out/downscaling/control/`, `out/downscaling/deep_channel/` | [7](<../Tutorial_03_Manual (modified).md#7-make-the-six-figures>) |
| `v01-plot_results.py` | Draws all six figures | The files above | `figure/f01`–`f06` | [7](<../Tutorial_03_Manual (modified).md#7-make-the-six-figures>) |

## Figures

All six are drawn in [Section 7](<../Tutorial_03_Manual (modified).md#7-make-the-six-figures>), Step 3, and read in Sections 8–13.

| Figure | File | Needs first | Read in |
| --- | --- | --- | --- |
| 1 | `figure/f01-rivhgt_map_change.png` | The Deep Channel map (Section 3) | [8](<../Tutorial_03_Manual (modified).md#8-analyse-the-river-depth-change-figure-1>) |
| 2 | `figure/f02-model_fields.png` | `a01-analyze_outputs.py` | [9](<../Tutorial_03_Manual (modified).md#9-analyse-the-four-model-outputs-figure-2>) |
| 3 | `figure/f03-river_timeseries.png` | `a01-analyze_outputs.py` | [10](<../Tutorial_03_Manual (modified).md#10-compare-the-river-through-time-figure-3>) |
| 4 | `figure/f04-flood_fraction_and_cell_area.png` | `a01-analyze_outputs.py` | [11](<../Tutorial_03_Manual (modified).md#11-turn-flooded-fraction-into-flooded-area-figure-4>) |
| 5 | `figure/f05-event_sensitivity.png` | `a01-analyze_outputs.py` | [12](<../Tutorial_03_Manual (modified).md#12-analyse-the-differences-between-the-two-runs-figure-5>) |
| 6 | `figure/f06-one_minute_inundation.png` | `a01-analyze_outputs.py`, `s04-downscale_event.sh` | [13](<../Tutorial_03_Manual (modified).md#13-analyse-the-one-minute-flood-depth-figure-6>) |

## Redrawing the figures

`python v01-plot_results.py` redraws all six, for example after a run is repeated. Run before `s04-downscale_event.sh`, it draws Figures 1–5 and then stops at Figure 6 with `Run s04-downscale_event.sh first`.
