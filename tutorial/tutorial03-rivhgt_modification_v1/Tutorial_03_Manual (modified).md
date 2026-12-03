# Tutorial03: Modify the River-Depth Map

In this tutorial you make every river channel in the Mekong map 3 m deeper, run the model for 2000 with both maps, and compare the two runs in six figures.

By the end of Tutorial03 you will be able to:

- Explain how the map tools set each channel's depth.
- Make every channel 3 m deeper in a new map, leaving Control's map unchanged.
- Create the Deep Channel experiment from the Control script, and show the two runs differ only in channel depth.
- Compare the two runs: water depth, water-surface elevation, discharge and flooding.
- Explain what the one-minute flood maps add, and what the results can't tell you about the real rivers.

Contents:

1. [Introduction and Terminal Set-up](#1-introduction-and-terminal-set-up)
2. [Read the river-depth map](#2-read-the-river-depth-map)
3. [Create the Deep Channel map](#3-create-the-deep-channel-map)
4. [Read the Control experiment](#4-read-the-control-experiment)
5. [Create the Deep Channel experiment](#5-create-the-deep-channel-experiment)
6. [Run Control and Deep Channel](#6-run-control-and-deep-channel)
7. [Make the six figures](#7-make-the-six-figures)
8. [Analyse the river-depth change](#8-analyse-the-river-depth-change)
9. [Analyse the four model outputs](#9-analyse-the-four-model-outputs)
10. [Compare the river through time](#10-compare-the-river-through-time)
11. [Turn flooded fraction into flooded area](#11-turn-flooded-fraction-into-flooded-area)
12. [Analyse the differences between the two runs](#12-analyse-the-differences-between-the-two-runs)
13. [Analyse the one-minute flood depth](#13-analyse-the-one-minute-flood-depth)
14. [Summary and open questions](#14-summary-and-open-questions)

## Appendices

These are in `Tutorial03_Appendices/`.

| Appendix | Read it when you want to know… |
|---|---|
| [Figure scripts](Tutorial03_Appendices/figure_scripts.md) | which script makes each figure, what it reads and writes, and which section uses it |
| [Reference figures](Tutorial03_Appendices/reference_figures.md) | what each figure should look like, to check your own |
| [Troubleshooting](Tutorial03_Appendices/troubleshooting.md) | what to do if a script stops with a message, or your figures look different |

Technical terms are explained in the [shared glossary](../glossary.md).

All results are **simulated**: no observations are used, so the comparison shows how the model responds, not how accurate it is.

In expected output, `...` marks lines left out or parts that differ on your computer, such as paths, user names, and times.

## 1. Introduction and Terminal Set-up

**What does Tutorial03 change, and what will it compare?**

Tutorial03 builds on [Tutorial01](../tutorial01-get_started/manual_tutorial01-get_started.md) and [Tutorial02](../tutorial02-mekong_netcdf_4exp/Tutorial_02_Manual_Part_A.md) and uses the same checkout, model program, and Python environment. At the repository root, set `cmf_root` and switch on the environment:

```bash
pwd
cmf_root="$(pwd)"
source .venv/bin/activate
```

`cmf_root` exists only in this terminal; set it again in a new one.

| Experiment (`PROJ`) | Script | What changes from Control |
| --- | --- | --- |
| Control (`control`) | `run-experiment.sh` (provided) | — |
| Deep Channel (`deep_channel`) | `run-deep-channel.sh` (you create it) | Every river channel 3 m deeper |

Both runs cover 2000 from a cold start (no Restart file) and take about a minute each.

Channel depth is hard to measure, so modellers check it against other outputs. After making every channel 3 m deeper:

- Which output changes the most: discharge, water-surface elevation, or flooded area?
- Which one changes the least?

Section 14 answers this.

## 2. Read the river-depth map

**What does the river-depth map tell the model about each channel?**

The channel depth (`rivhgt`, "river height") is the height from the bed to the bank top: bank top − bed = `rivhgt`. So the model puts the bed at `elevtn − rivhgt`, where `elevtn` is the bank-top height. The channel depth is stored in the map and never changes during a run. The sketch shows one channel in each experiment:

<img src="explanation_figure/channel_cross_section.svg" width="640" alt="Sketch of a river channel in Control and Deep Channel: the bank top, the channel bed, the water depth, and the water surface; in Deep Channel the bed is 3 m lower">

### 2.1 How the map tools set the depth

The map tools set each depth from the long-term mean discharge, with these settings in `map/tools/script_params/s01-channel_params.sh`:

```sh
# Channel cross-sections use H=max(HMIN,HC*Q**HP+HO) and W=max(WMIN,WC*Q**WP+WO), in m.
HC=0.1    # Depth coefficient [m/(m3/s)^HP].
HP=0.50   # Depth power-law exponent (dimensionless).
HO=0.00   # Depth offset [m].
HMIN=1.0  # Minimum channel depth [m].
```

`H` is the channel depth and `Q` the long-term mean discharge: the more water a river carries, the deeper its channel (0.1 × √Q), but never shallower than 1 m.

**Find the river-depth map**

List the map files in `map/mekong_15min/netcdf/`:

- Which file holds the channel depths?
- Which file holds the long-term mean discharge?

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

`rivhgt.nc` holds the channel depths, and `outclm.nc` the long-term mean discharge used to make them.

</details>

<br>

**Check the numbers — channels at the minimum**

How many river cells have the smallest possible depth? This command prints the map's channel depths:

```bash
cd "${cmf_root}"
python - <<'EOF'
from netCDF4 import Dataset
import numpy as np
with Dataset("map/mekong_15min/netcdf/rivhgt.nc") as f:
    depth = f.variables["rivhgt"][:]
print(f"Grid: {depth.shape[0]} rows, {depth.shape[1]} columns")
print("River cells:", depth.count(), "  Cells with no river:", np.ma.count_masked(depth))
print(f"Channel depth: smallest {depth.min():.2f} m, middle {np.ma.median(depth):.2f} m, largest {depth.max():.2f} m")
print("River cells at the 1.0 m minimum:", int((depth == 1.0).sum()))
EOF
```

<details>
<summary>Check your answer</summary>

```text
Grid: 120 rows, 80 columns
River cells: 6566   Cells with no river: 3034
Channel depth: smallest 1.00 m, middle 1.00 m, largest 10.85 m
River cells at the 1.0 m minimum: 5031
```

5,031 of 6,566 river cells (77%) are at 1.0 m, because their long-term mean discharge is below 100 m³/s; the deepest channel is 10.85 m, near the Mekong mouth.

</details>

<br>

**Open question — the 1 m minimum**

Why do you think the map tools set a minimum channel depth of 1 m?

<details>
<summary>Think about it, then open</summary>

Without it, the smallest streams would get very shallow channels (0.1 m at 1 m³/s). The 1 m is a default, not a measured depth, so how early small rivers flood partly reflects it. Which minimum suits the Mekong's small rivers is still an open question.

</details>

### Learning Check

- [ ] I can explain how a 3 m deeper channel changes where the water can go before it spills onto the floodplain, using `elevtn − rivhgt`.
- [ ] I can explain why a big river gets a deeper channel than a small one in the map tools' formula.

## 3. Create the Deep Channel map

**What is the one change between Control and Deep Channel?**

Deepening a channel increases how much water it can carry and lowers the water surface. In Deep Channel every river channel is 3 m deeper and nothing else changes, so every difference between the runs comes from the deeper channels.

### 3.1 Add 3 m, or change the formula?

The 3 m can go into the finished map or into the formula (`HO=3.0`), and the 1 m minimum makes them differ. A 25 m³/s river gets 0.5 m from the formula, raised to 1 m: `HO=3.0` adds 3 m before the minimum (3.5 m), the map edit after it (4 m). Most Mekong channels are at the minimum, so the choice matters; changing the formula would also rewrite the shared map files.

### 3.2 Make the map

**Step 1 — edit the script**

Open `s01-prepare_map.py` (Tutorial03 folder) in your text editor. On line 19, change `RIVHGT_INCREMENT_M = 0.0` to `RIVHGT_INCREMENT_M = 3.0`.

**Step 2 — run the script**

Save the file, then run the script from the Tutorial03 folder:

```bash
cd "${cmf_root}"
cd tutorial/tutorial03-rivhgt_modification_v1
python s01-prepare_map.py
```

<details>
<summary>Expected output</summary>

```text
[SUCCESS] Wrote .../tutorial/tutorial03-rivhgt_modification_v1/map_modify/rivhgt_deep.nc
[SUCCESS] Shape=(120, 80); valid=6566; missing=3034
[CHECK] Source SHA-256: be3f737dff56f3f18d07f880a44c7561827ff7bd4ffad9463fb6e7dea424bb5e
[CHECK] Output SHA-256: 629d61b7c6a4a30782a24d0bde4742a9fe141327fddb2f47209e21a50198d408
[CHECK] +3.0 m on valid cells; missing mask, grid, and dtype preserved.
```

</details>

<br>

**Step 3 — read the output**

The script read the shared map (`SOURCE`) and wrote a deeper copy (`OUTPUT`), leaving the shared map unchanged:

```python
SOURCE = SCRIPT_DIR.parents[1] / "map/mekong_15min/netcdf/rivhgt.nc"
OUTPUT = SCRIPT_DIR / "map_modify/rivhgt_deep.nc"
```

The copy has the same 6,566 river cells (`valid`) and 3,034 cells with no river (`missing`), each river cell 3.0 m deeper.

**Troubleshooting:** [Map script asks you to edit the change](Tutorial03_Appendices/troubleshooting.md#map-script-asks-you-to-edit-the-change) · [Map already exists](Tutorial03_Appendices/troubleshooting.md#map-already-exists)

### Learning Check

- [ ] I can describe how I made the Deep Channel map (the line I changed, the script I ran, the file it wrote), and how its checks show that only river channels changed.
- [ ] I can explain why adding 3 m to the map does not give the same channel depths as setting `HO=3.0`.

## 4. Read the Control experiment

**How does an experiment tell the model which river-depth map to use?**

The experiment settings are near the top of `run-experiment.sh`:

```sh
# Control settings. Copy this file to create another independent experiment.
PROJ="control"
RIVHGT="$MAP_NC/rivhgt.nc"
RUNDIR="$SCRIPT_DIR/out/$PROJ"
```

`PROJ` names the experiment and its output folder, `out/control/`. `RIVHGT` names the river-depth file, which the script writes into the namelist (the model's list of settings) for the model to read. Everything else is Tutorial02's Default experiment ([Tutorial02 Section 4](../tutorial02-mekong_netcdf_4exp/Tutorial_02_Manual_Part_A.md#4-read-the-default-experiment)), run for one year.

**Find the river-depth line**

In `run-experiment.sh`, which namelist line passes `RIVHGT` to the model?

<details>
<summary>Check your answer</summary>

`CRIVHGT = "$RIVHGT"`, in the `&NMAP` block. `$MAP_NC` is the shared folder `map/mekong_15min/netcdf/`.

</details>

### Learning Check

- [ ] I can explain how `run-experiment.sh` tells the model which river-depth map to read, using the `RIVHGT` and `CRIVHGT` lines.
- [ ] I can explain why Control and Deep Channel must share the same runoff, start, and settings for their difference to show the effect of deeper channels.

## 5. Create the Deep Channel experiment

**How do you point a copied experiment at the new map?**

Deep Channel (`deep_channel`) is a copy of the Control script with two lines changed: a new name, so its results get their own folder, and the deeper map.

**Step 1 — copy the Control script**

```bash
cd "${cmf_root}"
cd tutorial/tutorial03-rivhgt_modification_v1
cp run-experiment.sh run-deep-channel.sh
```

**Step 2 — edit the copy**

Open `run-deep-channel.sh` in your text editor and make these changes:

**Required:**

1. Line 19, the experiment's name:

   ```sh
   PROJ="deep_channel"
   ```

2. Line 20, the river-depth file:

   ```sh
   RIVHGT="$SCRIPT_DIR/map_modify/rivhgt_deep.nc"
   ```

   `$SCRIPT_DIR` is the script's folder: the model runs in its output folder, so the path must start from a fixed place.

Save the file.

**Step 3 — compare the copy with the original**

```bash
diff run-experiment.sh run-deep-channel.sh
```

**Check the result — two changed lines**

In your comparison:

- Which lines are shown?
- Is any other line different?

<details>
<summary>Check your answer</summary>

```text
19,20c19,20
< PROJ="control"
< RIVHGT="$MAP_NC/rivhgt.nc"
---
> PROJ="deep_channel"
> RIVHGT="$SCRIPT_DIR/map_modify/rivhgt_deep.nc"
```

Only lines 19 and 20; any other line is an accidental edit, and a missing one an unsaved edit.

</details>

### Learning Check

- [ ] I can tell from my comparison with `run-experiment.sh` whether I made an accidental edit.
- [ ] I can explain why `RIVHGT` needs `$SCRIPT_DIR` in front of the new map's name.

## 6. Run Control and Deep Channel

**How can you confirm that the two runs differ only in the river-depth map?**

Run both experiments from the Tutorial03 folder:

```bash
cd "${cmf_root}"
cd tutorial/tutorial03-rivhgt_modification_v1
bash s02-run_control.sh
bash run-deep-channel.sh
```

<details>
<summary>Expected output</summary>

```text
[STEP] Running control with CRIVHGT=.../map/mekong_15min/netcdf/rivhgt.nc
[SUCCESS] control completed in 43s; outputs are under .../tutorial/tutorial03-rivhgt_modification_v1/out/control
[STEP] Running deep_channel with CRIVHGT=.../tutorial/tutorial03-rivhgt_modification_v1/map_modify/rivhgt_deep.nc
[SUCCESS] deep_channel completed in 50s; outputs are under .../tutorial/tutorial03-rivhgt_modification_v1/out/deep_channel
```

</details>

<br>

`s02-run_control.sh` runs `run-experiment.sh` (Section 4); each `[STEP]` line shows the river-depth file that run reads.

**Find the output folders**

List `out/`, then list Deep Channel's folder.

<details>
<summary>Check your answer</summary>

```bash
cd "${cmf_root}"
cd tutorial/tutorial03-rivhgt_modification_v1
pwd
ls -lhF out
cd out/deep_channel
pwd
ls -lhF
```

```text
out/
├── control/
└── deep_channel/
    ├── input_cmf_2000.nam
    ├── log_CaMa_2000.txt
    ├── o_fldfrc2000.nc
    ├── o_outflw2000.nc
    ├── o_rivdph2000.nc
    ├── o_sfcelv2000.nc
    ├── restart2001010100.nc
    └── ...
```

One folder per `PROJ`, each with the four 2000 outputs, the namelist, the log, and the end-of-year Restart file.

</details>

<br>

As in Tutorial02, each daily value is stamped at the end of its day, so 1 January is stamped 2000-01-02 ([Tutorial02 Section 5](../tutorial02-mekong_netcdf_4exp/Tutorial_02_Manual_Part_A.md#5-run-default-for-20002003)).

**Check the result — what the model was given**

Each run saved the namelist it was given. Compare the two:

```bash
cd "${cmf_root}"
cd tutorial/tutorial03-rivhgt_modification_v1
diff out/control/input_cmf_2000.nam out/deep_channel/input_cmf_2000.nam
```

- Which lines differ?
- Why does each one differ?

<details>
<summary>Check your answer</summary>

```text
42c42
< CRIVHGT = ".../map/mekong_15min/netcdf/rivhgt.nc"
---
> CRIVHGT = ".../tutorial/tutorial03-rivhgt_modification_v1/map_modify/rivhgt_deep.nc"
48c48
< CRESTDIR = ".../tutorial/tutorial03-rivhgt_modification_v1/out/control/"
---
> CRESTDIR = ".../tutorial/tutorial03-rivhgt_modification_v1/out/deep_channel/"
68c68
< COUTDIR = ".../tutorial/tutorial03-rivhgt_modification_v1/out/control/"
---
> COUTDIR = ".../tutorial/tutorial03-rivhgt_modification_v1/out/deep_channel/"
```

Three lines: `CRIVHGT`, the river-depth map, and `CRESTDIR` and `COUTDIR`, the folders where each run writes its Restart and results. Everything else is identical, so the map is the only difference the model was given.

</details>

<br>

**Open question — one-year cold start**

Both runs start from the same artificial river state on 1 January 2000. Why might the first months of 2000 mix the start-up with the effect of deeper channels?

<details>
<summary>Think about it, then open</summary>

Deep Channel's rivers have more room to fill from the same start, so early differences mix this filling with the change itself. How long the start matters is still an open question.

</details>

<br>

**Troubleshooting:** [Outputs already exist](Tutorial03_Appendices/troubleshooting.md#outputs-already-exist) · [Required input is missing](Tutorial03_Appendices/troubleshooting.md#required-input-is-missing) · [A run fails](Tutorial03_Appendices/troubleshooting.md#a-run-fails)

### Learning Check

- [ ] I can show, from the two runs' namelists, that the river-depth map is the only setting the model was given differently.
- [ ] I can explain how the two runs keep their results apart, using the `COUTDIR` lines in their namelists.

## 7. Make the six figures

**How do you make the figures that Sections 8–13 read?**

Three scripts make the six figures that Sections 8–13 read. You need both runs from Section 6 and the Python environment switched on.

**Step 1 — check the runs and choose the sites and flood day**

```bash
cd "${cmf_root}"
cd tutorial/tutorial03-rivhgt_modification_v1
python a01-analyze_outputs.py --validate-only
python a01-analyze_outputs.py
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
[SUCCESS] Wrote analysis summaries, provisional sites/event, regional area series, and event difference map.
[EVENT:PROVISIONAL] {..., 'site': 'Phnom Penh', ..., 'represented_day': '2000-09-21', 'control_peak_sfcelv_m': 12.497422218322754}
[REGION:PROVISIONAL] Cell-center box: 104.0-108.0E, 8.0-13.0N; boundary-crossing catchments assigned by center.
```

</details>

<br>

The first command checked that the runs line up (366 days, same grid); the second picked, and saved in `analysis/`:

- **Three sites**: the river cells nearest Vientiane (upstream, one channel), Phnom Penh (where the delta starts to split), and Can Tho (in the delta).
- **The flood day**: 21 September 2000, the day Control's water level at Phnom Penh is highest.
- **The delta study area**: the rectangle from 104°E to 108°E and from 8°N to 13°N, over the lower Mekong and the delta, where the flooded area is added up.

You mapped these places in Tutorial02 Part B, Figure 1a, on the same grid as the maps in Sections 8–13:

<img src="../tutorial02-mekong_netcdf_4exp/figure/f01a-upstream_area.png" width="450" alt="Tutorial02 Figure 1a: upstream drainage area over the model domain, with the Tutorial02 stations marked, including Vientiane, Prek Kdam, and Can Tho">

*Tutorial02 Figure 1a. Upstream drainage area (km²) of each cell, with the Tutorial02 stations marked.*

Vientiane and Can Tho are the same cells as in Tutorial02; Phnom Penh is the cell just south of Prek Kdam's, where the Tonle Sap river joins the Mekong.

"Provisional" means chosen by a simple rule that has not been reviewed yet.

**Step 2 — downscale the flood day**

```bash
bash s04-downscale_event.sh
```

<details>
<summary>Expected output</summary>

```text
[STEP] Building existing downscaler with gfortran
...
Warning: Possible change of value in conversion from REAL(8) to REAL(4) at (1) [-Wconversion]
[SUCCESS] Derived flddph=max(rivdph-rivhgt,0) for 2000-09-22 00:00:00
[CHECK] time index=264; shape=(120, 80); valid=3453; missing=6147; range=0..18.0938 m
...
[STEP] Downscaling control in requested extent 102-108E, 9-15N
...
[CHECK] cells=129600; assigned=95543; min=0 m; max=17.5362 m; bytes=518400
[SUCCESS] control downscaling output: .../tutorial/tutorial03-rivhgt_modification_v1/out/downscaling/control/flddph_1min_provisional.bin
[SUCCESS] Derived flddph=max(rivdph-rivhgt,0) for 2000-09-22 00:00:00
[CHECK] time index=264; shape=(120, 80); valid=3453; missing=6147; range=0..16.0039 m
...
[CHECK] cells=129600; assigned=95543; min=0 m; max=16.0039 m; bytes=518400
[SUCCESS] deep_channel downscaling output: .../tutorial/tutorial03-rivhgt_modification_v1/out/downscaling/deep_channel/flddph_1min_provisional.bin
[WARNING] Reference-point, event, and regional-area choices remain provisional pending researcher review.
```

</details>

<br>

The script spread the flood day's water over a fine terrain map for both runs (Section 13). The four `Warning` lines come from building the program the first time and do not stop it.

**Troubleshooting:** [Downscaling asks for the flood day first](Tutorial03_Appendices/troubleshooting.md#downscaling-asks-for-the-flood-day-first) · [Downscaler cannot be built](Tutorial03_Appendices/troubleshooting.md#downscaler-cannot-be-built)

**Step 3 — draw the figures**

```bash
python v01-plot_results.py
```

<details>
<summary>Expected output</summary>

```text
[SUCCESS] Wrote .../tutorial/tutorial03-rivhgt_modification_v1/figure/f01-rivhgt_map_change.png
[SUCCESS] Wrote .../tutorial/tutorial03-rivhgt_modification_v1/figure/f02-model_fields.png
[SUCCESS] Wrote .../tutorial/tutorial03-rivhgt_modification_v1/figure/f03-river_timeseries.png
[SUCCESS] Wrote .../tutorial/tutorial03-rivhgt_modification_v1/figure/f04-flood_fraction_and_cell_area.png
[SUCCESS] Wrote .../tutorial/tutorial03-rivhgt_modification_v1/figure/f05-event_sensitivity.png
[SUCCESS] Wrote .../tutorial/tutorial03-rivhgt_modification_v1/figure/f06-one_minute_inundation.png
```

</details>

<br>

The figures are in `figure/` and appear in Sections 8–13; compare them with the [reference figures](Tutorial03_Appendices/reference_figures.md). Keep this terminal open for Section 13, which uses the Step 2 `[CHECK]` lines.

**Troubleshooting:** [Maps in different colours from the references](Tutorial03_Appendices/troubleshooting.md#maps-in-different-colours-from-the-references)

## 8. Analyse the river-depth change

**Did the map change only the river channels, and by the same amount?**

Figure 1 shows the change you made in Section 3:

<img src="figure/f01-rivhgt_map_change.png" width="750" alt="Figure 1: channel depth in Control and Deep Channel, and their difference">

*Figure 1. Channel depth (`rivhgt`, m) of every river cell. Left: Control. Centre: Deep Channel. Both share one colour scale that stops at about 8.8 m, so deeper channels show its top colour. Right: Deep Channel minus Control (m), from −3 m to +3 m. Blank cells are sea or outside the map.*

In CaMa-Flood, every land cell has one river channel, so the left and centre maps colour each whole cell by its channel's depth.

- **Left map (Control).** Most channels are at the 1 m minimum (Section 2), so most of the land is the lowest colour.
- **Centre map (Deep Channel).** Those channels are now 4 m deep, so the land turns blue-green. The large rivers look unchanged because the colour scale stops at 8.8 m.
- **Right map (Deep Channel − Control).** One solid red, at +3 m: every channel is 3 m deeper.

**Check the result — small and large rivers**

In Figure 1 above:

- A 1 m channel becomes 4 m deep. How much more water can it hold before it spills onto the floodplain?
- The deepest channel goes from 10.85 m to 13.85 m. Why does the extra 3 m matter less there?

<details>
<summary>Check your answer</summary>

Width and length stay the same, so the water a channel holds before it spills grows with its depth: the 4 m channel holds four times as much, the 13.85 m channel only about 28% more. With 77% of channels at 1 m, the change matters most for small rivers.

</details>

### Learning Check

- [ ] On Figure 1, I can explain why every land cell is coloured, not only the large rivers.
- [ ] I can explain why the same 3 m deepening matters more for a small river than for the Mekong main stem, using the water each channel holds before it spills.

## 9. Analyse the four model outputs

**What does each of the four outputs measure in the river?**

Each run wrote four outputs. Discharge is the day's average; the other three are the state at the end of the day:

- **Discharge (`outflw`)**, in m³/s.
- **Channel water depth (`rivdph`)**: the water's depth above the channel bed, in m.
- **Water-surface elevation (`sfcelv`)**: the water surface's height above sea level, in m (sketch in Section 2).
- **Flooded fraction (`fldfrc`)**: the share of each catchment under water, from 0 to 1.

Figure 2 shows how differently the four outputs describe the same day:

<img src="figure/f02-model_fields.png" width="750" alt="Figure 2: Control's discharge, water depth, water-surface elevation, and flooded fraction on the flood day">

*Figure 2. Control on the flood day, 21 September 2000. Top left: discharge (m³/s, day average). Top right: channel water depth (m). Bottom left: water-surface elevation above sea level (m). Bottom right: flooded fraction (0 to 1). Depth and elevation are end-of-day values. Each map's colour scale runs from its 1st to its 99th percentile, flooded fraction from 0 to 1. Blank cells have no output in this run.*

Discharge grows downstream, because each cell carries the water from everything upstream: about 11,000 m³/s at Vientiane and 55,000 m³/s at Phnom Penh. The water is deepest along these large rivers. The water-surface elevation mostly shows the land's height, from about 5,000 m on the north-western plateau to near 0 m at the coast, because it is measured from sea level. Flooding is concentrated around Tonle Sap lake and in the delta, where low, flat land lets water spread once it rises above the banks.

**Think about it — two kinds of discharge**

In Section 2, the map tools sized each channel from discharge (`outclm.nc`), but the model needs those channels to calculate discharge (`outflw`):

- How can the channel sizes come from discharge, if the model needs the channels before it can calculate discharge?
- How do the two discharges differ?

<details>
<summary>Think about it, then open</summary>

They are two different discharges, made in turn. Before any run, the map tools add up average runoff along the network into a rough long-term average (`outclm.nc`) and size the channels from it; the model then uses those channels to calculate the daily discharge (`outflw`). So deeper channels do not change `outclm.nc`.

</details>

### Learning Check

- [ ] I can say which of the four outputs is a daily average and which are end-of-day values, and why that matters when they are compared on one day.
- [ ] I can explain the difference between channel water depth and water-surface elevation, using the channel sketch in Section 2.

## 10. Compare the river through time

**Why does the water not get 3 m deeper when the channel does?**

A deeper channel lowers the water surface, but not as much as it lowers the bed. The surface is the channel bed plus the water depth (`sfcelv = elevtn − rivhgt + rivdph`): the bed drops 3 m, but the water gets deeper too, so the surface drops by less than 3 m.

The three sites' cells, from `analysis/provisional_sites.csv`:

| Site | Model cell (column, row) | Distance from the city to the cell centre |
| --- | --- | --- |
| Vientiane | (51, 69) | 6.1 km |
| Phnom Penh | (60, 94) | 9.4 km |
| Can Tho | (64, 100) | 11.3 km |

Figure 3 follows the two runs through the year at the three sites:

<img src="figure/f03-river_timeseries.png" width="750" alt="Figure 3: discharge, water depth, and water-surface elevation through 2000 at three sites, Control and Deep Channel">

*Figure 3. Daily values through 2000 at the three sites: Vientiane (top row), Phnom Penh (middle), Can Tho (bottom). Columns: discharge (m³/s), channel water depth (m), water-surface elevation above sea level (m). Blue is Control, orange Deep Channel. Each panel has its own vertical scale.*

At Vientiane, discharge and water depth are almost the same in both runs and the water surface is about 3 m lower all year: with the same slope and the same water, the river flows at the same depth, so its surface drops with the bed. Nearer the sea, the water downstream holds the surface up, so the deeper channel fills instead: over 2000 the water is 2.4 m deeper at Phnom Penh and 2.7 m deeper at Can Tho, and the surface drops by only 0.3 m to 0.6 m. Discharge changes most at Can Tho; Section 12 asks where that water comes from.

**Check the numbers — the three sites on the flood day**

This command prints both runs at the three sites on the flood day, from `analysis/provisional_timeseries.csv`:

```bash
cd "${cmf_root}"
cd tutorial/tutorial03-rivhgt_modification_v1
python - <<'EOF'
import pandas as pd
t = pd.read_csv("analysis/provisional_timeseries.csv")
day = t[t.time_coordinate_interval_end == "2000-09-22T00:00:00"].set_index("site")
for site in ("Vientiane", "Phnom Penh", "Can Tho"):
    r = day.loc[site]
    print(f"{site}:")
    print(f"  Water depth:   Control {r.control_rivdph:.2f} m, Deep Channel {r.deep_channel_rivdph:.2f} m")
    print(f"  Water surface: Control {r.control_sfcelv:.2f} m, Deep Channel {r.deep_channel_sfcelv:.2f} m")
    print(f"  Discharge:     Control {r.control_outflw:.0f} m3/s, Deep Channel {r.deep_channel_outflw:.0f} m3/s")
EOF
```

On the flood day at Phnom Penh:

- How much deeper is the water, and how much lower is its surface?
- Does that fit the explanation above?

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

2.38 m deeper and 0.62 m lower, which fits: 2.38 m − 3 m = −0.62 m. At Vientiane, discharge and water depth both fall on this day.

</details>

<br>

**Open question — site choice**

Why might choosing a different cell for Phnom Penh also change the flood day?

<details>
<summary>Think about it, then open</summary>

The flood day is Control's highest water level at this cell; a neighbouring cell, perhaps on another branch, could peak on another day and change every flood-day result in Sections 9–13. Which cell is best is still an open question.

</details>

### Learning Check

- [ ] I can explain why the water does not get 3 m deeper when the channel does, using `sfcelv = elevtn − rivhgt + rivdph` and Figure 3.
- [ ] I can explain why the three sites are labelled provisional, and what that means for analysing Figure 3.

## 11. Turn flooded fraction into flooded area

**How do you add up flooding over the delta study area?**

Two flood numbers are easy to mix up: flooded fraction, the share of one catchment under water, and flooded area, in km². Catchments differ in size, so only areas can be added up: the fraction times the catchment area (`ctmare`) gives the flooded area, summed over the 210 catchments whose cell centres lie in the delta study area (Section 7).

Figure 4 goes from fraction, to area, to the total over the delta study area:

<img src="figure/f04-flood_fraction_and_cell_area.png" width="750" alt="Figure 4: flooded fraction, flooded area per catchment, and the total flooded area in the delta study area through 2000">

*Figure 4. Flooding in Control (left) and Deep Channel (right). Top row: flooded fraction on the flood day, 21 September 2000 (0 to 1). Middle row: flooded area of each catchment on that day (km²), with slightly different colour scales. The dashed box is the delta study area. Bottom: total flooded area in the delta study area for each day of 2000 (km²); blue is Control and orange is Deep Channel. Blank cells have no output in this run.*

Deeper channels reduce flooding in the delta study area on almost every day, but only partly: smaller floods now stay in the channel, while larger ones still overflow (on the flood day, 129 catchments are flooded instead of 170). The difference is largest in November and December, after the peak, when Deep Channel's floodplains empty sooner.

**Check the numbers — the delta on the flood day**

This command prints the flooded area in the delta study area on the flood day:

```bash
cd "${cmf_root}"
cd tutorial/tutorial03-rivhgt_modification_v1
python - <<'EOF'
import pandas as pd
a = pd.read_csv("analysis/provisional_flooded_area.csv")
day = a[a.time_coordinate_interval_end == "2000-09-22T00:00:00"].iloc[0]
print(f"Flooded area in the delta study area on the flood day: Control {day.control_flooded_area_km2:.0f} km2, Deep Channel {day.deep_channel_flooded_area_km2:.0f} km2")
EOF
```

<details>
<summary>Check your answer</summary>

```text
Flooded area in the delta study area on the flood day: Control 38149 km2, Deep Channel 34383 km2
```

3,766 km² less flooding in Deep Channel on the flood day.

</details>

<br>

**Open question — the edges of the delta study area**

Why does the difference in flooded area depend on where the edges of the delta study area are drawn?

<details>
<summary>Think about it, then open</summary>

The 3,766 km² is for the delta study area only, not the whole delta. Its edges cut through catchments, each counted in full if its centre is inside and left out if not, so a different rectangle or rule gives a different total. Which rectangle best describes the delta is still an open question.

</details>

### Learning Check

- [ ] I can explain why flooded fraction must be multiplied by `ctmare` before it can be added up over the delta study area.
- [ ] I can explain why a flooded area added up over the delta study area should always be given with its rectangle and the cell-centre rule.

## 12. Analyse the differences between the two runs

**Do deeper channels change the river the same way everywhere?**

Figure 5 shows where across the basin the deeper channels change the river:

<img src="figure/f05-event_sensitivity.png" width="750" alt="Figure 5: Deep Channel minus Control on the flood day for discharge, water depth, water-surface elevation, and flooded fraction">

*Figure 5. Deep Channel minus Control on the flood day, 21 September 2000. Top left: discharge (m³/s). Top right: channel water depth (m). Bottom left: water-surface elevation (m). Bottom right: flooded fraction. Red is larger in Deep Channel, blue smaller, grey barely changed. Each scale is centred on zero and capped at the 98th percentile of the differences, shown on its colour bar; larger differences take the end colour. Blank cells have no output in this run.*

The water surface is lower in 3,394 of the 3,453 cells, because the water depth almost never rises enough to make up for the lower bed. The water depth rises most in the flat lowlands, where the level is held up by the water downstream and, in the end, by the sea (as at Can Tho), and hardly at all in the steep north, where the surface drops with the bed (as at Vientiane). Discharge falls along the Mekong below Vientiane and rises on some delta reaches, and flooded fraction falls in patches in the lowlands and the delta.

**Check the numbers — discharge goes both ways**

This command counts the cells where Deep Channel's discharge is higher and lower, and prints the range and the colour cap:

```bash
cd "${cmf_root}"
cd tutorial/tutorial03-rivhgt_modification_v1
python - <<'EOF'
import numpy as np
from netCDF4 import Dataset
with Dataset("analysis/difference_at_event.nc") as f:
    d = f.variables["delta_outflw"][:].compressed()
print("River cells where Deep Channel's discharge is higher:", (d > 0).sum(), " lower:", (d < 0).sum())
print(f"Discharge difference: from {d.min():.0f} m3/s to {d.max():.0f} m3/s")
print(f"Colour cap in Figure 5: {np.percentile(np.abs(d), 98):.0f} m3/s")
EOF
```

<details>
<summary>Check your answer</summary>

```text
River cells where Deep Channel's discharge is higher: 1130  lower: 2140
Discharge difference: from -5011 m3/s to 6547 m3/s
Colour cap in Figure 5: 1804 m3/s
```

Lower in about twice as many cells as higher. Differences up to 6,547 m³/s are far beyond the 1,804 m³/s cap, so they all show in the end colour.

</details>

<br>

**Think about it — where Can Tho's extra water comes from**

Both runs get the same runoff. This command prints each site's yearly mean discharge:

```bash
python - <<'EOF'
import pandas as pd
t = pd.read_csv("analysis/provisional_timeseries.csv")
for site in ("Vientiane", "Phnom Penh", "Can Tho"):
    g = t[t.site == site]
    c, d = g.control_outflw.mean(), g.deep_channel_outflw.mean()
    print(f"{site}: yearly mean discharge Control {c:.0f} m3/s, Deep Channel {d:.0f} m3/s ({100*(d-c)/c:+.0f}%)")
EOF
```

Over the year, about a quarter more water passes Can Tho in Deep Channel. Where can that extra water come from, if no extra runoff was added?

<details>
<summary>Think about it, then open</summary>

```text
Vientiane: yearly mean discharge Control 5055 m3/s, Deep Channel 5055 m3/s (+0%)
Phnom Penh: yearly mean discharge Control 17544 m3/s, Deep Channel 17889 m3/s (+2%)
Can Tho: yearly mean discharge Control 9265 m3/s, Deep Channel 11534 m3/s (+24%)
```

Not from new water: both runs get the same runoff. So in Control this water must reach the sea another way, by another branch of the delta: deeper channels change how the delta shares its water. Which branch carries less is still an open question.

</details>

<br>

**Open question — the cause of the pattern**

Why can Figure 5 show where discharge changes, but not why it changes there?

<details>
<summary>Think about it, then open</summary>

The experiment changes every channel at once, so the maps show where the river responds, not which process causes it. The cause is still an open question.

</details>

### Learning Check

- [ ] On Figure 5, I can describe how the sign of the discharge difference changes across the basin, without saying what causes it.
- [ ] I can explain what the colour cap in Figure 5 hides.
- [ ] I can explain why Figure 5 shows how the model responds to deeper channels, not what deepening the real Mekong's channels would do.

## 13. Analyse the one-minute flood depth

**What does downscaling add to the coarse flood result?**

The model gives one flood depth per 25 km cell; downscaling (finer detail from terrain) spreads it over a one-minute (about 2 km) terrain map, so the water lies in low ground. Its input, the floodplain depth, is easy to mix up with the water depth: water depth is measured from the bed, floodplain depth from the bank top. So floodplain depth is water depth minus channel depth (`max(rivdph − rivhgt, 0)`), zero while the river stays in its channel.

Figure 6 zooms in on the lower Mekong and the delta:

<img src="figure/f06-one_minute_inundation.png" width="750" alt="Figure 6: one-minute flood depth on the flood day in Control and Deep Channel">

*Figure 6. Floodplain depth (m) on 21 September 2000 on the one-minute terrain map of the lower Mekong, Tonle Sap lake, and the delta: Control (left), Deep Channel (right), one colour scale. 0 m is dry land; light grey pixels belong to no catchment, mostly sea.*

In both runs the flood follows the low ground: deepest in and around Tonle Sap lake and along the Mekong above Phnom Penh, shallower over much of the delta. The two maps look alike: mostly the same land floods in both runs. The difference is mostly in depth, with shallower flooding above Phnom Penh in Deep Channel.

**Check the numbers — the deepest pixel**

In Section 7, Step 2, each run printed two `[CHECK]` lines: the model grid, then the one-minute result. From the second, how deep is each run's deepest pixel?

<details>
<summary>Check your answer</summary>

17.54 m in Control and 16.00 m in Deep Channel, from the same 95,543 assigned pixels.

</details>

### Learning Check

- [ ] I can explain how `a02-prepare_downscale_input.py` turns channel water depth into floodplain depth, and why it never goes below zero.
- [ ] I can explain what Figure 6 adds to Figure 4, and what it cannot show about the model's result.

## 14. Summary and open questions

**What did deeper channels change in the model, and what stays unresolved?**

| Output | What deeper channels did | Figure |
| --- | --- | --- |
| Channel depth | 3 m deeper on every river channel | 1 |
| Water surface | 2.45 m lower on average over 2000; lower in 3,394 of 3,453 river cells on the flood day | 3, 5 |
| Water depth | Deeper at Phnom Penh and Can Tho, shallower at Vientiane on the flood day | 3, 5 |
| Discharge | 2% higher on average over 2000 (494 m³/s to 502 m³/s); lower in 2,140 river cells and higher in 1,130 on the flood day | 3, 5 |
| Flooding | Flooded fraction 32% smaller on average over 2000; 3,766 km² less flooded area in the delta study area on the flood day | 4 |
| One-minute flood depth | Much the same pattern, shallower above Phnom Penh; deepest pixel 16.00 m instead of 17.54 m | 6 |

Discharge changes the least, and the water surface and flooding the most, so a model's channel depths are better checked against water levels or flood extent than against discharge alone (Yamazaki 2025).

Open questions:

- Why do the map tools set a minimum channel depth of 1 m, and which minimum suits the Mekong's small rivers? (Section 2)
- Why might the first months of 2000 mix the start-up with the effect of deeper channels? (Section 6)
- Why might choosing a different cell for Phnom Penh also change the flood day? (Section 10)
- Why does the difference in flooded area depend on where the edges of the delta study area are drawn? (Section 11)
- Why can Figure 5 show where discharge changes, but not why it changes there? (Section 12)
- Which branch of the delta carries less water in Deep Channel? (Section 12)

These results come from one year, a cold start, and provisional sites, flood day, and delta study area, with no observations.

Further reading: Yamazaki, D. (2025). Advancing global river hydrodynamics simulations by catchment-based macro-scale floodplain modeling approach. *Geoscience Letters*, 12:72. <https://doi.org/10.1186/s40562-025-00452-z>: how CaMa-Flood represents channels and floodplains, and why channel depth is one of its most uncertain parameters.

Back to the [top](#tutorial03-modify-the-river-depth-map).
