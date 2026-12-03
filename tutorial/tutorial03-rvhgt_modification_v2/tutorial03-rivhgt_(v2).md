# Tutorial03: Modify the River-Depth Map

This tutorial follows a small, controlled CaMa-Flood sensitivity experiment.
The **Control** run uses the sample Mekong map. In the **Deep Channel** run,
every river cell's channel depth `rivhgt` is 3.0 m larger; all other inputs and
settings are the same. You will create the modified map yourself, create the
Deep Channel experiment by copying the Control script, run both for the year
2000, and compare their outputs and a one-minute flood-depth map.

Before looking at any results, consider: *If the mapped river channel becomes
deeper, must river depth, water-surface elevation, discharge, and inundation
all increase together?* Write down what you expect. Your expectation is not a
pass/fail test; the figures let you examine the question. This is a model
sensitivity example, **not** observational validation or a forecast of a real
channel-engineering project.

Expected outputs in this manual were captured on 2026-11-26 from a clean start
of this tutorial (Linux under WSL2, GNU Fortran 15.2.0, Python 3.14). Paths,
user names, sizes, timestamps, and run times differ on your computer; `...`
marks omitted lines.

**Contents:** [1. What might a deeper channel change?](#1-what-might-a-deeper-river-channel-change) ·
[2. Prepare the repository and environment](#2-prepare-the-repository-and-environment) ·
[3. Create the Deep Channel map](#3-create-the-deep-channel-map) ·
[4. Run the two simulations](#4-run-the-two-simulations) ·
[5. Read the four model outputs](#5-read-the-four-model-outputs) ·
[6. Compare river response through time](#6-compare-river-response-through-time) ·
[7. Interpret flooded fraction and area](#7-interpret-flooded-fraction-and-area) ·
[8. Spatial differences and one-minute downscaling](#8-spatial-differences-and-one-minute-downscaling) ·
[9. Discussion](#9-discussion-what-can-this-experiment-establish) ·
[Reproduce the complete workflow](#reproduce-the-complete-workflow)

## 1. What might a deeper river channel change?

**Question:** If the mapped river depth increases by 3 m, how might discharge,
channel water depth, water-surface elevation, and inundation respond?

CaMa-Flood represents each river cell with a channel of a given width, length,
and depth. The depth, `rivhgt`, decides how much water the channel holds before
it overflows onto the floodplain. Making it deeper changes one parameter while
the river network, runoff, and model settings stay the same. Comparing two runs
that differ only in that parameter is a *sensitivity experiment*: it shows how
the model responds to the parameter, not whether either run matches reality.

| Case | River-depth input (`CRIVHGT`) | Output folder |
| --- | --- | --- |
| Control | Shared sample map, `map/mekong_15min/netcdf/rivhgt.nc` | `out/control/` |
| Deep Channel | Tutorial-local `map_modify/rivhgt_deep.nc` (+3.0 m on river cells) | `out/deep_channel/` |

Both are one-year cold starts for calendar year 2000 with daily NetCDF output.
By the end of the tutorial you should be able to:

- explain how the map tools calculate `rivhgt`, and make and check a deeper
  copy of it without changing the shared map;
- select the modified map in a GOSH script and configure two runs that differ
  only in that map;
- distinguish channel water depth, water-surface elevation, flooded fraction,
  and flooded area, and interpret how each responds;
- describe what one-minute downscaling adds and what it does not establish;
- state the limits of a one-year, cold-start sensitivity experiment.

You do two things yourself: change one setting in `s01-prepare_map.py` to
create the Deep Channel map (Section 3), and copy the Control script to create
the Deep Channel experiment (Section 4). The analysis, downscaling, and figure
scripts are supplied. The scientific design is in
[`tutorial_design.md`](tutorial_design.md).

## 2. Prepare the repository and environment

**Question:** Are the software environment and the input data ready for two
reproducible runs?

### Start at the repository root

Tutorial03 uses the same checkout as
[Tutorial01](../tutorial01-get_started/manual_tutorial01-get_started.md). Open a
terminal and change to the root of your CaMa-Flood checkout:

```bash
cd /path/to/cmf_v5_beta
pwd
```

The printed path should end in your repository directory. Save it in a shell
variable:

```bash
cmf_root="$(pwd)"
```

`cmf_root` exists only in this terminal session; set it again in a new
terminal.

### Inspect the tutorial directory

```bash
cd "${cmf_root}"
cd tutorial/tutorial03-rvhgt_modification_v2
pwd
ls -lhF
```

Excerpt of the output:

```text
/home/clara/v5-tutorial-clara/tutorial/tutorial03-rvhgt_modification_v2
total 136K
-rw-r--r-- 1 clara clara  12K Nov 16 10:25 a01-analyze_outputs.py
-rwxr-xr-x 1 clara clara 5.2K Nov 16 10:25 a02-prepare_downscale_input.py*
drwxr-xr-x 2 clara clara 4.0K Nov 26 15:44 analysis/
drwxr-xr-x 2 clara clara 4.0K Nov 26 15:45 figure/
-rw-r--r-- 1 clara clara  33K Nov 26 15:39 tutorial03-rivhgt_(v2).md
drwxr-xr-x 2 clara clara 4.0K Nov 26 15:43 map_modify/
-rwxr-xr-x 1 clara clara 4.1K Nov 24 11:23 run-experiment.sh*
-rwxr-xr-x 1 clara clara 5.9K Nov 26 15:46 s01-prepare_map.py*
-rwxr-xr-x 1 clara clara  155 Nov 16 10:25 s02-run_control.sh*
-rwxr-xr-x 1 clara clara 3.5K Nov 16 10:25 s04-downscale_event.sh*
drwxr-xr-x 2 clara clara 4.0K Nov 26 15:17 sample_figure/
-rw-r--r-- 1 clara clara  20K Nov 26 15:40 tutorial_design.md
-rw-r--r-- 1 clara clara  12K Nov 16 10:25 v01-plot_results.py
...
```

The `*` marks an executable and `/` a directory. The scripts are numbered in
the order you use them: `s` scripts prepare and run, `a` scripts analyse, and
the `v` script draws figures. The folders have separate roles:

| Folder | Contents |
| --- | --- |
| `map_modify/` | The modified river-depth map you create (empty at the start) |
| `out/` | Model runs and downscaling products (created by the runs) |
| `analysis/` | Derived tables and NetCDF files |
| `figure/` | Your figures (empty at the start) |
| `sample_figure/` | Reference figures to compare yours with |

A GitHub checkout also contains a developer-only `design/` folder, which a
learner package excludes.

### Shared inputs

The runs read these repository files. They are inputs, not products of this
tutorial, and are not edited:

- map files in `map/mekong_15min/netcdf/`, including `rivhgt.nc`;
- runoff `inp/repo-mek_1deg/runoff2000.nc`;
- input matrix `map/mekong_15min/inpmat_repo-mek_1deg.bin` and its description
  `map/mekong_15min/diminfo_repo-mek_1deg.txt`.

### Model executable and Python

The runs use Tutorial01's NetCDF-enabled `src_main/MAIN_cmf`. Check that it
exists:

```bash
cd "${cmf_root}"
ls -lF src_main/MAIN_cmf
```

```text
-rwxr-xr-x 1 clara clara 648360 Nov 24 11:59 src_main/MAIN_cmf*
```

If it is missing, build it as in
[Tutorial01 Section 3](../tutorial01-get_started/manual_tutorial01-get_started.md#3-build-the-model).
The build must have NetCDF enabled (`DCDF = -DUseCDF_CMF` in
`config/Mkinclude`). Each run script copies the executable into its own run
folder.

The analysis and plotting use NumPy, netCDF4, xarray, pandas, Matplotlib, and
the repository's `cmf_colormap` package, installed in the repository `.venv`:

```bash
cd "${cmf_root}"
bash s02-python_setup.sh
source .venv/bin/activate
```

The setup script asks before it creates or updates the environment. See the
[Python environment guide](../../docs/python_environment.md) for details.
Activate `.venv` again in each new terminal. The shell scripts also call
`.venv/bin/python` by its full path, so `.venv` must exist. The downscaling
step in Section 8 needs `gfortran`.

### Learning Check

- [ ] I can prepare a new terminal for Tutorial03 (set `cmf_root`, activate `.venv`) and confirm that the model executable exists.

## 3. Create the Deep Channel map

**Question:** How can one map parameter be changed without changing the shared
map or its missing-cell pattern?

### Where the default river depth comes from

`rivhgt` is the river-channel depth in metres: the height of the channel's bank
top above its bed. The model places the channel bed at `elevtn − rivhgt`, where
`elevtn` is the bank-top elevation. A deeper channel therefore has a lower bed
and holds more water before it overflows.

The map-preparation tools estimate channel depth from each river's long-term
mean discharge `Q`. In `map/tools/script_params/s01-channel_params.sh`, the
first step calculates `Q` from annual-mean runoff; the second calculates width
and depth with these settings:

```sh
# Channel cross-sections use H=max(HMIN,HC*Q**HP+HO) and W=max(WMIN,WC*Q**WP+WO), in m.
HC=0.1    # Depth coefficient [m/(m3/s)^HP].
HP=0.50   # Depth power-law exponent (dimensionless).
HO=0.00   # Depth offset [m].
HMIN=1.0  # Minimum channel depth [m].
```

The calculation is one line of `map/tools/code/param_channel_calc_rivwth.F90`:

```fortran
rivhgt(ix,iy)=max( HMIN,  HC  * rivout(ix,iy)**HP +HO )
```

Depth grows with the square root of mean discharge, so larger rivers have
deeper channels, and no channel is shallower than `HMIN` (1 m).

Inspect the sample map with Python (`.venv` activated):

```bash
cd "${cmf_root}"
python - <<'PY'
import netCDF4, numpy as np
with netCDF4.Dataset("map/mekong_15min/netcdf/rivhgt.nc") as ds:
    v = ds.variables["rivhgt"]
    a = v[:]
    print("dimensions:", v.dimensions, "shape:", v.shape, "units:", v.units)
    print("river cells:", int(a.count()), " missing cells:", int(np.ma.count_masked(a)))
    print(f"depth min/median/max: {a.min():.2f} / {np.ma.median(a):.2f} / {a.max():.2f} m")
    print("cells at the 1.0 m minimum:", int((a == 1.0).sum()))
PY
```

```text
dimensions: ('lat', 'lon') shape: (120, 80) units: m
river cells: 6566  missing cells: 3034
depth min/median/max: 1.00 / 1.00 / 10.85 m
cells at the 1.0 m minimum: 5031
```

The map has 6,566 river cells on a 120 × 80 grid; the other 3,034 cells are
missing (outside the river network). Most river cells (5,031) are at the 1.0 m
minimum, because their mean discharge is below 100 m³/s
(`0.1 × √100 = 1`). The deepest channel, 10.85 m, is in the Mekong delta near
the river mouth (106.4°E, 9.6°N), where mean discharge is largest. For all
river cells, the sample map equals `max(1.0, 0.1 × √Q)` computed from the
sample's `outclm.nc`, so it was made with these default settings.

### Two ways to make a deeper channel

You could change the formula, for example set `HO=3.0` and rerun the map
tools, or add 3.0 m to the finished map. They do not give the same depths where
the minimum applies:

| River cell | Control depth | Add 3 m to the map | Set `HO=3.0` in the formula |
| --- | --- | --- | --- |
| Small river, `Q = 25 m³/s` (`0.1 × √25 = 0.5 m`) | `max(1.0, 0.5) = 1.0 m` | 4.0 m | `max(1.0, 0.5 + 3) = 3.5 m` |
| Large river, `Q = 10,000 m³/s` (`0.1 × √10000 = 10 m`) | 10.0 m | 13.0 m | 13.0 m |

This tutorial adds 3.0 m to the existing map. That changes exactly one
parameter by a known amount, needs no map-tool rebuild, and does not touch the
shared map: `s01-channel_params.sh` writes its products into the map folder,
replacing the existing ones.

### Why the shared map stays unchanged

Control reads the shared `rivhgt.nc` as its baseline, and other tutorials use
the same map. The modified map is therefore written inside this tutorial, in
`map_modify/`, and the Deep Channel run points to it directly. Nothing is
copied or linked into `map/mekong_15min/`.

### What `s01-prepare_map.py` does

The preparation script is a starting file that you complete. Its settings:

```python
SOURCE = SCRIPT_DIR.parents[1] / "map/mekong_15min/netcdf/rivhgt.nc"
OUTPUT = SCRIPT_DIR / "map_modify/rivhgt_deep.nc"
# Learner activity: change this to 3.0 before creating the Deep Channel map.
RIVHGT_INCREMENT_M = 0.0
```

It finds the river cells from the source file's missing-value marker (−9999)
and adds the increment only there:

```python
valid = np.isfinite(values) & (values != np.float32(fill))
...
modified[valid] = (
    modified[valid] + np.float32(RIVHGT_INCREMENT_M)
).astype(np.float32)
```

Unlike the map-tool formula, the script does not recalculate depth from
discharge: it reads the finished depths and shifts them. The grid,
coordinates, variable name and units, missing cells, and the source file stay
unchanged. Before writing the output, the script checks that the missing-cell
pattern is unchanged, that every river cell changed by exactly the increment,
that the coordinates are unchanged, and that the source file's SHA-256
checksum (a fingerprint of its contents) is the same before and after.

### Make the edit and run the script

Open the script in a text editor:

```bash
cd "${cmf_root}"
cd tutorial/tutorial03-rvhgt_modification_v2
nano s01-prepare_map.py
```

Change `RIVHGT_INCREMENT_M = 0.0` to `RIVHGT_INCREMENT_M = 3.0` and save
(Ctrl+O, Enter, then Ctrl+X in `nano`). The value 3.0 m is the approved
experiment setting, not a value to estimate. Run the script:

```bash
python s01-prepare_map.py
```

```text
[SUCCESS] Wrote /home/clara/v5-tutorial-clara/tutorial/tutorial03-rvhgt_modification_v2/map_modify/rivhgt_deep.nc
[SUCCESS] Shape=(120, 80); valid=6566; missing=3034
[CHECK] Source SHA-256: be3f737dff56f3f18d07f880a44c7561827ff7bd4ffad9463fb6e7dea424bb5e
[CHECK] Output SHA-256: 629d61b7c6a4a30782a24d0bde4742a9fe141327fddb2f47209e21a50198d408
[CHECK] +3.0 m on valid cells; missing mask, grid, and dtype preserved.
```

The new map has the same 6,566 river cells and 3,034 missing cells as the
source, and every river cell is 3.0 m deeper. The source checksum shows the
shared map was not changed; yours should be the same value. These checks show
the file is what was intended; they do not show that a deeper channel is
scientifically preferable.

If the value was not changed or not saved, the script stops without writing a
file:

```text
ValueError: Edit RIVHGT_INCREMENT_M to 3.0 before creating the approved +3 m map.
```

If the map already exists, the script refuses to replace it:

```text
FileExistsError: Output already exists (use --force to replace): /home/clara/v5-tutorial-clara/tutorial/tutorial03-rvhgt_modification_v2/map_modify/rivhgt_deep.nc
```

Add `--force` (`python s01-prepare_map.py --force`) only to regenerate it
deliberately.

Figure 1 compares the two maps.

![Control and Deep Channel river-depth maps and their difference](sample_figure/f01-rivhgt_map_change.png)

**Figure 1.** River-channel depth `rivhgt` (m) for Control (left) and Deep
Channel (centre), on the same colour scale, and Deep Channel minus Control
(right). The difference is +3 m on every river cell; the unchanged missing-cell
mask is outside the river network, not a physical zero-depth result.

### Learning Check

- [ ] I can explain how the map tools calculate the default `rivhgt`, and which part of that calculation I would change to make channels deeper.
- [ ] I can explain why adding 3 m to the existing map gives different depths from setting `HO=3.0`, using the `HMIN` minimum.
- [ ] I can explain why the increment is added only where the source map is valid, and how the script's checks confirm it.

## 4. Run the two simulations

**Question:** Which conditions must be matched to interpret a paired run as a
sensitivity comparison?

### How the script selects the river-depth map

`run-experiment.sh` is the Control experiment. Its experiment settings are near
the top:

```sh
# Control settings. Copy this file to create another independent experiment.
PROJ="control"
RIVHGT="$MAP_NC/rivhgt.nc"
RUNDIR="$SCRIPT_DIR/out/$PROJ"
```

`PROJ` names the experiment and its output folder `out/$PROJ`. `RIVHGT` holds
the river-depth file. The script then writes the model's namelist; in its
`&NMAP` block, the river-depth line is:

```text
CRIVHGT = "$RIVHGT"
```

The model reads exactly the path in `CRIVHGT`; it does not add the map folder
in front. The model also runs inside the run folder, not the tutorial folder,
so the path must be complete. `$SCRIPT_DIR` is the folder that contains the
script, worked out when the script starts, so
`$SCRIPT_DIR/map_modify/rivhgt_deep.nc` always points to your new map.

Everything else in the namelist is shared by both runs: Local Inertial routing
with floodplain storage and bifurcation flow (`LKINE=.FALSE.`,
`LFPLAIN=.TRUE.`, `LPTHOUT=.TRUE.`), an adaptive 600-second time step
(`LADPSTP=.TRUE.`, `DT=600`), a cold start (`LRESTART=.FALSE.`), the period
2000-01-01 to 2001-01-01, the runoff file `runoff2000.nc` with its input
matrix, and the four daily NetCDF outputs (`CVARSOUT="outflw,rivdph,sfcelv,fldfrc"`).
The full settings are in [the tutorial design](tutorial_design.md#3-simulation-configuration-and-outputs).

### Create the Deep Channel experiment

Copy the Control script and edit the copy:

```bash
cd "${cmf_root}"
cd tutorial/tutorial03-rvhgt_modification_v2
cp run-experiment.sh run-deep-channel.sh
nano run-deep-channel.sh
```

Change exactly two lines and keep everything else:

| Line | Control (`run-experiment.sh`) | Deep Channel (`run-deep-channel.sh`) |
| --- | --- | --- |
| Experiment name | `PROJ="control"` | `PROJ="deep_channel"` |
| River-depth map | `RIVHGT="$MAP_NC/rivhgt.nc"` | `RIVHGT="$SCRIPT_DIR/map_modify/rivhgt_deep.nc"` |

Save the file, then compare it with the original. `diff` prints only the lines
that differ:

```bash
diff run-experiment.sh run-deep-channel.sh
```

```text
19,20c19,20
< PROJ="control"
< RIVHGT="$MAP_NC/rivhgt.nc"
---
> PROJ="deep_channel"
> RIVHGT="$SCRIPT_DIR/map_modify/rivhgt_deep.nc"
```

`19,20c19,20` means lines 19–20 were changed; `<` lines come from the original
and `>` lines from the copy. Any other line in your output is an accidental
edit.

### Run both experiments

`s02-run_control.sh` runs the provided Control script. Run Control, then your
Deep Channel copy, from the tutorial folder:

```bash
sh s02-run_control.sh
sh run-deep-channel.sh
```

```text
[STEP] Running control with CRIVHGT=/home/clara/v5-tutorial-clara/map/mekong_15min/netcdf/rivhgt.nc
[SUCCESS] control completed in 18s; outputs are under /home/clara/v5-tutorial-clara/tutorial/tutorial03-rvhgt_modification_v2/out/control
[STEP] Running deep_channel with CRIVHGT=/home/clara/v5-tutorial-clara/tutorial/tutorial03-rvhgt_modification_v2/map_modify/rivhgt_deep.nc
[SUCCESS] deep_channel completed in 19s; outputs are under /home/clara/v5-tutorial-clara/tutorial/tutorial03-rvhgt_modification_v2/out/deep_channel
```

The `[STEP]` line shows which river-depth file each run reads. `[SUCCESS]`
appears only after the script has checked that all four NetCDF outputs exist
and are not empty. Each run took under 20 seconds here.

The scripts refuse to overwrite a case that has already run:

```text
[ERROR] Outputs already exist in /home/clara/v5-tutorial-clara/tutorial/tutorial03-rvhgt_modification_v2/out/control (use --force to replace this experiment's known outputs).
```

To rerun one case deliberately, add `--force` to its script, for example
`sh run-deep-channel.sh --force`; only that case's known outputs are replaced.
If a script stops with `[ERROR] Required input is missing: <path>`, check the
named file: for `map_modify/rivhgt_deep.nc`, complete Section 3 first; for
`src_main/MAIN_cmf`, build the model as in Tutorial01. If the model fails, the
script prints `[ERROR] <PROJ> failed` and the end of `console_2000.log`; read
that file and `log_CaMa.txt` in the same run folder, and check that your copy
differs from `run-experiment.sh` only in `PROJ` and `RIVHGT`.

### Check that the runs differ only in the map

Each run saves the namelist it used. Compare them:

```bash
diff out/control/input_cmf_2000.nam out/deep_channel/input_cmf_2000.nam
```

```text
42c42
< CRIVHGT = "/home/clara/v5-tutorial-clara/map/mekong_15min/netcdf/rivhgt.nc"
---
> CRIVHGT = "/home/clara/v5-tutorial-clara/tutorial/tutorial03-rvhgt_modification_v2/map_modify/rivhgt_deep.nc"
48c48
< CRESTDIR = "/home/clara/v5-tutorial-clara/tutorial/tutorial03-rvhgt_modification_v2/out/control/"
---
> CRESTDIR = "/home/clara/v5-tutorial-clara/tutorial/tutorial03-rvhgt_modification_v2/out/deep_channel/"
68c68
< COUTDIR = "/home/clara/v5-tutorial-clara/tutorial/tutorial03-rvhgt_modification_v2/out/control/"
---
> COUTDIR = "/home/clara/v5-tutorial-clara/tutorial/tutorial03-rvhgt_modification_v2/out/deep_channel/"
```

Only three lines differ: `CRIVHGT`, the river-depth map, and the two folders
where each run writes its Restart (`CRESTDIR`) and output (`COUTDIR`). The
runoff, input matrix, dates, physics, and outputs are identical, so the
river-depth map is the only scientific difference.

### Output files and time stamps

List one case folder:

```bash
pwd
ls -lhF out/control
```

```text
/home/clara/v5-tutorial-clara/tutorial/tutorial03-rvhgt_modification_v2
total 110M
-rwxr-xr-x 1 clara clara 634K Nov 26 15:43 MAIN_cmf*
-rw-r--r-- 1 clara clara    0 Nov 26 15:43 console_2000.log
-rw-r--r-- 1 clara clara 2.0K Nov 26 15:43 input_cmf.nam
-rw-r--r-- 1 clara clara 2.0K Nov 26 15:43 input_cmf_2000.nam
-rw-r--r-- 1 clara clara  46M Nov 26 15:43 log_CaMa.txt
-rw-r--r-- 1 clara clara  46M Nov 26 15:43 log_CaMa_2000.txt
-rw-r--r-- 1 clara clara   94 Nov 26 15:43 mapdata.txt
-rw-r--r-- 1 clara clara 3.0M Nov 26 15:43 o_fldfrc2000.nc
-rw-r--r-- 1 clara clara 5.2M Nov 26 15:43 o_outflw2000.nc
-rw-r--r-- 1 clara clara 5.0M Nov 26 15:43 o_rivdph2000.nc
-rw-r--r-- 1 clara clara 4.9M Nov 26 15:43 o_sfcelv2000.nc
-rw-r--r-- 1 clara clara 134K Nov 26 15:43 restart2001010100.nc
-rw-r--r-- 1 clara clara   35 Nov 26 15:43 run_time_2000.log
```

The four `o_*2000.nc` files are the daily outputs. The folder also holds the
script's copy of the executable, the namelist, the model log (large, because it
records every day), the run time, and the Restart file written at the end of
2000. An empty `console_2000.log` means the model printed nothing unexpected.

Each output has 366 daily records, because 2000 is a leap year. The time stamps
mark the **end** of each day: the first is 2000-01-02 00:00 and represents
1 January; the last is 2001-01-01 00:00 and represents 31 December. Both runs
start cold from the same initial state with no earlier spin-up, so the early
part of the year can still be affected by the start.

### Learning Check

- [ ] I can explain how `run-experiment.sh` tells the model which river-depth map to read, using the `RIVHGT` and `CRIVHGT` lines.
- [ ] I can explain why every setting except the river-depth map must match between Control and Deep Channel, and show from the two namelists that it does.

## 5. Read the four model outputs

**Question:** What does each output variable measure, and is it an interval
mean or a snapshot?

| Variable | Meaning | Time meaning | Units |
| --- | --- | --- | --- |
| `outflw` | River and floodplain discharge | Mean over the day | m³/s |
| `rivdph` | Channel water depth, measured from the channel bed | Snapshot | m |
| `sfcelv` | Water-surface elevation, above sea level | Snapshot | m |
| `fldfrc` | Flooded fraction of a unit catchment | Snapshot | fraction (0–1) |

Inspect the dimensions, units, and first and last times of all eight files:

```bash
cd "${cmf_root}"
cd tutorial/tutorial03-rvhgt_modification_v2
python - <<'PY'
import xarray as xr
for case in ("control", "deep_channel"):
    for name in ("outflw", "rivdph", "sfcelv", "fldfrc"):
        with xr.open_dataset(f"out/{case}/o_{name}2000.nc") as ds:
            var = ds[name]
            print(case, name, var.dims, var.shape, "units=", var.attrs.get("units"),
                  str(ds.time.values[0])[:10], str(ds.time.values[-1])[:10])
PY
```

```text
control outflw ('time', 'lat', 'lon') (366, 120, 80) units= m3/s 2000-01-02 2001-01-01
control rivdph ('time', 'lat', 'lon') (366, 120, 80) units= m 2000-01-02 2001-01-01
control sfcelv ('time', 'lat', 'lon') (366, 120, 80) units= m 2000-01-02 2001-01-01
control fldfrc ('time', 'lat', 'lon') (366, 120, 80) units= 1 2000-01-02 2001-01-01
deep_channel outflw ('time', 'lat', 'lon') (366, 120, 80) units= m3/s 2000-01-02 2001-01-01
deep_channel rivdph ('time', 'lat', 'lon') (366, 120, 80) units= m 2000-01-02 2001-01-01
deep_channel sfcelv ('time', 'lat', 'lon') (366, 120, 80) units= m 2000-01-02 2001-01-01
deep_channel fldfrc ('time', 'lat', 'lon') (366, 120, 80) units= 1 2000-01-02 2001-01-01
```

All eight files have 366 daily records on the same 120 × 80 grid, and the same
first and last time stamps, so the two cases can be compared cell by cell and
day by day. `fldfrc` has units `1`, meaning a fraction without units.

Figure 2 shows Control's four fields on the selected event day (Section 6).

![Control output fields at the selected event](sample_figure/f02-model_fields.png)

**Figure 2.** Control discharge (`outflw`, daily mean, m³/s), channel water
depth (`rivdph`, m), water-surface elevation (`sfcelv`, m), and flooded fraction
(`fldfrc`) for the represented day 2000-09-21 (stored time 2000-09-22). The last
three are end-of-day snapshots. Colour scales are chosen per variable and
should not be compared across panels as if they shared one unit.

Channel water depth and water-surface elevation look very different because
they are measured from different references: depth from the channel bed,
elevation from sea level. Water-surface elevation mostly shows the terrain,
high in the mountains and low near the sea.

### Learning Check

- [ ] I can explain why the daily discharge and the daily water-level values in Figure 2 are not the same kind of daily value.
- [ ] I can explain the difference between channel water depth (`rivdph`) and water-surface elevation (`sfcelv`).

## 6. Compare river response through time

**Question:** Does a deeper channel necessarily produce a higher water-surface
elevation?

The water-surface elevation is the bed elevation plus the water depth:

```text
sfcelv = elevtn - rivhgt + rivdph
```

At the same cell, `elevtn` is the same in both runs and `rivhgt` is 3 m larger
in Deep Channel. The difference between the runs is therefore:

```text
Δsfcelv = Δrivdph - 3 m
```

The water surface is higher in Deep Channel only if its water is more than 3 m
deeper. This experiment does not isolate a particular hydrodynamic mechanism;
the relation explains the bookkeeping, not the cause.

### Run the analysis

```bash
cd "${cmf_root}"
cd tutorial/tutorial03-rvhgt_modification_v2
python a01-analyze_outputs.py --validate-only
```

```text
[SUCCESS] Outputs aligned: 366 daily records (2000 leap year), 80x120 grid.
[CHECK] First/last interval-end time: 2000-01-02 00:00:00 / 2001-01-01 00:00:00
[CHECK] Provisional Phnom Penh cell: ix=60, iy=94; event=2000-09-21
[SITE:PROVISIONAL] Vientiane: (102.625E, 17.875N), distance~6.1 km
[SITE:PROVISIONAL] Phnom Penh: (104.875E, 11.625N), distance~9.4 km
[SITE:PROVISIONAL] Can Tho: (105.875E, 10.125N), distance~11.3 km
```

This first command only checks: both runs have aligned grids, masks, and time
stamps, and it reports the selected cells and event. The script selects the
nearest valid model cell to three reference points, Vientiane, Phnom Penh, and
Can Tho, and marks them *provisional*: chosen by a simple rule that has not
been reviewed. The cells are 6–11 km from the reference points.

Now write the comparison products:

```bash
python a01-analyze_outputs.py
```

```text
[SUCCESS] Wrote analysis summaries, provisional sites/event, regional area series, and event difference map.
[EVENT:PROVISIONAL] {'selection_status': 'provisional; researcher review required', 'rule': 'earliest interval-end timestamp attaining the maximum Control daily-snapshot sfcelv', 'site': 'Phnom Penh', 'target_lon': 104.932, 'target_lat': 11.562, 'ix_fortran_1based': 60, 'iy_fortran_1based': 94, 'cell_lon': 104.875, 'cell_lat': 11.625, 'distance_km_approx': 9.36111428688495, 'time_coordinate_interval_end': '2000-09-22T00:00:00', 'represented_day': '2000-09-21', 'control_peak_sfcelv_m': 12.497422218322754}
[REGION:PROVISIONAL] Cell-center box: 104.0-108.0E, 8.0-13.0N; boundary-crossing catchments assigned by center.
```

The products are in `analysis/`: `provisional_sites.csv`,
`provisional_timeseries.csv`, `event_selection.csv`,
`provisional_flooded_area.csv`, `output_summary.csv`, and
`difference_at_event.nc`. The **event** used in Sections 6–8 is the day of
Control's highest water-surface elevation at the Phnom Penh cell: stored as
2000-09-22, it represents 21 September 2000, when the level reached 12.50 m.
The same date is used for both runs. It is a reproducible rule, not a claim
that this is the most important flood.

![Control and Deep Channel time series](sample_figure/f03-river_timeseries.png)

**Figure 3.** Daily-mean discharge (m³/s) and end-of-day channel water depth
and water-surface elevation (m) at the three provisional cells, Control and
Deep Channel, through 2000. The cells are provisional nearest valid model
cells, not an observational validation dataset. In some places a deeper
channel coincides with higher discharge or channel depth while the
water-surface elevation is lower; the figure is a case-specific response, not
a universal rule.

The three sites on the event day, from `analysis/provisional_timeseries.csv`:

| Site | Discharge (m³/s): Control → Deep | Channel water depth (m): Control → Deep | Water-surface elevation (m): Control → Deep |
| --- | --- | --- | --- |
| Vientiane | 11,410 → 9,079 | 9.85 → 8.65 | 161.71 → 157.51 |
| Phnom Penh | 54,900 → 57,347 | 19.95 → 22.33 | 12.50 → 11.88 |
| Can Tho | 20,106 → 26,653 | 13.12 → 15.72 | 2.98 → 2.58 |

At Phnom Penh the water is 2.38 m deeper in Deep Channel, but the bed is 3 m
lower, so the water surface is 0.62 m lower (`2.38 − 3 = −0.62`), while
discharge is higher. At Vientiane, discharge and water depth are both lower,
and the surface is 4.20 m lower (`−1.20 − 3`). The same parameter change can
therefore move discharge in opposite directions at different places on the
same day.

### Learning Check

- [ ] I can use `sfcelv = elevtn − rivhgt + rivdph` to explain how `rivdph` can increase while `sfcelv` decreases.
- [ ] I can explain why the selected cells are provisional and what that means for interpreting Figure 3.

## 7. Interpret flooded fraction and area

**Question:** Is a flooded fraction the same as flooded area?

`fldfrc` is the fraction of a unit catchment that is flooded. Catchments have
different sizes, so the same fraction can mean very different areas. The
flooded area of one catchment is:

```text
cell_flooded_area = fldfrc × ctmare
```

Here `ctmare` is the catchment area in m²; dividing by 1,000,000 gives km².
Adding up the catchments in a region gives the regional flooded area.

`a01-analyze_outputs.py` uses a provisional rectangle from 104°E to 108°E and
8°N to 13°N. A catchment is included if its cell centre is inside; the east and
north edges are excluded. This selects 210 cells. The rectangle is not an
official boundary of the Mekong Delta, and a different region or edge rule
would give a different total.

The two regional series are in `analysis/provisional_flooded_area.csv`. On the
event day, the flooded area in this region was 38,149 km² for Control and
34,383 km² for Deep Channel, 3,766 km² less. This is a sensitivity result for
this setup and region, not a general prediction that deeper channels reduce
flooding.

![Flooded fraction, cell contributions, and regional area](sample_figure/f04-flood_fraction_and_cell_area.png)

**Figure 4.** Top: flooded fraction `fldfrc` on the event day for each case.
Middle: each catchment's flooded area `fldfrc × ctmare` (km²). Bottom: total
flooded area in the provisional 104–108°E, 8–13°N region through 2000,
selected by cell centre. The rectangle is an analysis choice, not an
authoritative delta outline.

### Learning Check

- [ ] I can explain why two cells with the same `fldfrc` can contribute different flooded areas.
- [ ] I can explain why the region and its boundary rule must accompany a regional flooded-area number.

## 8. Spatial differences and one-minute downscaling

### Spatial sensitivity

**Question:** Does the effect of the map change have the same sign everywhere?

`analysis/difference_at_event.nc` holds Deep Channel minus Control for the four
outputs on the event day. In Figure 5, red means Deep Channel is larger and blue
means it is smaller. The colour range is symmetric and capped at the 98th
percentile of the absolute differences, as the colour-bar label states. The cap
makes the main pattern visible, but the largest differences lie beyond the
shown range.

![Spatial difference fields](sample_figure/f05-event_sensitivity.png)

**Figure 5.** Deep Channel minus Control on the event day for daily-mean
discharge (m³/s), channel water depth, water-surface elevation (m), and flooded
fraction. The common event is selected from Control at a provisional cell.
Colour limits are capped at each field's 98th-percentile absolute difference;
the colour-bar labels give the cap.

The differences are mixed in sign and vary across the basin, as the three sites
in Section 6 already showed. Avoid generalizing from one sign or one location.

### One-minute downscaling

**Question:** What extra spatial detail does one-minute postprocessing
provide?

The model's cells are 0.25° (about 25–28 km) wide. Downscaling spreads the
model's floodplain water over a one-minute (about 2 km) terrain map, so water
lies in low ground. The workflow has three parts:

1. `a02-prepare_downscale_input.py` reads the event's `rivdph` record from
   NetCDF and the matching `rivhgt` map, checks their grid, units, and time,
   and calculates the floodplain depth, the water above the bank top:

   ```text
   flddph = max(rivdph - rivhgt, 0)
   ```

   When the river stays inside its channel, `rivdph` is less than `rivhgt` and
   the floodplain depth is zero. Missing cells stay unassigned. It writes one
   Float32 Binary grid.
2. The existing Fortran downscaler
   (`etc/downscale_flddph/src/downscale_flddph_trib.F90`) reads that grid and
   the sample's one-minute map layers. Its algorithm was not changed; the
   Python step only converts the NetCDF output to the Binary input it expects.
3. The output is a 360 × 360 one-minute depth grid for 102–108°E, 9–15°N. The
   downscaler also reads a five-model-cell buffer around this area.

This step needs both model runs, the event table from Section 6, `.venv`, the
Mekong one-minute map layers, and `gfortran`. Run it from the tutorial folder:

```bash
cd "${cmf_root}"
cd tutorial/tutorial03-rvhgt_modification_v2
sh s04-downscale_event.sh
```

Excerpt of the output:

```text
[STEP] Building existing downscaler with gfortran
...
Warning: Possible change of value in conversion from REAL(8) to REAL(4) at (1) [-Wconversion]
[SUCCESS] Derived flddph=max(rivdph-rivhgt,0) for 2000-09-22 00:00:00
[CHECK] time index=264; shape=(120, 80); valid=3453; missing=6147; range=0..18.0938 m
[SUCCESS] Wrote one Float32 map record: .../out/downscaling/control/input/flddph_event.bin
[STEP] Downscaling control in requested extent 102-108E, 9-15N
 domain:   102.00000000000000        108.00000000000000        9.0000000000000000        15.000000000000000              360         360
 domain+buf:   100.75000000000000        109.25000000000000        7.7500000000000000        16.250000000000000              510         510
...
[CHECK] cells=129600; assigned=95543; min=0 m; max=17.5362 m; bytes=518400
[SUCCESS] control downscaling output: .../out/downscaling/control/flddph_1min_provisional.bin
[SUCCESS] Derived flddph=max(rivdph-rivhgt,0) for 2000-09-22 00:00:00
[CHECK] time index=264; shape=(120, 80); valid=3453; missing=6147; range=0..16.0039 m
...
[CHECK] cells=129600; assigned=95543; min=0 m; max=16.0039 m; bytes=518400
[SUCCESS] deep_channel downscaling output: .../out/downscaling/deep_channel/flddph_1min_provisional.bin
[WARNING] Reference-point, event, and regional-area choices remain provisional pending researcher review.
```

On the first run the script builds the downscaler in `out/bin/`. The compiler
prints four `Warning: Possible change of value in conversion` messages; they
do not stop the build. For each case, the `[CHECK] time index=264` line shows
the event record that was used and the coarse floodplain depths (up to 18.09 m
for Control, 16.00 m for Deep Channel). The second `[CHECK]` line describes
the one-minute result: 129,600 pixels, of which 95,543 are assigned to a
river catchment and the rest are outside the downscaling map. The final
`[WARNING]` is a reminder that the sites, event, and region are provisional.

If you run this step before `a01-analyze_outputs.py`, it stops with:

```text
[ERROR] Run a01-analyze_outputs.py first to select the event.
```

If outputs already exist, add `--force` to replace them deliberately.

### Make the figures

Make the six figures from the saved products:

```bash
python v01-plot_results.py
```

```text
[SUCCESS] Wrote /home/clara/v5-tutorial-clara/tutorial/tutorial03-rvhgt_modification_v2/figure/f01-rivhgt_map_change.png
[SUCCESS] Wrote /home/clara/v5-tutorial-clara/tutorial/tutorial03-rvhgt_modification_v2/figure/f02-model_fields.png
[SUCCESS] Wrote /home/clara/v5-tutorial-clara/tutorial/tutorial03-rvhgt_modification_v2/figure/f03-river_timeseries.png
[SUCCESS] Wrote /home/clara/v5-tutorial-clara/tutorial/tutorial03-rvhgt_modification_v2/figure/f04-flood_fraction_and_cell_area.png
[SUCCESS] Wrote /home/clara/v5-tutorial-clara/tutorial/tutorial03-rvhgt_modification_v2/figure/f05-event_sensitivity.png
[SUCCESS] Wrote /home/clara/v5-tutorial-clara/tutorial/tutorial03-rvhgt_modification_v2/figure/f06-one_minute_inundation.png
```

The plotting script reads saved results; it does not rerun the model or the
downscaler. Your figures are in `figure/`; compare them with the reference
figures in `sample_figure/`, shown in this manual. If the `cmf_colormap`
package is not installed in `.venv`, the script uses Matplotlib's `viridis`
colours for the maps instead, without a message; the plotted values are the
same.

![One-minute postprocessed inundation depth](sample_figure/f06-one_minute_inundation.png)

**Figure 6.** Downscaled inundation depth (m) on the event day for Control and
Deep Channel, 102–108°E, 9–15°N, same colour scale. Unassigned pixels are
masked. The result adds spatial detail but is not an independent one-minute
simulation or evidence that either experiment is observationally correct.

The two maps look similar at this colour scale. That does not mean they are
numerically identical: no difference map or statistic is shown here, and the
deepest pixel differs (17.54 m and 16.00 m).

### Learning Check

- [ ] I can explain why the river response in Figure 5 can be positive in one place and negative in another.
- [ ] I can explain how floodplain depth is derived from `rivdph` and `rivhgt` before downscaling, and why it is clipped at zero.
- [ ] I can explain what one-minute postprocessing adds and what it does not validate.

## 9. Discussion: what can this experiment establish?

**Question:** Which conclusions follow from this comparison, and which would go
beyond its evidence?

Return to the question in Section 1. Keep the interpretation tied to the
evidence:

- Channel water depth and water-surface elevation are different quantities.
  The `rivhgt` change enters the elevation relationship directly, so deeper
  water can come with a lower surface, as at Phnom Penh.
- Discharge and water-depth responses vary from place to place: on the event
  day, discharge was higher in Deep Channel at Phnom Penh and Can Tho but lower
  at Vientiane. A deeper mapped channel does not give a uniform response.
- A flooded fraction becomes an area only with the catchment area, and a
  regional total depends on the region and its boundary rule.
- Downscaling adds spatial detail through terrain-based postprocessing, not
  independent evidence.

No observations were used. The simulations cover only 2000, start cold, use
provisional reference cells, and calculate regional area over a provisional
rectangle. The experiment does not establish spin-up adequacy, isolate a
single physical mechanism, or predict a real intervention.

**Exercises**

1. Using the table in Section 6, check `Δsfcelv = Δrivdph − 3` for Can Tho.
2. In the bottom panel of Figure 4, find a period when the two regional series
   are close, and one when they differ most. Why might the start of the run
   matter for the early months?
3. Most river cells are at the 1 m minimum depth. For such a cell, what depth
   does Deep Channel have, and what would it have if `HO=3.0` had been set in
   the map tools instead?

### Learning Check

- [ ] I can give two reasons why these results are a sensitivity example rather than a validated prediction.
- [ ] I can name one provisional choice I would review before using the workflow in a new study, and explain why.

## Reproduce the complete workflow

After preparing the environment (Section 2) and making the two edits (Sections
3 and 4), run the whole workflow from the tutorial folder with `.venv`
activated:

```bash
cd "${cmf_root}"
cd tutorial/tutorial03-rvhgt_modification_v2
python s01-prepare_map.py
sh s02-run_control.sh
sh run-deep-channel.sh
python a01-analyze_outputs.py --validate-only
python a01-analyze_outputs.py
sh s04-downscale_event.sh
python v01-plot_results.py
```

In the run for this manual, the two model runs took about 20 seconds each and
the downscaling about 16 seconds, including the build. Existing outputs are
protected; use each script's `--force` option only to regenerate its products
deliberately.
