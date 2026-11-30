# Tutorial02 Part A: Run the four experiments

In this tutorial you run CaMa-Flood v5 over the Mekong basin for four years (2000–2003), passing the model state from one year to the next. You create three new experiments by copying and editing the provided Default experiment (`mek_default`), run all four, and compare the results in figures.

By the end of Tutorial02 you will be able to:

- Create the three experiments yourself (No Bifurcation, Kinematic Wave, No Floodplain) by copying the Default script and changing a few settings;
- Find where each run reads its river map and runoff (water draining off the land), and where it writes its results;
- Run all four experiments for 2000–2003;
- Compare them in figures: daily discharge at six sites, and each experiment's largest daily discharge in 2001 across the basin, with the differences between neighboring experiments;
- Read the river-network maps to see how the model links grid cells into rivers;
- Say what the figures show about the model, and what they cannot show about the real rivers.

Tutorial02 has two parts, each with its own section numbers:

- **Part A: Run the four experiments** (this file)
  - [1. Introduction and Terminal Set-up](#1-introduction-and-terminal-set-up)
  - [2. Check the NetCDF-enabled executable and set up Python](#2-check-the-netcdf-enabled-executable-and-set-up-python)
  - [3. Locate the NetCDF inputs](#3-locate-the-netcdf-inputs)
  - [4. Read the Default experiment](#4-read-the-default-experiment)
  - [5. Run Default for 2000–2003](#5-run-default-for-20002003)
  - [6. Create the No Bifurcation experiment](#6-create-the-no-bifurcation-experiment)
  - [7. Create the Kinematic Wave experiment](#7-create-the-kinematic-wave-experiment)
  - [8. Create the No Floodplain experiment](#8-create-the-no-floodplain-experiment)
  - [9. Run the three new experiments](#9-run-the-three-new-experiments)
- **Part B: Draw and read the figures** ([`Tutorial_02_Manual_Part_B.md`](Tutorial_02_Manual_Part_B.md)); start it once your experiments have finished
  - [1. Figure Scripts and Setup](Tutorial_02_Manual_Part_B.md#1-figure-scripts-and-setup)
  - [2. Read the drainage area and river network (Figures 1a–1b)](Tutorial_02_Manual_Part_B.md#2-read-the-drainage-area-and-river-network-figures-1a1b)
  - [3. Read the outlets, bifurcations and catchments (Figures 1c–1d)](Tutorial_02_Manual_Part_B.md#3-read-the-outlets-bifurcations-and-catchments-figures-1c1d)
  - [4. Compare the spin-up year (Figure 2)](Tutorial_02_Manual_Part_B.md#4-compare-the-spin-up-year-figure-2)
  - [5. Extract discharge at one site](Tutorial_02_Manual_Part_B.md#5-extract-discharge-at-one-site)
  - [6. Compare discharge at six sites (Figure 3)](Tutorial_02_Manual_Part_B.md#6-compare-discharge-at-six-sites-figure-3)
  - [7. Compare annual maximum discharge (Figure 4)](Tutorial_02_Manual_Part_B.md#7-compare-annual-maximum-discharge-figure-4)
  - [8. Summary and open questions](Tutorial_02_Manual_Part_B.md#8-summary-and-open-questions)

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

All results are **simulated**. No observed discharge is used; the comparisons show how the model responds to its settings, not how accurate it is.

In expected output, `...` marks lines left out, or parts that differ on your computer, such as your repository path, user name, and dates and times.

## 1. Introduction and Terminal Set-up

Tutorial02 builds on [Tutorial01](../tutorial01-get_started/manual_tutorial01-get_started.md); use the same checkout. Open a terminal at the repository root and set `cmf_root`:

```bash
pwd
cmf_root="$(pwd)"
```

`cmf_root` exists only in this terminal. In a new terminal, go to the repository root and set it again.

You will run four experiments of the same Mekong rivers, each with a different combination of model settings:

- **Default (`mek_default`)**: the reference run, which you are given. Water follows the Local Inertial routing equation (how water moves downstream), can split into side channels (bifurcation), and can spread onto floodplains. The model shortens its time step (how often it calculates) when the water moves fast.
- **No Bifurcation (`mek_nobif`)**: the same as Default, but water cannot split into side channels. Comparing the two shows what bifurcation does.
- **Kinematic Wave (`mek_kine`)**: uses the simpler Kinematic Wave routing equation (water always flows downhill), which is not expected to represent water flowing backwards in the same way. Bifurcation is off, and the time step is a fixed 10 minutes. Comparing it with No Bifurcation shows the effect of the routing equation and the time step together.
- **No Floodplain (`mek_nofld`)**: the same as the Kinematic Wave experiment, but water cannot spread onto floodplains. Comparing the two shows what floodplain storage does.

You create the last three yourself. Each `PROJ` name is also the name of the experiment's script and of its output folder:

| Experiment (`PROJ`) | What changes from Default | Script | Short name (also the Part B figure label) |
| --- | --- | --- | --- |
| `mek_default` | — | provided: `mek_default.sh` | Default |
| `mek_nobif` | bifurcation flow off | you create `mek_nobif.sh` | No Bifurcation |
| `mek_kine` | simpler routing equation, bifurcation off, fixed timestep | you create `mek_kine.sh` | Kinematic Wave |
| `mek_nofld` | as Kinematic Wave, plus floodplain storage off | you create `mek_nofld.sh` | No Floodplain |

Each experiment simulates four years. On the computer used to prepare this tutorial, the model itself took about 5 minutes for all four; yours may be faster or slower. The full experiment specification is in [`tutorial_design.md`](tutorial_design.md).

## 2. Check the NetCDF-enabled executable and set up Python

**What does Tutorial02 need that Tutorial01 did not?**

- **A NetCDF-enabled executable (model program).** Tutorial02 reads NetCDF (a common gridded-data file format) maps and runoff and writes NetCDF output. It uses the same program you built in Tutorial01, `src_main/MAIN_cmf`, so that program must have been built with NetCDF support turned on. The experiment scripts copy it into each experiment's folder before running; there is nothing new to build.
- **A Python environment** for the figures. Tutorial01 made it optional, and you may have answered `n`.

### 2.1 Check the executable

Whether `MAIN_cmf` can read NetCDF was decided when you built it, by one line in `config/Mkinclude`, your build settings from Tutorial01. The file name `MAIN_cmf` is the same either way, so check the setting itself:

```bash
cd "${cmf_root}"
grep "^DCDF" config/Mkinclude
```

<details>
<summary>Expected output</summary>

```text
DCDF = -DUseCDF_CMF
```

</details>

<br>

This line turns on NetCDF reading and writing when the model is compiled. The `^` in the command shows only the active setting, not the comment lines that mention it. If nothing is printed, NetCDF is off; see [No NetCDF line in `config/Mkinclude`](Tutorial02_Appendices/troubleshooting.md#no-netcdf-line-in-configmkinclude).

**Check the result — the executable**

The executable is in `src_main/`, where Tutorial01 built it. List it from the repository root with `ls -F`.

<details>
<summary>Check your answer</summary>

```bash
cd "${cmf_root}"
ls -F src_main/MAIN_cmf
```

You should see `src_main/MAIN_cmf*`; the `*` marks an executable.

</details>

<br>

**Troubleshooting:** [Executable not found](Tutorial02_Appendices/troubleshooting.md#executable-not-found) · [No NetCDF line in `config/Mkinclude`](Tutorial02_Appendices/troubleshooting.md#no-netcdf-line-in-configmkinclude)

### 2.2 Set up Python

```bash
cd "${cmf_root}"
bash s02-python_setup.sh
```

At `Create/update .venv and install requirements? [Y/n]:` answer `y`. The script installs the required packages, including the bundled `cmf_colormap` used by Figure 4, into a **Python environment**: a folder called `.venv/` inside the repository that keeps Tutorial02's packages separate, so your system Python is not changed.

<details>
<summary>Expected output</summary>

```text
Create/update .venv and install requirements? [Y/n]: y

[STEP 1/3] Create the repository-local virtual environment.
[STEP 2/3] Install requirements into .venv.
...
[STEP 3/3] Install CMF Colormaps into .venv in editable mode.
...
[SUCCESS] Python environment ready.
```

</details>

<br>

If `.venv` already exists, step 1 says `Reuse the validated repository-local virtual environment.` and step 2 mostly prints `Requirement already satisfied`. After `[SUCCESS]`, a box shows the `source .venv/bin/activate` command used next.

Activate the environment:

```bash
source .venv/bin/activate
```

<details>
<summary>Expected output</summary>

```text
(.venv) ...$
```

</details>

<br>

Your prompt usually starts with `(.venv)`, which shows the Python environment is switched on; every Python command in Tutorial02 needs it. Like `cmf_root`, it lasts only for this terminal: in a new one, run `source .venv/bin/activate` again from the repository root. If you manage Python another way, see the [Tutorial02 README](README.md#existing-python-environment).

### Learning Check

- [ ] I can get a new terminal ready for Tutorial02 (set `cmf_root`, switch on the Python environment).
- [ ] I can say which executable Tutorial02 runs, and which line in `config/Mkinclude` lets it read the NetCDF inputs.

## 3. Locate the NetCDF inputs

**Which map, runoff, and input-matrix files does this experiment read?**

The river map is Tutorial01's, now read as individual NetCDF files; runoff is one NetCDF file per year; the runoff-to-map pair is the same as in Tutorial01. `mek_default.sh` points to all three:

```text
MAPDIR="${CMF_BASE}/map/mekong_15min"
MAP_NETCDF_DIR="${MAPDIR}/netcdf"
RUNOFF_DIR="${CMF_BASE}/inp/repo-mek_1deg"
DIMINFO="${MAPDIR}/diminfo_repo-mek_1deg.txt"
INPMAT="${MAPDIR}/inpmat_repo-mek_1deg.bin"
```

`CMF_BASE` is the repository root, the same place as `${cmf_root}`.

**Find the input folders**

Starting from `${cmf_root}`, go to each folder below, check where you are with `pwd`, and list it with `ls -lhF`:

- `map/mekong_15min/netcdf/`
- `inp/repo-mek_1deg/`
- `map/mekong_15min/`

<details>
<summary>Check your answer</summary>

```bash
cd "${cmf_root}"
cd map/mekong_15min/netcdf
pwd
ls -lhF
cd "${cmf_root}"
cd inp/repo-mek_1deg
pwd
ls -lhF
cd ..
cd ../map/mekong_15min
pwd
ls -lhF
```

`cd ..` moves up one folder; `cd ../map/mekong_15min` moves up again from `inp/` to the root and then into the map. You could also start each one from `cd "${cmf_root}"`.

You should see, among others:

```text
${cmf_root}/
├── inp/
│   └── repo-mek_1deg/
│       ├── ...
│       ├── runoff2000.nc
│       ├── ...
│       ├── runoff2003.nc
│       └── ...
└── map/
    └── mekong_15min/
        ├── diminfo_repo-mek_1deg.txt
        ├── inpmat_repo-mek_1deg.bin
        ├── ...
        └── netcdf/
            ├── bifprm.nc
            ├── nextxy_noedge.nc
            ├── rivhgt.nc
            └── ...
```

</details>

<br>

Every run reads nine map files from `map/mekong_15min/netcdf/`, one for each property CaMa-Flood needs to route water; [Map files](Tutorial02_Appendices/map_files.md) lists them with their namelist settings. A tenth, `bifprm.nc`, lists the bifurcation paths, extra channels where river water can split; the model reads it only when bifurcation is switched on, a switch you will see in Section 4.

### 3.1 Runoff

Tutorial02 uses `runoff2000.nc` to `runoff2003.nc`, the same daily runoff as Tutorial01 converted to NetCDF, one file per year. A NetCDF file describes its own contents; with the Python environment switched on, print a summary of each of the four files:

```bash
cd "${cmf_root}"
python - <<'EOF'
from netCDF4 import Dataset, num2date
for year in (2000, 2001, 2002, 2003):
    with Dataset(f"inp/repo-mek_1deg/runoff{year}.nc") as f:
        v = f.variables["runoff"]
        t = f.variables["time"]
        dates = num2date(t[:], t.units, t.calendar)
        print(f"runoff{year}.nc", v.dimensions, v.shape, v.units)
        print("    first:", dates[0], " last:", dates[-1])
EOF
```

<details>
<summary>Expected output</summary>

```text
runoff2000.nc ('time', 'latitude', 'longitude') (366, 30, 20) mm day-1
    first: 2000-01-01 12:00:00  last: 2000-12-31 12:00:00
runoff2001.nc ('time', 'latitude', 'longitude') (365, 30, 20) mm day-1
    first: 2001-01-01 12:00:00  last: 2001-12-31 12:00:00
runoff2002.nc ('time', 'latitude', 'longitude') (365, 30, 20) mm day-1
    first: 2002-01-01 12:00:00  last: 2002-12-31 12:00:00
runoff2003.nc ('time', 'latitude', 'longitude') (365, 30, 20) mm day-1
    first: 2003-01-01 12:00:00  last: 2003-12-31 12:00:00
```

</details>

<br>

One file per year of daily runoff (`mm day-1`) on a 30 × 20 grid, with 366 days in the leap year 2000; the model reads the file for the year it runs.

### 3.2 Runoff-to-map files

The runoff grid (20 × 30 cells, 1 degree each) and the river map (80 × 120 cells, 0.25 degrees each, with catchments shaped by the terrain) do not line up, so two files connect them:

- **`diminfo_repo-mek_1deg.txt`**: a short text file describing the pairing: both grid sizes, their shared edges, how many runoff cells can feed one catchment (`input num`), and the matrix filename.
- **`inpmat_repo-mek_1deg.bin`**: the **input matrix**. For each catchment it stores up to 4 overlapping runoff cells and their overlap areas. Every day the model multiplies each runoff depth by its overlap area and adds them up, giving the water entering that catchment (`LINTERP = .TRUE.`, `CINPMAT`). Without it, no runoff reaches the rivers.
- **Both** belong to this map and runoff grid, recorded in the name `repo-mek_1deg`; a different runoff dataset or map needs a different pair. Tutorial02 reuses Tutorial01's pair because only the runoff file format changed, not its grid ([Tutorial01 Section 7](../tutorial01-get_started/manual_tutorial01-get_started.md#7-inspect-runoff-to-map-mapping)).

Look inside the descriptor:

```bash
cd "${cmf_root}"
cat map/mekong_15min/diminfo_repo-mek_1deg.txt
```

<details>
<summary>Expected output</summary>

```text
        80     !! nXX
       120     !! nYY
        10     !! floodplain layer
        20     !! input nXX
        30     !! input nYY
         4     !! input num
inpmat_repo-mek_1deg.bin
      90.000     !! west  edge
     110.000     !! east  edge
      35.000     !! north edge
       5.000     !! south edge
```

</details>

<br>

`nXX`/`nYY` give the river map's size, `input nXX`/`input nYY` the runoff grid's, and `input num` the maximum of 4 runoff cells per catchment.

### Learning Check

- [ ] I can say which runoff files in `inp/repo-mek_1deg/` the four-year run uses, and which ones in that folder it does not use.
- [ ] I can name the map file that lists the bifurcation paths, and say when the model reads it.
- [ ] Using the grid sizes in `diminfo_repo-mek_1deg.txt`, I can explain why runoff needs `inpmat_repo-mek_1deg.bin` to reach the river map.

## 4. Read the Default experiment

**Where are the settings that define an experiment, and what does each switch control?**

Default (`mek_default`) is defined by a single script. Open `tutorial/tutorial02-mekong_netcdf_4exp/mek_default.sh` in a plain-text editor such as `nano`, without saving changes. The settings you change are in the user-settings block at the top; [Default script settings](Tutorial02_Appendices/default_script.md) shows the whole block and explains each line.

Four switches in that block define the four experiments:

- **Routing equation** (`LKINE`, `.FALSE.` in Default): `.FALSE.` is Local Inertial, which can simulate water flowing upstream (reverse flow); `.TRUE.` is the simpler Kinematic Wave.
- **Bifurcation flow** (`LPTHOUT`, `.TRUE.`): water can split into side channels, read from `bifprm.nc`.
- **Floodplain storage** (`LFPLAIN`, `.TRUE.`): water can spread from the channel onto a floodplain.
- **Adaptive time step** (`LADPSTP`, `.TRUE.`): the model shortens its 10-minute step (`DT=600`) when the water moves fast. This one is numerical, how the time step is chosen; the other three are physical, what the model includes.

Two lines further down matter later. `RUNDIR` is where the results go:

```text
RUNDIR="${SCRIPT_DIR}/out/${PROJ}"
```

Only `PROJ` changes it, so a different `PROJ` keeps each experiment's results apart. `CVARSOUT`, in the namelist the script writes, lists what the model saves, river discharge (`outflw`) and discharge along bifurcation paths (`pthflw`); you will change it in Section 6:

```text
CVARSOUT = "outflw,pthflw"   ! Daily means: grid discharge and bifurcation-path discharge [m3/s].
```

**Open question — timestep**

All four experiments finish without any errors. Does that mean a 10-minute step is right for all of them?

<details>
<summary>Think about it, then open</summary>

Not necessarily: a run that finishes shows the model worked, not that its answers are accurate, and a step that is too long can distort results without an error. The Kinematic Wave experiment (`mek_kine`) and No Floodplain (`mek_nofld`) always take 10-minute steps, so in Part B some of the difference between No Bifurcation (`mek_nobif`) and the Kinematic Wave experiment may come from the time step. Whether 10 minutes is short enough is still an open question.

</details>

### Learning Check

- [ ] I can find `LKINE`, `LFPLAIN`, `LPTHOUT`, `LADPSTP`, and `CVARSOUT` in `mek_default.sh` and give the value of each.
- [ ] I can say which of those four switches is a numerical setting (how the time step is chosen) rather than a physical one.
- [ ] I can explain how `PROJ` decides where an experiment's results go, using the `RUNDIR` line.

## 5. Run Default for 2000–2003

**How does a four-year run carry the model state from one year to the next?**

The script runs the model once per calendar year:

- **2000** starts cold, without a Restart (`LRESTART=.FALSE.`); the model sets up initial river storage itself. Because the river starts from this artificial state, 2000 is the **spin-up** year.
- **2001–2003** each start from the Restart written at the end of the previous year, for example `restart2001010100.nc` for 2001. A Restart is the river's state at the end of the previous year, like a saved game, so the river does not start from scratch each January.

Each year's results are kept separately. This line of the namelist that `mek_default.sh` writes gives each year its own discharge file (`o_outflw2000.nc`, `o_outflw2001.nc`, …):

```text
COUTTAG = "$YEAR"            ! Annual tag in the output filename.
```

The script also keeps each year's namelist and log.

```bash
cd "${cmf_root}"
cd tutorial/tutorial02-mekong_netcdf_4exp
bash mek_default.sh
```

<details>
<summary>Expected output</summary>

```text
...
[STEP] Configure and run 2003
Start 2003: Tue Nov 17 10:42:41 JST 2026
End 2003: Tue Nov 17 10:42:55 JST 2026
Elapsed: 14 seconds
Exit status: 0
[SUCCESS] mek_default 2003 complete: .../out/mek_default/o_outflw2003.nc and .../out/mek_default/o_pthflw2003.nc

[SUCCESS] mek_default completed for 2000-2003.
Results: .../tutorial/tutorial02-mekong_netcdf_4exp/out/mek_default
```

</details>

<br>

Each year prints a block like the 2003 one in the box, where `Exit status: 0` means the year ran without an error and `[SUCCESS]` names its discharge (`o_outflw`) and bifurcation-path discharge (`o_pthflw`) files. The last two lines confirm all four years finished and give the output folder.

**Find the output folder**

The run's last line, `Results: ...`, prints the folder, but you will often need to find an experiment's output without it. Work it out from the script. In Section 4 you saw:

```text
RUNDIR="${SCRIPT_DIR}/out/${PROJ}"
```

- `SCRIPT_DIR` is the folder that contains `mek_default.sh` itself.
- `PROJ` is the experiment name from the user settings.

Starting from the repository root, `cd` to that folder, confirm where you are with `pwd`, and list it with `ls -lhF`.

<details>
<summary>Check your answer</summary>

`mek_default.sh` is in `tutorial/tutorial02-mekong_netcdf_4exp/` and `PROJ` is `mek_default`, so `RUNDIR` is `tutorial/tutorial02-mekong_netcdf_4exp/out/mek_default/`.

```bash
cd "${cmf_root}"
cd tutorial/tutorial02-mekong_netcdf_4exp/out/mek_default
pwd
ls -lhF
```

You should see, among others:

```text
out/mek_default/
├── log_CaMa_2000.txt
├── ...
├── log_CaMa_2003.txt
├── MAIN_cmf*
├── o_outflw2000.nc
├── ...
├── o_outflw2003.nc
├── restart2001010100.nc
├── ...
└── restart2004010100.nc
```

</details>

<br>

`MAIN_cmf*` is the script's own copy of Tutorial01's `src_main/MAIN_cmf`, so each experiment keeps the program it ran with.

Every year has its own `o_outflw` file, namelist, and log; that is `COUTTAG` at work. `restart2001010100.nc` is the state at the end of the 2000 run. The logs are too long to read through, so use `grep`, which prints only the lines that contain a given text. From inside `out/mek_default/`:

```bash
grep "NetCDF Restart file" log_CaMa_2001.txt
```

<details>
<summary>Expected output</summary>

```text
 RESTART_UTIL_OPEN_READ_CDF: NetCDF Restart file: .../out/mek_default/restart2001010100.nc
```

</details>

<br>

The 2001 run starts from the Restart file that the 2000 run wrote:

```text
2000 run  --writes-->  restart2001010100.nc  --read by-->  2001 run
```

Try the same command on the other logs: the 2002 and 2003 logs name `restart2002010100.nc` and `restart2003010100.nc`, and `log_CaMa_2000.txt` prints nothing, because 2000 started cold (the spin-up year).

### 5.1 Timestamps in the output

Each output record is a daily mean, stamped at the **end** of the day it averages. The first record in `o_outflw2000.nc` is stamped 2000-01-02 00:00 but represents 1 January 2000; the last is stamped 2001-01-01 00:00 and represents 31 December 2000. With the Python environment switched on:

```bash
cd "${cmf_root}"
cd tutorial/tutorial02-mekong_netcdf_4exp
python - <<'EOF'
from netCDF4 import Dataset, num2date
with Dataset("out/mek_default/o_outflw2000.nc") as f:
    t = f.variables["time"]
    dates = num2date(t[:], t.units, getattr(t, "calendar", "standard"))
    print("records:", len(dates))
    print("first:", dates[0], " last:", dates[-1])
EOF
```

<details>
<summary>Expected output</summary>

```text
records: 366
first: 2000-01-02 00:00:00  last: 2001-01-01 00:00:00
```

</details>

<br>

Each of the 366 daily records is stamped at the end of the day it averages: the first (2 January) holds 1 January's mean, and the last (1 January 2001) holds 31 December's.

### Learning Check

- [ ] I can explain why the 2003 run does not start from scratch, and name the file that carries its starting state.
- [ ] Starting from the repository root, I can go to `tutorial/tutorial02-mekong_netcdf_4exp/out/mek_default/` and point to the 2001 discharge file and the 2001 log.
- [ ] I can say which day the first record of `o_outflw2000.nc` represents, and why it is stamped 2000-01-02.

## 6. Create the No Bifurcation experiment

**How do you make a new experiment without changing the original?**

Copy a working script, give the copy its own name, and change the settings that define the new experiment. The original stays untouched, so every new experiment can still be compared with it, and the new name sends results to a new folder. Here you make No Bifurcation (`mek_nobif`): the same as Default, except that water cannot split into side channels.

```bash
cd "${cmf_root}"
cd tutorial/tutorial02-mekong_netcdf_4exp
cp mek_default.sh mek_nobif.sh
```

Open `mek_nobif.sh` in your editor and make these changes.

**Required:**

1. In the user settings, set the new name (exactly `mek_nobif`, which the figure scripts look for) and turn bifurcation off:

   ```text
   PROJ="mek_nobif"
   LPTHOUT=".FALSE."
   ```

2. Below `User settings end here`, remove `pthflw` from `CVARSOUT`:

   ```text
   CVARSOUT = "outflw"          ! Daily mean river/floodplain discharge [m3/s].
   ```

   **Why this line too?** `pthflw` is discharge along bifurcation paths, which do not exist when `LPTHOUT=".FALSE."`, so the model stops before it runs and writes the reason to `log_CaMa.txt` (see [Run stops in 2000](Tutorial02_Appendices/troubleshooting.md#run-stops-in-2000)). `CVARSOUT` is below the user settings because only the most often changed settings are at the top; after changing a switch, check that nothing further down depends on it.

**Recommended:**

3. On line 2, name the new experiment:

   ```text
   # Run the mek_nobif Tutorial 02 experiment for 2000-2003.
   ```

4. Near the end of the file, change the success message so it no longer names an `o_pthflw` file this experiment will not write:

   ```text
       printf '[SUCCESS] %s %s complete: %s/o_outflw%s.nc\n' \
           "$PROJ" "$YEAR" "$RUNDIR" "$YEAR"
       YEAR=$NEXT_YEAR
   ```

   Change only the two `printf` lines. Keep `YEAR=$NEXT_YEAR` below them, because it moves the run on to the next year.

**Check the result — your No Bifurcation edits**

**Save the file first.** `diff` and `bash` read the file as it is saved, not what is open in your editor, so unsaved changes are not compared or run. Save with Ctrl+S in most editors, or Ctrl+O then Enter in `nano`.

Then compare it with `mek_default.sh`:

```bash
diff mek_default.sh mek_nobif.sh
```

`diff` (short for difference) prints only the lines that differ between the two files. `<` lines are from `mek_default.sh`, `>` lines from your copy, and `12c12` means line 12 changed; spacing before a `#` comment does not matter.

In your comparison:

- Which lines did you change
- Which of those changes are required

Then open the box to compare.

<details>
<summary>Check your answer</summary>

```text
2c2
< # Run the mek_default Tutorial 02 experiment for 2000-2003.
---
> # Run the mek_nobif Tutorial 02 experiment for 2000-2003.
12c12
< PROJ="mek_default"                 # Experiment name and output directory.
---
> PROJ="mek_nobif"                 # Experiment name and output directory.
19c19
< LPTHOUT=".TRUE."           # TRUE: activate bifurcation routing.
---
> LPTHOUT=".FALSE."           # TRUE: activate bifurcation routing.
144c144
< CVARSOUT = "outflw,pthflw"   ! Daily means: grid discharge and bifurcation-path discharge [m3/s].
---
> CVARSOUT = "outflw"          ! Daily mean river/floodplain discharge [m3/s].
171,172c171,172
<     printf '[SUCCESS] %s %s complete: %s/o_outflw%s.nc and %s/o_pthflw%s.nc\n' \
<         "$PROJ" "$YEAR" "$RUNDIR" "$YEAR" "$RUNDIR" "$YEAR"
---
>     printf '[SUCCESS] %s %s complete: %s/o_outflw%s.nc\n' \
>         "$PROJ" "$YEAR" "$RUNDIR" "$YEAR"
```

Lines 12 (`PROJ`), 19 (`LPTHOUT`), and 144 (`CVARSOUT`) are required; lines 2 and 171–172 are recommended. An extra or missing difference means an accidental or missed edit.

</details>

### Learning Check

- [ ] I can tell from my comparison whether I made an accidental edit.
- [ ] I can say what happens if `pthflw` stays in `CVARSOUT` with `LPTHOUT=".FALSE."`, and which file explains why.
- [ ] I can explain why I make `mek_nobif.sh` as a copy instead of editing `mek_default.sh`.

## 7. Create the Kinematic Wave experiment

**How do you change the routing equation, and what else must change with it?**

The Kinematic Wave experiment (`mek_kine`) uses the simpler Kinematic Wave routing equation and always takes 10-minute steps, because shortening the step is recommended only for the default equation. The model cannot combine this equation with bifurcation, so bifurcation is switched off too, as in No Bifurcation (`mek_nobif`).

```bash
cd "${cmf_root}"
cd tutorial/tutorial02-mekong_netcdf_4exp
cp mek_default.sh mek_kine.sh
```

Open `mek_kine.sh` in your editor and make these changes.

**Required:**

1. In the user settings, set:

   ```text
   PROJ="mek_kine"
   LKINE=".TRUE."
   LPTHOUT=".FALSE."
   LADPSTP=".FALSE."
   ```

2. Below `User settings end here`, remove `pthflw` from `CVARSOUT` (line 144), as in Section 6:

   ```text
   CVARSOUT = "outflw"          ! Daily mean river/floodplain discharge [m3/s].
   ```

**Recommended:**

3. On line 2, name the new experiment:

   ```text
   # Run the mek_kine Tutorial 02 experiment for 2000-2003.
   ```

4. Near the end of the file, change the success message as in Section 6:

   ```text
       printf '[SUCCESS] %s %s complete: %s/o_outflw%s.nc\n' \
           "$PROJ" "$YEAR" "$RUNDIR" "$YEAR"
       YEAR=$NEXT_YEAR
   ```

   Change only the two `printf` lines and keep `YEAR=$NEXT_YEAR` below them.

**Check the result — your Kinematic Wave edits**

**Save the file first** (Section 6 explains why), then compare it with `mek_default.sh`:

```bash
diff mek_default.sh mek_kine.sh
```

In your comparison:

- Which experiment switches did you change
- On which lines

Then open the box to compare.

<details>
<summary>Check your answer</summary>

```text
2c2
< # Run the mek_default Tutorial 02 experiment for 2000-2003.
---
> # Run the mek_kine Tutorial 02 experiment for 2000-2003.
12c12
< PROJ="mek_default"                 # Experiment name and output directory.
---
> PROJ="mek_kine"                 # Experiment name and output directory.
17c17
< LKINE=".FALSE."              # TRUE: Kinematic Wave; FALSE: Local Inertial routing.
---
> LKINE=".TRUE."              # TRUE: Kinematic Wave; FALSE: Local Inertial routing.
19c19
< LPTHOUT=".TRUE."           # TRUE: activate bifurcation routing.
---
> LPTHOUT=".FALSE."           # TRUE: activate bifurcation routing.
23c23
< LADPSTP=".TRUE."           # TRUE: adaptive timestep; FALSE: fixed DT.
---
> LADPSTP=".FALSE."           # TRUE: adaptive timestep; FALSE: fixed DT.
144c144
< CVARSOUT = "outflw,pthflw"   ! Daily means: grid discharge and bifurcation-path discharge [m3/s].
---
> CVARSOUT = "outflw"          ! Daily mean river/floodplain discharge [m3/s].
171,172c171,172
<     printf '[SUCCESS] %s %s complete: %s/o_outflw%s.nc and %s/o_pthflw%s.nc\n' \
<         "$PROJ" "$YEAR" "$RUNDIR" "$YEAR" "$RUNDIR" "$YEAR"
---
>     printf '[SUCCESS] %s %s complete: %s/o_outflw%s.nc\n' \
>         "$PROJ" "$YEAR" "$RUNDIR" "$YEAR"
```

The switches are `LKINE` (line 17), `LPTHOUT` (line 19), and `LADPSTP` (line 23). The other lines are `PROJ` (12), `CVARSOUT` (144), the header (2), and the success message (171–172), as in Section 6.

</details>

<br>

The Kinematic Wave experiment differs from No Bifurcation in both `LKINE` and `LADPSTP`, so comparing them does not isolate the routing equation.

### Learning Check

- [ ] I can list the four user settings that differ between `mek_kine.sh` and `mek_default.sh`, and say why `LPTHOUT` must be `.FALSE.`.

## 8. Create the No Floodplain experiment

**How do you turn off floodplain storage, and what does that change for high water?**

No Floodplain (`mek_nofld`) has the same settings as the Kinematic Wave experiment (`mek_kine`), with floodplain storage turned off. In the Kinematic Wave experiment, water that rises above the channel can spread onto the floodplain and be stored there, like a basin beside the river that fills in a flood and drains back slowly; in No Floodplain, all the water stays in the river channel. Like the other new scripts, start from `mek_default.sh`:

```bash
cd "${cmf_root}"
cd tutorial/tutorial02-mekong_netcdf_4exp
cp mek_default.sh mek_nofld.sh
```

Open `mek_nofld.sh` in your editor and make these changes.

**Required:**

1. In the user settings, set:

   ```text
   PROJ="mek_nofld"
   LKINE=".TRUE."
   LFPLAIN=".FALSE."
   LPTHOUT=".FALSE."
   LADPSTP=".FALSE."
   ```

2. Below `User settings end here`, remove `pthflw` from `CVARSOUT` (line 144), as in Section 6:

   ```text
   CVARSOUT = "outflw"          ! Daily mean river/floodplain discharge [m3/s].
   ```

**Recommended:**

3. On line 2, name the new experiment:

   ```text
   # Run the mek_nofld Tutorial 02 experiment for 2000-2003.
   ```

4. Near the end of the file, change the success message as in Section 6:

   ```text
       printf '[SUCCESS] %s %s complete: %s/o_outflw%s.nc\n' \
           "$PROJ" "$YEAR" "$RUNDIR" "$YEAR"
       YEAR=$NEXT_YEAR
   ```

   Change only the two `printf` lines and keep `YEAR=$NEXT_YEAR` below them.

Leave `LFLDOUT=".TRUE."`: it controls water flowing across the floodplain, which is separate from floodplain storage (`LFPLAIN`).

**Check the result — your No Floodplain edits**

**Save the file first** (Section 6 explains why), then compare it with `mek_default.sh`:

```bash
diff mek_default.sh mek_nofld.sh
```

In your comparison:

- Which switches did you change
- Which one is different from the Kinematic Wave experiment

Then open the box to compare.

<details>
<summary>Check your answer</summary>

```text
2c2
< # Run the mek_default Tutorial 02 experiment for 2000-2003.
---
> # Run the mek_nofld Tutorial 02 experiment for 2000-2003.
12c12
< PROJ="mek_default"                 # Experiment name and output directory.
---
> PROJ="mek_nofld"                 # Experiment name and output directory.
17,19c17,19
< LKINE=".FALSE."              # TRUE: Kinematic Wave; FALSE: Local Inertial routing.
< LFPLAIN=".TRUE."            # TRUE: include floodplain storage representation.
< LPTHOUT=".TRUE."           # TRUE: activate bifurcation routing.
---
> LKINE=".TRUE."              # TRUE: Kinematic Wave; FALSE: Local Inertial routing.
> LFPLAIN=".FALSE."            # TRUE: include floodplain storage representation.
> LPTHOUT=".FALSE."           # TRUE: activate bifurcation routing.
23c23
< LADPSTP=".TRUE."           # TRUE: adaptive timestep; FALSE: fixed DT.
---
> LADPSTP=".FALSE."           # TRUE: adaptive timestep; FALSE: fixed DT.
144c144
< CVARSOUT = "outflw,pthflw"   ! Daily means: grid discharge and bifurcation-path discharge [m3/s].
---
> CVARSOUT = "outflw"          ! Daily mean river/floodplain discharge [m3/s].
171,172c171,172
<     printf '[SUCCESS] %s %s complete: %s/o_outflw%s.nc and %s/o_pthflw%s.nc\n' \
<         "$PROJ" "$YEAR" "$RUNDIR" "$YEAR" "$RUNDIR" "$YEAR"
---
>     printf '[SUCCESS] %s %s complete: %s/o_outflw%s.nc\n' \
>         "$PROJ" "$YEAR" "$RUNDIR" "$YEAR"
```

The switches are `LKINE`, `LFPLAIN`, and `LPTHOUT` (`17,19c17,19` means lines 17 to 19 changed) and `LADPSTP` (line 23). Only `LFPLAIN` is different from the Kinematic Wave experiment. The other lines are `PROJ` (12), `CVARSOUT` (144), the header (2), and the success message (171–172), as in Section 6.

</details>

<br>

Because `LFPLAIN` is the only setting that differs from the Kinematic Wave experiment, comparing the two isolates floodplain storage.

### Learning Check

- [ ] I can explain what happens to high water in `mek_kine.sh` that does not happen in `mek_nofld.sh`.
- [ ] I can say what `LFLDOUT` controls and why it stays `.TRUE.` in `mek_nofld`.

## 9. Run the three new experiments

**How do separate experiments keep their results apart?**

Each script writes only into its own folder, so the results of Default (`mek_default`) stay in place. Run the three new scripts one after another:

```bash
cd "${cmf_root}"
cd tutorial/tutorial02-mekong_netcdf_4exp
bash mek_nobif.sh
bash mek_kine.sh
bash mek_nofld.sh
```

<details>
<summary>Expected output</summary>

```text
[SUCCESS] mek_nofld completed for 2000-2003.
Results: .../tutorial/tutorial02-mekong_netcdf_4exp/out/mek_nofld
```

</details>

<br>

Each script ends with the two lines in the box, with its own `PROJ`: all four years finished, and `Results:` gives the experiment's own folder.

**Check the result — the new output folders**

List the experiment folders under the Tutorial02 `out/` folder, then go into `mek_nobif/` and list it.

<details>
<summary>Check your answer</summary>

```bash
cd "${cmf_root}"
cd tutorial/tutorial02-mekong_netcdf_4exp/out
pwd
ls -lhF
cd mek_nobif
pwd
ls -lhF
```

You should see, among others:

```text
out/
├── mek_default/
├── mek_kine/
├── mek_nobif/
│   ├── log_CaMa_2000.txt
│   ├── ...
│   ├── o_outflw2000.nc
│   ├── o_outflw2001.nc
│   ├── ...
│   ├── restart2001010100.nc
│   ├── restart2002010100.nc
│   └── ...
└── mek_nofld/
```

`mek_nobif/` has no `o_pthflw` files, because you removed `pthflw` from `CVARSOUT` in Section 6.

</details>

<br>

**Troubleshooting:** [Run stops in 2000](Tutorial02_Appendices/troubleshooting.md#run-stops-in-2000) · [Run keeps repeating 2000](Tutorial02_Appendices/troubleshooting.md#run-keeps-repeating-2000)

### Learning Check

- [ ] I can list the four experiment folders under `out/` and say which `PROJ` created each.
- [ ] I can explain how the files in `out/mek_nobif/` show that my `CVARSOUT` change worked.

**Part A is complete.** Continue with [Part B: draw and read the figures](Tutorial_02_Manual_Part_B.md).
