# Tutorial03: Modify the River-Depth Map

In this tutorial you make every river channel in the Mekong map 3 m deeper, run the model for 2000 with the original and the deeper channels, and compare how the rivers and floodplains respond. You make the deeper map and the second experiment yourself, then analyse the results in six figures.

By the end of Tutorial03 you will be able to:

- Explain how the river map sets each channel's depth, and make every channel 3 m deeper without changing the shared map;
- Create the Deep Channel experiment yourself by copying the Control script and changing two lines;
- Show, from the settings the model was given, that the two runs differ only in the channel depth;
- Compare the two runs in figures: water depth, water-surface height, discharge, and flooding;
- Say what one-minute flood maps add, and what the figures cannot show about the real rivers.

Contents:

1. [Introduction and Terminal Set-up](#1-introduction-and-terminal-set-up)
2. [Read the river-depth map](#2-read-the-river-depth-map)
3. [Create the Deep Channel map](#3-create-the-deep-channel-map)
4. [Read the Control experiment](#4-read-the-control-experiment)
5. [Create the Deep Channel experiment](#5-create-the-deep-channel-experiment)
6. [Run Control and Deep Channel](#6-run-control-and-deep-channel)
7. [Scripts for Analysing the Two Runs](#7-scripts-for-analysing-the-two-runs)
8. [Analyse the river-depth change (Figure 1)](#8-analyse-the-river-depth-change-figure-1)
9. [Analyse the four model outputs (Figure 2)](#9-analyse-the-four-model-outputs-figure-2)
10. [Compare the river through time (Figure 3)](#10-compare-the-river-through-time-figure-3)
11. [Turn flooded fraction into flooded area (Figure 4)](#11-turn-flooded-fraction-into-flooded-area-figure-4)
12. [Analyse the differences between the two runs (Figure 5)](#12-analyse-the-differences-between-the-two-runs-figure-5)
13. [Analyse the one-minute flood depth (Figure 6)](#13-analyse-the-one-minute-flood-depth-figure-6)
14. [Summary and open questions](#14-summary-and-open-questions)

## Appendices

These are in `Tutorial03_Appendices/`.

| Appendix | Read it when you want to know… |
|---|---|
| [Control script settings](Tutorial03_Appendices/control_script.md) | every setting in `run-experiment.sh`, and how the river-depth file reaches the model |
| [Figure scripts](Tutorial03_Appendices/figure_scripts.md) | which script makes each figure, what it reads and writes, and which section uses it |
| [Reference figures](Tutorial03_Appendices/reference_figures.md) | what each figure should look like, to check your own |
| [Troubleshooting](Tutorial03_Appendices/troubleshooting.md) | what to do if a script stops with a message, or your figures look different |

For plain-language explanations of technical terms, see the [shared glossary](../glossary.md), which all tutorials use.

All results are **simulated**. No observations are used; the comparison shows how the model responds to deeper channels, not how accurate it is.

In expected output, `...` marks lines left out, or parts that differ on your computer, such as your repository path, user name, and dates and times.

## 1. Introduction and Terminal Set-up

**What does Tutorial03 change, and what will it compare?**

Tutorial03 builds on [Tutorial01](../tutorial01-get_started/manual_tutorial01-get_started.md) and [Tutorial02](../tutorial02-mekong_netcdf_4exp/Tutorial_02_Manual_Part_A.md). It uses the same checkout, the same model program, and the same Python environment. Switch on the Python environment:

```bash
cd "${cmf_root}"
source .venv/bin/activate
```

You will run two experiments over the same Mekong rivers:

- **Control (`control`)**: the river map as it comes. You are given this experiment.
- **Deep Channel (`deep_channel`)**: every river channel is 3 m deeper; everything else is the same as Control. You create the deeper map and this experiment yourself.

Each experiment has a short name, a `PROJ` name, and a script:

| Experiment (`PROJ`) | Script | What changes from Control |
| --- | --- | --- |
| Control (`control`) | `run-experiment.sh` (provided) | — |
| Deep Channel (`deep_channel`) | `run-deep-channel.sh` (you create it) | Every river channel 3 m deeper |

Both runs cover the year 2000 and start from a cold start (no Restart file). Each takes about a minute.

A question to keep in mind: channel depth is hard to measure, so modellers often check it against other outputs. After making every channel 3 m deeper:

- Which output changes the most: discharge, water-surface elevation, or flooded area
- Which one changes the least

Section 14 comes back to this.

## 2. Read the river-depth map

**What does the river-depth map tell the model about each channel?**

Each river cell has a channel of fixed depth below its bank top. The model puts the channel bed at the bank-top height minus that depth (`elevtn − rivhgt`). Water fills the channel first, and spills onto the floodplain only when it rises above the bank top.

The sketch below shows one channel in each experiment, with the names the model uses:

<img src="explanation_figure/channel_cross_section.svg" width="640" alt="Sketch of a river channel in Control and Deep Channel: the bank top, the channel bed, the water depth, and the water surface; in Deep Channel the bed is 3 m lower">

The channel depth `rivhgt` is a map parameter (a value stored in the map): the model reads it once at the start and never changes it.

### 2.1 How the map tools set the depth

The map tools size each channel from its long-term mean discharge (average river flow over many years): bigger rivers get deeper channels, and no channel is shallower than 1 m. The depth settings are in `map/tools/script_params/s01-channel_params.sh`:

```sh
# Channel cross-sections use H=max(HMIN,HC*Q**HP+HO) and W=max(WMIN,WC*Q**WP+WO), in m.
HC=0.1    # Depth coefficient [m/(m3/s)^HP].
HP=0.50   # Depth power-law exponent (dimensionless).
HO=0.00   # Depth offset [m].
HMIN=1.0  # Minimum channel depth [m].
```

Here `H` is the channel depth and `Q` the long-term mean discharge, so depth = 0.1 × √Q, but never less than 1 m.

**Find the river-depth map**

The map files the model reads are in `map/mekong_15min/netcdf/`. Go there and list them. Which file holds:

- The channel depths
- The long-term mean discharge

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

`rivhgt.nc` holds the channel depths, and `outclm.nc` the long-term mean discharge the map tools used to make them.

</details>

<br>

**Check the numbers — channels at the minimum**

How many river cells have the smallest possible depth? This command prints the size of the map and its channel depths:

```bash
cd "${cmf_root}"
python - <<'EOF'
from netCDF4 import Dataset
import numpy as np
with Dataset("map/mekong_15min/netcdf/rivhgt.nc") as f:
    depth = f.variables["rivhgt"][:]
print("Grid (rows, columns):", depth.shape)
print("River cells:", depth.count(), "  Cells with no river:", np.ma.count_masked(depth))
print(f"Channel depth (m): smallest {depth.min():.2f}, middle {np.ma.median(depth):.2f}, largest {depth.max():.2f}")
print("River cells at the 1.0 m minimum:", int((depth == 1.0).sum()))
EOF
```

<details>
<summary>Check your answer</summary>

```text
Grid (rows, columns): (120, 80)
River cells: 6566   Cells with no river: 3034
Channel depth (m): smallest 1.00, middle 1.00, largest 10.85
River cells at the 1.0 m minimum: 5031
```

5,031 of the 6,566 river cells (77%) are at the 1.0 m minimum, because their long-term mean discharge is below 100 m³/s. Only the larger rivers have deeper channels, up to 10.85 m near the Mekong mouth.

</details>

<br>

**Open question — one change for every river**

Is adding the same 3 m to every river channel the only way to make the model's channels deeper?

<details>
<summary>Think about it, then open</summary>

No: changing the settings of the formula would deepen big and small rivers by different amounts, and Section 3 shows one example. Tutorial03 uses one simple change because it is easy to describe, not because it is the natural or only choice. How best to deepen the model's channels is still an open question.

</details>

### Learning Check

- [ ] I can explain how a 3 m deeper channel changes where the water can go before it spills onto the floodplain, using `elevtn − rivhgt`.
- [ ] I can explain why a big river gets a deeper channel than a small one in the map tools' formula.

## 3. Create the Deep Channel map

**How do you make every channel deeper without changing the shared map?**

Control reads the shared river-depth map, which other tutorials use too. Deep Channel needs its own copy of the map, with 3 m added to every river channel, saved in this tutorial's `map_modify/` folder.

### 3.1 Add 3 m, or change the formula?

Adding 3 m to the finished map is not the same as setting `HO=3.0` in the formula, because of the 1 m minimum. The table compares a small and a large river:

| River | Control | Add 3 m to the map | Set `HO=3.0` |
| --- | --- | --- | --- |
| Small (`Q` = 25 m³/s, so 0.1 × √25 = 0.5 m) | 1.0 m | 4.0 m | 3.5 m |
| Large (`Q` = 10,000 m³/s, so 0.1 × √10000 = 10 m) | 10.0 m | 13.0 m | 13.0 m |

For most Mekong channels, which sit at the 1 m minimum, the two ways give different depths. Changing the formula would also mean rerunning the map tools, which rewrite the files in the shared map folder.

### 3.2 Make the map

`s01-prepare_map.py`, in the Tutorial03 folder, reads the shared map and writes the deeper copy. These lines set where it reads from, where it writes to, and the size of the change:

```python
SOURCE = SCRIPT_DIR.parents[1] / "map/mekong_15min/netcdf/rivhgt.nc"
OUTPUT = SCRIPT_DIR / "map_modify/rivhgt_deep.nc"
# Learner activity: change this to 3.0 before creating the Deep Channel map.
RIVHGT_INCREMENT_M = 0.0
```

These lines add the change only to river cells (`valid`), so cells with no river stay empty:

```python
valid = np.isfinite(values) & (values != np.float32(fill))
...
modified[valid] = (
    modified[valid] + np.float32(RIVHGT_INCREMENT_M)
).astype(np.float32)
```

You edit this script, which is expected; the shared map itself is never edited. Open it:

```bash
cd "${cmf_root}"
cd tutorial/tutorial03-rivhgt_modification_v1
nano s01-prepare_map.py
```

**Required:**

1. Line 19, the size of the change:

   ```python
   RIVHGT_INCREMENT_M = 3.0
   ```

**Save the file first.** `python` runs the file as saved, not what is open in the editor (in `nano`: Ctrl+O, Enter, then Ctrl+X). Then run the script:

```bash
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

The new map has the same 6,566 river cells and 3,034 empty cells as the shared map, with every channel 3.0 m deeper. The SHA-256 checksum (a fingerprint of the file) of the shared map should match yours exactly.

**Check the result — the new map**

In the output above:

- Which line shows that the shared map was not changed?
- Which line shows how many channels got deeper?

<details>
<summary>Check your answer</summary>

The `[CHECK] Source SHA-256` line: the script takes the shared map's fingerprint before and after writing, and stops if it changed. The `[SUCCESS] Shape` line gives `valid=6566`, the number of river cells whose channels are now 3 m deeper.

</details>

<br>

**Troubleshooting:** [Map script asks you to edit the change](Tutorial03_Appendices/troubleshooting.md#map-script-asks-you-to-edit-the-change) · [Map already exists](Tutorial03_Appendices/troubleshooting.md#map-already-exists)

### Learning Check

- [ ] I can describe how I made the Deep Channel map (the line I changed, the script I ran, the file it wrote), and how its checks show that only river channels changed.
- [ ] I can explain why adding 3 m to the map does not give the same channel depths as setting `HO=3.0`.

## 4. Read the Control experiment

**How does an experiment tell the model which river-depth map to use?**

The Control script keeps the experiment's name and its river-depth file near the top. It then writes the namelist (the model's list of settings), and the model reads the river-depth file named there.

Open `run-experiment.sh` in the Tutorial03 folder. Its experiment settings are near the top:

```sh
# Control settings. Copy this file to create another independent experiment.
PROJ="control"
RIVHGT="$MAP_NC/rivhgt.nc"
RUNDIR="$SCRIPT_DIR/out/$PROJ"
```

`PROJ` names the experiment and its output folder, `out/control/`, and `RIVHGT` names the river-depth file. One line of the namelist that `run-experiment.sh` writes, in its `&NMAP` block:

```text
CRIVHGT = "$RIVHGT"
```

The model reads exactly the path in `CRIVHGT`; it does not look for the file in the map folder. This line of the same namelist lists the four outputs:

```text
CVARSOUT = "outflw,rivdph,sfcelv,fldfrc"
```

The routing, floodplain, and time-step settings are those of Tutorial02's Default experiment ([Tutorial02 Section 4](../tutorial02-mekong_netcdf_4exp/Tutorial_02_Manual_Part_A.md#4-read-the-default-experiment)), run for one year. All settings are on the [Control script settings](Tutorial03_Appendices/control_script.md) page. You run Control with `s02-run_control.sh`, a three-line script that runs `run-experiment.sh` (Section 6).

**Find the river-depth line**

In `run-experiment.sh`, find:

- The namelist line that tells the model which river-depth file to read.
- The setting near the top that fills it in.

<details>
<summary>Check your answer</summary>

`CRIVHGT = "$RIVHGT"` in the `&NMAP` block, filled in by `RIVHGT="$MAP_NC/rivhgt.nc"` near the top. `$MAP_NC` is the shared folder `map/mekong_15min/netcdf/`.

</details>

### Learning Check

- [ ] I can explain how `run-experiment.sh` tells the model which river-depth map to read, using the `RIVHGT` and `CRIVHGT` lines.
- [ ] I can explain why Control and Deep Channel must share the same runoff, start, and settings for their difference to show the effect of deeper channels.

## 5. Create the Deep Channel experiment

**How do you point a copied experiment at the new map?**

Deep Channel (`deep_channel`) is a copy of the Control script with two lines changed. Its new name sends its results to their own folder, and its new river-depth file makes the model read the deeper map. Everything else stays the same, which is what makes the comparison fair.

Copy the Control script and open the copy:

```bash
cd "${cmf_root}"
cd tutorial/tutorial03-rivhgt_modification_v1
cp run-experiment.sh run-deep-channel.sh
nano run-deep-channel.sh
```

**Required:**

1. Line 19, the experiment's name:

   ```sh
   PROJ="deep_channel"
   ```

2. Line 20, the river-depth file:

   ```sh
   RIVHGT="$SCRIPT_DIR/map_modify/rivhgt_deep.nc"
   ```

   `$SCRIPT_DIR` is the folder that holds the script. The model runs inside its own output folder and reads the path exactly as written, so the path must start from a fixed folder.

**Save the file first** (see Section 3.2). Then compare the copy with the original. `diff` (short for difference) prints only the lines that differ: `<` lines come from the first file and `>` lines from the second, and `19,20c19,20` means lines 19–20 were changed.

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

Only lines 19 and 20: any other line in your comparison is an accidental edit, and a missing one is an edit you have not saved.

</details>

### Learning Check

- [ ] I can tell from my comparison with `run-experiment.sh` whether I made an accidental edit.
- [ ] I can explain why `RIVHGT` needs `$SCRIPT_DIR` in front of the new map's name.

## 6. Run Control and Deep Channel

**How can you confirm that the two runs differ only in the river-depth map?**

Each run writes the namelist it was given into its own output folder. Comparing the two namelists shows what the model actually used, not only what the scripts say.

Run Control, then Deep Channel (`deep_channel`), from the Tutorial03 folder:

```bash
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

The `[STEP]` line shows which river-depth file each run reads. `[SUCCESS]` appears only after the script has checked that all four output files were written.

**Find the output folders**

Each run writes to `out/` followed by its `PROJ` name. Go to the Tutorial03 folder, list `out/`, then list Deep Channel's folder.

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

Two folders, one for each `PROJ`. Each holds the four outputs for 2000, the namelist the run was given, the model log, and the Restart file written at the end of the year.

</details>

<br>

As in Tutorial02, each daily value is stamped at the end of its day: the first is stamped 2000-01-02 and the last 2001-01-01 ([Tutorial02 Section 5](../tutorial02-mekong_netcdf_4exp/Tutorial_02_Manual_Part_A.md#5-run-default-for-20002003)).

**Check the result — what the model was given**

From the Tutorial03 folder, compare the two namelists:

- Which lines differ?
- Why does each one differ?

```bash
cd "${cmf_root}"
cd tutorial/tutorial03-rivhgt_modification_v1
diff out/control/input_cmf_2000.nam out/deep_channel/input_cmf_2000.nam
```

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

Three lines: `CRIVHGT` is the river-depth map, and `CRESTDIR` and `COUTDIR` are the folders where each run writes its Restart and its results. The runoff, dates, routing, and outputs are identical, so the river-depth map is the only difference the model was given.

</details>

<br>

**Open question — one-year cold start**

Both runs start from the same artificial river state on 1 January 2000. Do the first months of 2000 show the effect of deeper channels alone?

<details>
<summary>Think about it, then open</summary>

Not necessarily: the deeper channels also fill up differently from the artificial start, and that can mix with the effect of the change itself. Early-year differences should not be read as the effect of deeper channels alone, and how long the start affects the results is still an open question.

</details>

<br>

**Troubleshooting:** [Outputs already exist](Tutorial03_Appendices/troubleshooting.md#outputs-already-exist) · [Required input is missing](Tutorial03_Appendices/troubleshooting.md#required-input-is-missing) · [A run fails](Tutorial03_Appendices/troubleshooting.md#a-run-fails)

### Learning Check

- [ ] I can show, from the two runs' namelists, that the river-depth map is the only setting the model was given differently.

## 7. Scripts for Analysing the Two Runs

**What do you need to make the figures?**

Each of the next six sections makes one figure and analyses it. Three scripts do the work:

- `a01-analyze_outputs.py` checks the two runs and chooses the sites, the flood day, and the region (Section 9);
- `s04-downscale_event.sh` spreads the flood day's water over a fine terrain map (Section 13);
- `v01-plot_results.py` holds the drawing steps for all six figures.

You need both runs from Section 6, the Python environment switched on, and the Tutorial03 folder as your working folder:

```bash
cd "${cmf_root}"
cd tutorial/tutorial03-rivhgt_modification_v1
```

Each figure is drawn with a short command like this one. It loads the drawing steps from `v01-plot_results.py` and draws one figure; only the last line changes from section to section:

```bash
python - <<'EOF'
import runpy
v01 = runpy.run_path("v01-plot_results.py")
v01["plot_map_change"]()
EOF
```

Each command prints one `[SUCCESS] Wrote …` line. The figures are saved in `figure/` and appear in the sections below, so they stay blank until you have drawn them. Compare yours with the [reference figures](Tutorial03_Appendices/reference_figures.md).

**Troubleshooting:** [Maps in different colours from the references](Tutorial03_Appendices/troubleshooting.md#maps-in-different-colours-from-the-references)

## 8. Analyse the river-depth change (Figure 1)

**Did the map change only the river channels, and by the same amount?**

Draw Figure 1, which needs only the two maps:

```bash
python - <<'EOF'
import runpy
v01 = runpy.run_path("v01-plot_results.py")
v01["plot_map_change"]()
EOF
```

<details>
<summary>Expected output</summary>

```text
[SUCCESS] Wrote .../tutorial/tutorial03-rivhgt_modification_v1/figure/f01-rivhgt_map_change.png
```

</details>

<br>

Figure 1 shows the change you made in Section 3:

<img src="figure/f01-rivhgt_map_change.png" width="750" alt="Figure 1: channel depth in Control and Deep Channel, and their difference">

*Figure 1. Channel depth `rivhgt` (m) in Control (left) and Deep Channel (centre), on one colour scale, and Deep Channel minus Control (right, m). Blank cells have no river.*

Every river channel is 3 m deeper, so the difference map has one colour across the whole river network. Cells with no river have no channel depth, so they stay blank rather than showing zero.

**Check the result — the deepest channels**

In Figure 1 above:

- Where in the basin are the deepest channels?
- Why are the channels deepest in those places?

<details>
<summary>Check your answer</summary>

On the main channels of the largest rivers, deepest near the Mekong mouth: the map tools give the deepest channels to the rivers with the largest long-term mean discharge (Section 2.1).

</details>

<br>

**Check the numbers — the size of the change**

This command prints the smallest and largest change in channel depth, and the deepest channel in each map:

```bash
python - <<'EOF'
from netCDF4 import Dataset
with Dataset("../../map/mekong_15min/netcdf/rivhgt.nc") as f:
    before = f.variables["rivhgt"][:]
with Dataset("map_modify/rivhgt_deep.nc") as f:
    after = f.variables["rivhgt"][:]
change = after - before
print(f"Change in channel depth (m): smallest {change.min():.2f}, largest {change.max():.2f}")
print(f"Deepest channel (m): Control {before.max():.2f}, Deep Channel {after.max():.2f}")
EOF
```

<details>
<summary>Check your answer</summary>

```text
Change in channel depth (m): smallest 3.00, largest 3.00
Deepest channel (m): Control 10.85, Deep Channel 13.85
```

Every river channel changed by exactly 3 m, from the shallowest to the deepest.

</details>

### Learning Check

- [ ] On Figure 1, I can explain why the difference map shows 3 m on every river channel and nothing outside the river network.

## 9. Analyse the four model outputs (Figure 2)

**What does each of the four outputs measure in the river?**

Each run wrote four outputs. Discharge is the day's average; the other three are the state at the end of the day:

- **Discharge (`outflw`)**: the volume of water flowing past each cell, averaged over the day, in m³/s.
- **Channel water depth (`rivdph`)**: how deep the water is above the channel bed, in m.
- **Water-surface elevation (`sfcelv`)**: the height of the water surface above sea level, in m (see the sketch in Section 2).
- **Flooded fraction (`fldfrc`)**: the share of each catchment under water, from 0 to 1.

### 9.1 Check the runs and choose the flood day

`a01-analyze_outputs.py` first checks that the two runs line up. It then picks what the next sections look at, and saves the comparison data in `analysis/`:

- **Three sites**: the river cells nearest Vientiane (upstream, where the river has one channel), Phnom Penh (where the Mekong starts to split into the delta), and Can Tho (in the delta), so the river can be followed from upstream to the sea.
- **The flood day**: the day Control's water level at Phnom Penh is highest.
- **The region**: a rectangle over the lower Mekong and the delta, where the flooded area is added up.

```bash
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

Both runs have 366 days on the same grid, so they can be compared day by day and cell by cell. "Provisional" means chosen by a simple rule that has not been reviewed yet. The flood day is 21 September 2000, when Control's water level at Phnom Penh was highest.

### 9.2 Make Figure 2

Draw Control's four outputs on the flood day:

```bash
python - <<'EOF'
import runpy
v01 = runpy.run_path("v01-plot_results.py")
v01["plot_model_fields"](v01["load_event"]())
EOF
```

<details>
<summary>Expected output</summary>

```text
[SUCCESS] Wrote .../tutorial/tutorial03-rivhgt_modification_v1/figure/f02-model_fields.png
```

</details>

<br>

Figure 2 shows how differently the four outputs describe the same day:

<img src="figure/f02-model_fields.png" width="750" alt="Figure 2: Control's discharge, water depth, water-surface elevation, and flooded fraction on the flood day">

*Figure 2. Control on the flood day, 21 September 2000: discharge (m³/s, daily average), channel water depth (m), water-surface elevation (m), and flooded fraction (0–1), each with its own colour scale. Blank cells have no river.*

Discharge and water depth pick out the large rivers, and flooded fraction shows where water has spread beyond the channels. Water depth is measured from the channel bed, while water-surface elevation is measured from sea level.

**Check the result — the land's height**

In Figure 2 above:

- Which map shows mostly the height of the land rather than the rivers?
- Why does that map show the land's height?

<details>
<summary>Check your answer</summary>

Water-surface elevation: it is measured from sea level. Rivers on the high plateau in the north-west are up to about 5,060 m high, and rivers near the coast are close to zero.

</details>

<br>

**Think about it — two kinds of discharge**

In Section 2, the map tools sized each channel from its long-term mean discharge, in `outclm.nc`. But discharge (`outflw`) is what the model calculates, and it needs the channel sizes to do that:

- How can the channel sizes come from discharge, if the model needs the channels before it can calculate discharge
- How do the two discharges differ

<details>
<summary>Think about it, then open</summary>

| | `outclm.nc` (map folder) | `outflw` (your output folder) |
| --- | --- | --- |
| What it is | Long-term average discharge, one value per cell | Daily discharge for each day of your run |
| Made by | The map tools, before any run (`map/tools/script_params/s01-channel_params.sh`) | The CaMa-Flood run |
| How | A simple estimate: average runoff, added up along the river network from upstream | The full calculation, with water levels, flow speed, and floodplains |
| Used for | Sizing the channels (`rivwth`, `rivhgt`) | The results you analyse |

They are two different discharges, so there is no chicken-and-egg problem: the map tools first make a rough average discharge to size the channels, and only then does the model run and calculate the daily discharge. The channel depths therefore come from a simple estimate, not from the model's own results, and making the channels deeper in this tutorial does not change `outclm.nc`.

</details>

### Learning Check

- [ ] I can say which of the four outputs is a daily average and which are end-of-day values, and why that matters when they are compared on one day.
- [ ] I can explain the difference between channel water depth and water-surface elevation, using the channel sketch in Section 2.

## 10. Compare the river through time (Figure 3)

**Does a deeper channel always mean a higher water surface?**

The water surface is the channel bed plus the water depth: `sfcelv = elevtn − rivhgt + rivdph`. In Deep Channel the bed is 3 m lower, so the water surface is higher only if the water is more than 3 m deeper. At the same cell, the change in water surface is the change in water depth minus 3 m.

The three sites, chosen by `a01-analyze_outputs.py` in Section 9, are the nearest river cells to three places. Their cells are listed in `analysis/provisional_sites.csv`:

| Site | Model cell (column, row) | Distance from the place |
| --- | --- | --- |
| Vientiane | (51, 69) | 6.1 km |
| Phnom Penh | (60, 94) | 9.4 km |
| Can Tho | (64, 100) | 11.3 km |

Draw Figure 3:

```bash
python - <<'EOF'
import runpy
v01 = runpy.run_path("v01-plot_results.py")
v01["plot_timeseries"]()
EOF
```

<details>
<summary>Expected output</summary>

```text
[SUCCESS] Wrote .../tutorial/tutorial03-rivhgt_modification_v1/figure/f03-river_timeseries.png
```

</details>

<br>

Figure 3 follows the two runs through the year at the three sites:

<img src="figure/f03-river_timeseries.png" width="750" alt="Figure 3: discharge, water depth, and water-surface elevation through 2000 at three sites, Control and Deep Channel">

*Figure 3. Daily discharge (m³/s, left), channel water depth (m, centre), and water-surface elevation (m, right) through 2000. Rows are the model cells nearest Vientiane (top), Phnom Penh (middle), and Can Tho (bottom); blue is Control and orange is Deep Channel.*

These are simulated values at model cells, not measurements. Water depth and water-surface elevation can move in opposite directions, because the bed moved down by 3 m.

**Check the result — Phnom Penh in the flood season**

In Figure 3 above, at Phnom Penh in the flood season:

- Is Deep Channel's water deeper or shallower than Control's?
- Is Deep Channel's water surface higher or lower than Control's?

<details>
<summary>Check your answer</summary>

Deeper, but lower: the water in the deeper channel is about 2–3 m deeper, which is less than the 3 m the bed went down, so the surface ends up lower.

</details>

<br>

**Check the numbers — the three sites on the flood day**

This command prints both runs at the three sites on the flood day, from `analysis/provisional_timeseries.csv`:

```bash
python - <<'EOF'
import pandas as pd
t = pd.read_csv("analysis/provisional_timeseries.csv")
day = t[t.time_coordinate_interval_end == "2000-09-22T00:00:00"].set_index("site")
for site in ("Vientiane", "Phnom Penh", "Can Tho"):
    r = day.loc[site]
    print(f"{site}:")
    print(f"  Water depth (m):   Control {r.control_rivdph:.2f}  Deep Channel {r.deep_channel_rivdph:.2f}")
    print(f"  Water surface (m): Control {r.control_sfcelv:.2f}  Deep Channel {r.deep_channel_sfcelv:.2f}")
    print(f"  Discharge (m3/s):  Control {r.control_outflw:.0f}  Deep Channel {r.deep_channel_outflw:.0f}")
EOF
```

At Phnom Penh, how much deeper is the water, and how much lower is the surface?

<details>
<summary>Check your answer</summary>

```text
Vientiane:
  Water depth (m):   Control 9.85  Deep Channel 8.65
  Water surface (m): Control 161.71  Deep Channel 157.51
  Discharge (m3/s):  Control 11410  Deep Channel 9079
Phnom Penh:
  Water depth (m):   Control 19.95  Deep Channel 22.33
  Water surface (m): Control 12.50  Deep Channel 11.88
  Discharge (m3/s):  Control 54900  Deep Channel 57347
Can Tho:
  Water depth (m):   Control 13.12  Deep Channel 15.72
  Water surface (m): Control 2.98  Deep Channel 2.58
  Discharge (m3/s):  Control 20106  Deep Channel 26653
```

2.38 m deeper and 0.62 m lower: 2.38 − 3 = −0.62. At Vientiane, discharge and water depth both go down instead, so deeper channels do not change every site the same way.

</details>

<br>

**Open question — site choice**

Is the nearest river cell the only reasonable cell to stand for Phnom Penh?

<details>
<summary>Think about it, then open</summary>

No: a neighbouring cell on another branch could also stand for Phnom Penh, and the flood day used in Sections 9–13 is chosen at this cell. Figure 3 describes these model cells, not the places themselves, and which cell is best is still an open question.

</details>

### Learning Check

- [ ] I can use `sfcelv = elevtn − rivhgt + rivdph` to explain how the water in the deeper channel can be deeper while its surface is lower.
- [ ] I can explain why the three sites are labelled provisional, and what that means for analysing Figure 3.

## 11. Turn flooded fraction into flooded area (Figure 4)

**How do you add up flooding over a region?**

Flooded fraction is a share of each catchment, so the same fraction can mean very different areas in a small and a large catchment. Multiplying it by the catchment area (`ctmare`, in m²) gives the flooded area, which can be added up; dividing by 1,000,000 gives km². The region, chosen by `a01-analyze_outputs.py` in Section 9, is a rectangle over the lower Mekong and the delta, and a catchment counts if its cell centre is inside it (210 cells).

Draw Figure 4:

```bash
python - <<'EOF'
import runpy
v01 = runpy.run_path("v01-plot_results.py")
v01["plot_flooded_area"](v01["load_event"]())
EOF
```

<details>
<summary>Expected output</summary>

```text
[SUCCESS] Wrote .../tutorial/tutorial03-rivhgt_modification_v1/figure/f04-flood_fraction_and_cell_area.png
```

</details>

<br>

Figure 4 goes from fraction, to area, to the region's total:

<img src="figure/f04-flood_fraction_and_cell_area.png" width="750" alt="Figure 4: flooded fraction, flooded area per catchment, and the region's total flooded area through 2000">

*Figure 4. Top: flooded fraction on the flood day in Control and Deep Channel. Middle: flooded area of each catchment (km²) on the same day. Bottom: total flooded area in the region (dashed box) through 2000 (km²); blue is Control and orange is Deep Channel.*

The results are simulated; no observed flood maps are used. The deeper channels hold more water before it spills, and the region's flooded area is smaller in Deep Channel for most of the flood season.

**Check the result — when the runs differ**

In the bottom panel of Figure 4 above:

- In which months do the two runs have about the same flooded area?
- When do they differ most?

<details>
<summary>Check your answer</summary>

From January to June both are close to zero, because there is almost no flooding in the dry season; they differ most in November and December, after the flood peak. The largest difference is 8,775 km², on 15 November.

</details>

<br>

**Check the numbers — the delta on the flood day**

This command prints the region's flooded area on the flood day, and how many days Deep Channel's is smaller:

```bash
python - <<'EOF'
import pandas as pd
a = pd.read_csv("analysis/provisional_flooded_area.csv")
day = a[a.time_coordinate_interval_end == "2000-09-22T00:00:00"].iloc[0]
print(f"Flooded area on the flood day (km2): Control {day.control_flooded_area_km2:.0f}, Deep Channel {day.deep_channel_flooded_area_km2:.0f}")
print("Days when Deep Channel's flooded area is smaller:", (a.deep_minus_control_km2 < 0).sum(), "of", len(a))
EOF
```

<details>
<summary>Check your answer</summary>

```text
Flooded area on the flood day (km2): Control 38149, Deep Channel 34383
Days when Deep Channel's flooded area is smaller: 355 of 366
```

3,766 km² less flooding in Deep Channel on the flood day, and less on 355 of the 366 days in this region.

</details>

<br>

**Think about it — why the delta still floods**

Every channel in Deep Channel holds 3 m more water before it spills. Yet in Figure 4 the delta is still widely flooded on the flood day. Why does the deeper channel not stop the flooding?

<details>
<summary>Think about it, then open</summary>

Because the flood is far bigger than the extra room: on the flood day, Control's floodplain water in the delta region is about 2.5 m deep in a typical flooded cell, and more than 3 m deep in many of them. The deeper channels hold back the smaller floods, so some cells stop flooding, but where the river rises well above the bank, it still overtops. That is why the flooded area falls by only about 10% (38,149 → 34,383 km²), not to zero.

</details>

<br>

**Open question — region choice**

Would a different region, or counting catchments that only partly lie inside it, give the same difference in flooded area?

<details>
<summary>Think about it, then open</summary>

Not necessarily: another rectangle or edge rule includes other catchments and gives another total. The 3,766 km² belongs to this region and rule, not to the delta as a whole, and which region best describes the delta is still an open question.

</details>

### Learning Check

- [ ] I can explain why flooded fraction must be multiplied by `ctmare` before it can be added up over a region.
- [ ] I can explain why a regional flooded area should always be given with its region and the cell-centre rule.

## 12. Analyse the differences between the two runs (Figure 5)

**Do deeper channels change the river the same way everywhere?**

Each map in Figure 5 is Deep Channel minus Control, cell by cell, on the flood day. Red means Deep Channel is larger and blue that it is smaller. The colours stop at a cap, given on each colour bar, so all differences beyond it show in the end colour.

Draw Figure 5:

```bash
python - <<'EOF'
import runpy
v01 = runpy.run_path("v01-plot_results.py")
v01["plot_sensitivity"](v01["load_event"]())
EOF
```

<details>
<summary>Expected output</summary>

```text
[SUCCESS] Wrote .../tutorial/tutorial03-rivhgt_modification_v1/figure/f05-event_sensitivity.png
```

</details>

<br>

Figure 5 shows where across the basin the deeper channels change the river:

<img src="figure/f05-event_sensitivity.png" width="750" alt="Figure 5: Deep Channel minus Control on the flood day for discharge, water depth, water-surface elevation, and flooded fraction">

*Figure 5. Deep Channel minus Control on the flood day, 21 September 2000: discharge (m³/s), channel water depth (m), water-surface elevation (m), and flooded fraction. Red is larger in Deep Channel, blue is smaller, and grey is little change; each colour scale stops at the value on its colour bar.*

The results are simulated. Discharge is lower along some reaches and higher along others, while the water surface is lower almost everywhere.

**Check the result — one colour**

In Figure 5 above:

- Which map is almost all one colour?
- Why is that map almost all one colour?

<details>
<summary>Check your answer</summary>

Water-surface elevation, almost all blue: the bed is 3 m lower everywhere, and the water rarely gets more than 3 m deeper, so the surface ends up lower almost everywhere.

</details>

<br>

**Check the numbers — discharge goes both ways**

This command counts the river cells where Deep Channel's discharge is higher and lower on the flood day, and prints the range and the colour cap:

```bash
python - <<'EOF'
import numpy as np
from netCDF4 import Dataset
with Dataset("analysis/difference_at_event.nc") as f:
    d = f.variables["delta_outflw"][:].compressed()
print("River cells where Deep Channel's discharge is higher:", (d > 0).sum(), " lower:", (d < 0).sum())
print(f"Discharge difference (m3/s): from {d.min():.0f} to {d.max():.0f}")
print(f"Colour cap in Figure 5 (m3/s): {np.percentile(np.abs(d), 98):.0f}")
EOF
```

<details>
<summary>Check your answer</summary>

```text
River cells where Deep Channel's discharge is higher: 1130  lower: 2140
Discharge difference (m3/s): from -5011 to 6547
Colour cap in Figure 5 (m3/s): 1804
```

Discharge is lower in about twice as many cells as it is higher. The largest differences, up to 6,547 m³/s, are well beyond the 1,804 m³/s cap, so the map shows them in the same end colour.

</details>

<br>

**Think about it — where Can Tho's extra water comes from**

Both runs get exactly the same runoff. This command prints how much water passes each of the three sites on average over the year:

```bash
python - <<'EOF'
import pandas as pd
t = pd.read_csv("analysis/provisional_timeseries.csv")
for site in ("Vientiane", "Phnom Penh", "Can Tho"):
    g = t[t.site == site]
    c, d = g.control_outflw.mean(), g.deep_channel_outflw.mean()
    print(f"{site}: yearly mean discharge (m3/s) Control {c:.0f}, Deep Channel {d:.0f} ({100*(d-c)/c:+.0f}%)")
EOF
```

Over the year, about a quarter more water passes Can Tho in Deep Channel. Where can that extra water come from, if no extra runoff was added?

<details>
<summary>Think about it, then open</summary>

```text
Vientiane: yearly mean discharge (m3/s) Control 5055, Deep Channel 5055 (+0%)
Phnom Penh: yearly mean discharge (m3/s) Control 17544, Deep Channel 17889 (+2%)
Can Tho: yearly mean discharge (m3/s) Control 9265, Deep Channel 11534 (+24%)
```

Not from new water: upstream at Vientiane, where the river has no branches, the yearly flow is exactly the same in both runs. Over a whole year, water held on floodplains cannot make up a difference this large, so in Control this water must have reached the sea by another branch of the delta; deeper channels change how the delta shares its water between branches. Which branch carries less in Deep Channel is not shown by these three sites, and is still an open question.

</details>

<br>

**Open question — the cause of the pattern**

Does Figure 5 show why deeper channels change discharge where they do?

<details>
<summary>Think about it, then open</summary>

No: the experiment changes the channel depth everywhere at once, not one process at a time, so the maps show where the river responds but not which process causes it. A pattern on the map should not be read as its cause, and what causes it is still an open question.

</details>

### Learning Check

- [ ] On Figure 5, I can describe how the sign of the discharge difference changes across the basin, without saying what causes it.
- [ ] I can explain what the colour cap in Figure 5 hides.

## 13. Analyse the one-minute flood depth (Figure 6)

**What does downscaling add to the coarse flood result?**

The model's cells are about 25 km wide, so the model gives one flood depth per catchment. Downscaling (finer detail from terrain) spreads that water over a one-minute (about 2 km) terrain map, so it lies in low ground and not on high ground. Its input is the floodplain depth (water above the bank top), `max(rivdph − rivhgt, 0)`, which is zero while the river stays in its channel.

### 13.1 Downscale the flood day

`s04-downscale_event.sh` does this for both runs on the flood day. The first time, it also builds the downscaling program:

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

The four `Warning` lines come from building the program and do not stop it. For each run, the first `[CHECK]` line describes the floodplain depth on the model grid, and the second the one-minute result.

**Troubleshooting:** [Downscaling asks for the flood day first](Tutorial03_Appendices/troubleshooting.md#downscaling-asks-for-the-flood-day-first) · [Downscaler cannot be built](Tutorial03_Appendices/troubleshooting.md#downscaler-cannot-be-built)

### 13.2 Make Figure 6

Draw the one-minute flood depth for both runs:

```bash
python - <<'EOF'
import runpy
v01 = runpy.run_path("v01-plot_results.py")
v01["plot_downscaling"](v01["load_event"]())
EOF
```

<details>
<summary>Expected output</summary>

```text
[SUCCESS] Wrote .../tutorial/tutorial03-rivhgt_modification_v1/figure/f06-one_minute_inundation.png
```

</details>

<br>

Figure 6 zooms in on the lower Mekong and the delta:

<img src="figure/f06-one_minute_inundation.png" width="750" alt="Figure 6: one-minute flood depth on the flood day in Control and Deep Channel">

*Figure 6. Flood depth (m) on the flood day, 21 September 2000, spread over the one-minute terrain map, for Control (left) and Deep Channel (right), on one colour scale. Blank pixels are not assigned to any catchment.*

Downscaling shows where the flood water lies within each catchment. It is not a new model run, and it does not test whether either run is right.

**Check the result — two similar maps**

In Figure 6 above, do the two runs look alike?

<details>
<summary>Check your answer</summary>

Broadly yes, at this colour scale: the flooding lies in the same low ground. Looking alike is not being identical, because no difference map is shown here.

</details>

<br>

**Check the numbers — the deepest pixel**

From the second `[CHECK]` line of each run in Section 13.1, how deep is the deepest pixel in each run?

<details>
<summary>Check your answer</summary>

17.54 m in Control and 16.00 m in Deep Channel, with the same 95,543 of 129,600 pixels assigned: the deepest floodplain water is shallower in Deep Channel.

</details>

### Learning Check

- [ ] I can explain how `a02-prepare_downscale_input.py` turns channel water depth into floodplain depth, and why it never goes below zero.
- [ ] I can explain what Figure 6 adds to Figure 4, and what it cannot show about the model's result.

## 14. Summary and open questions

**What did deeper channels change in the model, and what stays unresolved?**

Section 1 asked which output changes the most when every channel is 3 m deeper, and which the least. Averaged over all river cells and all of 2000, the three outputs respond very differently:

| Output | Control | Deep Channel | Change |
| --- | --- | --- | --- |
| Discharge (m³/s) | 494 | 502 | +2% |
| Water-surface elevation | — | — | 2.45 m lower |
| Flooded fraction | 0.0152 | 0.0104 | −32% |

Discharge changes the least, and the water surface and flooding change the most. So comparing discharge alone would say little about whether a model's channel depths are right, while water levels and flood extent are much more sensitive to them. This matches research on CaMa-Flood (Yamazaki 2025, citing Modi et al. 2022). Can Tho is the exception: its peak discharge rises by 32%, against 3.5% at Vientiane and 5% at Phnom Penh.

The table sums up what deeper channels did in this model and this year:

| What | What deeper channels did | Figure |
| --- | --- | --- |
| Channel depth | 3 m deeper on every river channel | 1 |
| Water depth | Deeper at Phnom Penh and Can Tho, shallower at Vientiane on the flood day | 3, 5 |
| Water surface | Lower at all three sites, and in 3,394 of 3,453 river cells on the flood day | 3, 5 |
| Discharge | Higher at Phnom Penh and Can Tho, lower at Vientiane; lower in 2,140 river cells and higher in 1,130 | 3, 5 |
| Flooded area in the delta region | 3,766 km² smaller on the flood day; smaller on 355 of 366 days | 4 |
| One-minute flood depth | Similar pattern; deepest pixel 16.00 m instead of 17.54 m | 6 |

Open questions from this tutorial:

- Is adding the same 3 m to every river channel the only way to make the model's channels deeper? (Section 2)
- Do the first months of 2000 show the effect of deeper channels alone? (Section 6)
- Is the nearest river cell the only reasonable cell to stand for Phnom Penh? (Section 10)
- Would a different region or edge rule give the same difference in flooded area? (Section 11)
- Does Figure 5 show why deeper channels change discharge where they do? (Section 12)
- Which branch of the delta carries less water in Deep Channel? (Section 12)

These results come from one year, a cold start, and provisional sites, flood day, and region. No observations are used, so they show how the model responds to deeper channels, not what a real channel project would do.

Further reading: Yamazaki, D. (2025). Advancing global river hydrodynamics simulations by catchment-based macro-scale floodplain modeling approach. *Geoscience Letters*, 12:72. <https://doi.org/10.1186/s40562-025-00452-z>. It explains how CaMa-Flood represents channels and floodplains, and why channel depth is one of the model's most uncertain parameters.

Back to the [top](#tutorial03-modify-the-river-depth-map).
