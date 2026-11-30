# Tutorial02 Part B: Draw and read the figures

This is the second part of Tutorial02. [Part A](Tutorial_02_Manual_Part_A.md) ran the four Mekong experiments; here you make the figures yourself and read what they show.

In Part B you will:

- Read the river-network maps to see how the model links grid cells into rivers: where each cell's water flows next, where it splits into side channels (bifurcations), and which land drains into each cell;
- Compare the spin-up year (2000, when the model's rivers are still filling up) with the three years that follow;
- Take the daily discharge at one site out of the model output, then compare the four experiments' hydrographs (discharge through time) at six sites;
- Compare each experiment's largest daily discharge in 2001 across the basin, with the differences between neighboring experiments;
- Sum up what each comparison shows about the model, and which questions stay open.

## Appendices

These cover both parts of Tutorial02 and are in `Tutorial02_Appendices/`.

| Appendix | Read it when you want to know… |
|---|---|
| [Figure files and scripts](Tutorial02_Appendices/figure_scripts.md) | which script makes each figure, what data it reads, and which section uses it |
| [Reference figures](Tutorial02_Appendices/reference_figures.md) | what each figure should look like, to check your own after running `v00` |
| [Default script settings](Tutorial02_Appendices/default_script.md) | every setting in `mek_default.sh`, what the four experiment switches control, and where the script writes its results |
| [Map files](Tutorial02_Appendices/map_files.md) | which map files the model reads, and which ones are behind each panel of Figure 1 |
| [Troubleshooting](Tutorial02_Appendices/troubleshooting.md) | what to do if the executable is missing, or a run stops or repeats |

For plain-language explanations of technical terms, see the [shared glossary](../glossary.md), which all tutorials use.

All results are **simulated**. No observed discharge is used; the comparisons show how the model responds to its settings. They are not an accuracy ranking and not a validation against real rivers.

> **Draft status.** Blocks marked `[EXPECTED OUTPUT — to be captured from a real run]` will be replaced with real terminal output once the workflow has been run. Do not treat them as output you should see.

## 1. Figure Scripts and Setup

**How do you make the figures that Part B reads?**

You need all four experiments run ([Part A Section 9](Tutorial_02_Manual_Part_A.md#9-run-the-three-new-experiments)). In a new terminal, go to the repository root and restore your setup:

```bash
cmf_root="$(pwd)"
source .venv/bin/activate
cd tutorial/tutorial02-mekong_netcdf_4exp
```

Then make all seven figures with one command. It runs the four figure scripts in turn, each under its own `[STEP n/4]` heading:

```bash
bash v00-visualize_all.sh
```

<details>
<summary>Expected output</summary>

```text
[STEP 1/4] Draw the river-network maps (Figures 1a-1d).
...
Grid: 80 x 120; valid river cells: 6566; valid nextxy connections: 3150; nonlocal connections: 128; invalid destinations: 0.
Bifurcation endpoints: 382; invalid endpoints: 0; channel (width layer 1 > 0): 77; overland: 305.
...
Wrote .../figure/f01a-upstream_area.png
Panel (b): 3150 valid downstream links and 3150 directed arrows rendered (3022 local, 128 flexible).
Wrote .../figure/f01b-grid_network.png
...
Panel (d): 17720 mapped pixels, 102 catchments, 1069 unassigned land pixels, ...

[STEP 2/4] Draw the spin-up comparison (Figure 2).
Wrote .../figure/f02-spinup_comparison.png

[STEP 3/4] Draw the six-site discharge comparison (Figure 3).
[EXPECTED OUTPUT — to be captured from a real run: key lines printed by v03-discharge_comparison.py]

[STEP 4/4] Draw the annual maximum discharge maps (Figure 4).
[EXPECTED OUTPUT — to be captured from a real run: key lines printed by v04-annual_max_discharge.py]

[SUCCESS] Figures written to .../figure
```

</details>

<br>

The counts under `[STEP 1/4]` describe the river network the model routes water through: how many cells pass their water on to a downstream cell, how many of those connections skip a neighboring cell, and how many side channels (bifurcations) exist. Keep this terminal open: later sections ask about the lines printed under a `[STEP n/4]` heading.

The figures are saved in `figure/` in the Tutorial02 folder, and the sections below show them from there, so they stay blank until you have run `v00`. To check that yours look right, compare them with the [Reference figures](Tutorial02_Appendices/reference_figures.md). Which script makes each figure, and what it reads, is in [Figure files and scripts](Tutorial02_Appendices/figure_scripts.md).

## 2. Read the drainage area and river network (Figures 1a–1b)

**How does a regular grid store where rivers are and where water goes next?**

CaMa-Flood divides the Mekong region into 0.25-degree cells. The river network is not drawn as lines; it is stored as numbers in each cell, and the four Figure 1 maps show those numbers.

Figure 1a shows how much land drains into each cell, so you can see where the large rivers run:

<img src="figure/f01a-upstream_area.png" width="450" alt="Figure 1a: upstream drainage area on the 0.25-degree grid">

*Figure 1a. Upstream drainage area (`uparea`, km², logarithmic color scale) of each 0.25-degree cell over the model domain; crosses mark station coordinates and circles their grid-cell centers. Made from the river map; no model run is used.*

`uparea` is the area of all the land upstream of each cell. It adds up as rivers join, so the main channels show up as lines of large values.

Figure 1b adds, for each cell, an arrow to the cell its water flows into next:

<img src="figure/f01b-grid_network.png" width="450" alt="Figure 1b: grid network from nextxy">

*Figure 1b. Downstream links stored in `nextxy`, drawn as arrows between grid-cell centers over faint `uparea`: blue arrows go to one of the eight neighboring cells, orange arrows are nonlocal links.*

For each cell, `nextxy` records which cell its water flows into next, the cell downstream. Each of these connections is a **downstream link**. Because `nextxy` names the downstream cell rather than a compass direction, that cell does not have to be one of the eight cells around it; a link that skips past them is a **nonlocal link** (called *flexible* in the legend and the script's output).

The diagram below shows these links on a few cells:

<img src="explanation_figure/downstream_links.svg" width="560" alt="Diagram: model cells with their centers, blue downstream links to neighboring cells, all draining toward the main river along the bottom row, and one straight orange nonlocal link that jumps two rows down, passing between the cells it skips">

Because rivers are stored as cell-to-cell links, a river traced through the grid can look broken: a link may jump past neighboring cells, and the real channel may run between cell centers. The map files behind each panel of Figure 1 are listed in [Map files](Tutorial02_Appendices/map_files.md#map-files-behind-figure-1).

**Check the result — drainage area at two sites**

In Figure 1a above, find Ubon Ratchathani, on the Mun River, and Stung Treng, on the Mekong further downstream:

- Which site has more land draining to it
- How the map shows this

<details>
<summary>Check your answer</summary>

Stung Treng. Its cell is a darker blue, because it sits on the Mekong mainstream below the point where the Mun and other tributaries have joined. All the land that drains past Ubon Ratchathani also drains past Stung Treng, along with the land of the Mekong above the junction. In `station_map_locations.csv`, the drainage areas are about 638,000 km² at Stung Treng and 107,000 km² at Ubon Ratchathani, about six times smaller.

</details>

<br>

**Check the numbers — nonlocal links**

From the lines printed under `[STEP 1/4]` in Section 1, find:

- How many downstream links the network has
- How many of them are nonlocal

<details>
<summary>Check your answer</summary>

In 128 of the 3,150 downstream links, about 4%, the water passes to a cell that is not a neighbor (`Panel (b): 3150 valid downstream links … 3022 local, 128 flexible`).

</details>

### Learning Check

- [ ] I can explain why the main rivers stand out in Figure 1a, and trace the Mekong mainstream on it.
- [ ] On Figure 1b, I can point to one nonlocal link and say why `nextxy` allows it.
- [ ] Apart from nonlocal links, I can give one reason the river network in Figure 1b can look broken.

## 3. Read the outlets, bifurcations and catchments (Figures 1c–1d)

**Where is a unit catchment's outlet, and how do high-resolution pixels build a coarse catchment?**

Figures 1c and 1d were made by the same script in Section 2. Each grid cell represents a **unit catchment**, an area that drains to one **outlet**. The outlet's real position (`lonlat.nc`) is usually not at the cell's center, and in Figures 1c and 1d the arrows join outlets, not centers.

The diagram below shows the parts of Figure 1c in a simplified form:

<img src="explanation_figure/outlets_bifurcations.svg" width="600" alt="Diagram: irregular catchments over square cells, pink outlet squares, blue main-channel arrows between outlets, a red channel bifurcation, and a green overland bifurcation">

Figure 1c shows the same features on the model's river network in the lower Mekong:

<img src="figure/f01c-outlet_bifurcation.png" width="450" alt="Figure 1c: outlets, main channels, and bifurcations">

*Figure 1c. Unit-catchment outlets (pink squares) joined by main channels (blue arrows, thicker for larger drainage area), with channel bifurcations (red arrows) and overland bifurcations (green arrows); pale colors mark river basins, the river system each cell drains to (`bsncol.nc`).*

Besides the main channel from `nextxy`, `bifprm.nc` lists **bifurcation paths**, places where a river splits into side branches. A **channel bifurcation** is a real side channel that carries water even at normal flow; an **overland bifurcation** carries water only when the river rises and spreads across the land.

Each path has a width for several height levels. The first value, `width_1`, is the width at the river-channel level:

- If `width_1` is greater than zero, water can flow along the path even at normal river levels, so it is a **channel bifurcation**, where the river itself splits.
- If `width_1` is zero, the path only carries water once the river overflows its banks, so it is an **overland bifurcation** across the floodplain.

Figure 1d zooms in on the delta, where the river splits into several branches, to show the high-resolution pixels that make up each catchment:

<img src="figure/f01d-delta_catchments.png" width="450" alt="Figure 1d: delta catchments from 1-minute pixels">

*Figure 1d. 1-minute pixels colored by the drainage area of the 0.25-degree catchment they belong to, with catchment boundaries (black lines), outlets (white squares), main channels (blue arrows), and channel bifurcations (red arrows); gray pixels are land assigned to no catchment.*

The high-resolution map `catmxy` assigns every 1-minute pixel to one coarse cell, so a unit catchment is an irregular group of pixels, not a square. Its outlet is not taken from the pixels: its position is stored separately, in `lonlat.nc`. Station coordinates, grid-cell centers, outlets, and bifurcation endpoints are four different kinds of location.

**Check the result — bifurcations at My Thuan**

In Figure 1d above, find My Thuan's outlet, the pink square at the end of the dashed line from its station cross:

- How many channel bifurcations (red lines) meet at this outlet
- Which way their arrows point

<details>
<summary>Check your answer</summary>

Two, and both arrows point into My Thuan's outlet (paths 327 and 331); none starts there. Each path runs from one outlet to another, and its arrow shows the direction it is stored in, from the outlet where it starts to the one where it ends. An overland bifurcation (path 326) also ends here, but Figure 1d draws only channel bifurcations.

</details>

<br>

**Check the numbers — bifurcation paths and catchments**

From the lines printed under `[STEP 1/4]` in Section 1, find:

- How many bifurcation paths are channel bifurcations
- How many are overland
- How many catchments make up Figure 1d

<details>
<summary>Check your answer</summary>

77 channel and 305 overland (`channel (width layer 1 > 0): 77; overland: 305`): most side paths carry water only when it spreads across land at high flow. Figure 1d shows 102 catchments (`Panel (d): … 102 catchments`).

</details>

<br>

**Open question — outlets and pixels**

In Figure 1d, every outlet sits inside its own catchment. Is that true everywhere on the map?

<details>
<summary>Think about it, then open</summary>

Not quite. For 143 of 6,507 outlets, the 1-minute pixel at the outlet's position belongs to a different catchment, because the outlet positions (`lonlat.nc`) and the pixel assignments (`catmxy`) do not always agree. Why the two files differ is still an open question, so do not treat these as mistakes to fix, or assume the nearest catchment is the "right" one.

</details>

### Learning Check

- [ ] On Figure 1c, I can point to a grid-cell center, its outlet, a main-channel arrow, a channel bifurcation, and an overland bifurcation.
- [ ] I can state the `width_1` rule that separates channel from overland bifurcations.
- [ ] On Figure 1d, I can explain why one coarse catchment has an irregular shape, using `catmxy`, and say where its outlet comes from.

## 4. Compare the spin-up year (Figure 2)

**How does the cold-start year differ from the following years?**

Figure 2 compares the spin-up year with the three years after it, in Default:

<img src="figure/f02-spinup_comparison.png" width="750" alt="Figure 2: Default discharge in 2000–2003 on a seasonal axis">

*Figure 2. Daily discharge (m³/s) in Default (`mek_default`) at six sites, one curve per year from 2000 to 2003 on a common January–December axis (29 February 2000 is left out of the plot only); the thick line is 2000, the spin-up year. Below the dashed zero line, water flows against the direction stored in the model.*

Two things differ between 2000 and later years: 2000 started cold, and each year had different runoff. The plot cannot separate them.

**Check the result — reverse flow at Prek Kdam**

In Figure 2 above, in which months does discharge at Prek Kdam fall below zero?

<details>
<summary>Check your answer</summary>

From about June to September or early October, in every year: the curves dip below the dashed zero line, so the water flows against the direction stored in the model.

</details>

<br>

**Check the numbers — flood peaks at Stung Treng**

At Stung Treng, the 2000 and 2002 flood peaks in Figure 2 look the same height. Which is higher? `v02-spinup_comparison.py` saved the discharge behind Figure 2 in `out/analysis/v02_spinup_station_discharge.nc`, a NetCDF file, which is binary and cannot be read in a text editor. This command reads it with Python and prints Stung Treng's largest daily discharge (m³/s) in each year:

```bash
python - <<'EOF'
from netCDF4 import Dataset
with Dataset("out/analysis/v02_spinup_station_discharge.nc") as f:
    years = f.variables["year"][:]
    q = f.variables["outflw"][:, 2, :]     # site 2, counting from 0: Stung Treng
for year, flow in zip(years, q):
    print(int(year), round(float(flow.max())))
EOF
```

<details>
<summary>Check your answer</summary>

```text
2000 65101
2001 61770
2002 65402
2003 50987
```

2002, by about 300 m³/s, less than 1%. At Stung Treng the spin-up year's peak does not stand out from the later years.

</details>

<br>

**Open question — spin-up**

Does Figure 2 tell you whether one year of spin-up was enough?

<details>
<summary>Think about it, then open</summary>

No: 2000 started from an artificial state and every year had different runoff, and Figure 2 cannot tell these two effects apart. Finding out would need a different kind of test from this tutorial, so whether one year of spin-up is enough is still an open question.

</details>

### Learning Check

- [ ] At one site in Figure 2, I can describe one way the 2000 curve differs from 2001–2003.
- [ ] I can explain why Figure 2 cannot show whether spin-up is complete.

## 5. Extract discharge at one site

**How do you get one site's hydrograph, its discharge through time, out of the model output?**

Each `o_outflwYYYY.nc` file holds the simulated river discharge for every cell on every day of one year. A site's hydrograph, its discharge through time, comes from the one cell that represents the site. `station_map_locations.csv`, in the Tutorial02 folder, lists that cell and the coordinates for each of the six sites.

`station_map_locations.csv` gives each cell's position in two ways. `map_x_1based` and `map_y_1based` count from 1, as CaMa-Flood does. `python_array_column_0based` and `python_array_row_0based` count from 0, as Python does. For Prek Kdam, cell (60, 93) in CaMa-Flood is column 59, row 92 in Python.

### 5.1 Prek Kdam's 2001 hydrograph

With the Python environment switched on, extract Prek Kdam's 2001 daily discharge from Default (`mek_default`) and the Kinematic Wave experiment (`mek_kine`):

```bash
cd "${cmf_root}"
cd tutorial/tutorial02-mekong_netcdf_4exp
python - <<'EOF'
from netCDF4 import Dataset
row, col = 92, 59                      # Prek Kdam, 0-based (from the CSV)
for proj in ("mek_default", "mek_kine"):
    with Dataset(f"out/{proj}/o_outflw2001.nc") as f:
        q = f.variables["outflw"][:, row, col]
    print(proj, "records:", len(q), " first 5 days:", q[:5].round(1))
    print(proj, "days with negative discharge:", int((q < 0).sum()))
EOF
```

<details>
<summary>Expected output</summary>

```text
mek_default records: 365  first 5 days: [4003.2 3919.2 3849.  3789.6 3746.9]
mek_default days with negative discharge: 105
mek_kine records: 365  first 5 days: [544.9 519.9 496.8 475.6 461.3]
mek_kine days with negative discharge: 0
```

</details>

<br>

The result is Prek Kdam's 2001 hydrograph (`[:, row, col]` takes every day at one cell), the same series Figure 3 shows. Negative discharge means the Tonle Sap River flows against its usual downstream direction; compare how many days this happens in each experiment.

**Check the numbers — Stung Treng without bifurcation**

How much does switching bifurcation off change the flood peak at Stung Treng? Find Stung Treng's `python_array_row_0based` and `python_array_column_0based` in `station_map_locations.csv` and, in the command below, replace `92, 59` (Prek Kdam) with them. The command prints the largest daily discharge in 2001 for Default and No Bifurcation (`mek_nobif`):

```bash
python - <<'EOF'
from netCDF4 import Dataset
row, col = 92, 59                      # change to Stung Treng's row and column
for proj in ("mek_default", "mek_nobif"):
    with Dataset(f"out/{proj}/o_outflw2001.nc") as f:
        q = f.variables["outflw"][:, row, col]
    print(f"{proj} maximum daily discharge in 2001: {round(float(q.max()))} m³/s")
EOF
```

<details>
<summary>Check your answer</summary>

Stung Treng is row 85, column 63:

```text
mek_default maximum daily discharge in 2001: 61770 m³/s
mek_nobif maximum daily discharge in 2001: 61374 m³/s
```

The two peaks are almost the same, less than 1% apart: Stung Treng is on the mainstream, upstream of the delta, where most of the side channels are. You can check them against the Stung Treng panel of Figure 3, in Section 6.

</details>

<br>

**Open question — sites**

Prek Kdam is represented by one model cell. Is that cell the only reasonable choice?

<details>
<summary>Think about it, then open</summary>

Not necessarily: the cell is about 28 km across and its center is not at the site's coordinates, so a neighboring cell, possibly on a different branch of the river, could also have been chosen and could give a different hydrograph. Which cell best represents each site is still an open question, so treat each hydrograph as the flow of one model cell.

</details>

### Learning Check

- [ ] I can explain why the CSV gives each site two sets of cell numbers, and use the right ones to print Prek Kdam's 2001 discharge.
- [ ] I can say which of my two extracted experiments shows negative discharge, using my own printed counts.

## 6. Compare discharge at six sites (Figure 3)

**How do the four experiments differ at a tributary, the Tonle Sap, and the two delta branches?**

In Section 5 you took one site's hydrograph out of the model output; `v03-discharge_comparison.py` did the same for six sites when you ran `v00` in Section 1.

Figure 3 compares the four experiments at each of the six sites:

<img src="figure/f03-discharge_comparison.png" width="750" alt="Figure 3: four-experiment discharge at six sites">

*Figure 3. Daily discharge (m³/s) from 1 May 2001 to 31 March 2002 for the four experiments at six model cells; the thick line is Default, and each panel has its own y-axis.*

The table gives each site's river and what to look for in its panel:

| Site | River | What to look at |
| --- | --- | --- |
| Vientiane | Mekong mainstream | Upper-reach discharge and flood-wave timing |
| Ubon Ratchathani | Mun River, a tributary | Tributary response, in a cell separate from the mainstream |
| Stung Treng | Mekong mainstream, Cambodia | The large basin after major tributaries join |
| Prek Kdam | Tonle Sap River | Possible reverse flow |
| My Thuan | Tien River, delta | Bifurcation sensitivity, compared with Can Tho |
| Can Tho | Hau/Bassac River, delta | Bifurcation sensitivity, compared with My Thuan |

Each site is represented by one 0.25° model cell, not the gauge point itself. For Prek Kdam, the gauge is at 104.804°E, 11.821°N, but the cell center is at 104.875°E, 11.875°N. The discharge shown for a site is the flow of that cell.

Default and No Bifurcation use Local Inertial routing, which can simulate reverse flow ([Part A Section 4](Tutorial_02_Manual_Part_A.md#4-read-the-default-experiment)); in Figure 3 it appears as negative discharge. Kinematic Wave is not expected to represent it the same way.

**Check the result — spikes at Vientiane**

In Figure 3 above, which experiment has the sharpest spikes at Vientiane?

<details>
<summary>Check your answer</summary>

No Floodplain. Without floodplain storage, high water stays in the river channel ([Part A Section 8](Tutorial_02_Manual_Part_A.md#8-create-the-no-floodplain-experiment)), so its peaks rise and fall faster than in the other experiments.

</details>

<br>

**Open question — Prek Kdam and the delta**

Default shows water flowing backwards at Prek Kdam, and large, opposite changes at My Thuan and Can Tho when bifurcation is turned off. Is this what really happens in the Mekong?

<details>
<summary>Think about it, then open</summary>

This tutorial cannot tell you: these runs are not compared with any measurements, and the coarse grid simplifies both the river and the delta. The figure shows how the model behaves with each setting, not how closely it matches the real river, so how to interpret these results is still an open question.

</details>

### Learning Check

- [ ] On Figure 3, I can describe how Ubon Ratchathani (Mun) compares with Stung Treng, and how Default and No Bifurcation differ at My Thuan and Can Tho.

## 7. Compare annual maximum discharge (Figure 4)

**Where across the basin does each configuration change alter the largest flows?**

Figure 4 maps each experiment's largest discharge in 2001, and the differences between neighboring experiments:

<img src="figure/f04-annual_max_discharge.png" width="100%" alt="Figure 4: 2001 annual maximum discharge and differences">

*Figure 4. Largest daily discharge in 2001, ignoring direction (m³/s, logarithmic color scale; gray is exactly zero), one column per experiment (Default, No Bifurcation, Kinematic Wave, No Floodplain): row 1 on the model grid, row 2 on the river network (dashed lines are Default's bifurcations), and row 3 the difference between neighboring experiments, left minus right, on main channels only.*

Only Default shows bifurcation lines in row 2, because only Default has bifurcation on; their absence elsewhere is a configuration difference, not missing data. The middle map of row 3 is labeled "impact of local inertial equation", but No Bifurcation and Kinematic Wave also differ in `LADPSTP`, so it is not a pure routing-equation comparison. Each cell's maximum is found separately, so maxima need not occur on the same day, and the colors do not show flow direction.

**Check the result — sign of the row 3 differences**

In Figure 4 above, look at the right-hand map of row 3 (Kinematic Wave − No Floodplain). Find:

- Whether most links are blue or red
- What that sign means

<details>
<summary>Check your answer</summary>

Mostly blue, so Kinematic Wave − No Floodplain is negative: No Floodplain's largest flows are bigger. That fits [Part A Section 8](Tutorial_02_Manual_Part_A.md#8-create-the-no-floodplain-experiment): without floodplain storage, high water stays in the channel.

</details>

<br>

**Check the numbers — largest bifurcation change**

Where does switching bifurcation off change the largest flow the most? Find the river channel with the largest Default − No Bifurcation change inside the row 3 map area, then find that spot on the left-hand map of row 3.

```bash
python - <<'EOF'
import numpy as np
from netCDF4 import Dataset
with Dataset("out/analysis/v04_annual_max_discharge.nc") as f:
    left = f.variables["difference_left"][0]
    right = f.variables["difference_right"][0]
    diff = f.variables["main_outflw_annual_max_abs_difference"][0]   # Default − No Bifurcation
    lon = f.variables["main_link_longitude"][:, 0]
    lat = f.variables["main_link_latitude"][:, 0]
shown = (lon >= 102) & (lon <= 108) & (lat >= 8) & (lat <= 15)   # area of Figure 4, row 3
i = int(np.argmax(np.where(shown, np.abs(diff), -1)))
print(f"{left} - {right}: largest change {diff[i]:.0f} m3/s at {lon[i]:.2f}E, {lat[i]:.2f}N")
EOF
```

<details>
<summary>Check your answer</summary>

```text
mek_default - mek_nobif: largest change -23500 m3/s at 105.50E, 10.32N
```

That is a delta channel, drawn dark blue on the left-hand map of row 3. Negative means No Bifurcation's largest flow is bigger there; with bifurcation on, part of the water can leave along side channels.

</details>

### Learning Check

- [ ] For each row 3 map in Figure 4, I can name the two experiments it compares and the settings that differ.
- [ ] I can explain why only Default's row 2 panel shows bifurcation lines.
- [ ] I can explain why Figures 2–4 compare model configurations rather than validate the model against real rivers.

## 8. Summary and open questions

The table sums up what each comparison between neighboring experiments changed, and what that comparison can isolate:

| Comparison | Settings that differ | What it isolates |
| --- | --- | --- |
| Default vs No Bifurcation | `LPTHOUT` | Bifurcation flow |
| No Bifurcation vs Kinematic Wave | `LKINE`, `LADPSTP` | Routing equation and timestep together, not one alone |
| Kinematic Wave vs No Floodplain | `LFPLAIN` | Floodplain storage, within Kinematic Wave |

Default vs Kinematic Wave and Default vs No Floodplain change several settings at once and do not isolate a single mechanism.

In Part A you created three experiments by copying a working script, changing `PROJ` and the switches, and checking settings further down the file (`CVARSOUT`) that depend on them. Each kept its results in its own folder, which let you compare all four here.

Still unresolved, and not answered by this tutorial:

- Whether `DT=600` is stable and accurate for every configuration;
- Why 143 outlets fall in pixels assigned to a different catchment;
- Whether one cold-start year is enough spin-up;
- Which 0.25-degree cell best represents each of the six sites;
- How to interpret the Prek Kdam reverse flow and the delta differences against reality.

These are simulated model-sensitivity results; no observed discharge was used. To rerun or change an experiment, return to [Part A](Tutorial_02_Manual_Part_A.md).
