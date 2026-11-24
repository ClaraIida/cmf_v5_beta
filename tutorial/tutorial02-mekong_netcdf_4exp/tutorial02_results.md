# Tutorial02 Part B: Draw and read the figures

This is the second part of Tutorial02. [Part A](tutorial02_manual.md) ran the four Mekong experiments; here you make each figure yourself and read what it shows.

In Part B you will:

- read the river-network maps to see how the model links grid cells into rivers: where each cell's water flows next, where it splits into side channels (bifurcations), and which land drains into each cell;
- compare the spin-up year (2000, when the model's rivers are still filling up) with the three years that follow;
- take the daily discharge at one site out of the model output, then compare the four experiments' hydrographs (discharge through time) at six sites;
- compare each experiment's largest daily discharge in 2001 across the basin, with the differences between neighboring experiments;
- sum up what each comparison shows about the model, and which questions stay open.

All results are **simulated**. No observed discharge is used; the comparisons show how the model responds to its settings. They are not an accuracy ranking and not a validation against real rivers.

> **Draft status.** Blocks marked `[EXPECTED OUTPUT — to be captured from a real run]` will be replaced with real terminal output once the workflow has been run. Do not treat them as output you should see.

In expected output, `...` marks lines left out, or parts that differ on your computer, such as your repository path.

## 9. The figure scripts and your setup

**What do you need from Part A, and how are the figures made from the saved outputs?**

You need all four experiments run ([Section 8](tutorial02_manual.md#8-run-the-three-new-experiments)). Technical terms are explained in the [glossary](tutorial02_manual.md#appendix-terms-used-in-tutorial02) at the end of Part A. Each section below makes its own figure, so you run every command from the Tutorial02 folder with `.venv` active. In a new terminal, go to the repository root and restore your setup:

```bash
cmf_root="$(pwd)"
source .venv/bin/activate
cd tutorial/tutorial02-mekong_netcdf_4exp
```

The four experiments, for reference:

| Experiment | `PROJ` | Differs from Default by |
| --- | --- | --- |
| Default | `mek_default` | — |
| No Bifurcation | `mek_nobif` | `LPTHOUT` off |
| Kinematic Wave | `mek_kine` | `LKINE` on, `LPTHOUT` off, `LADPSTP` off |
| No Floodplain | `mek_nofld` | as Kinematic Wave, plus `LFPLAIN` off |

Four scripts turn the simulated discharge and the river map into figures: how the river network is stored, how the spin-up year compares with later years, and how the four experiments differ. You make each figure yourself, in the section that reads it. Each script saves its figure into `figure/`, and steps 2–4 also save the numbers they plotted into `out/analysis/`.

The table lists each figure file, the script that makes it, and the section where you make and read it:

| Figure file | Made by | Shows (section) |
| --- | --- | --- |
| `f01a-upstream_area.png` … `f01d-delta_catchments.png` | `v01-network_maps.py` | How the river network is stored (10–11) |
| `f02-spinup_comparison.png` | `v02-spinup_comparison.py` | The spin-up year against later years (12) |
| `f03-discharge_comparison.png` | `v03-discharge_comparison.py` | Daily discharge at six sites (14) |
| `f04-annual_max_discharge.png` | `v04-annual_max_discharge.py` | 2001 maximum discharge across the basin (15) |

Each analysis file is named after the script that made it, so `out/analysis/v03_station_discharge.nc` holds the data behind Figure 3. Figures 2–4 compare the experiments, so all four experiments from Section 8 must have finished first.

To make all seven figures at once instead, run `bash v00-visualize_all.sh` from the Tutorial02 folder with `.venv` active.

The figures shown in this part are previews in `updated_figure/`, made with the updated figure scripts. Your own figures are saved in `figure/` when you run each script, and should look the same, apart from small rendering differences.

### Learning Check

- [ ] I can name the figure file for the six-site hydrographs and the script that made it.
- [ ] I can explain how the numbers in the file names link a script, its figure, and its analysis file.
- [ ] I can explain why `v00-visualize_all.sh` can only run after all four experiments have finished.

## 10. Read the drainage area and river network (Figures 1a–1b)

**How does a regular grid store where rivers are and where water goes next?**

CaMa-Flood divides the Mekong region into 0.25-degree cells. The river network is not drawn as lines; it is stored as numbers in each cell. Make the four Figure 1 maps from these stored numbers:

```bash
python v01-network_maps.py
```

#### Expected output

```text
...
Grid: 80 x 120; valid river cells: 6566; valid nextxy connections: 3150; nonlocal connections: 128; invalid destinations: 0.
Bifurcation endpoints: 382; invalid endpoints: 0; channel (width layer 1 > 0): 77; overland: 305.
...
Wrote .../figure/f01a-upstream_area.png
Panel (b): 3150 valid downstream links and 3150 directed arrows rendered (3022 local, 128 flexible).
Wrote .../figure/f01b-grid_network.png
...
Panel (d): 17720 mapped pixels, 102 catchments, 1069 unassigned land pixels, ...
```

These counts describe the river network the model routes water through: how many cells pass their water on to a downstream cell, how many of those connections skip a neighboring cell, and how many side channels (bifurcations) exist. Keep them for this section and Section 11; the `WARNING` about map-edge cells is expected.

Figure 1a shows how much land drains into each cell, so you can see where the large rivers run:

<img src="updated_figure/f01a-upstream_area.png" width="450" alt="Figure 1a: upstream drainage area on the 0.25-degree grid">

*Figure 1a. Upstream drainage area (`uparea`) for each 0.25-degree cell over the model domain, with station locations. Preview figure from the updated figure scripts.*

`uparea` is the area of all the land upstream of each cell. It adds up as rivers join, so the main channels show up as lines of large values.

Figure 1b adds, for each cell, an arrow to the cell its water flows into next:

<img src="updated_figure/f01b-grid_network.png" width="450" alt="Figure 1b: grid network from nextxy">

*Figure 1b. Downstream links stored in `nextxy`, drawn between grid-cell centers over `uparea`. Preview figure from the updated figure scripts.*

For each cell, `nextxy` records which cell its water flows into next, the cell downstream. Each of these connections is a **downstream link**, drawn as an arrow in Figure 1b. Because `nextxy` names the downstream cell rather than a compass direction, that cell does not have to be one of the eight cells around it; a link that skips past them is a **nonlocal link** (Figure 1b's legend and the script's output call it *flexible*). In Figure 1b, the blue arrows are downstream links and the orange arrows are nonlocal links.

The diagram below shows these links on a few cells:

<img src="explanation_figure/downstream_links.svg" width="560" alt="Diagram: model cells with their centers, blue downstream links to neighboring cells, all draining toward the main river along the bottom row, and one straight orange nonlocal link that jumps two rows down, passing between the cells it skips">

<details>
<summary>More detail: where the network ends</summary>

Special values in `nextxy` mark cells with no downstream cell: `-9` and `-10` at river mouths and domain edges, `-9999` where there is no land.

</details>

<br>

Because rivers are stored as cell-to-cell links, a river traced through the grid can look broken: a link may jump past neighboring cells, and the real channel may run between cell centers. The files behind each panel are listed in the [appendix](#appendix-what-each-map-file-controls-in-figure-1).

**Check the result**

Open your own `figure/f01a-upstream_area.png` and find Ubon Ratchathani, on the Mun River, and Stung Treng, on the Mekong further downstream. Which site has more land draining to it, and how does the map show this?

<details>
<summary>Check your answer</summary>

Stung Treng. Its cell is a darker blue, because it sits on the Mekong mainstream below the point where the Mun and other tributaries have joined. All the land that drains past Ubon Ratchathani also drains past Stung Treng, along with the land of the Mekong above the junction. In `station_map_locations.csv`, the drainage areas are about 638,000 km² at Stung Treng and 107,000 km² at Ubon Ratchathani, about six times smaller. Your figure should match Figure 1a above.

</details>

<br>

**Check the numbers**

From the lines `v01-network_maps.py` printed, how many downstream links does the network have, and how many of them are nonlocal?

<details>
<summary>Check your answer</summary>

In 128 of the 3,150 downstream links, about 4%, the water passes to a cell that is not a neighbor (`Panel (b): 3150 valid downstream links … 3022 local, 128 flexible`).

</details>

### Learning Check

- [ ] I can explain why the main rivers stand out in Figure 1a, and trace the Mekong mainstream on it.
- [ ] On Figure 1b, I can point to one nonlocal link and say why `nextxy` allows it.
- [ ] Apart from nonlocal links, I can give one reason the river network in Figure 1b can look broken.

## 11. Read the outlets, bifurcations and catchments (Figures 1c–1d)

**Where is a unit catchment's outlet, and how do high-resolution pixels build a coarse catchment?**

Figures 1c and 1d were made by the same script in Section 10. Each grid cell represents a **unit catchment**, an area that drains to one **outlet**. The outlet's real position (`lonlat.nc`) is usually not at the cell's center, and in Figures 1c and 1d the arrows join outlets, not centers.

The diagram below shows the parts of Figure 1c in a simplified form:

<img src="explanation_figure/outlets_bifurcations.svg" width="600" alt="Diagram: irregular catchments over square cells, pink outlet squares, blue main-channel arrows between outlets, a red channel bifurcation, a green overland bifurcation, and a gray headwater guide">

Figure 1c shows the same features on the model's river network in the lower Mekong:

<img src="updated_figure/f01c-outlet_bifurcation.png" width="450" alt="Figure 1c: outlets, main channels, and bifurcations">

*Figure 1c. Main-channel links between unit-catchment outlets, with channel and overland bifurcation paths and basin colors, 102–108°E, 8–15°N. Preview figure from the updated figure scripts.*

Besides the main channel from `nextxy`, `bifprm.nc` lists **bifurcation paths**, places where a river splits into side branches. A **channel bifurcation** is a real side channel that carries water even at normal flow; an **overland bifurcation** carries water only when the river rises and spreads across the land. In Figure 1c, outlets are pink squares, main channels are blue arrows, channel bifurcations are red arrows, overland bifurcations are green arrows, and the thin gray lines are headwater guides: drawing aids from the middle of a catchment where a river begins to its outlet, not river paths.

<details>
<summary>More detail: how the two kinds of bifurcation are told apart</summary>

Each path has a width at five levels, like steps up a riverbank: layer 1 is the river channel, and layers 2–5 are higher up the floodplain, so they only carry water in a flood. If a path has width at the channel level (`width_1` greater than zero), it is a channel bifurcation; if not (`width_1` zero or less), it is an overland bifurcation.

</details>

<br>

Figure 1d zooms in on Phnom Penh and the delta, where the river splits into several branches, and shows the high-resolution pixels that make up each catchment:

<img src="updated_figure/f01d-delta_catchments.png" width="450" alt="Figure 1d: delta catchments from 1-minute pixels">

*Figure 1d. High-resolution (1-minute) pixels colored by the coarse catchment they belong to, with outlets and network links, 104.5–106.8°E, 9.4–11.8°N. Preview figure from the updated figure scripts.*

The high-resolution map `catmxy` assigns every 1-minute pixel to one coarse cell, so a unit catchment is an irregular group of pixels, not a square. Its outlet is not taken from the pixels: its position is stored separately, in `lonlat.nc`. Station coordinates, grid-cell centers, outlets, and bifurcation endpoints are four different kinds of location. The files behind each panel are listed in the [appendix](#appendix-what-each-map-file-controls-in-figure-1).

> **Open question — outlets and pixels.** In Figure 1d, every outlet sits inside its own catchment. Is that true everywhere on the map?
>
> <details>
> <summary>Think about it, then open</summary>
>
> Not quite: 143 of 6,507 outlets land in a pixel that belongs to a different catchment, because the file that places the outlets and the file that assigns the pixels do not always agree.
>
> Do not treat these as mistakes to fix, or assume the nearest catchment is the "right" one.
>
> Why the two files differ is still an open question.
>
> </details>

**Check the result**

Open your own `figure/f01c-outlet_bifurcation.png` and find Can Tho, near the bottom. How many bifurcation arrows start at its outlet, and of which kinds?

<details>
<summary>Check your answer</summary>

Two: one channel bifurcation (path 338) and one overland bifurcation (path 337). Both start at the outlet square, not at a cell center.

</details>

<br>

**Check the numbers**

From the lines printed in Section 10, how many bifurcation paths are channel bifurcations and how many are overland? How many catchments make up Figure 1d?

<details>
<summary>Check your answer</summary>

77 channel and 305 overland (`channel (width layer 1 > 0): 77; overland: 305`): most side paths carry water only when it spreads across land at high flow. Figure 1d shows 102 catchments (`Panel (d): … 102 catchments`).

</details>

### Learning Check

- [ ] On Figure 1c, I can point to a grid-cell center, its outlet, a main-channel arrow, a channel bifurcation, and an overland bifurcation.
- [ ] I can state the `width_1` rule that separates channel from overland bifurcations.
- [ ] On Figure 1d, I can explain why one coarse catchment has an irregular shape, using `catmxy`, and say where its outlet comes from.

## 12. Compare the spin-up year (Figure 2)

**How does the cold-start year differ from the following years?**

Make Figure 2:

```bash
python v02-spinup_comparison.py
```

#### Expected output

```text
Wrote .../figure/f02-spinup_comparison.png
```

The discharge behind each curve is also saved, in `out/analysis/v02_spinup_station_discharge.nc`, so you can compare flood peaks below.

Figure 2 shows Default's daily discharge at the six sites, with one curve for each year from 2000 to 2003, so you can see how the spin-up year compares with the years after it.

<img src="updated_figure/f02-spinup_comparison.png" width="750" alt="Figure 2: Default discharge in 2000–2003 on a seasonal axis">

*Figure 2. Daily discharge (m³/s) in Default (`mek_default`) at six sites for 2000–2003 on a common January–December axis; 2000, the spin-up year, is emphasized. Preview figure from the updated figure scripts.*

Each year is drawn on the same January–December axis so you can compare seasons; 29 February 2000 is left out of the plot only, and the output file still contains it. Two things differ between 2000 and later years: 2000 started cold, and each year had different runoff. The plot cannot separate them.

**Check the result**

Open your own `figure/f02-spinup_comparison.png`. At Prek Kdam, in which months does discharge fall below zero?

<details>
<summary>Check your answer</summary>

From about June to September or early October, in every year: the curves dip below the dashed zero line, so the water flows against the direction stored in the model.

</details>

<br>

**Check the numbers**

Compare each year's flood peak, the largest daily discharge, at each site. At which sites is the 2000 peak the largest of the four years?

```bash
python - <<'EOF'
from netCDF4 import Dataset
with Dataset("out/analysis/v02_spinup_station_discharge.nc") as f:
    years = f.variables["year"][:]
    names = f.variables["station_name"][:]
    q = f.variables["outflw"][:]          # (year, station, day)
for s, name in enumerate(names):
    peaks = ", ".join(f"{int(y)}: {q[i, s].max():.0f}" for i, y in enumerate(years))
    print(f"{name}: {peaks}")
EOF
```

<details>
<summary>Check your answer</summary>

```text
Vientiane: 2000: 23581, 2001: 22027, 2002: 30163, 2003: 15218
Ubon Ratchathani (Mun): 2000: 7103, 2001: 4538, 2002: 6506, 2003: 1689
Stung Treng: 2000: 65101, 2001: 61770, 2002: 65402, 2003: 50987
Prek Kdam (Tonle Sap): 2000: 13894, 2001: 11243, 2002: 10127, 2003: 6847
My Thuan (Tien): 2000: 3063, 2001: 2569, 2002: 2512, 2003: 2027
Can Tho (Hau/Bassac): 2000: 20373, 2001: 19470, 2002: 19321, 2003: 18153
```

At four of the six sites (Ubon Ratchathani, Prek Kdam, My Thuan, Can Tho), 2000 has the largest peak. This is a pattern, not proof that spin-up is unfinished, because each year also had different runoff.

</details>

<br>

> **Open question — spin-up.** Does Figure 2 tell you whether one year of spin-up was enough?
>
> <details>
> <summary>Think about it, then open</summary>
>
> No: 2000 started from an artificial state and every year had different runoff, and Figure 2 cannot tell these two effects apart.
>
> Finding out would need a different kind of test from this tutorial.
>
> Whether one year of spin-up is enough is still an open question.
>
> </details>

### Learning Check

- [ ] At one site in Figure 2, I can describe one way the 2000 curve differs from 2001–2003.
- [ ] I can explain why Figure 2 cannot show whether spin-up is complete.

## 13. Extract discharge at one site

**How do you get one site's hydrograph, its discharge through time, out of the model output?**

**Find the site's cell**

Each `o_outflwYYYY.nc` file holds the simulated river discharge for every cell on every day of one year. A site's hydrograph, its discharge through time, comes from the one cell that represents the site; `station_map_locations.csv` lists that cell.

The CSV is in the Tutorial02 folder. Go there, print it with `cat`, and find the Prek Kdam row.

<details>
<summary>Check your answer</summary>

```bash
cd "${cmf_root}"
cd tutorial/tutorial02-mekong_netcdf_4exp
cat station_map_locations.csv
```

</details>

<br>

You should see six station rows below a header line. The header and the Prek Kdam row are:

```text
station_name,plot_label,longitude_deg_e,latitude_deg_n,upstream_drainage_area_km2,map_x_1based,map_y_1based,python_array_column_0based,python_array_row_0based,index_language,map_cell_center_longitude_deg_e,map_cell_center_latitude_deg_n,cell_assignment_method
...
Prek Kdam,Prek Kdam (Tonle Sap),104.80400000,11.82100000,87707.57,60,93,59,92,Python,104.875000,11.875000,GRDC allocated model cell
...
```

The cell appears twice. `map_x_1based`, `map_y_1based` (60, 93) count from 1, as CaMa-Flood does; Python counts from 0, so the same cell is column 59, row 92 (`python_array_column_0based`, `python_array_row_0based`). The station coordinate (104.804°E, 11.821°N) and the cell center (104.875°E, 11.875°N) differ: the site is represented by a 0.25-degree cell, not the gauge point.

### 13.1 Prek Kdam's 2001 hydrograph

With `.venv` active, extract Prek Kdam's 2001 daily discharge from Default (`mek_default`) and the Kinematic Wave experiment (`mek_kine`):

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

#### Expected output

```text
mek_default records: 365  first 5 days: [4003.2 3919.2 3849.  3789.6 3746.9]
mek_default days with negative discharge: 105
mek_kine records: 365  first 5 days: [544.9 519.9 496.8 475.6 461.3]
mek_kine days with negative discharge: 0
```

The result is Prek Kdam's 2001 hydrograph (`[:, row, col]` takes every day at one cell), the same series Figure 3 shows. Negative discharge means the Tonle Sap River flows against its usual downstream direction; compare how many days this happens in each experiment.

**Check the numbers**

How much does switching bifurcation off change the flood peak at another site? Choose a site from the CSV, put its `python_array_row_0based` and `python_array_column_0based` into `row, col` in the command, and compare its largest 2001 daily discharge in Default and No Bifurcation (`mek_nobif`), using `q.max()`.

<details>
<summary>Check your answer</summary>

For example, Stung Treng is row 85, column 63:

```text
mek_default records: 365  largest daily discharge: 61770
mek_nobif records: 365  largest daily discharge: 61374
```

At Stung Treng, on the mainstream above the delta, the two peaks are almost the same. Any site works; you can check your two peaks against that site's panel in Figure 3, in Section 14.

</details>

<br>

> **Open question — sites.** Is the discharge in the Prek Kdam model cell the same as the discharge at the real Prek Kdam gauge?
>
> <details>
> <summary>Think about it, then open</summary>
>
> Not necessarily: each site is a model cell about 28 km across, its center is not at the gauge (as the CSV shows), and a coarse cell can miss real channels.
>
> No measurements are used in this tutorial, so it cannot check this.
>
> Whether these six cells represent the real sites well enough is still an open question.
>
> </details>

### Learning Check

- [ ] I can explain why the CSV gives each site two sets of cell numbers, and use the right ones to print Prek Kdam's 2001 discharge.
- [ ] I can say which of my two extracted experiments shows negative discharge, using my own printed counts.

## 14. Compare discharge at six sites (Figure 3)

**How do the four experiments differ at a tributary, the Tonle Sap, and the two delta branches?**

In Section 13 you took one site's hydrograph out of the model output; the figure script does the same for six sites. Make Figure 3:

```bash
python v03-discharge_comparison.py
```

#### Expected output

```text
[EXPECTED OUTPUT — to be captured from a real run: key lines printed by v03-discharge_comparison.py]
```

Figure 3 shows daily discharge for all four experiments at the six sites, from May 2001 to March 2002, so you can compare how each experiment behaves at the same place.

<img src="updated_figure/f03-discharge_comparison.png" width="750" alt="Figure 3: four-experiment discharge at six sites">

*Figure 3. Daily discharge (m³/s) from 2001-05-01 to 2002-03-31 for the four experiments at six model cells; each panel has its own y-axis. Preview figure from the updated figure scripts.*

The table gives each site's river and what to look for in its panel:

| Site | River | What to look at |
| --- | --- | --- |
| Vientiane | Mekong mainstream | Upper-reach discharge and flood-wave timing |
| Ubon Ratchathani | Mun River, a tributary | Tributary response, in a cell separate from the mainstream |
| Stung Treng | Mekong mainstream, Cambodia | The large basin after major tributaries join |
| Prek Kdam | Tonle Sap River | Possible reverse flow |
| My Thuan | Tien River, delta | Bifurcation sensitivity, compared with Can Tho |
| Can Tho | Hau/Bassac River, delta | Bifurcation sensitivity, compared with My Thuan |

Local Inertial routing (also uses water-surface slope), used by Default and No Bifurcation (`mek_nobif`), can simulate reverse flow (water flowing upstream), which appears as negative discharge. The Kinematic Wave equation keeps the slope positive, so it is not expected to represent reversal the same way.

**Check the result**

Open your own `figure/f03-discharge_comparison.png`. At Vientiane, which experiment has the sharpest spikes?

<details>
<summary>Check your answer</summary>

No Floodplain. Without floodplain storage, high water stays in the river channel (Section 7), so its peaks rise and fall faster than in the other experiments.

</details>

<br>


> **Open question — Prek Kdam and the delta.** Default shows water flowing backwards at Prek Kdam, and large, opposite changes at My Thuan and Can Tho when bifurcation is turned off. Is this what really happens in the Mekong?
>
> <details>
> <summary>Think about it, then open</summary>
>
> This tutorial cannot tell you: these runs are not compared with any measurements, and the coarse grid simplifies both the river and the delta.
>
> The figure shows how the model behaves with each setting, not how closely it matches the real river.
>
> How to interpret these results is still an open question.
>
> </details>

### Learning Check

- [ ] On Figure 3, I can describe how Ubon Ratchathani (Mun) compares with Stung Treng, and how Default and No Bifurcation differ at My Thuan and Can Tho.

## 15. Compare annual maximum discharge (Figure 4)

**Where across the basin does each configuration change alter the largest flows?**

Make Figure 4:

```bash
python v04-annual_max_discharge.py
```

#### Expected output

```text
[EXPECTED OUTPUT — to be captured from a real run: key lines printed by v04-annual_max_discharge.py]
```

Figure 4 maps each experiment's largest discharge in 2001 across the basin, and the differences between neighboring experiments; the list below the figure explains its rows and columns.

<img src="updated_figure/f04-annual_max_discharge.png" width="100%" alt="Figure 4: 2001 annual maximum discharge and differences">

*Figure 4. 2001 maximum absolute daily-mean discharge (m³/s) for the four experiments on the grid (row 1) and on the river network (row 2), and differences between neighboring experiments (row 3). Preview figure from the updated figure scripts.*

- **Columns:** Default (`mek_default`), No Bifurcation (`mek_nobif`), Kinematic Wave (`mek_kine`), No Floodplain (`mek_nofld`).
- **Row 1:** for each cell, the largest daily discharge in 2001, ignoring direction, on a logarithmic color scale; gray marks exactly zero.
- **Row 2:** the same values on the river network. Only Default shows bifurcation lines, because only Default has bifurcation on; their absence elsewhere is a configuration difference, not missing data.
- **Row 3:** each map sits between the two experiments it compares and shows left minus right, on main channels only:
  - Default − No Bifurcation: impact of the bifurcation scheme.
  - No Bifurcation − Kinematic Wave: labeled "impact of local inertial equation", but these two also differ in `LADPSTP`, so it is not a pure routing-equation comparison.
  - Kinematic Wave − No Floodplain: impact of floodplain storage.

Each cell's maximum is found separately, so maxima need not occur on the same day, and the colors do not show flow direction.

**Check the result**

Open your own `figure/f04-annual_max_discharge.png`. In the right-hand map of row 3 (Kinematic Wave − No Floodplain), are most links blue or red, and what does that sign mean?

<details>
<summary>Check your answer</summary>

Mostly blue, so Kinematic Wave − No Floodplain is negative: No Floodplain's largest flows are bigger. That fits Section 7: without floodplain storage, high water stays in the channel.

</details>

<br>

**Check the numbers**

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

## 16. Summary and open questions

The table sums up what each comparison between neighboring experiments changed, and what that comparison can isolate:

| Comparison | Settings that differ | What it isolates |
| --- | --- | --- |
| Default vs No Bifurcation | `LPTHOUT` | Bifurcation flow |
| No Bifurcation vs Kinematic Wave | `LKINE`, `LADPSTP` | Routing equation and timestep together, not one alone |
| Kinematic Wave vs No Floodplain | `LFPLAIN` | Floodplain storage, within Kinematic Wave |

Default vs Kinematic Wave and Default vs No Floodplain change several settings at once and do not isolate a single mechanism.

In Part A you created three experiments by copying a working script, changing `PROJ` and the switches, and checking settings further down the file (`CVARSOUT`) that depend on them. Each kept its results in its own folder, which let you compare all four here.

Still unresolved, and not answered by this tutorial:

- whether `DT=600` is stable and accurate for every configuration;
- why 143 outlets fall in pixels assigned to a different catchment;
- whether one cold-start year is enough spin-up;
- whether the six 0.25-degree cells represent the intended real sites;
- how to interpret the Prek Kdam reverse flow and the delta differences against reality.

These are simulated model-sensitivity results; no observed discharge was used. To rerun or change an experiment, return to [Part A](tutorial02_manual.md).

## Appendix: what each map file controls in Figure 1

For each panel of Figure 1, the table lists the map files it uses and what they control in the picture:

| Panel | Map files | What they control in the figure |
| --- | --- | --- |
| 1a | `uparea.nc` | Cell colors (drainage area) |
| 1b | `uparea.nc`, `nextxy_noedge.nc` | Cell colors and the downstream links between cell centers |
| 1c | `nextxy_noedge.nc`, `lonlat.nc`, `bsncol.nc`, `bifprm.nc`, 1-minute `catmxy` | Outlet positions, main-channel and bifurcation arrows, basin colors, headwater guides |
| 1d | 1-minute `catmxy`, `uparea.nc`, `lonlat.nc`, `nextxy_noedge.nc`, `bifprm.nc` | Pixel assignment to catchments, outlets, links, and bifurcation paths |
