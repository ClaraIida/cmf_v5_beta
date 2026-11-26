# Figure files and scripts

Appendix to Tutorial02 [Part A](../Tutorial_02_Manual_Part_A.md) and [Part B](../Tutorial_02_Manual_Part_B.md).

Four scripts turn the simulated discharge and the river map into figures: how the river network is stored, how the spin-up year compares with later years, and how the four experiments differ. `bash v00-visualize_all.sh` runs all four in [Part B Section 1](../Tutorial_02_Manual_Part_B.md#1-figure-scripts-and-setup); `v02`–`v04` also save the numbers they plotted into `out/analysis/`.

Each script's number appears in the names of the files it writes. For example, `v03-discharge_comparison.py` makes Figure 3, the six-site hydrographs, as `figure/f03-discharge_comparison.png`, and saves the numbers behind it as `out/analysis/v03_station_discharge.nc`.

The table lists each figure file, the script that makes it, the model output or map data it reads, and the Part B section where you read it:

| Figure file | Made by | Reads | Shows | Part B section |
| --- | --- | --- | --- | --- |
| `f01a-upstream_area.png` … `f01d-delta_catchments.png` | `v01-network_maps.py` | Map files only; no model run | How the river network is stored | [2](../Tutorial_02_Manual_Part_B.md#2-read-the-drainage-area-and-river-network-figures-1a1b)–[3](../Tutorial_02_Manual_Part_B.md#3-read-the-outlets-bifurcations-and-catchments-figures-1c1d) |
| `f02-spinup_comparison.png` | `v02-spinup_comparison.py` | Default: `out/mek_default/o_outflw2000.nc`–`o_outflw2003.nc` | The spin-up year against later years | [4](../Tutorial_02_Manual_Part_B.md#4-compare-the-spin-up-year-figure-2) |
| `f03-discharge_comparison.png` | `v03-discharge_comparison.py` | All four experiments: `out/<PROJ>/o_outflw2001.nc` and `o_outflw2002.nc` | Daily discharge at six sites | [6](../Tutorial_02_Manual_Part_B.md#6-compare-discharge-at-six-sites-figure-3) |
| `f04-annual_max_discharge.png` | `v04-annual_max_discharge.py` | All four experiments: `out/<PROJ>/o_outflw2001.nc`, plus Default's `o_pthflw2001.nc` | 2001 maximum discharge across the basin | [7](../Tutorial_02_Manual_Part_B.md#7-compare-annual-maximum-discharge-figure-4) |

Figures 2–4 compare the four experiments, so every experiment must have finished before you run `v00`. To remake one figure, for example after fixing a problem, run its script on its own from the Tutorial02 folder with the Python environment switched on, such as `python v03-discharge_comparison.py`. To check that your figures look right, compare them with the [Reference figures](reference_figures.md).
