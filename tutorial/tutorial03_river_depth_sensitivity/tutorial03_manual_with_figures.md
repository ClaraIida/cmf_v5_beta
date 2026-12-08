# Tutorial03: Deepen every river channel by 3 m and compare the river and floods

In this tutorial you make every river channel in the Mekong map 3 m deeper, run the model for 2000 with both maps, and compare the two runs in six figures.

> This version of the manual shows the approved figures, so you can read it without running the model. The [main manual](tutorial03_manual.md) shows the figures your own run makes.

By the end of Tutorial03 you will be able to:

- Explain where the starting depth of each river channel comes from.
- Make a river-depth map with every channel 3 m deeper, without changing the shared map.
- Make a second experiment by copying and editing the Control run script.
- Check that the two experiments differ only in the river-depth map.
- Compare the drop in water surface with the 3 m deepening, from upstream to near the river mouth.
- Explain how deeper channels change the flooded area.

Contents:

1. [Set up the terminal](#1-set-up-the-terminal)
2. [Read the river-depth map](#2-read-the-river-depth-map)
3. [Deepen the river channels](#3-deepen-the-river-channels)
4. [Run both experiments](#4-run-both-experiments)
5. [Analyse and plot the runs](#5-analyse-and-plot-the-runs)
6. [Compare channel depth](#6-compare-channel-depth)
7. [Follow the water surface](#7-follow-the-water-surface)
8. [Map the flood day](#8-map-the-flood-day)
9. [Measure flooding in the delta](#9-measure-flooding-in-the-delta)
10. [Summary and open questions](#10-summary-and-open-questions)

## Appendices

These are in `appendices/`.

| Appendix | Read it when you want to know… |
| --- | --- |
| [Scripts](appendices/tutorial03_scripts.md) | which script does each step, and what it reads and writes |
| [Reference figures](appendices/tutorial03_reference_figures.md) | what a figure should look like, if yours is missing or looks different |
| [Troubleshooting](appendices/tutorial03_troubleshooting.md) | what to do if a script stops with a message, or your results look different |

Technical terms are explained in the [shared glossary](../glossary.md).

All results are **simulated**: they show how the model responds to deeper channels for one year, 2000, starting from empty rivers, not how the real Mekong would respond.

In expected output, `...` marks lines left out or parts that differ on your computer, such as paths, user names, and times.

## 1. Set up the terminal

You need the model built with NetCDF support and the Python environment from [Tutorial01](../tutorial01-get_started/) and [Tutorial02](../tutorial02-mekong_netcdf_4exp/). At the repository root, set `cmf_root` and `t03`, the Tutorial03 folder, and switch on the Python environment:

```bash
pwd
cmf_root="$(pwd)"
t03="${cmf_root}/tutorial/tutorial03_river_depth_sensitivity"
source .venv/bin/activate
```

`cmf_root` and `t03` exist only in this terminal; set them again in a new one.

| Experiment (`PROJ`) | Script | What changes from Control |
| --- | --- | --- |
| Control (`control`) | `s02_run_control.sh` | — |
| Deep Channel (`deep_channel`) | `s03_run_deep_channel.sh`, which you make | every river channel 3 m deeper |

Keep these questions in mind; Section 10 answers them. After every channel is made 3 m deeper:

- Which output changes the most: discharge, water surface, or flooded area?
- Which one changes the least?

## 2. Read the river-depth map

**How deep is each channel at the start, and where does that depth come from?**

In CaMa-Flood every river cell has a channel, and the river-depth map sets how deep it is. The map tools set each depth from the river's long-term mean discharge, with these settings in `map/tools/script_params/s01-channel_params.sh`:

```sh
# Channel cross-sections use H=max(HMIN,HC*Q**HP+HO) and W=max(WMIN,WC*Q**WP+WO), in m.
HC=0.1    # Depth coefficient [m/(m3/s)^HP].
HP=0.50   # Depth power-law exponent (dimensionless).
HO=0.00   # Depth offset [m].
HMIN=1.0  # Minimum channel depth [m].
```

`H` is the channel depth and `Q` the long-term mean discharge: the more water a river carries, the deeper its channel, 0.1 × √Q, but never shallower than 1.0 m.

Two depths are easy to mix up: the channel depth you change and the water depth the model calculates. Channel depth is how far the bed lies below the bank top; the river-depth map sets it, and it stays the same through a run. Water depth is how deep the water stands above the bed; the model calculates it as the water moves. Adding 3 m to the channel depth lowers the bed by 3 m and leaves the bank top where it is, so the water depth is then measured from a lower bed. Channel depth is a setting you choose; water depth is a result you read.

The diagram shows one channel across the river, with the two depths and the deeper bed of Deep Channel.

<img src="appendices/reference_figures/tutorial03_diagram01_channel_cross_section.svg" width="600" alt="Diagram: a river channel across the river, showing the bank top, the bed, channel depth from bank top to bed, water depth from bed to water surface, and the Deep Channel bed 3 m lower">

**Find the river-depth map**

List the map files in `map/mekong_15min/netcdf/`:

- Which file holds the channel depths?
- Which file holds the long-term mean discharge they come from?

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

`rivhgt.nc` holds the channel depths, and `outclm.nc` the long-term mean discharge the map tools made them from.

</details>

<br>

**Step 1 — run the script before changing it**

`s01_prepare_map.py` reads the shared map and makes the deeper copy. Run it once before changing it, from the Tutorial03 folder:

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

The script printed the shared map: 5,031 of the 6,566 river cells are at the 1.0 m minimum, and the deepest channels, 10.83 m to 10.85 m, lie near the river mouth. It then stopped without writing anything, because the deepening is still 0.0 m.

**Open question — the 1 m minimum**

Why do the map tools give every channel a depth of at least 1.0 m?

<details>
<summary>Think about it, then open</summary>

Without it, a stream carrying 1 m³/s would get a channel only 0.1 m deep, so even a little extra water would overflow onto its floodplain. The 1.0 m is a setting, not a measured depth, so how early small rivers flood partly reflects it. This run does not test which minimum suits the Mekong's small rivers.

</details>

### Learning Check

- [ ] I can explain why most channels in the shared map are 1.0 m deep while the river near its mouth is about 10.8 m deep, using the map tools' settings and the lines the script printed.
- [ ] I can explain the difference between channel depth and water depth, using the diagram.

## 3. Deepen the river channels

The script writes the Deep Channel river-depth map as a new file in the tutorial's `input/map/` folder, so the shared map that every tutorial and run uses stays unchanged.

**Step 1 — set the deepening**

Open `s01_prepare_map.py`, in the Tutorial03 folder, in your text editor. On line 26, change `RIVHGT_INCREMENT_M = 0.0` to `RIVHGT_INCREMENT_M = 3.0`:

```python
RIVHGT_INCREMENT_M = 3.0
```

**Step 2 — make the Deep Channel river-depth map**

Save the file, then run the script from the Tutorial03 folder:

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

The script wrote the Deep Channel river-depth map, `input/map/rivhgt_deep.nc`, with 3.0 m added to all 6,566 river cells. The SHA-256 checksum (a fingerprint of the file's contents) of the shared map was the same before and after, so the shared map is unchanged.

**Think about it — add 3 m to the map, or to the formula?**

The 3 m could also go into the map tools' formula, as `HO=3.0`, before the 1.0 m minimum is applied. For a river with a long-term mean discharge of 25 m³/s:

- What channel depth does the map edit give?
- What does `HO=3.0` give?

<details>
<summary>Check your answer</summary>

4.0 m and 3.5 m. The formula gives 0.1 × √25 = 0.5 m, raised to the 1.0 m minimum; the map edit adds 3 m after that (4.0 m), while `HO=3.0` adds it before (0.5 m + 3.0 m = 3.5 m). Most Mekong channels are at the minimum, so the choice matters, and changing the formula would also rewrite the shared map.

</details>

<br>

**Troubleshooting:** [the script stops with `[STOP] RIVHGT_INCREMENT_M is 0.0 m`](appendices/tutorial03_troubleshooting.md#the-script-stops-with-stop-rivhgt_increment_m-is-00-m)

### Learning Check

- [ ] I can make a deepened river-depth map from the shared one (edit `RIVHGT_INCREMENT_M` in `s01_prepare_map.py`, run it, find the `[SUCCESS] Wrote` line).
- [ ] I can explain how I know the shared river-depth map was not changed, using the script's `[CHECK]` lines.

## 4. Run both experiments

`s02_run_control.sh` runs Control. Its user settings, near the top, hold the experiment name, `PROJ`, which also names the output folder `out/<PROJ>/`, and the river-depth map, `RIVHGT`, which the script passes to the model. Deep Channel is a copy with those two lines changed.

**Step 1 — copy the Control run script**

```bash
cd "${t03}"
cp s02_run_control.sh s03_run_deep_channel.sh
```

**Step 2 — edit the copy**

Open `s03_run_deep_channel.sh`, in the Tutorial03 folder, in your text editor.

**Required:**

1. Line 16, the experiment name:

   ```sh
   PROJ="deep_channel"
   ```

2. Line 19, the river-depth map:

   ```sh
   RIVHGT="$SCRIPT_DIR/input/map/rivhgt_deep.nc"
   ```

Save the file.

**Step 3 — compare the two run scripts**

`diff`, short for difference, prints only the lines that differ between two files:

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

Only the experiment name and the river-depth map differ, so every difference between the two runs comes from the deeper channels.

**Step 4 — run Control (`control`)**

Both experiments run from 1 January 2000 to 1 January 2001 and start with empty rivers (a cold start). On the test computer each run took between 113 s and 389 s.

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

**Step 5 — run Deep Channel (`deep_channel`)**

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

**Step 6 — list the Control output**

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

The four `o_…2000.nc` files hold the daily discharge (`outflw`), water depth (`rivdph`), water surface (`sfcelv`), and flooded fraction (`fldfrc`).

**Open question — a year that starts with empty rivers**

Both runs start with empty rivers on 1 January 2000. Why might the first months of 2000 mix the start-up with the effect of deeper channels?

<details>
<summary>Think about it, then open</summary>

The deeper channels have more room to fill from the same empty start, so early differences between the runs mix that filling with the effect of the change itself. This run does not show how long the start-up matters.

</details>

<br>

**Troubleshooting:** [a run stops with `[ERROR] Outputs already exist`](appendices/tutorial03_troubleshooting.md#a-run-stops-with-error-outputs-already-exist)

### Learning Check

- [ ] I can make an experiment that differs from Control only in river depth (copy `s02_run_control.sh`, edit `PROJ` and `RIVHGT`, check with `diff`).
- [ ] I can explain why the copy must change `PROJ` as well as `RIVHGT`, using the two output folders.

## 5. Analyse and plot the runs

**Step 1 — compare the two experiments**

`a01_analyze_outputs.py` reads both experiments and saves, in `out/analysis/`, the data the figures plot.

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
[FLOOD DAY] 21 September 2000: the Control water surface at Phnom Penh is highest that day (12.50 m).
[AREA] Delta study area 104–108°E, 8–13°N: 210 cells
[SUCCESS] Wrote .../tutorial/tutorial03_river_depth_sensitivity/out/analysis/three_points.nc, flooded_area.nc, and flood_day_differences.nc
```

</details>

<br>

The script read every day of 2000 in each experiment and took the river at three points from the nearest model cells. It also picked the flood day: 21 September 2000, the day the Control water surface at Phnom Penh is highest. Both experiments are compared on that day. The three points:

| Point | Model cell | Distance from the place to the cell centre | Where on the river |
| --- | --- | --- | --- |
| Vientiane | 102.625°E, 17.875°N | 6.1 km | upstream, about 1,685 km above the river mouth |
| Phnom Penh | 104.875°E, 11.625°N | 9.4 km | where the Tonle Sap river joins and the river first splits, about 325 km above the river mouth |
| Can Tho | 105.875°E, 10.125°N | 11.3 km | in the delta, about 91 km above the river mouth |

**Find the three points**

You mapped these places in Tutorial02. Find Vientiane, Phnom Penh, and Can Tho on its location map:

<img src="../tutorial02-mekong_netcdf_4exp/sample_figure/f01a-upstream_area.png" width="450" alt="Tutorial02 Figure 1a: upstream drainage area of each cell, with the Tutorial02 stations marked">

*Tutorial02 Figure 1a. Upstream drainage area (km²) of each cell, with the Tutorial02 stations marked.*

<details>
<summary>Check your answer</summary>

Vientiane and Can Tho are Tutorial02 stations. Phnom Penh is the cell just south of Prek Kdam: in the model's river network, the Tonle Sap river at Prek Kdam flows into it, and a side channel leaves it towards the delta. All three lie on the main river, upstream to downstream.

</details>

<br>

**Step 2 — redraw the flood depth at finer resolution**

`s04_downscale_event.sh` redraws each experiment's flood depth on the flood day onto 1-minute land heights. This is called downscaling.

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

The script compiled the downscaler once and wrote a 1-minute flood-depth map for each experiment in `out/downscaling/`.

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
[SUCCESS] Wrote .../tutorial/tutorial03_river_depth_sensitivity/out/figures/tutorial03_fig01_channel_depth.png
[SUCCESS] Wrote .../tutorial/tutorial03_river_depth_sensitivity/out/figures/tutorial03_fig02_water_at_three_points.png
[SUCCESS] Wrote .../tutorial/tutorial03_river_depth_sensitivity/out/figures/tutorial03_fig03_control_flood_day.png
[SUCCESS] Wrote .../tutorial/tutorial03_river_depth_sensitivity/out/figures/tutorial03_fig04_flood_day_differences.png
[SUCCESS] Wrote .../tutorial/tutorial03_river_depth_sensitivity/out/figures/tutorial03_fig05_flooded_area.png
[SUCCESS] Wrote .../tutorial/tutorial03_river_depth_sensitivity/out/figures/tutorial03_fig06_flood_depth_fine.png
```

</details>

<br>

The script wrote six figures to `out/figures/`. The sections below show the approved versions; yours should look the same.

**Troubleshooting:** [the plotting script prints `[WARNING] cmf_colormap is not installed`](appendices/tutorial03_troubleshooting.md#the-plotting-script-prints-warning-cmf_colormap-is-not-installed)

## 6. Compare channel depth

**Where were channels shallow or deep at the start, and what did the edit change?**

This figure shows the map you changed, before the runs that use it.

<img src="appendices/reference_figures/tutorial03_fig01_channel_depth.png" width="750" alt="Figure 1: channel depth of the shared and Deep Channel maps, and their difference">

*Figure 1. Channel depth before and after deepening. The two left maps share one colour scale, from the 1st to the 99th percentile of the shared map, so the deepest Deep Channel channels show in the top colour. Blank cells have no river channel.*

Every river cell has a channel, so the maps are coloured almost everywhere on land, not only along the large rivers.

Most channels sit at the 1.0 m minimum (Section 2), because only rivers with a long-term mean discharge above 100 m³/s get a deeper channel. The deepest lie close to the river mouth, where the river carries the most water. Deep Channel adds exactly 3.00 m everywhere, so channel depth now runs from 4.00 m to 13.85 m. At the three points it goes from 6.04 m to 9.04 m at Vientiane, 10.75 m to 13.75 m at Phnom Penh, and 10.84 m to 13.84 m at Can Tho.

**Think about it — small and large rivers**

A channel holds water in proportion to its depth before it spills, when its width and length stay the same:

- How much more water can a 1.00 m channel hold before it spills, once it is 4.00 m deep?
- How much more can the 10.85 m channel hold, once it is 13.85 m deep?

<details>
<summary>Check your answer</summary>

Four times as much, and about 28 % more (3.00 m ÷ 10.85 m). The same 3 m matters far more for the many small rivers at the 1.0 m minimum than for the main river.

</details>

<br>

### Learning Check

- [ ] I can explain why the deepest channels lie close to the river mouth, using Figure 1 and the map tools' settings.
- [ ] I can explain why the same 3 m deepening matters more for a small river than for the main river, using the water each channel holds before it spills.

## 7. Follow the water surface

**Does the water surface drop by the full 3 m at each point, and does that change from upstream to near the river mouth?**

Discharge in these files is a mean over each day; water depth and water surface are values at the end of each day. The water surface is the bed plus the water depth (see the diagram in Section 2).

This figure follows the river through 2000 at the three points, from upstream to near the river mouth.

<img src="appendices/reference_figures/tutorial03_fig02_water_at_three_points.png" width="750" alt="Figure 2: discharge, water depth, and water surface through 2000 at Vientiane, Phnom Penh, and Can Tho">

*Figure 2. The river at three points through 2000, upstream (top row) to downstream (bottom row). Each panel has its own vertical scale.*

The water surface drops at all three points, by less towards the river mouth. On the flood day, 21 September 2000, it drops by 4.20 m at Vientiane, 0.62 m at Phnom Penh, and 0.41 m at Can Tho. Over 2000 it drops by 2.91 m, 0.57 m, and 0.26 m on average.

Only at Vientiane does it ever drop by the full 3 m or more, by up to 4.20 m. There, discharge and water depth hardly change over the year: the yearly mean discharge is 5,055 m³/s in both runs, and the water depth is 0.09 m higher on average. With the same water on the same slope, the river flows at about the same depth, so its surface drops almost as much as the bed.

Downstream the lower bed fills with water instead. Over 2000 the water depth is 2.43 m higher at Phnom Penh and 2.74 m higher at Can Tho, because on the flat lowland the water level is held up by the water downstream. There the water surface drops by at most 2.04 m and 0.73 m, and on a few days, mostly in January, it is slightly higher. On the flood day discharge is 2,331 m³/s lower at Vientiane, but 2,447 m³/s higher at Phnom Penh and 6,547 m³/s higher at Can Tho.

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
    print(f"  Water depth:   Control {float(c.rivdph):.2f} m, Deep Channel {float(d.rivdph):.2f} m")
    print(f"  Water surface: Control {float(c.sfcelv):.2f} m, Deep Channel {float(d.sfcelv):.2f} m")
    print(f"  Discharge:     Control {float(c.outflw):.0f} m3/s, Deep Channel {float(d.outflw):.0f} m3/s")
PY
```

On the flood day at Phnom Penh:

- How much deeper is the water, and how much lower is its surface?
- Why is the drop in water surface smaller than 3 m?

<details>
<summary>Check your answer</summary>

```text
Vientiane:
  Water depth:   Control 9.85 m, Deep Channel 8.65 m
  Water surface: Control 161.71 m, Deep Channel 157.51 m
  Discharge:     Control 11410 m3/s, Deep Channel 9079 m3/s
Phnom Penh:
  Water depth:   Control 19.95 m, Deep Channel 22.33 m
  Water surface: Control 12.50 m, Deep Channel 11.88 m
  Discharge:     Control 54900 m3/s, Deep Channel 57347 m3/s
Can Tho:
  Water depth:   Control 13.12 m, Deep Channel 15.72 m
  Water surface: Control 2.98 m, Deep Channel 2.58 m
  Discharge:     Control 20106 m3/s, Deep Channel 26653 m3/s
```

2.38 m deeper and 0.62 m lower. The water surface is the bed plus the water depth, so it changes by −3.00 m + 2.38 m = −0.62 m: most of the 3 m lower bed is filled again by deeper water.

</details>

<br>

**Open question — the smaller drop near the river mouth**

Why might the water surface drop by less near the river mouth than upstream?

<details>
<summary>Think about it, then open</summary>

The water downstream holds the level up on the flat lowland, and the model holds the water level beyond the river mouth at 0.0 m in both experiments, whatever the channel depth, while far upstream no level is held. This run does not show how much of the smaller drop comes from that fixed level; a run with a different level at the river mouth, or with only the upstream channels deepened, would.

</details>

<br>

### Learning Check

- [ ] I can explain why the water surface at a point does or does not drop by the full 3 m, using Figure 2 and the relation between bed, water depth, and water surface.
- [ ] I can describe how the drop in water surface changes from Vientiane to Can Tho, using Figure 2.

## 8. Map the flood day

**Where across the basin is the water on the flood day, and where does deepening change it?**

The first figure shows Control alone on the flood day.

<img src="appendices/reference_figures/tutorial03_fig03_control_flood_day.png" width="750" alt="Figure 3: Control discharge, water depth, water surface, and flooded fraction on 21 September 2000">

*Figure 3. Control on the flood day. Each map has its own colour scale, from its 1st to its 99th percentile (flooded fraction: 0 to 1). Blank cells are not simulated.*

On the flood day, 70 cells in Control are more than half flooded, and one cell, at 103.875°E, 13.125°N, is fully flooded. Discharge is largest at 105.375°E, 11.875°N, with 62,660 m³/s. Water depth is largest at 106.125°E, 12.625°N, with 27.75 m.

The second figure shows how Deep Channel differs from Control on the same day.

<img src="appendices/reference_figures/tutorial03_fig04_flood_day_differences.png" width="750" alt="Figure 4: Deep Channel minus Control on 21 September 2000 for discharge, water depth, water surface, and flooded fraction">

*Figure 4. Deep Channel minus Control on the flood day. Each map's scale is symmetric about zero and capped at the 98th percentile of its absolute differences, the value in its colour-bar label; larger differences show in the end colour. Blank cells are not simulated.*

The water surface is lower in Deep Channel in 3,394 of the 3,453 simulated cells, because the bed is 3.00 m lower and the water depth rises by at most 3.19 m. It drops by less than 3.00 m in 1,431 cells, by about 3.00 m in 1,190, and by more in 773. Water depth and discharge change both ways: water depth is higher in 1,931 cells, and discharge is lower in 2,140. The flooded fraction is lower in 2,316 cells and higher in only 15.

**Check the numbers — discharge goes both ways**

This command counts the cells where Deep Channel's discharge is higher and lower on the flood day, from `out/analysis/flood_day_differences.nc`, and prints the colour cap of Figure 4:

```bash
cd "${t03}"
python - <<'PY'
import numpy as np
import xarray as xr
d = xr.open_dataset("out/analysis/flood_day_differences.nc")["delta_outflw"].values
d = d[np.isfinite(d)]
print("Cells where Deep Channel's discharge is higher:", int((d > 0).sum()), " lower:", int((d < 0).sum()))
print(f"Discharge difference: from {d.min():.0f} m3/s to {d.max():.0f} m3/s")
print(f"Colour cap in Figure 4: {np.percentile(np.abs(d), 98):.0f} m3/s")
PY
```

- Is discharge lower or higher in more cells?
- What does the colour cap hide in the discharge map of Figure 4?

<details>
<summary>Check your answer</summary>

```text
Cells where Deep Channel's discharge is higher: 1130  lower: 2140
Discharge difference: from -5011 m3/s to 6547 m3/s
Colour cap in Figure 4: 1804 m3/s
```

Lower, in about twice as many cells. Differences up to 6,547 m³/s are far beyond the 1,804 m³/s cap, so the map shows them all in the end colour and hides how large they are.

</details>

<br>

**Think about it — where Can Tho's extra water comes from**

Both experiments get the same runoff. This command prints each point's yearly mean discharge, from `out/analysis/three_points.nc`:

```bash
cd "${t03}"
python - <<'PY'
import xarray as xr
q = xr.open_dataset("out/analysis/three_points.nc")["outflw"].mean("day")
for point in q.point.values:
    c = float(q.sel(experiment="control", point=point))
    d = float(q.sel(experiment="deep_channel", point=point))
    print(f"{point}: yearly mean discharge Control {c:.0f} m3/s, Deep Channel {d:.0f} m3/s ({100 * (d - c) / c:+.0f}%)")
PY
```

Where can the extra water at Can Tho come from, if no runoff was added?

<details>
<summary>Think about it, then open</summary>

```text
Vientiane: yearly mean discharge Control 5055 m3/s, Deep Channel 5055 m3/s (+0%)
Phnom Penh: yearly mean discharge Control 17544 m3/s, Deep Channel 17889 m3/s (+2%)
Can Tho: yearly mean discharge Control 9265 m3/s, Deep Channel 11534 m3/s (+24%)
```

Not from new water: about a quarter more water passes Can Tho, but both runs get the same runoff. So in Control this water reaches the sea another way, along another branch of the delta: deeper channels change how the delta shares its water. This run does not show which branch carries less.

</details>

<br>

### Learning Check

- [ ] I can explain what the water-surface map of Figure 3 shows that the water-depth map does not, using the relation between bed, water depth, and water surface.
- [ ] I can point to where the water surface drops by less than 3 m on the flood day, using Figure 4 and its water-depth map.
- [ ] I can explain why more water passes Can Tho in Deep Channel although no runoff was added, using the yearly mean discharge at the three points.

## 9. Measure flooding in the delta

**How does deepening change the flooded area of the delta through 2000, and how does the flooded land look on the flood day?**

Flooded fraction and flooded area are easy to mix up: the model calculates the fraction, and the area is worked out from it. Flooded fraction is the share of a catchment under floodwater, from 0 to 1. Flooded area is that fraction times the catchment's area, in km². Catchments differ in size, so the same fraction can mean very different areas, and only the areas can be added up over a region. The flooded area of a region is therefore the sum of fraction × catchment area, not of the fractions.

The delta study area is the box from 104°E to 108°E and 8°N to 13°N; a cell counts when its centre lies inside, which gives 210 cells. This figure shows the fraction and the area on the flood day, and the flooded area of the delta study area through 2000.

<img src="appendices/reference_figures/tutorial03_fig05_flooded_area.png" width="750" alt="Figure 5: flooded fraction and flooded area on 21 September 2000, and the flooded area of the delta study area through 2000">

*Figure 5. Flooding on the flood day and through 2000. The two middle maps share one colour scale, up to the 99th percentile of both. Blank cells are not simulated.*

On the flood day, 34,383 km² of the delta study area is flooded in Deep Channel against 38,149 km² in Control. That is 3,766 km² less, because the deeper channels hold more water before it spills onto the floodplain. Control's flooded area peaks later and higher: 38,781 km² on 13 October, against 34,538 km² on 20 September. After the peak, Deep Channel's flooded area shrinks faster. The difference grows to 8,775 km² on 15 November, and on 31 December 3,783 km² is still flooded against 9,443 km² in Control.

The lower Mekong map area is the box from 102°E to 108°E and 9°N to 15°N. This figure redraws the flood depth there on 1-minute land heights.

<img src="appendices/reference_figures/tutorial03_fig06_flood_depth_fine.png" width="750" alt="Figure 6: flood depth at 1-minute resolution in the lower Mekong map area on 21 September 2000, Control and Deep Channel">

*Figure 6. Flood depth at 1-minute resolution on the flood day. Both maps share one colour scale, from 0 m to the 98th percentile of both. Light grey: pixels with no value.*

On the flood day, 21,926 of the 95,543 pixels with a value are flooded in Deep Channel, against 23,645 in Control. The deepest flood water is 16.00 m, against 17.54 m.

**Open question — the edges of the delta study area**

Why does the difference in flooded area depend on where the edges of the delta study area are drawn?

<details>
<summary>Think about it, then open</summary>

The 3,766 km² is for this box only, not the whole delta. Its edges cut through catchments, each counted in full when its centre lies inside and left out when not, so a different box or rule gives a different total. This run cannot say which box describes the delta best.

</details>

### Learning Check

- [ ] I can explain why the flooded area of the delta study area is summed from fraction × catchment area, not from the fraction alone, using Figure 5.
- [ ] I can explain how long the delta study area stays flooded after the peak in each experiment, using the time series in Figure 5.
- [ ] I can explain why Figure 6 shows flooding as shapes on the land rather than as a fraction of each cell, using Figures 5 and 6.

## 10. Summary and open questions

**What did deepening every channel by 3 m do to the river and the floods, and what can this experiment not show?**

**Check the numbers — the whole map over 2000**

This command compares the two experiments over the whole map and the whole of 2000:

```bash
cd "${t03}"
python - <<'PY'
import xarray as xr
area = xr.open_dataset("../../map/mekong_15min/netcdf/ctmare.nc")["ctmare"]
for name, label in (("outflw", "Discharge (mean of all cells)"), ("sfcelv", "Water surface (mean of all cells)")):
    c = float(xr.open_dataset(f"out/control/o_{name}2000.nc")[name].mean())
    d = float(xr.open_dataset(f"out/deep_channel/o_{name}2000.nc")[name].mean())
    unit = "m3/s" if name == "outflw" else "m"
    share = f" ({100 * (d - c) / c:+.0f}%)" if name == "outflw" else ""
    print(f"{label}: Control {c:.2f} {unit}, Deep Channel {d:.2f} {unit}, change {d - c:+.2f} {unit}{share}")
fc = (xr.open_dataset("out/control/o_fldfrc2000.nc")["fldfrc"] * area).sum(["lat", "lon"]).mean() / 1e6
fd = (xr.open_dataset("out/deep_channel/o_fldfrc2000.nc")["fldfrc"] * area).sum(["lat", "lon"]).mean() / 1e6
print(f"Flooded area (whole map, mean over 2000): Control {float(fc):.0f} km2, Deep Channel {float(fd):.0f} km2, change {100 * float(fd - fc) / float(fc):+.0f}%")
PY
```

Back to the questions of Section 1:

- Which output changes the most?
- Which changes the least?

<details>
<summary>Check your answer</summary>

```text
Discharge (mean of all cells): Control 493.79 m3/s, Deep Channel 501.55 m3/s, change +7.75 m3/s (+2%)
Water surface (mean of all cells): Control 565.17 m, Deep Channel 562.79 m, change -2.37 m
Flooded area (whole map, mean over 2000): Control 37582 km2, Deep Channel 26125 km2, change -30%
```

Flooded area changes the most, by 30 %, and discharge the least, by 2 %; the water surface drops by 2.37 m on average, most of the 3 m.

</details>

<br>

| Output | What 3 m deeper channels did | Figure |
| --- | --- | --- |
| Channel depth | +3.00 m in all 6,566 river cells | 1 |
| Water surface | 4.20 m lower at Vientiane, 0.62 m at Phnom Penh, 0.41 m at Can Tho on 21 September 2000; 2.37 m lower on average over the whole map and 2000 | 2, 4 |
| Discharge | lower in 2,140 cells and higher in 1,130 on 21 September 2000; 2 % higher on average over the whole map and 2000 | 4 |
| Flooded area | 3,766 km² less in the delta study area on 21 September 2000; 30 % less on average over the whole map and 2000 | 5 |
| Flooded pixels, lower Mekong map area | 21,926 instead of 23,645 on 21 September 2000 | 6 |

Deepening a channel increases its flow capacity, lowers the water surface, and reduces flooding. Discharge changed the least, by 2 %, and the flooded area the most, by 30 %; the water surface dropped by 2.37 m, most of the 3 m the bed was lowered. So the deeper channels show up far more in the water surface and the flooding than in the discharge.

Open questions:

- Why do the map tools give every channel a depth of at least 1.0 m? (Section 2)
- Why might the first months of 2000 mix the start-up with the effect of deeper channels? (Section 4)
- Why might the water surface drop by less near the river mouth than upstream? (Section 7)
- Which branch of the delta carries less water in Deep Channel? (Section 8)
- Why does the difference in flooded area depend on where the edges of the delta study area are drawn? (Section 9)

These results come from one region, one year, one runoff dataset, and a start from empty rivers; they test one change, 3 m added to every channel, and give the river level beyond the river mouth no sea level.

Back to the [top](#tutorial03-deepen-every-river-channel-by-3-m-and-compare-the-river-and-floods).
