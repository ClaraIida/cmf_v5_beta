# Tutorial03: Deepen every river channel by 3 m and compare the river and floods

In this tutorial, you make every river channel in the Mekong map 3 m deeper. You run the model for 2000 with each map. Then you compare the two runs in Figures 2 to 7.

> This version of the manual shows the approved figures, so you can read it without running the model. The [main manual](tutorial03_manual.md) shows the figures your own run makes.

By the end of Tutorial03 you will be able to:

- Explain where the starting depth of each river channel comes from.
- Make a river-depth map with every channel 3 m deeper, without a change to the shared map.
- Make a second experiment from a copy of the Original Channel run script.
- Check that the two experiments differ only in the river-depth map.
- Compare the drop in water surface elevation with the 3 m deepening, from upstream to near the river mouth.
- Explain how deeper channels change the flooded area.

Contents:

1. [Set up the terminal](#1-set-up-the-terminal)
2. [Read the river-depth map](#2-read-the-river-depth-map)
3. [Deepen the river channels](#3-deepen-the-river-channels)
4. [Run both experiments](#4-run-both-experiments)
5. [Analyse and plot the runs](#5-analyse-and-plot-the-runs)
6. [Compare channel depth](#6-compare-channel-depth)
7. [Follow the water surface elevation](#7-follow-the-water-surface-elevation)
8. [Map the flood day](#8-map-the-flood-day)
9. [Measure flooding in the delta](#9-measure-flooding-in-the-delta)
10. [Summary and open questions](#10-summary-and-open-questions)

## Appendices

The appendices are in `appendices/`.

| Appendix | Read it when you want to know… |
| --- | --- |
| [Scripts](appendices/tutorial03_scripts.md) | which script does each step, and what it reads and writes |
| [Reference figures](appendices/tutorial03_reference_figures.md) | what a figure must look like, if yours is missing or looks different |
| [Troubleshooting](appendices/tutorial03_troubleshooting.md) | what to do if a script stops with a message, or if your results look different |

The [shared glossary](../glossary.md) explains the technical terms.

All results are **simulated**. They show how the model responds to deeper channels for one year, 2000, from empty rivers. They do not show how the real Mekong responds.

In the expected output, `...` shows lines that the manual does not show. It also shows parts that are different on your computer, for example paths, user names, and times.

## 1. Set up the terminal

You need the model with NetCDF support and the Python environment from [Tutorial01](../tutorial01-get_started/) and [Tutorial02](../tutorial02-mekong_netcdf_4exp/).

At the repository root, set `cmf_root` and `t03` (the Tutorial03 folder). Then start the Python environment:

```bash
pwd
cmf_root="$(pwd)"
t03="${cmf_root}/tutorial/tutorial03_river_depth_sensitivity"
source .venv/bin/activate
```

`cmf_root` and `t03` exist only in this terminal. If you open a new terminal, set them again.

| Experiment (`PROJ`) | Script | Difference from the Original Channel |
| --- | --- | --- |
| Original Channel (`control`) | `s02_run_control.sh` | — |
| Deep Channel (`deep_channel`) | `s03_run_deep_channel.sh`, which you make | every river channel 3 m deeper |

Keep these questions in mind. Section 10 answers them. After you make every channel 3 m deeper:

- Which output changes the most: discharge, water surface elevation, or flooded area?
- Which output changes the least?

## 2. Read the river-depth map

**How deep is each channel at the start, and where does that depth come from?**

In CaMa-Flood, every river cell has a channel. The river-depth map gives the depth of each channel. The map tools calculate each depth from the long-term mean discharge of the river. The settings are in `map/tools/script_params/s01-channel_params.sh`:

```sh
# Channel cross-sections use H=max(HMIN,HC*Q**HP+HO) and W=max(WMIN,WC*Q**WP+WO), in m.
HC=0.1    # Depth coefficient [m/(m3/s)^HP].
HP=0.50   # Depth power-law exponent (dimensionless).
HO=0.00   # Depth offset [m].
HMIN=1.0  # Minimum channel depth [m].
```

`H` is the channel depth, and `Q` is the long-term mean discharge. A river with more water gets a deeper channel: 0.1 × √Q. The minimum depth is 1.0 m.

Do not mix up the channel depth and the water depth:

- The channel depth is the distance from the bank top down to the bed. The river-depth map sets it, and it does not change during a run. You change it.
- The water depth is the distance from the bed up to the water surface. The model calculates it every time step. You read it.

When you add 3 m to the channel depth, the bed goes down by 3 m. The bank top stays at the same height. The model then measures the water depth from the lower bed.

Figure 1 shows one channel across the river. It shows the two depths and the lower bed of the Deep Channel.

<img src="appendices/reference_figures/tutorial03_diagram01_channel_cross_section.svg" width="720" alt="Figure 1: a river channel across the river, showing the bank top, the bed, channel depth from bank top to bed, water depth from bed to water surface, and the Deep Channel bed 3 m lower">

*Figure 1. One river channel across the river, in the Original Channel and the Deep Channel. The dashed orange line is the Deep Channel bed.*

**Find the river-depth map**

List the map files in `map/mekong_15min/netcdf/`:

- Which file holds the channel depths?
- Which file holds the long-term mean discharge that the map tools use for these depths?

<details>
<summary>Check your answer</summary>

```bash
cd "${cmf_root}"
cd map/mekong_15min/netcdf
pwd
ls -lhF
```

```text
.../map/mekong_15min/netcdf
├── ...
├── outclm.nc
├── ...
├── rivhgt.nc
├── rivhgt_inf.nc
└── ...
```

`rivhgt.nc` holds the channel depths. `outclm.nc` holds the long-term mean discharge.

</details>

<br>

**Step 1 — run the script before you change it**

`s01_prepare_map.py` reads the shared map and makes the deeper copy. Run it once from the Tutorial03 folder:

```bash
cd "${t03}"
python s01_prepare_map.py
```

<details>
<summary>Expected output</summary>

```text
[MAP] Shared river-depth map: .../map/mekong_15min/netcdf/rivhgt.nc
[MAP] Variable: rivhgt (river-channel depth), units: m
[MAP] River cells: 6566 cells; at the 1.0 m minimum: 5031 cells
[MAP] Median depth: 1.00 m; largest depth: 10.85 m
[MAP] The five deepest channels:
[MAP]   106.375°E, 9.625°N: 10.85 m
[MAP]   106.125°E, 9.875°N: 10.85 m
[MAP]   105.875°E, 9.875°N: 10.85 m
[MAP]   105.875°E, 10.125°N: 10.84 m
[MAP]   105.625°E, 10.125°N: 10.83 m

[STOP] RIVHGT_INCREMENT_M is 0.0 m. Set it to 3.0 in s01_prepare_map.py, save the file, and run the script again.
```

</details>

<br>

The script printed data about the shared map. 5,031 of the 6,566 river cells have the 1.0 m minimum depth. The deepest channels (10.83 m to 10.85 m) are near the river mouth. The script did not write a file, because the deepening is still 0.0 m.

**Open question — the 1 m minimum**

Why do the map tools give every channel a depth of 1.0 m or more?

<details>
<summary>Think about it, then open</summary>

Without the minimum, a stream with 1 m³/s gets a channel of only 0.1 m depth. Even a little extra water then spills onto the floodplain. The 1.0 m is a setting, not a measured depth, so it partly decides when small rivers flood. This run does not test which minimum is correct for the small rivers of the Mekong.

</details>

### Learning Check

- [ ] I can explain why most channels are 1.0 m deep but those near the river mouth are 10.8 m, using the map tools' settings.
- [ ] I can explain the difference between the channel depth and the water depth, using Figure 1.

## 3. Deepen the river channels

The script writes the Deep Channel river-depth map as a new file in the `input/map/` folder of the tutorial. The shared map, which all tutorials and runs use, does not change.

**Step 1 — set the deepening**

Open `s01_prepare_map.py` (in the Tutorial03 folder) in your text editor. On line 26, change `RIVHGT_INCREMENT_M = 0.0` to `RIVHGT_INCREMENT_M = 3.0`:

```python
RIVHGT_INCREMENT_M = 3.0
```

**Step 2 — make the Deep Channel river-depth map**

Save the file. Then run the script from the Tutorial03 folder:

```bash
cd "${t03}"
python s01_prepare_map.py
```

<details>
<summary>Expected output</summary>

```text
[MAP] Shared river-depth map: .../map/mekong_15min/netcdf/rivhgt.nc
...

[SUCCESS] Wrote .../tutorial/tutorial03_river_depth_sensitivity/input/map/rivhgt_deep.nc
[SUCCESS] Shape=(120, 80); river cells=6566; missing=3034
[CHECK] Shared map SHA-256 (unchanged): be3f737dff56f3f18d07f880a44c7561827ff7bd4ffad9463fb6e7dea424bb5e
[CHECK] New map SHA-256: 55cf9a0b8a02fac9aa6f3c80419af9f82fe15113c6438c7e7311a9ef04cd758e
[CHECK] +3.0 m in every river cell; missing cells, grid, and data type unchanged.
```

</details>

<br>

The script wrote the Deep Channel river-depth map, `input/map/rivhgt_deep.nc`. It added 3.0 m to all 6,566 river cells. The SHA-256 checksum (a fingerprint of the file contents) of the shared map is the same as before, so the shared map did not change.

**Think about it — add 3 m to the map, or to the formula?**

You can also put the 3 m into the map tools' formula, as `HO=3.0`. The formula adds `HO` before it applies the 1.0 m minimum. For a river with a long-term mean discharge of 25 m³/s:

- Which channel depth does the map edit give?
- Which channel depth does `HO=3.0` give?

<details>
<summary>Check your answer</summary>

4.0 m and 3.5 m. The formula gives 0.1 × √25 = 0.5 m, and the minimum increases this to 1.0 m. The map edit adds 3 m after the minimum: 1.0 m + 3.0 m = 4.0 m. `HO=3.0` adds 3 m before the minimum: 0.5 m + 3.0 m = 3.5 m. Most Mekong channels have the minimum depth, so the choice matters. A change to the formula also changes the shared map.

</details>

<br>

**Troubleshooting:** [the script stops with `[STOP] RIVHGT_INCREMENT_M is 0.0 m`](appendices/tutorial03_troubleshooting.md#the-script-stops-with-stop-rivhgt_increment_m-is-00-m)

### Learning Check

- [ ] I can make a deeper river-depth map from the shared map (edit `RIVHGT_INCREMENT_M` in `s01_prepare_map.py`, run it, find the `[SUCCESS] Wrote` line).
- [ ] I can explain how I know that the shared river-depth map did not change, using the script's `[CHECK]` lines.

## 4. Run both experiments

`s02_run_control.sh` runs the Original Channel. The user settings at the top of the script hold two lines that you change:

- `PROJ`, the experiment name. It also gives the name of the output folder, `out/<PROJ>/`.
- `RIVHGT`, the river-depth map. The script gives this map to the model.

The Deep Channel is a copy of the script with these two lines changed.

**Step 1 — copy the Original Channel run script**

```bash
cd "${t03}"
cp s02_run_control.sh s03_run_deep_channel.sh
```

**Step 2 — edit the copy**

Open `s03_run_deep_channel.sh` (in the Tutorial03 folder) in your text editor.

**Required:**

1. On line 16, change the experiment name:

   ```sh
   PROJ="deep_channel"
   ```

2. On line 19, change the river-depth map:

   ```sh
   RIVHGT="$SCRIPT_DIR/input/map/rivhgt_deep.nc"
   ```

Save the file.

**Step 3 — compare the two run scripts**

`diff` (short for "difference") prints only the lines that are different in two files:

```bash
cd "${t03}"
diff s02_run_control.sh s03_run_deep_channel.sh
```

<details>
<summary>Expected output</summary>

```text
16c16
< PROJ="control"
---
> PROJ="deep_channel"
19c19
< RIVHGT="$CMF_BASE/map/mekong_15min/netcdf/rivhgt.nc"
---
> RIVHGT="$SCRIPT_DIR/input/map/rivhgt_deep.nc"
```

</details>

<br>

Only the experiment name and the river-depth map are different, so all differences between the two runs come from the deeper channels.

**Step 4 — run the Original Channel (`control`)**

Both experiments run from 1 January 2000 to 1 January 2001. Both start with empty rivers (a cold start). On the test computer, each run took 113 s to 389 s.

```bash
cd "${t03}"
bash s02_run_control.sh
```

<details>
<summary>Expected output</summary>

```text

[STEP 1/1] Running control with CRIVHGT=.../map/mekong_15min/netcdf/rivhgt.nc

[SUCCESS] control completed in 113 s; outputs are in .../tutorial/tutorial03_river_depth_sensitivity/out/control
```

</details>

<br>

**Step 5 — run the Deep Channel (`deep_channel`)**

```bash
cd "${t03}"
bash s03_run_deep_channel.sh
```

<details>
<summary>Expected output</summary>

```text

[STEP 1/1] Running deep_channel with CRIVHGT=.../tutorial/tutorial03_river_depth_sensitivity/input/map/rivhgt_deep.nc

[SUCCESS] deep_channel completed in 153 s; outputs are in .../tutorial/tutorial03_river_depth_sensitivity/out/deep_channel
```

</details>

<br>

**Step 6 — list the Original Channel output**

```bash
cd "${t03}"
ls -lhF out/control
```

<details>
<summary>Expected output</summary>

```text
total 110M
-rwxr-xr-x 1 ... 634K ... MAIN_cmf*
-rw-r--r-- 1 ...    0 ... console_2000.log
-rw-r--r-- 1 ... 2.0K ... input_cmf.nam
-rw-r--r-- 1 ... 2.0K ... input_cmf_2000.nam
-rw-r--r-- 1 ...  46M ... log_CaMa.txt
-rw-r--r-- 1 ...  46M ... log_CaMa_2000.txt
-rw-r--r-- 1 ...   94 ... mapdata.txt
-rw-r--r-- 1 ... 3.0M ... o_fldfrc2000.nc
-rw-r--r-- 1 ... 5.2M ... o_outflw2000.nc
-rw-r--r-- 1 ... 5.0M ... o_rivdph2000.nc
-rw-r--r-- 1 ... 4.9M ... o_sfcelv2000.nc
-rw-r--r-- 1 ... 134K ... restart2001010100.nc
-rw-r--r-- 1 ...   36 ... run_time_2000.log
```

</details>

<br>

The four `o_…2000.nc` files hold the daily values of four outputs:

- `outflw`: discharge (m³/s).
- `rivdph`: water depth (m).
- `sfcelv`: water surface elevation (m). This is the height of the water surface above sea level.
- `fldfrc`: flooded fraction (0 to 1).

**Open question — a year that starts with empty rivers**

Both runs start with empty rivers on 1 January 2000. Why can the first months of 2000 mix the start-up with the effect of the deeper channels?

<details>
<summary>Think about it, then open</summary>

From the same empty start, the deeper channels need more water before they are full. So the early differences between the runs mix this filling with the effect of the deeper channels. This run does not show how long the start-up has an effect.

</details>

<br>

**Troubleshooting:** [a run stops with `[ERROR] Outputs already exist`](appendices/tutorial03_troubleshooting.md#a-run-stops-with-error-outputs-already-exist)

### Learning Check

- [ ] I can make an experiment that is different from the Original Channel only in the river depth (copy `s02_run_control.sh`, edit `PROJ` and `RIVHGT`, check with `diff`).
- [ ] I can explain why the copy must change `PROJ` and `RIVHGT`, using the two output folders.

## 5. Analyse and plot the runs

**Step 1 — compare the two experiments**

`a01_analyze_outputs.py` reads both experiments. It saves the data for the figures in `out/analysis/`.

```bash
cd "${t03}"
python a01_analyze_outputs.py
```

<details>
<summary>Expected output</summary>

```text
[SUCCESS] Both experiments read: 366 daily records each for 2000.
[POINT] Vientiane: model cell 102.625°E, 17.875°N (6.1 km away)
[POINT] Phnom Penh: model cell 104.875°E, 11.625°N (9.4 km away)
[POINT] Can Tho: model cell 105.875°E, 10.125°N (11.3 km away)
[FLOOD DAY] 21 September 2000: the Original Channel water surface elevation at Phnom Penh is highest that day (12.50 m).
[AREA] Delta study area 104–108°E, 8–13°N: 210 cells
[SUCCESS] Wrote .../tutorial/tutorial03_river_depth_sensitivity/out/analysis/three_points.nc, flooded_area.nc, and flood_day_differences.nc
```

</details>

<br>

The script read all days of 2000 in each experiment. It took the river data at three points from the nearest model cells.

The script also selected the flood day, 21 September 2000. On this day, the Original Channel water surface elevation at Phnom Penh is the highest of the year (12.50 m). The sections below compare the two experiments on this day.

| Point | Model cell | Distance from the place to the cell centre | Position on the river |
| --- | --- | --- | --- |
| Vientiane | 102.625°E, 17.875°N | 6.1 km | upstream, about 1,685 km from the river mouth |
| Phnom Penh | 104.875°E, 11.625°N | 9.4 km | the Tonle Sap river joins here, and the river divides for the first time; about 325 km from the river mouth |
| Can Tho | 105.875°E, 10.125°N | 11.3 km | in the delta, about 91 km from the river mouth |

Figure 3, in Section 7, shows the three points on a map.

**Step 2 — draw the flood depth again at a finer resolution**

`s04_downscale_event.sh` puts the flood depth of each experiment on the flood day onto 1-minute land heights. This method is "downscaling".

```bash
cd "${t03}"
bash s04_downscale_event.sh
```

<details>
<summary>Expected output</summary>

```text

[STEP] Compiling the downscaler with gfortran
...

[STEP 1/2] Downscaling control over 102-108°E, 9-15°N
[SUCCESS] control: flood depth above the bank on 21 September 2000, 3453 cells, 0.00 m to 18.09 m
...
[CHECK] 129600 pixels; 95543 assigned; flood depth 0.00 m to 17.54 m
[SUCCESS] control: .../tutorial/tutorial03_river_depth_sensitivity/out/downscaling/control/flddph_1min.bin

[STEP 2/2] Downscaling deep_channel over 102-108°E, 9-15°N
[SUCCESS] deep_channel: flood depth above the bank on 21 September 2000, 3453 cells, 0.00 m to 16.00 m
...
[CHECK] 129600 pixels; 95543 assigned; flood depth 0.00 m to 16.00 m
[SUCCESS] deep_channel: .../tutorial/tutorial03_river_depth_sensitivity/out/downscaling/deep_channel/flddph_1min.bin
```

</details>

<br>

The script compiled the downscaler one time. It wrote a 1-minute flood-depth map for each experiment in `out/downscaling/`.

**Troubleshooting:** [the compiler prints warnings](appendices/tutorial03_troubleshooting.md#the-compiler-prints-warnings)

**Step 3 — draw the figures**

```bash
cd "${t03}"
python v01_plot_results.py
```

<details>
<summary>Expected output</summary>

```text
[WARNING] cmf_colormap is not installed in this Python environment; figures use the viridis colour map instead of shade_rainbow.
[SUCCESS] Wrote .../tutorial/tutorial03_river_depth_sensitivity/out/figures/tutorial03_fig02_channel_depth.png
[SUCCESS] Wrote .../tutorial/tutorial03_river_depth_sensitivity/out/figures/tutorial03_fig03_water_at_three_points.png
[SUCCESS] Wrote .../tutorial/tutorial03_river_depth_sensitivity/out/figures/tutorial03_fig04_control_flood_day.png
[SUCCESS] Wrote .../tutorial/tutorial03_river_depth_sensitivity/out/figures/tutorial03_fig05_flood_day_differences.png
[SUCCESS] Wrote .../tutorial/tutorial03_river_depth_sensitivity/out/figures/tutorial03_fig06_flooded_area.png
[SUCCESS] Wrote .../tutorial/tutorial03_river_depth_sensitivity/out/figures/tutorial03_fig07_flood_depth_fine.png
```

</details>

<br>

The script wrote six figures to `out/figures/`. The sections below show the approved versions. Your figures must look the same.

**Troubleshooting:** [the plotting script prints `[WARNING] cmf_colormap is not installed`](appendices/tutorial03_troubleshooting.md#the-plotting-script-prints-warning-cmf_colormap-is-not-installed)

## 6. Compare channel depth

**Where were the channels shallow or deep at the start, and what did the edit change?**

This figure shows the map that you changed.

<img src="appendices/reference_figures/tutorial03_fig02_channel_depth.png" width="100%" alt="Figure 2: channel depth of the shared and Deep Channel maps, and their difference">

*Figure 2. Channel depth before and after the deepening. Left: the shared map (Original Channel). Middle: the Deep Channel map. These two maps share one colour scale, from the 1st to the 99th percentile of the shared map; the deepest channels of the Deep Channel show in the top colour. Right: the Deep Channel minus the Original Channel. Blank cells have no river channel.*

Every river cell has a channel, so the maps have colour on almost all land, not only along the large rivers.

In the left map, most cells are in the bottom colour of the colour bar: most channels have the 1.0 m minimum depth (Section 2). Only rivers with a long-term mean discharge of more than 100 m³/s get a deeper channel, so only the large rivers stand out as lines of brighter colour. The deepest channels are near the river mouth, where the river has the most water.

The Deep Channel adds exactly 3.00 m to all channels, so the map on the right is the same dark red everywhere. The channel depth is now 4.00 m to 13.85 m. At the three points, the channel depth changes:

- Vientiane: from 6.04 m to 9.04 m.
- Phnom Penh: from 10.75 m to 13.75 m.
- Can Tho: from 10.84 m to 13.84 m.

**Think about it — small and large rivers**

Keep the width and the length of a channel the same. Then the water that the channel holds before it overflows is in proportion to its depth:

- How much more water can a 1.00 m channel hold when it is 4.00 m deep?
- How much more water can the 10.85 m channel hold when it is 13.85 m deep?

<details>
<summary>Check your answer</summary>

Four times as much water, and about 28 % more water (3.00 m ÷ 10.85 m). The same 3 m has a much larger effect on the many small rivers at the 1.0 m minimum than on the main river.

</details>

<br>

### Learning Check

- [ ] I can explain why the deepest channels are near the river mouth, using Figure 2 and the map tools' settings.
- [ ] I can explain why 3 m matters more for a small river than for the main river, using the water each channel holds.

## 7. Follow the water surface elevation

**Does the water surface elevation drop by the full 3 m at each point, and does the drop change towards the river mouth?**

In these files, the discharge is a mean value for each day. The water depth and the water surface elevation are values at the end of each day.

This figure shows where the three points are, and the river at each point through 2000, from upstream to near the river mouth.

<img src="appendices/reference_figures/tutorial03_fig03_water_at_three_points.png" width="100%" alt="Figure 3: map of the three points, and discharge, water depth, and water surface elevation through 2000 at Vientiane, Phnom Penh, and Can Tho">

*Figure 3. Where the three points are, and the river at each point through 2000. Left: one row of graphs for each point, from upstream (top row) to near the river mouth (bottom row). The columns show discharge, water depth, and water surface elevation. Blue line: the Original Channel. Orange line: the Deep Channel. Right: the three points on the map of upstream drainage area. Each graph has its own vertical scale.*

The water surface elevation is the bed elevation plus the water depth (see Figure 1 in Section 2). The bed goes down by 3 m, so the drop in water surface elevation is 3 m minus the increase in water depth.

| Point | Increase in water depth (mean over 2000) | Drop in water surface elevation (mean over 2000) |
| --- | --- | --- |
| Vientiane | 0.09 m | 2.91 m |
| Phnom Penh | 2.43 m | 0.57 m |
| Can Tho | 2.74 m | 0.26 m |

In the water-surface-elevation graphs (third column) of Figure 3, the orange line (Deep Channel) is below the blue line (Original Channel) at all three points, but the gap narrows towards the river mouth. Upstream at Vientiane, the yearly mean discharge does not change, so the water depth changes little: the two lines are close in the discharge and water-depth graphs. Downstream, less water goes onto the floodplain and more water flows in the channel. This deeper water fills most of the 3 m.

**Check the numbers — the three points on the flood day**

This command prints both experiments at the three points on the flood day, from `out/analysis/three_points.nc`:

```bash
cd "${t03}"
python - <<'PY'
import xarray as xr
p = xr.open_dataset("out/analysis/three_points.nc").sel(day="2000-09-21")
for point in p.point.values:
    c = p.sel(experiment="control", point=point)
    d = p.sel(experiment="deep_channel", point=point)
    print(f"{point}:")
    print(f"  Water depth:             Original Channel {float(c.rivdph):.2f} m, Deep Channel {float(d.rivdph):.2f} m")
    print(f"  Water surface elevation: Original Channel {float(c.sfcelv):.2f} m, Deep Channel {float(d.sfcelv):.2f} m")
    print(f"  Discharge:               Original Channel {float(c.outflw):.0f} m3/s, Deep Channel {float(d.outflw):.0f} m3/s")
PY
```

On the flood day at Phnom Penh:

- How much deeper is the water?
- How much lower is the water surface elevation?
- Why is the drop in water surface elevation smaller than 3 m?

<details>
<summary>Check your answer</summary>

```text
Vientiane:
  Water depth:             Original Channel 9.85 m, Deep Channel 8.65 m
  Water surface elevation: Original Channel 161.71 m, Deep Channel 157.51 m
  Discharge:               Original Channel 11410 m3/s, Deep Channel 9079 m3/s
Phnom Penh:
  Water depth:             Original Channel 19.95 m, Deep Channel 22.33 m
  Water surface elevation: Original Channel 12.50 m, Deep Channel 11.88 m
  Discharge:               Original Channel 54900 m3/s, Deep Channel 57347 m3/s
Can Tho:
  Water depth:             Original Channel 13.12 m, Deep Channel 15.72 m
  Water surface elevation: Original Channel 2.98 m, Deep Channel 2.58 m
  Discharge:               Original Channel 20106 m3/s, Deep Channel 26653 m3/s
```

The water is 2.38 m deeper, and the water surface elevation is 0.62 m lower: −3.00 m + 2.38 m = −0.62 m.

At Vientiane, the drop on this day is 4.20 m, more than 3 m. The discharge is 2,331 m³/s lower, so the water is 1.20 m shallower. The deeper channels pass the water earlier: at Vientiane, the Deep Channel discharge is higher in June and July and lower from August to October, with the same yearly mean.

</details>

<br>

**Open question — the river mouth**

The model keeps the water level after the river mouth at 0.0 m in both experiments. How much of the small drop at Can Tho comes from this fixed level, and how much from the higher discharge?

<details>
<summary>Think about it, then open</summary>

This run cannot separate the two causes. A run with a different water level at the river mouth can show the effect of the fixed level. A run with only the upstream channels deepened can show the effect of the discharge.

</details>

<br>

### Learning Check

- [ ] I can explain why the water surface elevation does or does not drop by the full 3 m, using Figure 3 and the relation above.
- [ ] I can find the point where the water surface elevation drops the least, using the water-surface-elevation graphs of Figure 3.

## 8. Map the flood day

**Where in the basin is the water on the flood day, and where does the deepening change it?**

Figure 4 shows only the Original Channel on the flood day.

<img src="appendices/reference_figures/tutorial03_fig04_control_flood_day.png" width="100%" alt="Figure 4: Original Channel discharge, water depth, water surface elevation, and flooded fraction on 21 September 2000">

*Figure 4. The Original Channel on the flood day. Each map has its own colour scale, from its 1st to its 99th percentile (flooded fraction: 0 to 1). Blank cells are not simulated.*

On the flood day in the Original Channel:

- In the discharge map, the Mekong main river is a line in the top colour of the colour bar. The largest discharge is 62,660 m³/s, at 105.375°E, 11.875°N, near Phnom Penh.
- In the water-depth map, the same main rivers are in the top colour. The largest water depth is 27.75 m, at 106.125°E, 12.625°N.
- The water-surface-elevation map looks like a map of the land height: the top colour is in the mountains in the north (up to 5,062 m), and the bottom colour is near the river mouth (0 m). The water surface elevation is the bed elevation plus the water depth, and the bed elevation is much larger than the water depth.
- In the flooded-fraction map, almost all cells are in the bottom colour. Only the cells around the Tonle Sap lake and in the delta are bright: 70 cells are more than half flooded. One cell, at 103.875°E, 13.125°N, in the Tonle Sap lake, is fully flooded.

Figure 5 shows the difference between the Deep Channel and the Original Channel on the same day.

<img src="appendices/reference_figures/tutorial03_fig05_flood_day_differences.png" width="100%" alt="Figure 5: Deep Channel minus Original Channel on 21 September 2000 for discharge, water depth, water surface elevation, and flooded fraction">

*Figure 5. Deep Channel minus Original Channel on the flood day. The scale of each map is symmetric about zero. The scale stops at the 98th percentile of the absolute differences (the value in the colour-bar label). Larger differences show in the end colour. Blank cells are not simulated.*

In Figure 5, blue cells are lower in the Deep Channel, and red cells are higher.

The water-surface-elevation map is blue almost everywhere: the water surface elevation is lower in 3,394 of the 3,453 simulated cells. The drop is:

- less than 3.00 m in 1,431 cells,
- about 3.00 m in 1,190 cells,
- more than 3.00 m in 773 cells.

The water-depth and discharge maps have both colours. The water depth is higher (red) in 1,931 cells. The discharge is lower (blue) in 2,140 cells. The flooded-fraction map is blue in 2,316 cells and red in only 15 cells.

**Check the numbers — the discharge changes in the two directions**

This command counts the cells where the discharge of the Deep Channel is higher or lower on the flood day, from `out/analysis/flood_day_differences.nc`. It also prints the colour limit of Figure 5:

```bash
cd "${t03}"
python - <<'PY'
import numpy as np
import xarray as xr
d = xr.open_dataset("out/analysis/flood_day_differences.nc")["delta_outflw"].values
d = d[np.isfinite(d)]
print("Cells where Deep Channel's discharge is higher:", int((d > 0).sum()), " lower:", int((d < 0).sum()))
print(f"Discharge difference: from {d.min():.0f} m3/s to {d.max():.0f} m3/s")
print(f"Colour cap in Figure 5: {np.percentile(np.abs(d), 98):.0f} m3/s")
PY
```

- Is the discharge lower or higher in more cells?
- What does the colour limit hide in the discharge map of Figure 5?

<details>
<summary>Check your answer</summary>

```text
Cells where Deep Channel's discharge is higher: 1130  lower: 2140
Discharge difference: from -5011 m3/s to 6547 m3/s
Colour cap in Figure 5: 1804 m3/s
```

The discharge is lower in about twice as many cells. Some differences are up to 6,547 m³/s, much more than the 1,804 m³/s limit. The map shows all of them in the end colour, so it hides how large they are.

</details>

<br>

**Think about it — the source of the extra water at Can Tho**

Both experiments get the same runoff. This command prints the yearly mean discharge at each point, from `out/analysis/three_points.nc`:

```bash
cd "${t03}"
python - <<'PY'
import xarray as xr
q = xr.open_dataset("out/analysis/three_points.nc")["outflw"].mean("day")
for point in q.point.values:
    c = float(q.sel(experiment="control", point=point))
    d = float(q.sel(experiment="deep_channel", point=point))
    print(f"{point}: yearly mean discharge Original Channel {c:.0f} m3/s, Deep Channel {d:.0f} m3/s ({100 * (d - c) / c:+.0f}%)")
PY
```

The runoff is the same in the two runs. Where does the extra water at Can Tho come from?

<details>
<summary>Think about it, then open</summary>

```text
Vientiane: yearly mean discharge Original Channel 5055 m3/s, Deep Channel 5055 m3/s (+0%)
Phnom Penh: yearly mean discharge Original Channel 17544 m3/s, Deep Channel 17889 m3/s (+2%)
Can Tho: yearly mean discharge Original Channel 9265 m3/s, Deep Channel 11534 m3/s (+24%)
```

The extra water is not new water. About 24 % more water flows past Can Tho, but the runoff is the same. So in the Original Channel, this water reaches the sea along a different branch of the delta. The deeper channels change how the delta divides its water. This run does not show which branch gets less water.

</details>

<br>

### Learning Check

- [ ] I can explain what the water-surface-elevation map of Figure 4 adds to its water-depth map, using the relation from Section 7.
- [ ] I can find where the water surface elevation drops by less than 3 m on the flood day, using Figure 5.
- [ ] I can explain why more water flows past Can Tho in the Deep Channel with the same runoff, using the yearly mean discharge.

## 9. Measure flooding in the delta

**How does the deepening change the flooded area of the delta through 2000, and how does the flooded land look on the flood day?**

Do not mix up the flooded fraction and the flooded area:

- The flooded fraction is the part of a catchment under floodwater, from 0 to 1. The model calculates it.
- The flooded area is the flooded fraction × the catchment area, in km².

Catchments have different sizes, so the same fraction can give very different areas. To get the flooded area of a region, add the areas, not the fractions.

The delta study area is the box from 104°E to 108°E and from 8°N to 13°N. A cell is in the box when its centre is in the box. The box has 210 cells. This figure shows the flooded fraction and the flooded area on the flood day, and the flooded area of the delta study area through 2000.

<img src="appendices/reference_figures/tutorial03_fig06_flooded_area.png" width="100%" alt="Figure 6: flooded fraction and flooded area on 21 September 2000, and the flooded area of the delta study area through 2000">

*Figure 6. Flooding on the flood day and through 2000. Top, left pair: the flooded fraction (0 to 1). Top, right pair: the flooded area of each cell, up to the 99th percentile of the two maps. Each pair of maps shares the colour bar below it. The dashed box is the delta study area. Bottom: the flooded area of the delta study area through 2000; blue line: the Original Channel, orange line: the Deep Channel. Blank cells are not simulated.*

Inside the dashed box, the flooded area on the flood day is 34,383 km² in the Deep Channel and 38,149 km² in the Original Channel. This is 3,766 km² less, because the deeper channels hold more water before the water goes onto the floodplain.

In the graph at the bottom of Figure 6, the Original Channel (blue line) peaks later and higher: 38,781 km² on 13 October. The Deep Channel (orange line) peaks on 20 September, at 34,538 km². After the peak, the orange line falls faster. The difference increases to 8,775 km² on 15 November. On 31 December, the flooded area is 3,783 km² in the Deep Channel and 9,443 km² in the Original Channel.

The lower Mekong map area is the box from 102°E to 108°E and from 9°N to 15°N. This figure shows the flood depth in this box on 1-minute land heights.

<img src="appendices/reference_figures/tutorial03_fig07_flood_depth_fine.png" width="800" alt="Figure 7: flood depth at 1-minute resolution in the lower Mekong map area on 21 September 2000, Original Channel and Deep Channel">

*Figure 7. Flood depth at 1-minute resolution on the flood day. The two maps use the same colour scale, from 0 m to the 98th percentile of the two maps. Light grey: pixels with no value.*

In both maps, the flood shows as shapes of colour on the land: the Tonle Sap lake, the main river, and the delta. The rest of the land is in the bottom colour, not flooded. The shapes in the Deep Channel are a little smaller, most clearly in the delta. On the flood day, 95,543 pixels have a value. Of these pixels, 21,926 are flooded in the Deep Channel and 23,645 in the Original Channel. The maximum flood depth is 16.00 m in the Deep Channel and 17.54 m in the Original Channel.

**Open question — the edges of the delta study area**

Why does the difference in flooded area change with the position of the edges of the delta study area?

<details>
<summary>Think about it, then open</summary>

The 3,766 km² is for this box only, not for the full delta. The edges of the box cut through catchments. A catchment counts fully when its centre is in the box, and not at all when its centre is outside. So a different box or rule gives a different total. This run cannot show which box is the best for the delta.

</details>

### Learning Check

- [ ] I can explain why I add the flooded areas (fraction × catchment area), not the fractions, for the delta study area, using Figure 6.
- [ ] I can explain how long the delta study area stays flooded after the peak in each experiment, using the time series in Figure 6.
- [ ] I can explain why Figure 7 shows the flooding as shapes on the land, not as a fraction of each cell, using Figures 6 and 7.

## 10. Summary and open questions

**What did the 3 m deepening of all channels do to the river and the floods, and what can this experiment not show?**

**Check the numbers — the full map over 2000**

This command compares the two experiments over the full map and the full year 2000:

```bash
cd "${t03}"
python - <<'PY'
import xarray as xr
area = xr.open_dataset("../../map/mekong_15min/netcdf/ctmare.nc")["ctmare"]
for name, label in (("outflw", "Discharge (mean of all cells)"), ("sfcelv", "Water surface elevation (mean of all cells)")):
    c = float(xr.open_dataset(f"out/control/o_{name}2000.nc")[name].mean())
    d = float(xr.open_dataset(f"out/deep_channel/o_{name}2000.nc")[name].mean())
    unit = "m3/s" if name == "outflw" else "m"
    share = f" ({100 * (d - c) / c:+.0f}%)" if name == "outflw" else ""
    print(f"{label}: Original Channel {c:.2f} {unit}, Deep Channel {d:.2f} {unit}, change {d - c:+.2f} {unit}{share}")
fc = (xr.open_dataset("out/control/o_fldfrc2000.nc")["fldfrc"] * area).sum(["lat", "lon"]).mean() / 1e6
fd = (xr.open_dataset("out/deep_channel/o_fldfrc2000.nc")["fldfrc"] * area).sum(["lat", "lon"]).mean() / 1e6
print(f"Flooded area (whole map, mean over 2000): Original Channel {float(fc):.0f} km2, Deep Channel {float(fd):.0f} km2, change {100 * float(fd - fc) / float(fc):+.0f}%")
PY
```

Go back to the questions of Section 1:

- Which output changes the most?
- Which output changes the least?

<details>
<summary>Check your answer</summary>

```text
Discharge (mean of all cells): Original Channel 493.79 m3/s, Deep Channel 501.55 m3/s, change +7.75 m3/s (+2%)
Water surface elevation (mean of all cells): Original Channel 565.17 m, Deep Channel 562.79 m, change -2.37 m
Flooded area (whole map, mean over 2000): Original Channel 37582 km2, Deep Channel 26125 km2, change -30%
```

The flooded area changes the most (30 %). The discharge changes the least (2 %). The water surface elevation goes down by 2.37 m on average, which is most of the 3 m.

</details>

<br>

| Output | Effect of 3 m deeper channels | Figure |
| --- | --- | --- |
| Channel depth | +3.00 m in all 6,566 river cells | 2 |
| Water surface elevation | on 21 September 2000: 4.20 m lower at Vientiane, 0.62 m lower at Phnom Penh, 0.41 m lower at Can Tho; 2.37 m lower on average over the full map and 2000 | 3, 5 |
| Discharge | on 21 September 2000: lower in 2,140 cells, higher in 1,130 cells; 2 % higher on average over the full map and 2000 | 3, 5 |
| Flooded area | 3,766 km² less in the delta study area on 21 September 2000; 30 % less on average over the full map and 2000 | 6 |
| Flooded pixels, lower Mekong map area | 21,926 pixels instead of 23,645 pixels on 21 September 2000 | 7 |

Deepening a channel increases its flow capacity, lowers the water surface elevation, and reduces flooding.

The discharge changed the least (2 %), and the flooded area changed the most (30 %). On average, the water surface elevation went down by 2.37 m. The drop is less near the river mouth, where deeper water fills most of the 3 m.

Open questions:

- Why do the map tools give every channel a depth of 1.0 m or more? (Section 2)
- Why can the first months of 2000 mix the start-up with the effect of the deeper channels? (Section 4)
- How much of the small drop at Can Tho comes from the fixed water level at the river mouth? (Section 7)
- Which branch of the delta gets less water in the Deep Channel? (Section 8)
- Why does the difference in flooded area change with the edges of the delta study area? (Section 9)

These results come from one region, one year, one runoff dataset, and a start with empty rivers. They test one change: 3 m added to all channels. The model is given no sea level: the water level just beyond the river mouth is fixed at 0.0 m.

Go back to the [top](#tutorial03-deepen-every-river-channel-by-3-m-and-compare-the-river-and-floods).
