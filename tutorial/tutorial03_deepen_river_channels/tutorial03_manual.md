# Tutorial03: Deepen the river channels and compare two runs

In this tutorial you make every river channel in the Mekong map 3 m deeper, run the model for 2000 with the original and the deeper map, and compare the two runs in six figures.

By the end of Tutorial03 you will be able to:

- Explain how the map tools set each channel's depth.
- Make every channel 3 m deeper in a new map, leaving the shared map unchanged.
- Create the Deep Channel experiment from the Control script by changing two lines.
- Explain why the water surface drops by less than 3 m where the water gets deeper.
- Compare flooding in the two runs, and say what the results cannot show.

Contents:

1. [Introduction and terminal set-up](#1-introduction-and-terminal-set-up)
2. [The channel depth in the map](#2-the-channel-depth-in-the-map)
3. [Make the Deep Channel map](#3-make-the-deep-channel-map)
4. [Create and run the two experiments](#4-create-and-run-the-two-experiments)
5. [Make the analysis data and figures](#5-make-the-analysis-data-and-figures)
6. [Figure 1: the channel-depth change](#6-figure-1-the-channel-depth-change)
7. [Figure 2: Control on the flood day](#7-figure-2-control-on-the-flood-day)
8. [Figure 3: the river through the year](#8-figure-3-the-river-through-the-year)
9. [Figure 4: flooded area in the delta study area](#9-figure-4-flooded-area-in-the-delta-study-area)
10. [Figure 5: differences on the flood day](#10-figure-5-differences-on-the-flood-day)
11. [Figure 6: flood depth on the one-minute map](#11-figure-6-flood-depth-on-the-one-minute-map)
12. [Summary and open questions](#12-summary-and-open-questions)

## Appendices

These are in `appendices/`.

| Appendix | Read it when you want to know… |
| --- | --- |
| [Scripts](appendices/tutorial03_scripts.md) | which script does each step, and what it reads and writes |
| [Reference figures](appendices/reference_figures/README.md) | what each figure should look like, to check your own |
| [Troubleshooting](appendices/tutorial03_troubleshooting.md) | what to do if a script stops with a message, or your results look different |

Technical terms are explained in the [shared glossary](../glossary.md).

All results are **simulated**, for one year and one region: no observations are used, so the comparison shows how the model responds to deeper channels, not which run is closer to the real river.

In expected output, `...` marks lines left out or parts that differ on your computer, such as paths, user names, and times.

## 1. Introduction and terminal set-up

**What changes between the two runs, and what will you compare?**

You need the model built in `src_main/` and the Python environment in `.venv/`. At the repository root, set `cmf_root` and switch on the environment:

```bash
pwd
cmf_root="$(pwd)"
source .venv/bin/activate
```

`cmf_root` exists only in this terminal; set it again in a new one.

| Experiment (`PROJ`) | Script | What changes from Control |
| --- | --- | --- |
| Control (`control`) | `s02_run_control.sh` | — |
| Deep Channel (`deep_channel`) | `s03_run_deep_channel.sh` (you create it) | Every river channel is 3 m deeper |

Both runs cover 2000-01-01 to 2001-01-01 with the same runoff and settings, so every difference between them comes from the deeper channels.

## 2. The channel depth in the map

**How deep is each river channel in the map, and where does that depth come from?**

Each river cell has a channel depth (`rivhgt`): the height from the channel bed to the top of its banks. The model reads it once from the map and never changes it. Above the bank top, water spills onto the floodplain. The model places the bed at the bank-top height (`elevtn`) minus the channel depth, and the water surface (`sfcelv`) at the bed plus the water depth (`rivdph`):

<img src="appendices/reference_figures/tutorial03_diagram01_channel_cross_section.svg" width="700" alt="Diagram: a channel cross-section in Control and in Deep Channel, showing bank top, channel depth, water depth, and water surface">

*Diagram 1. One river channel in each run, not to scale. Brown: the ground and channel; blue: the water, with its surface as a solid line. In Deep Channel the bed is 3 m lower; the dashed line is Control's water surface.*

**Step 1 — print the channel formula**

The map tools set each channel's depth from its yearly mean discharge (`Q`). Print the formula and its settings:

```bash
cd "${cmf_root}"
sed -n 28,32p map/tools/script_params/s01-channel_params.sh
```

<details>
<summary>Expected output</summary>

```text
# Channel cross-sections use H=max(HMIN,HC*Q**HP+HO) and W=max(WMIN,WC*Q**WP+WO), in m.
HC=0.1    # Depth coefficient [m/(m3/s)^HP].
HP=0.50   # Depth power-law exponent (dimensionless).
HO=0.00   # Depth offset [m].
HMIN=1.0  # Minimum channel depth [m].
```

</details>

<br>

The depth is `0.1 × Q^0.5` m, but never less than 1 m. A river with a yearly mean discharge of 100 m³/s gets exactly 1 m.

**Step 2 — summarise the channel depths**

```bash
cd "${cmf_root}"
python - <<'EOF'
import numpy as np, xarray as xr
h = xr.open_dataset("map/mekong_15min/netcdf/rivhgt.nc")["rivhgt"].values
h = h[np.isfinite(h)]
print(f"River cells: {h.size}")
print(f"Channel depth: min {h.min():.2f} m, median {np.median(h):.2f} m, max {h.max():.2f} m")
print(f"Cells at the 1 m minimum: {100 * np.mean(h == 1.0):.0f}%")
EOF
```

<details>
<summary>Expected output</summary>

```text
River cells: 6566
Channel depth: min 1.00 m, median 1.00 m, max 10.85 m
Cells at the 1 m minimum: 77%
```

</details>

<br>

**Step 3 — read the output**

Of the 6,566 river cells, 77% have a channel depth of exactly 1 m: their rivers carry less than 100 m³/s, so the minimum applies. Only the large rivers are deeper, up to 10.85 m.

### Learning Check

- [ ] I can explain why most channels in the map are exactly 1 m deep, using the formula from Step 1.
- [ ] I can say which of `rivhgt` and `rivdph` is read once from the map, and which changes during a run.

## 3. Make the Deep Channel map

**How do you make every channel 3 m deeper without changing the shared map?**

`s01_prepare_map.py` reads the shared map, adds a set depth to every river cell, and writes the result to `input/map/rivhgt_deep.nc` in the Tutorial03 folder. The shared map is never changed, so other tutorials still use the original.

**Step 1 — run the script before editing it**

```bash
cd "${cmf_root}"
cd tutorial/tutorial03_deepen_river_channels
python s01_prepare_map.py
```

<details>
<summary>Expected output</summary>

```text
...
ValueError: Edit RIVHGT_INCREMENT_M to 3.0 before creating the approved +3 m map.
```

</details>

<br>

The script stops: it is provided with an increase of 0.0 m, so it cannot make a Deep Channel map by mistake.

**Step 2 — edit the script**

Open `s01_prepare_map.py` in your text editor. On line 19, change `RIVHGT_INCREMENT_M = 0.0` to `RIVHGT_INCREMENT_M = 3.0`.

**Step 3 — run the script**

Save the file, then run the script from the Tutorial03 folder:

```bash
cd "${cmf_root}"
cd tutorial/tutorial03_deepen_river_channels
python s01_prepare_map.py
```

<details>
<summary>Expected output</summary>

```text
[SUCCESS] Wrote .../tutorial/tutorial03_deepen_river_channels/input/map/rivhgt_deep.nc
[SUCCESS] Shape=(120, 80); valid=6566; missing=3034
[CHECK] Source SHA-256: be3f737dff56f3f18d07f880a44c7561827ff7bd4ffad9463fb6e7dea424bb5e
[CHECK] Output SHA-256: ...
[CHECK] +3.0 m on valid cells; missing mask, grid, and dtype preserved.
```

</details>

<br>

**Step 4 — read the output**

The script wrote `input/map/rivhgt_deep.nc` with the same 6,566 river cells (`valid`) and 3,034 cells without a river (`missing`). Every river cell is 3.0 m deeper, and cells without a river are unchanged. The source checksum (`Source SHA-256`) is computed before and after writing: it did not change, so the shared map is untouched.

**Troubleshooting:** [Edit RIVHGT_INCREMENT_M to 3.0](appendices/tutorial03_troubleshooting.md#valueerror-edit-rivhgt_increment_m-to-30-before-creating-the-approved-3-m-map) · [Output already exists](appendices/tutorial03_troubleshooting.md#fileexistserror-output-already-exists-use---force-to-replace)

### Learning Check

- [ ] I can name the line I changed, the file the script wrote, and the check that shows the shared map is unchanged.

## 4. Create and run the two experiments

**How does an experiment choose its channel-depth map, and how do you make a second experiment?**

**Step 1 — print the experiment settings**

```bash
cd "${cmf_root}"
cd tutorial/tutorial03_deepen_river_channels
sed -n 18,20p s02_run_control.sh
```

<details>
<summary>Expected output</summary>

```text
# Experiment settings: the only two lines that differ between experiments.
PROJ="control"
RIVHGT="$MAP_NC/rivhgt.nc"
```

</details>

<br>

`PROJ` names the run and its output folder, `out/control/`. `RIVHGT` is the channel-depth map; the script writes it into the model's settings file (the namelist) as `CRIVHGT`.

**Step 2 — copy the Control script**

```bash
cd "${cmf_root}"
cd tutorial/tutorial03_deepen_river_channels
cp s02_run_control.sh s03_run_deep_channel.sh
```

**Step 3 — edit the copy**

Open `s03_run_deep_channel.sh` in your text editor. On line 19, change `PROJ="control"` to `PROJ="deep_channel"`. On line 20, change `RIVHGT="$MAP_NC/rivhgt.nc"` to `RIVHGT="$SCRIPT_DIR/input/map/rivhgt_deep.nc"`.

**Step 4 — compare the two scripts**

Save the file, then compare it with the Control script:

```bash
cd "${cmf_root}"
cd tutorial/tutorial03_deepen_river_channels
diff s02_run_control.sh s03_run_deep_channel.sh
```

<details>
<summary>Expected output</summary>

```text
19,20c19,20
< PROJ="control"
< RIVHGT="$MAP_NC/rivhgt.nc"
---
> PROJ="deep_channel"
> RIVHGT="$SCRIPT_DIR/input/map/rivhgt_deep.nc"
```

</details>

<br>

Only lines 19–20 differ, so the two runs share every other setting.

**Step 5 — run Control**

```bash
cd "${cmf_root}"
cd tutorial/tutorial03_deepen_river_channels
sh s02_run_control.sh
```

<details>
<summary>Expected output</summary>

```text
[STEP] Running control with CRIVHGT=.../map/mekong_15min/netcdf/rivhgt.nc
[SUCCESS] control completed in ...s; outputs are under .../tutorial/tutorial03_deepen_river_channels/out/control
```

</details>

<br>

The run took 43 s in the recorded run.

**Step 6 — run Deep Channel**

```bash
cd "${cmf_root}"
cd tutorial/tutorial03_deepen_river_channels
sh s03_run_deep_channel.sh
```

<details>
<summary>Expected output</summary>

```text
[STEP] Running deep_channel with CRIVHGT=.../tutorial/tutorial03_deepen_river_channels/input/map/rivhgt_deep.nc
[SUCCESS] deep_channel completed in ...s; outputs are under .../tutorial/tutorial03_deepen_river_channels/out/deep_channel
```

</details>

<br>

**Step 7 — compare the two namelists**

Each run saved the namelist it used. Compare them:

```bash
cd "${cmf_root}"
cd tutorial/tutorial03_deepen_river_channels
diff out/control/input_cmf_2000.nam out/deep_channel/input_cmf_2000.nam
```

<details>
<summary>Expected output</summary>

```text
42c42
< CRIVHGT = ".../map/mekong_15min/netcdf/rivhgt.nc"
---
> CRIVHGT = ".../tutorial/tutorial03_deepen_river_channels/input/map/rivhgt_deep.nc"
48c48
< CRESTDIR = ".../tutorial/tutorial03_deepen_river_channels/out/control/"
---
> CRESTDIR = ".../tutorial/tutorial03_deepen_river_channels/out/deep_channel/"
68c68
< COUTDIR = ".../tutorial/tutorial03_deepen_river_channels/out/control/"
---
> COUTDIR = ".../tutorial/tutorial03_deepen_river_channels/out/deep_channel/"
```

</details>

<br>

The runs differ in the channel-depth map (`CRIVHGT`) and in where they write restart files (`CRESTDIR`) and output (`COUTDIR`). Physics, period, and runoff are the same.

**Troubleshooting:** [Outputs already exist](appendices/tutorial03_troubleshooting.md#error-outputs-already-exist-in--use---force-to-replace-this-experiments-known-outputs)

### Learning Check

- [ ] I can explain why `PROJ` must change as well as `RIVHGT`.
- [ ] I can say what the three differing namelist lines show about the two runs.

## 5. Make the analysis data and figures

**What do the analysis scripts calculate, and where do they save them?**

**Step 1 — check that the two runs match**

```bash
cd "${cmf_root}"
cd tutorial/tutorial03_deepen_river_channels
python a01_analyze_outputs.py --validate-only
```

<details>
<summary>Expected output</summary>

```text
[SUCCESS] Outputs aligned: 366 daily records (2000 leap year), 80x120 grid.
[CHECK] First/last interval-end time: 2000-01-02 00:00:00 / 2001-01-01 00:00:00
[CHECK] Provisional Phnom Penh cell: ix=60, iy=94; event=2000-09-21
[SITE:PROVISIONAL] Vientiane: (102.625E, 17.875N), distance~6.1 km
[SITE:PROVISIONAL] Phnom Penh: (104.875E, 11.625N), distance~9.4 km
[SITE:PROVISIONAL] Can Tho: (105.875E, 10.125N), distance~11.3 km
```

</details>

<br>

Each output time marks the end of its day: 2000-01-02 00:00 holds 1 January. The script picked three provisional sites, the river cell nearest each city, and the **flood day**, 21 September 2000: the day Control's water surface is highest at Phnom Penh.

**Step 2 — write the analysis data**

```bash
cd "${cmf_root}"
cd tutorial/tutorial03_deepen_river_channels
python a01_analyze_outputs.py
```

<details>
<summary>Expected output</summary>

```text
[SUCCESS] Wrote analysis summaries, provisional sites/event, regional area series, and event difference map.
[EVENT:PROVISIONAL] {'selection_status': 'provisional; researcher review required', ...}
[REGION:PROVISIONAL] Cell-center box: 104.0-108.0E, 8.0-13.0N; boundary-crossing catchments assigned by center.
```

</details>

<br>

The script saved its data in `out/analysis/`, so the figures can be redrawn without recalculating. It also added up flooding over **the delta study area**: the catchments whose cell centres lie in 104–108°E, 8–13°N.

**Step 3 — make the one-minute flood maps**

```bash
cd "${cmf_root}"
cd tutorial/tutorial03_deepen_river_channels
sh a02_downscale_event.sh
```

<details>
<summary>Expected output</summary>

```text
[STEP] Building existing downscaler with gfortran
...
[SUCCESS] Derived flddph=max(rivdph-rivhgt,0) for 2000-09-22 00:00:00
...
[CHECK] cells=129600; assigned=95543; min=0 m; max=17.5362 m; bytes=518400
[SUCCESS] control downscaling output: .../out/downscaling/control/flddph_1min_provisional.bin
...
[CHECK] cells=129600; assigned=95543; min=0 m; max=16.0039 m; bytes=518400
[SUCCESS] deep_channel downscaling output: .../out/downscaling/deep_channel/flddph_1min_provisional.bin
[WARNING] Reference-point, event, and regional-area choices remain provisional pending researcher review.
```

</details>

<br>

For the flood day, the script took each cell's flood depth, the water depth above the bank top (`max(rivdph − rivhgt, 0)`), and spread it over a one-minute terrain map for 102–108°E, 9–15°N. The compiler warnings are expected.

**Step 4 — draw the figures**

```bash
cd "${cmf_root}"
cd tutorial/tutorial03_deepen_river_channels
python v01_plot_results.py
```

<details>
<summary>Expected output</summary>

```text
[SUCCESS] Wrote .../out/figures/tutorial03_fig01_channel_depth_change.png
[SUCCESS] Wrote .../out/figures/tutorial03_fig02_control_flood_day.png
[SUCCESS] Wrote .../out/figures/tutorial03_fig03_river_through_time.png
[SUCCESS] Wrote .../out/figures/tutorial03_fig04_flooded_area.png
[SUCCESS] Wrote .../out/figures/tutorial03_fig05_flood_day_differences.png
[SUCCESS] Wrote .../out/figures/tutorial03_fig06_one_minute_flood_depth.png
```

</details>

<br>

**Troubleshooting:** [Run a01 first](appendices/tutorial03_troubleshooting.md#error-run-a01_analyze_outputspy-first-to-select-the-event)

### Learning Check

- [ ] I can name the file I would open to redraw Figure 4 without recalculating.

## 6. Figure 1: the channel-depth change

**Where did the channels get deeper?**

Figure 1 checks the map you made before looking at any run.

<img src="appendices/reference_figures/tutorial03_fig01_channel_depth_change.png" width="750" alt="Figure 1: channel depth in Control and Deep Channel, and the difference">

*Figure 1. Channel depth (m) over the whole Mekong map, 90–110°E, 5–35°N. Left: Control; middle: Deep Channel, on the same colour scale (1st to 99th percentile of Control). Right: Deep Channel minus Control, blue to red from −3 m to +3 m. White: no river.*

Your own figure is `out/figures/tutorial03_fig01_channel_depth_change.png`; compare it with Figure 1.

Every one of the 6,566 river cells is 3.0 m deeper, and cells without a river are unchanged. Control's channels are 1.00 m to 10.85 m deep, with 77% at the 1 m minimum; Deep Channel's are 4.00 m to 13.85 m.

### Learning Check

- [ ] I can explain why the right-hand panel is a single colour wherever there is a river.

## 7. Figure 2: Control on the flood day

**What does the river look like in Control on the flood day?**

Figure 2 shows the four outputs of one run on one day, before comparing the runs.

<img src="appendices/reference_figures/tutorial03_fig02_control_flood_day.png" width="750" alt="Figure 2: Control discharge, water depth, water-surface elevation, and flooded fraction on the flood day">

*Figure 2. Control on the flood day, 21 September 2000, over the whole map. Top left: discharge (m³/s), the mean over the day. Top right: water depth (m). Bottom left: water-surface elevation (m above sea level). Bottom right: flooded fraction (0 to 1). The other three are values at the end of the day. Colour scales run from the 1st to the 99th percentile, and from 0 to 1 for flooded fraction.*

Your own figure is `out/figures/tutorial03_fig02_control_flood_day.png`; compare it with Figure 2.

On the flood day, discharge in Control reaches 62,700 m³/s and water depth 27.8 m. Most catchments have little flooding: the median flooded fraction is 0.001, and only 2% of river cells are more than half flooded.

### Learning Check

- [ ] I can explain why the water-surface panel looks like a map of terrain height.

## 8. Figure 3: the river through the year

**Why does the water surface drop by less than 3 m in the lower basin?**

Figure 3 follows both runs through 2000 at three places along the river: Vientiane upstream, Phnom Penh, and Can Tho near the sea.

<img src="appendices/reference_figures/tutorial03_fig03_river_through_time.png" width="750" alt="Figure 3: discharge, water depth, and water-surface elevation through 2000 at three sites, Control and Deep Channel">

*Figure 3. Daily values through 2000 at the three provisional sites: Vientiane (top row), Phnom Penh (middle), Can Tho (bottom). Columns: discharge (m³/s), water depth (m), water-surface elevation (m above sea level). Blue: Control; orange: Deep Channel. Each panel has its own vertical scale.*

Your own figure is `out/figures/tutorial03_fig03_river_through_time.png`; compare it with Figure 3.

Deepening a channel lowers its bed; the water surface drops by the bed's drop minus any gain in water depth. At Vientiane, discharge is the same in both runs (5,055 m³/s yearly mean), the water is only 0.09 m deeper, and the surface is 2.91 m lower: almost the full 3 m.

Downstream the water gets deeper instead. Over the year it is 2.43 m deeper at Phnom Penh and 2.74 m deeper at Can Tho, so the surface is only 0.57 m and 0.26 m lower. At Can Tho, yearly mean discharge is also 2,269 m³/s (24.5%) higher in Deep Channel.

**Check the numbers — the three sites**

This command prints the yearly mean change at each site, and both runs at Phnom Penh on the flood day, from `out/analysis/provisional_timeseries.csv`:

```bash
cd "${cmf_root}"
cd tutorial/tutorial03_deepen_river_channels
python - <<'EOF'
import pandas as pd
t = pd.read_csv("out/analysis/provisional_timeseries.csv")
for site, g in t.groupby("site", sort=False):
    depth = (g.deep_channel_rivdph - g.control_rivdph).mean()
    surface = (g.deep_channel_sfcelv - g.control_sfcelv).mean()
    print(f"{site}: water depth {depth:+.2f} m, water surface {surface:+.2f} m (yearly mean change)")
pp = t[(t.site == "Phnom Penh") & (t.represented_day == "2000-09-21")].iloc[0]
print(f"Phnom Penh, flood day: water depth {pp.control_rivdph:.2f} m -> {pp.deep_channel_rivdph:.2f} m, "
      f"water surface {pp.control_sfcelv:.2f} m -> {pp.deep_channel_sfcelv:.2f} m")
EOF
```

- How much deeper is the water at Phnom Penh on the flood day, and how much lower is the surface?
- Does the change in surface equal the change in water depth minus 3 m?

<details>
<summary>Check your answer</summary>

```text
Vientiane: water depth +0.09 m, water surface -2.91 m (yearly mean change)
Phnom Penh: water depth +2.43 m, water surface -0.57 m (yearly mean change)
Can Tho: water depth +2.74 m, water surface -0.26 m (yearly mean change)
Phnom Penh, flood day: water depth 19.95 m -> 22.33 m, water surface 12.50 m -> 11.88 m
```

The water is 2.38 m deeper and the surface 0.62 m lower: 2.38 m − 3 m = −0.62 m. The same holds for the yearly means at all three sites.

</details>

<br>

**Open question — why the water gets deeper near the sea**

The runs show that the water gets deeper downstream, but not why. What would you compare to find out?

<details>
<summary>Think about it, then open</summary>

These two runs differ only in channel depth, so they cannot separate possible causes, such as the water level further downstream or water moving between branches. A run that deepens only part of the river would help.

</details>

<br>

### Learning Check

- [ ] I can explain, using `sfcelv = elevtn − rivhgt + rivdph` and Figure 3, why the surface drops by almost 3 m at Vientiane but by about 0.6 m at Phnom Penh.
- [ ] I can explain why the three sites are labelled provisional.

## 9. Figure 4: flooded area in the delta study area

**How much less land floods with deeper channels, and when?**

Flooded fraction is the share of one catchment under water, and catchments differ in size, so only areas can be added up: the fraction times the catchment area (`ctmare`) gives the flooded area of each catchment.

<img src="appendices/reference_figures/tutorial03_fig04_flooded_area.png" width="750" alt="Figure 4: flooded fraction and flooded area on the flood day, and flooded area in the delta study area through 2000">

*Figure 4. Top row: flooded fraction (0 to 1) on the flood day in Control (left) and Deep Channel (right). Middle row: each catchment's flooded area (km²) on the flood day. The dashed box is the delta study area, 104–108°E, 8–13°N. Bottom: flooded area of the delta study area (km²) on each day of 2000; blue: Control, orange: Deep Channel.*

Your own figure is `out/figures/tutorial03_fig04_flooded_area.png`; compare it with Figure 4.

Deeper channels reduce flooding in the delta study area on 355 of the 366 days of 2000, but they do not remove it. On the flood day, 38,149 km² is flooded in Control and 34,383 km² in Deep Channel, 9.9% less over the 210 catchments. The difference is largest after the peak: in November the flooded area is 8,192 km² smaller on average, and in December 7,090 km².

**Check the numbers — flooded area**

This command prints the flood-day areas and the mean change in each month, from `out/analysis/provisional_flooded_area.csv`:

```bash
cd "${cmf_root}"
cd tutorial/tutorial03_deepen_river_channels
python - <<'EOF'
import pandas as pd
a = pd.read_csv("out/analysis/provisional_flooded_area.csv")
day = a[a.represented_day == "2000-09-21"].iloc[0]
print(f"Flood day: Control {day.control_flooded_area_km2:.0f} km2, Deep Channel {day.deep_channel_flooded_area_km2:.0f} km2")
month = pd.to_datetime(a.represented_day).dt.strftime("%b")
change = a.groupby(month, sort=False).deep_minus_control_km2.mean()
print("Monthly mean change (km2):", ", ".join(f"{m} {v:.0f}" for m, v in change.items()))
EOF
```

- In which month is the difference largest?
- How does that month compare with the flood day in Figure 4's bottom panel?

<details>
<summary>Check your answer</summary>

```text
Flood day: Control 38149 km2, Deep Channel 34383 km2
Monthly mean change (km2): Jan -2, Feb -14, Mar -12, Apr -13, May -29, Jun -824, Jul -3761, Aug -4379, Sep -4139, Oct -5636, Nov -8192, Dec -7090
```

November, with 8,192 km² less on average: two months after the flood day, while the flooded area is falling in both runs.

</details>

<br>

### Learning Check

- [ ] I can explain why flooded fraction is converted to area before adding up the delta study area.

## 10. Figure 5: differences on the flood day

**Where do the two runs differ on the flood day?**

Figure 5 maps Deep Channel minus Control for all four outputs on the flood day.

<img src="appendices/reference_figures/tutorial03_fig05_flood_day_differences.png" width="750" alt="Figure 5: Deep Channel minus Control on the flood day for discharge, water depth, water-surface elevation, and flooded fraction">

*Figure 5. Deep Channel minus Control on the flood day, 21 September 2000, over the whole map. Top left: discharge (m³/s); top right: water depth (m); bottom left: water-surface elevation (m); bottom right: flooded fraction. Red: higher in Deep Channel; blue: lower. Each colour scale is capped at the 98th percentile of the absolute change, given in its label.*

Your own figure is `out/figures/tutorial03_fig05_flood_day_differences.png`; compare it with Figure 5.

The water surface is lower in 98% of the 3,453 river cells, with a median change of −3.00 m; in 20% of cells it dropped by less than 1 m, where the water depth rose by more than 2 m. Flooded fraction falls in 67% of cells and is nowhere more than 0.009 higher; the catchments with any flooding fall from 2,328 to 1,030. Discharge rises most at the Can Tho cell (+6,547 m³/s) and falls most at 105.875°E, 13.125°N (−5,011 m³/s).

### Learning Check

- [ ] I can use the water-depth panel to say where the surface drops by close to 3 m and where by much less.

## 11. Figure 6: flood depth on the one-minute map

**What does the one-minute map add?**

Figure 6 spreads each catchment's flood depth on the flood day over one-minute terrain, so the flooded land shows its shape.

<img src="appendices/reference_figures/tutorial03_fig06_one_minute_flood_depth.png" width="750" alt="Figure 6: one-minute flood depth on the flood day in Control and Deep Channel">

*Figure 6. Flood depth (m) on a one-minute grid, 102–108°E, 9–15°N, on the flood day, 21 September 2000. Left: Control; right: Deep Channel, on the same colour scale (0 m to the 98th percentile of both). Grey: no value.*

Your own figure is `out/figures/tutorial03_fig06_one_minute_flood_depth.png`; compare it with Figure 6.

Both runs cover the same 95,543 one-minute pixels; Deep Channel floods 21,926 of them, 7.3% fewer than Control's 23,645. The deepest flood falls from 17.54 m to 16.00 m, and the mean depth of flooded pixels from 2.66 m to 2.39 m.

### Learning Check

- [ ] I can explain why the one-minute map is not a finer model run.

## 12. Summary and open questions

- Read how the map tools set each channel's depth.
- Made a Deep Channel map with every channel 3 m deeper, leaving the shared map unchanged.
- Created the Deep Channel experiment by changing two lines of the Control script.
- Ran both experiments for 2000 and drew six figures.
- Found that the water surface drops by up to 3 m, but by much less where the water gets deeper, and that flooded area falls but does not disappear.

Open questions:

- Why does the water get deeper near the sea when the channels are deepened? (Section 8)
- Where does the extra discharge at Can Tho come from? (Sections 8 and 10)
- Would another choice of site cells, flood day, or study area change the results? (Section 5)
- How would a realistic change, such as deepening one reach, compare with +3 m everywhere? (Section 3)
