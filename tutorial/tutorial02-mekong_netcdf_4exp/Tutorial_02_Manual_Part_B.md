# Tutorial02 Part B: Draw and read the figures

[Part A](Tutorial_02_Manual_Part_A.md) ran the four Mekong experiments; here you make the figures and read what they show.

In Part B you will:

- Read the river-network maps to see where each cell's water flows next, where it splits into side channels (bifurcations), and which land drains into each cell.
- Compare the spin-up year (2000, when the model's rivers are still filling up) with the three years that follow.
- Take one site's daily discharge out of the model output, then compare the four experiments' hydrographs (discharge through time) at six sites.
- Compare each experiment's largest daily discharge in 2001 across the basin.
- Sum up what each comparison shows about the model, and which questions stay open.

## Appendices

These cover both parts of Tutorial02 and are in `Tutorial02_Appendices/`.

| Appendix | Read it when you want to know… |
|---|---|
| [Figure files and scripts](Tutorial02_Appendices/figure_scripts.md) | which script makes each figure, what data it reads, and which section uses it |
| [Reference figures](Tutorial02_Appendices/reference_figures.md) | what each figure should look like, to check your own after running `v00` |
| [Map files](Tutorial02_Appendices/map_files.md) | which map files the model reads, and which ones are behind each panel of Figure 1 |
| [Troubleshooting](Tutorial02_Appendices/troubleshooting.md) | what to do if the executable is missing, or a run stops or repeats |

Technical terms are explained in the [shared glossary](../glossary.md).

All results are **simulated**: no observed discharge is used, so the comparisons show how the model responds to its settings, not how accurate it is.

> **Draft status.** Blocks marked `[EXPECTED OUTPUT — to be captured from a real run]` will be replaced with real terminal output once the workflow has been run. Do not treat them as output you should see.

## 1. Figure Scripts and Setup

**How do you make the figures that Part B reads?**

You need all four experiments ([Part A Section 9](Tutorial_02_Manual_Part_A.md#9-run-the-three-new-experiments)). At the repository root, set `cmf_root`, switch on the Python environment, and go to the Tutorial02 folder:

```bash
pwd
cmf_root="$(pwd)"
source .venv/bin/activate
cd tutorial/tutorial02-mekong_netcdf_4exp
```

`cmf_root` exists only in this terminal; set it again in a new one.

One command makes all seven figures, running the four figure scripts under `[STEP n/4]` headings:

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

The `[STEP 1/4]` counts describe the river network: downstream links, links that skip a neighboring cell, and side channels (bifurcations). Keep this terminal open: later sections use these lines.

The figures are in `figure/` and appear in the sections below; compare them with the [Reference figures](Tutorial02_Appendices/reference_figures.md). [Figure files and scripts](Tutorial02_Appendices/figure_scripts.md) lists which script makes each.

## 2. Read the drainage area and river network

**How does a regular grid store where rivers are and where water goes next?**

CaMa-Flood divides the Mekong into 0.25-degree cells and stores the river network as numbers in each cell, not as lines; the four Figure 1 maps show those numbers.

Figure 1a shows how much land drains into each cell, so you can see where the large rivers run:

<img src="figure/f01a-upstream_area.png" width="450" alt="Figure 1a: upstream drainage area on the 0.25-degree grid">

*Figure 1a. Upstream drainage area (`uparea`, km², logarithmic color scale) of each 0.25-degree cell over the model domain; crosses mark station coordinates and circles their grid-cell centers. Made from the river map; no model run is used.*

In `uparea`, the main channels show up as lines of large values.

Figure 1b adds, for each cell, an arrow to the cell its water flows into next:

<img src="figure/f01b-grid_network.png" width="450" alt="Figure 1b: grid network from nextxy">

*Figure 1b. Downstream links stored in `nextxy`, drawn as arrows between grid-cell centers over faint `uparea`: blue arrows go to one of the eight neighboring cells, orange arrows are nonlocal links.*

For each cell, `nextxy` records the cell its water flows into next: a **downstream link**. Because it names the cell, not a direction, that cell need not be one of the eight around it; a link that skips past them is a **nonlocal link** (*flexible* in the legend and the script's output).

The diagram below shows these links on a few cells:

<img src="sample_figure/downstream_links.svg" width="560" alt="Diagram: model cells with their centers, blue downstream links to neighboring cells, all draining toward the main river along the bottom row, and one straight orange nonlocal link that jumps two rows down, passing between the cells it skips">

*Diagram 1. Downstream links on a few model cells, simplified from Figure 1b: grey squares are the cells, blue arrows link a cell center to a neighboring cell, and the orange arrow is a nonlocal link.*

So a river traced through the grid can look broken: a link may jump past neighboring cells, and the real channel may run between cell centers. The map files behind Figure 1 are in [Map files](Tutorial02_Appendices/map_files.md#map-files-behind-figure-1).

**Check the result — drainage area at two sites**

In Figure 1a above, find Ubon Ratchathani, on the Mun River, and Stung Treng, on the Mekong further downstream:

- Which site has more land draining to it?
- How does the map show this?

<details>
<summary>Check your answer</summary>

Stung Treng: its cell is darker, because it is on the mainstream below where the Mun and other tributaries join (about 638,000 km² against 107,000 km² in `station_map_locations.csv`).

</details>

<br>

**Check the numbers — nonlocal links**

From the lines printed under `[STEP 1/4]` in Section 1, answer:

- How many downstream links does the network have?
- How many of them are nonlocal?

<details>
<summary>Check your answer</summary>

In 128 of the 3,150 downstream links (about 4%), the water passes to a cell that is not a neighbor (`Panel (b): 3150 valid downstream links … 3022 local, 128 flexible`).

</details>

### Learning Check

- [ ] I can explain why the main rivers stand out in Figure 1a, and trace the Mekong mainstream on it.
- [ ] On Figure 1b, I can point to one nonlocal link and say why `nextxy` allows it.
- [ ] Apart from nonlocal links, I can give one reason the river network in Figure 1b can look broken.

## 3. Read the outlets, bifurcations and catchments

**Where is a unit catchment's outlet, and how do high-resolution pixels build a coarse catchment?**

Each grid cell represents a **unit catchment**, an area that drains to one **outlet**. The outlet's position (`lonlat.nc`) is usually not the cell's center, and in Figures 1c and 1d the arrows join outlets.

The diagram below shows the parts of Figure 1c in a simplified form:

<img src="sample_figure/outlets_bifurcations.svg" width="600" alt="Diagram: irregular catchments over square cells, pink outlet squares, blue main-channel arrows between outlets, a red channel bifurcation, and a green overland bifurcation">

*Diagram 2. Outlets and bifurcations on a few unit catchments, simplified from Figure 1c: pale shapes are the catchments, dashed grey squares the model cells, pink squares the outlets, blue arrows the main channels, the red arrow a channel bifurcation, and the green arrow an overland bifurcation.*

Figure 1c shows the same features on the model's river network in the lower Mekong:

<img src="figure/f01c-outlet_bifurcation.png" width="450" alt="Figure 1c: outlets, main channels, and bifurcations">

*Figure 1c. Unit-catchment outlets (pink squares) joined by main channels (blue arrows, thicker for larger drainage area), with channel bifurcations (red arrows) and overland bifurcations (green arrows); pale colors mark river basins, the river system each cell drains to (`bsncol.nc`).*

Besides the main channel, `bifprm.nc` lists **bifurcation paths**, where a river splits into side branches.

Each path has a width for several height levels. The first value, `width_1`, is the width at the river-channel level:

- If `width_1` is greater than zero, water flows along the path at normal levels: a **channel bifurcation**.
- If `width_1` is zero, it carries water only once the river overflows its banks: an **overland bifurcation** across the floodplain.

Figure 1d zooms in on the delta to show the high-resolution pixels that make up each catchment:

<img src="figure/f01d-delta_catchments.png" width="450" alt="Figure 1d: delta catchments from 1-minute pixels">

*Figure 1d. 1-minute pixels colored by the drainage area of the 0.25-degree catchment they belong to, with catchment boundaries (black lines), outlets (white squares), main channels (blue arrows), and channel bifurcations (red arrows); gray pixels are land assigned to no catchment.*

`catmxy` assigns every 1-minute pixel to one coarse cell, so a unit catchment is an irregular group of pixels; its outlet is stored separately, in `lonlat.nc`. Station coordinates, cell centers, outlets, and bifurcation endpoints are four different locations.

**Check the result — bifurcations at My Thuan**

In Figure 1d above, find My Thuan's outlet, the pink square at the end of the dashed line from its station cross:

- How many channel bifurcations (red lines) meet at this outlet?
- Which way do their arrows point?

<details>
<summary>Check your answer</summary>

Two, both pointing into My Thuan's outlet (paths 327 and 331): each path runs from one outlet to another, and the arrow shows its stored direction. Overland path 326 also ends here, but Figure 1d draws only channel bifurcations.

</details>

<br>

**Check the numbers — bifurcation paths and catchments**

From the lines printed under `[STEP 1/4]` in Section 1, answer:

- How many bifurcation paths are channel bifurcations?
- How many are overland?
- How many catchments make up Figure 1d?

<details>
<summary>Check your answer</summary>

77 channel and 305 overland (`channel (width layer 1 > 0): 77; overland: 305`), so most side paths carry water only at high flow. Figure 1d shows 102 catchments (`Panel (d): … 102 catchments`).

</details>

<br>

**Open question — outlets and pixels**

In Figure 1d, every outlet sits inside its own catchment. Is that true everywhere on the map?

<details>
<summary>Think about it, then open</summary>

Not quite: for 143 of 6,507 outlets, the pixel at the outlet belongs to another catchment, because `lonlat.nc` and `catmxy` do not always agree. Why they differ is still an open question.

</details>

### Learning Check

- [ ] On Figure 1c, I can point to a grid-cell center, its outlet, a main-channel arrow, a channel bifurcation, and an overland bifurcation.
- [ ] I can state the `width_1` rule that separates channel from overland bifurcations.
- [ ] On Figure 1d, I can explain why one coarse catchment has an irregular shape, using `catmxy`, and say where its outlet comes from.

## 4. Compare the spin-up year

**How does the cold-start year differ from the following years?**

Figure 2 compares the spin-up year with the three years after it, in Default:

<img src="figure/f02-spinup_comparison.png" width="750" alt="Figure 2: Default discharge in 2000–2003 on a seasonal axis">

*Figure 2. Daily discharge (m³/s) in Default (`mek_default`) at six sites, upstream to delta: Vientiane, Ubon Ratchathani (Mun), Stung Treng, Prek Kdam (Tonle Sap), My Thuan (Tien), and Can Tho (Hau/Bassac). One line per year on a January–December axis: thick dark blue 2000 (spin-up), teal 2001, yellow 2002, red 2003; 29 February 2000 is left out. Below the dashed zero line, water flows against the stored direction. Each panel has its own vertical scale.*

Every year has the same seasons, but the spin-up year (thick dark blue line) differs most at the start: on 1 January 2000 discharge is zero everywhere, because the rivers started empty, while in 2001–2003 they still carry the previous flood (6,300 m³/s to 7,700 m³/s at Can Tho, 2,700 m³/s to 4,000 m³/s at Prek Kdam as the lake drains). By May the 2000 flows have caught up, so the start mainly affects the first dry season. At Prek Kdam, discharge is below zero from about June to September every year: as the Mekong's water level rises, water flows up the Tonle Sap river into the lake, and drains back from October. In the wet season the dark blue line stands out only at Ubon Ratchathani, where the flood starts about two months earlier and is larger; empty rivers can only make flows smaller, so this comes from 2000's runoff.

**Check the numbers — flood peaks at Stung Treng**

At Stung Treng, the 2000 and 2002 peaks look the same height. Which is higher? This command prints Stung Treng's largest daily discharge each year from `out/analysis/v02_spinup_station_discharge.nc`, the data behind Figure 2:

```bash
cd "${cmf_root}"
cd tutorial/tutorial02-mekong_netcdf_4exp
python - <<'EOF'
from netCDF4 import Dataset
with Dataset("out/analysis/v02_spinup_station_discharge.nc") as f:
    years = f.variables["year"][:]
    q = f.variables["outflw"][:, 2, :]     # site 2, counting from 0: Stung Treng
for year, flow in zip(years, q):
    print(f"{int(year)}: {round(float(flow.max()))} m³/s")
EOF
```

<details>
<summary>Check your answer</summary>

```text
2000: 65101 m³/s
2001: 61770 m³/s
2002: 65402 m³/s
2003: 50987 m³/s
```

2002, by about 300 m³/s (under 1%): here the spin-up year's peak does not stand out.

</details>

<br>

**Open question — spin-up**

Why can't Figure 2 tell you whether one year of spin-up was enough?

<details>
<summary>Think about it, then open</summary>

2000 started from an artificial state and every year had different runoff, and Figure 2 cannot tell the two apart. Whether one year of spin-up is enough is still an open question.

</details>

### Learning Check

- [ ] At one site in Figure 2, I can describe one way the 2000 curve differs from 2001–2003.
- [ ] I can explain why Figure 2 cannot show whether spin-up is complete.

## 5. Extract discharge at one site

**How do you get one site's hydrograph out of the model output?**

Each `o_outflwYYYY.nc` holds the discharge of every cell for every day of one year; a site's hydrograph comes from its one cell, listed in `station_map_locations.csv` (Tutorial02 folder).

The CSV gives each cell two ways: `map_x_1based` and `map_y_1based` count from 1, as CaMa-Flood does; `python_array_column_0based` and `python_array_row_0based` count from 0, as Python does. Prek Kdam's cell (60, 93) is column 59, row 92 in Python.

### 5.1 Prek Kdam's 2001 hydrograph

Extract Prek Kdam's 2001 daily discharge from Default (`mek_default`) and the Kinematic Wave experiment (`mek_kine`):

```bash
cd "${cmf_root}"
cd tutorial/tutorial02-mekong_netcdf_4exp
python - <<'EOF'
from netCDF4 import Dataset
row, col = 92, 59                      # Prek Kdam, 0-based (from the CSV)
for proj in ("mek_default", "mek_kine"):
    with Dataset(f"out/{proj}/o_outflw2001.nc") as f:
        q = f.variables["outflw"][:, row, col]
    print(proj, "records:", len(q), " first 5 days:", ", ".join(f"{x:.1f} m³/s" for x in q[:5]))
    print(proj, "days with negative discharge:", int((q < 0).sum()))
EOF
```

<details>
<summary>Expected output</summary>

```text
mek_default records: 365  first 5 days: 4003.2 m³/s, 3919.2 m³/s, 3849.0 m³/s, 3789.6 m³/s, 3746.9 m³/s
mek_default days with negative discharge: 105
mek_kine records: 365  first 5 days: 544.9 m³/s, 519.9 m³/s, 496.8 m³/s, 475.6 m³/s, 461.3 m³/s
mek_kine days with negative discharge: 0
```

</details>

<br>

This is Prek Kdam's 2001 hydrograph (`[:, row, col]` takes every day at one cell), as in Figure 3. Compare the days of negative discharge.

**Check the numbers — Stung Treng without bifurcation**

How much does switching bifurcation off change Stung Treng's flood peak? Replace `92, 59` (Prek Kdam) below with Stung Treng's `python_array_row_0based` and `python_array_column_0based` from the CSV; the command prints the largest 2001 daily discharge in Default and No Bifurcation (`mek_nobif`):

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

Less than 1% apart: Stung Treng is upstream of the delta, where most side channels are. Compare the Stung Treng panel of Figure 3 (Section 6).

</details>

<br>

**Open question — sites**

Prek Kdam is represented by one model cell. Why might a neighbouring cell give Prek Kdam a different hydrograph?

<details>
<summary>Think about it, then open</summary>

The cell is about 28 km across and its center is not at the site, so a neighboring cell, perhaps on another branch, could have been chosen, with its own drainage area and hydrograph. Which cell best represents each site is still an open question.

</details>

### Learning Check

- [ ] I can explain why the CSV gives each site two sets of cell numbers, and use the right ones to print Prek Kdam's 2001 discharge.
- [ ] I can say which of my two extracted experiments shows negative discharge, using my own printed counts.

## 6. Compare discharge at six sites

**How do the four experiments differ at a tributary, the Tonle Sap, and the two delta branches?**

`v03-discharge_comparison.py` did what you did in Section 5, for six sites.

Figure 3 compares the four experiments at each of the six sites:

<img src="figure/f03-discharge_comparison.png" width="750" alt="Figure 3: four-experiment discharge at six sites">

*Figure 3. Daily discharge (m³/s) from 1 May 2001 to 31 March 2002 at six model cells: Vientiane and Ubon Ratchathani (Mun) in the top row, Stung Treng and Prek Kdam (Tonle Sap) in the middle, My Thuan (Tien) and Can Tho (Hau/Bassac) at the bottom. Thick dark blue is Default, orange No Bifurcation, green Kinematic Wave, pink No Floodplain. Below the dashed zero line, water flows against the stored direction. Each panel has its own vertical scale.*

The table gives each site's river and what to look for in its panel:

| Site | River | What to look at |
| --- | --- | --- |
| Vientiane | Mekong mainstream | Upper-reach discharge and flood-wave timing |
| Ubon Ratchathani | Mun River, a tributary | Tributary response, in a cell separate from the mainstream |
| Stung Treng | Mekong mainstream, Cambodia | The large basin after major tributaries join |
| Prek Kdam | Tonle Sap River | Possible reverse flow |
| My Thuan | Tien River, delta | Bifurcation sensitivity, compared with Can Tho |
| Can Tho | Hau/Bassac River, delta | Bifurcation sensitivity, compared with My Thuan |

Each site is one 0.25° model cell, not the gauge point: Prek Kdam's gauge is at 104.804°E, 11.821°N, its cell center at 104.875°E, 11.875°N.

Upstream, Default (`mek_default`), No Bifurcation (`mek_nobif`), and Kinematic Wave (`mek_kine`) are almost the same. No Floodplain (`mek_nofld`, pink line) has sharp spikes: high water cannot be stored beside the river, so peaks pass higher and faster (about 32,000 m³/s at Vientiane, against 22,000 m³/s in Default) and flows drop sooner.

At Prek Kdam, Default and No Bifurcation go below zero from June to September: Local Inertial routing ([Part A Section 4](Tutorial_02_Manual_Part_A.md#4-read-the-default-experiment)) lets water flow up into the lake as the Mekong's water level rises, and back from October. Kinematic Wave and No Floodplain send water one way only, so it goes on to the delta instead, and Kinematic Wave (green line) carries much more water past Can Tho. In the delta, My Thuan drains only about 1,900 km² of its own and gets its water through bifurcation paths, so only Default carries much there; without bifurcation that water stays on the path through Can Tho, where No Bifurcation's peak (orange line) is about twice Default's.

**Think about it — more water into the lake**

In Figure 3 above, at Prek Kdam, No Bifurcation goes further below zero than Default. Why would closing the delta's side channels send more water into Tonle Sap lake?

<details>
<summary>Think about it, then open</summary>

With the side channels closed, the flood cannot spread over the delta's branches, so the water level near Phnom Penh rises higher and pushes more water up the Tonle Sap river: about 15,000 m³/s into the lake in 2001, against 12,000 m³/s in Default.

</details>

### Learning Check

- [ ] On Figure 3, I can describe how Ubon Ratchathani (Mun) compares with Stung Treng.
- [ ] On Figure 3, I can explain how bifurcation moves water between My Thuan and Can Tho, using Default and No Bifurcation.

## 7. Compare annual maximum discharge

**Where across the basin does each configuration change alter the largest flows?**

Figure 4 maps each experiment's largest 2001 discharge and the differences between neighboring experiments:

<img src="figure/f04-annual_max_discharge.png" width="100%" alt="Figure 4: 2001 annual maximum discharge and differences">

*Figure 4. Largest daily discharge in 2001, ignoring direction (m³/s, logarithmic scale; light gray exactly zero, dark gray below 1 m³/s), one column per experiment (Default, No Bifurcation, Kinematic Wave, No Floodplain). Row 1: model grid. Row 2: river network (dashed lines are Default's bifurcations). Row 3: neighboring experiments' difference, left minus right, on main channels. White is sea.*

Rows 1 and 2 look alike: the largest flows depend mostly on how much water each river collects, the same in all four, so they grow down the main stem. Row 3 shows where the settings matter, in the lower Mekong and the delta. Bifurcation (left: Default (`mek_default`) − No Bifurcation (`mek_nobif`)) lowers the largest flows on the delta's main path and the Tonle Sap river (blue) and raises them on side branches (yellow to red), which take part of the flood. Local Inertial routing (centre: No Bifurcation − Kinematic Wave (`mek_kine`)) raises them on the Tonle Sap river (orange to red), while Kinematic Wave sends that water downstream; this map also differs in `LADPSTP`, so it does not isolate the equation. Without floodplains (right: Kinematic Wave − No Floodplain (`mek_nofld`)), the largest flows are bigger almost everywhere (the right map is blue), because the flood cannot be stored beside the river. Each cell's maximum is found separately, so maxima need not fall on the same day.

**Check the numbers — largest bifurcation change**

Where does switching bifurcation off change the largest flow most? Find the channel with the largest Default − No Bifurcation change in the row 3 area, then find it on row 3's left-hand map.

```bash
cd "${cmf_root}"
cd tutorial/tutorial02-mekong_netcdf_4exp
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

A delta channel, dark blue on row 3's left-hand map: negative means No Bifurcation's largest flow is bigger, because with bifurcation on, part of the water leaves along side channels.

</details>

### Learning Check

- [ ] For each row 3 map in Figure 4, I can name the two experiments it compares and the settings that differ.
- [ ] I can explain why only Default's row 2 panel shows bifurcation lines.
- [ ] I can explain why Figures 2–4 compare model configurations rather than validate the model against real rivers.

## 8. Summary and open questions

**What did each comparison isolate, and what remains unresolved?**

What each comparison between neighboring experiments changes, and what it isolates:

| Comparison | Settings that differ | What it isolates |
| --- | --- | --- |
| Default vs No Bifurcation | `LPTHOUT` | Bifurcation flow |
| No Bifurcation vs Kinematic Wave | `LKINE`, `LADPSTP` | Routing equation and timestep together, not one alone |
| Kinematic Wave vs No Floodplain | `LFPLAIN` | Floodplain storage, within Kinematic Wave |

Default vs Kinematic Wave and Default vs No Floodplain change several settings at once and do not isolate a single mechanism.

Open questions:

- Is `DT=600` stable and accurate for every configuration? (Part A Section 4)
- Why do 143 outlets fall in pixels of another catchment? (Section 3)
- Is one cold-start year enough spin-up? (Section 4)
- Which cell best represents each site? (Section 5)
- Which split of water between the delta branches is right? (Section 6)

To rerun or change an experiment, return to [Part A](Tutorial_02_Manual_Part_A.md).
