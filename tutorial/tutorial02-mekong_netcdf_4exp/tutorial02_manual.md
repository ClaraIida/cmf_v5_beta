# Tutorial02 Part A: Run the four experiments

In this tutorial you run CaMa-Flood v5 over the Mekong basin for four years (2000–2003), passing the model state from one year to the next. You create three new experiments by copying and editing the provided Default experiment (`mek_default`), run all four, and compare the results in figures.

By the end of Tutorial02 you will be able to:

- create the three experiments yourself (No Bifurcation, Kinematic Wave, No Floodplain) by copying the Default script and changing a few settings;
- find where each run reads its river map and runoff (water draining off the land), and where it writes its results;
- run all four experiments for 2000–2003;
- compare them in figures: daily discharge at six sites, and each experiment's largest daily discharge in 2001 across the basin, with the differences between neighboring experiments;
- read the river-network maps to see how the model links grid cells into rivers;
- say what the figures show about the model, and what they cannot show about the real rivers.

Tutorial02 has two parts, with one set of section numbers running through both:

- **Part A: Run the four experiments** (this file)
  - [0. The four experiments](#0-the-four-experiments)
  - [1. Prepare the NetCDF executable and Python environment](#1-prepare-the-netcdf-executable-and-python-environment)
  - [2. Locate the NetCDF inputs](#2-locate-the-netcdf-inputs)
  - [3. Read the Default experiment](#3-read-the-default-experiment)
  - [4. Run Default for 2000–2003](#4-run-default-for-20002003)
  - [5. Create the No Bifurcation experiment](#5-create-the-no-bifurcation-experiment)
  - [6. Create the Kinematic Wave experiment](#6-create-the-kinematic-wave-experiment)
  - [7. Create the No Floodplain experiment](#7-create-the-no-floodplain-experiment)
  - [8. Run the three new experiments](#8-run-the-three-new-experiments)
- **Part B: Draw and read the figures** ([`tutorial02_results.md`](tutorial02_results.md)); start it once your experiments have finished
  - [9. The figure scripts and your setup](tutorial02_results.md#9-the-figure-scripts-and-your-setup)
  - [10. Read the drainage area and river network (Figures 1a–1b)](tutorial02_results.md#10-read-the-drainage-area-and-river-network-figures-1a1b)
  - [11. Read the outlets, bifurcations and catchments (Figures 1c–1d)](tutorial02_results.md#11-read-the-outlets-bifurcations-and-catchments-figures-1c1d)
  - [12. Compare the spin-up year (Figure 2)](tutorial02_results.md#12-compare-the-spin-up-year-figure-2)
  - [13. Extract discharge at one site](tutorial02_results.md#13-extract-discharge-at-one-site)
  - [14. Compare discharge at six sites (Figure 3)](tutorial02_results.md#14-compare-discharge-at-six-sites-figure-3)
  - [15. Compare annual maximum discharge (Figure 4)](tutorial02_results.md#15-compare-annual-maximum-discharge-figure-4)
  - [16. Summary and open questions](tutorial02_results.md#16-summary-and-open-questions)

Technical terms are explained in plain words in the [glossary](#appendix-terms-used-in-tutorial02) at the end of this part.

All results are **simulated**. No observed discharge is used; the comparisons show how the model responds to its settings, not how accurate it is.

> **Draft status.** Blocks marked `[EXPECTED OUTPUT — to be captured from a real run]` will be replaced with real terminal output once the workflow has been run. Do not treat them as output you should see.

In expected output, `...` marks lines left out, or parts that differ on your computer, such as your repository path, user name, and dates and times.

## 0. The four experiments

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

## 1. Prepare the NetCDF executable and Python environment

**What does Tutorial02 need that Tutorial01 did not?**

- **A NetCDF-enabled executable (model program).** Tutorial01's `src_main/MAIN_cmf` reads and writes Binary files. Tutorial02 reads NetCDF (a common gridded-data file format) maps and runoff and writes NetCDF output, so it uses `out/bin/MAIN_cmf_netcdf`. The experiment scripts copy it into each experiment's folder before running.
- **A Python environment** for the figures. Tutorial01 made it optional, and you may have answered `n`.

### 1.1 Build the NetCDF executable

The build script compiles a separate copy of the model source with NetCDF support and saves it as `out/bin/MAIN_cmf_netcdf`; Tutorial01's `src_main/MAIN_cmf` is not changed. It uses your `config/Mkinclude` from Tutorial01 and the NetCDF-Fortran library that `s01-setup_fortran.sh` checked.

```bash
cd "${cmf_root}"
cd gosh_test
bash compile_netcdf.sh
```

#### Expected output

```text
[STEP 1/3] Copy v5 sources into an isolated temporary build directory.
[STEP 2/3] Compile with NetCDF support.
...
[STEP 3/3] Install the separate executable at .../out/bin/MAIN_cmf_netcdf.
[SUCCESS] NetCDF-enabled executable built: .../out/bin/MAIN_cmf_netcdf
```

The final `[SUCCESS]` line shows the build worked.

**Check the result**

The `[SUCCESS]` line names the folder the executable went to. Go to `out/bin/` under the repository root and list it.

<details>
<summary>Check your answer</summary>

```bash
cd "${cmf_root}"
cd out/bin
pwd
ls -lhF
```

You should see `MAIN_cmf_netcdf*`; the `*` marks an executable.

</details>

<br>

**Troubleshooting**

<details>
<summary>Build shows <code>Warning: Unused module variable</code> lines</summary>

These warnings are normal and do not stop the build; what matters is the final `[SUCCESS]` line.

</details>

<details>
<summary>Build error: <code>config/Mkinclude</code> is missing</summary>

If `compile_netcdf.sh` stops straight away with this message, `config/Mkinclude` is missing:

```text
ERROR: v5 build configuration is missing: .../config/Mkinclude
Run ./s01-setup_fortran.sh, then copy ./Mkinclude to config/Mkinclude.
```

A fresh checkout never includes `config/Mkinclude`, because it describes your own computer. Repeat the Tutorial01 step it names, then build again.

</details>

### 1.2 Set up Python

```bash
cd "${cmf_root}"
bash s02-python_setup.sh
```

At `Create/update .venv and install requirements? [Y/n]:` answer `y`. The script installs the required packages, including the bundled `cmf_colormap` used by Figure 4, into `.venv/` inside the repository; your system Python is not changed.

#### Expected output

```text
Create/update .venv and install requirements? [Y/n]: y

[STEP 1/3] Create the repository-local virtual environment.
[STEP 2/3] Install requirements into .venv.
...
[STEP 3/3] Install CMF Colormaps into .venv in editable mode.
...
[SUCCESS] Python environment ready.
```

If `.venv` already exists, step 1 says `Reuse the validated repository-local virtual environment.` and step 2 mostly prints `Requirement already satisfied`. After `[SUCCESS]`, a box shows the `source .venv/bin/activate` command used next.

Activate the environment:

```bash
source .venv/bin/activate
```

#### Expected output

```text
(.venv) ...$
```

Your prompt usually starts with `(.venv)`, and every Python command in Tutorial02 needs it. Like `cmf_root`, it lasts only for this terminal: in a new one, run `source .venv/bin/activate` again from the repository root. If you manage Python another way, see the [Tutorial02 README](README.md#existing-python-environment).

### Learning Check

- [ ] I can get a new terminal ready for Tutorial02 (set `cmf_root`, activate `.venv`).
- [ ] I can say which executable Tutorial02 runs, where it is, and why it differs from Tutorial01's.

## 2. Locate the NetCDF inputs

**Which map, runoff, and input-matrix files does this experiment read?**

The river map is Tutorial01's, now read as individual NetCDF files; runoff is one NetCDF file per year; the runoff-to-map pair is the same as in Tutorial01. `mek_default.sh` points to all three:

```text
MAPDIR="${CMF_BASE}/map/mekong_15min"
MAP_NETCDF_DIR="${MAPDIR}/netcdf"
RUNOFF_DIR="${CMF_BASE}/inp/test-mek_1deg_nc"
INPDIM="${MAPDIR}/inpdim_test-mek_1deg.txt"
INPMAT="${MAPDIR}/inpmat_test-mek_1deg.bin"
```

`CMF_BASE` is the repository root, the same place as `${cmf_root}`.

**Find the input folders**

Starting from `${cmf_root}`, go to each folder below, check where you are with `pwd`, and list it with `ls -lhF`:

- `map/mekong_15min/netcdf/`
- `inp/test-mek_1deg_nc/`
- `map/mekong_15min/`

<details>
<summary>Check your answer</summary>

```bash
cd "${cmf_root}"
cd map/mekong_15min/netcdf
pwd
ls -lhF
cd "${cmf_root}"
cd inp/test-mek_1deg_nc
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
│   └── test-mek_1deg_nc/
│       ├── runoff2000.nc
│       ├── ...
│       ├── runoff2003.nc
│       └── ...
└── map/
    └── mekong_15min/
        ├── inpdim_test-mek_1deg.txt
        ├── inpmat_test-mek_1deg.bin
        ├── ...
        └── netcdf/
            ├── bifprm.nc
            ├── nextxy_noedge.nc
            ├── rivhgt.nc
            └── ...
```

</details>

### 2.1 The nine map files

Each model run reads the same nine files from `map/mekong_15min/netcdf/`, one for each property CaMa-Flood always needs to route water. Each is named on its own line of the namelist (the model's list of settings) in `mek_default.sh`:

| What the model needs | Namelist setting | File |
| --- | --- | --- |
| Where water goes: the next cell downstream | `CNEXTXY` | `nextxy_noedge.nc` |
| Catchment area (m²) | `CGRAREA` | `ctmare.nc` |
| River length inside the catchment (m) | `CRIVLEN` | `rivlen.nc` |
| Distance to the next catchment downstream (m) | `CNXTDST` | `nxtdst.nc` |
| Height of the channel top (m) | `CELEVTN` | `elevtn.nc` |
| River width (m) | `CRIVWTH` | `rivwth_merit.nc` |
| River channel depth (m) | `CRIVHGT` | `rivhgt.nc` |
| Channel roughness, which slows the flow | `CRIVMAN` | `rivman.nc` |
| Floodplain shape: how water spreads once the channel is full | `CFLDHGT` | `fldhgt.nc` |

The other files in the folder are optional. `bifprm.nc` lists the bifurcation paths, extra channels where river water can split. The script always names it (`CPTHOUT`), but the model reads it only when bifurcation is switched on; you will see that switch in Section 3. `uparea.nc` and `lonlat.nc` are used by the figure scripts.

### 2.2 Runoff

Tutorial02 uses `runoff2000.nc` to `runoff2003.nc`, the same daily runoff as Tutorial01 converted to NetCDF, one file per year. A NetCDF file describes its own contents; with `.venv` active, print a summary of each of the four files:

```bash
cd "${cmf_root}"
python - <<'EOF'
from netCDF4 import Dataset, num2date
for year in (2000, 2001, 2002, 2003):
    with Dataset(f"inp/test-mek_1deg_nc/runoff{year}.nc") as f:
        v = f.variables["runoff"]
        t = f.variables["time"]
        dates = num2date(t[:], t.units, t.calendar)
        print(f"runoff{year}.nc", v.dimensions, v.shape, v.units)
        print("    first:", dates[0], " last:", dates[-1])
EOF
```

#### Expected output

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

One file per year of daily runoff (`mm day-1`) on a 30 × 20 grid, with 366 days in the leap year 2000; the model reads the file for the year it runs.

### 2.3 Runoff-to-map files

The runoff grid (20 × 30 cells, 1 degree each) and the river map (80 × 120 cells, 0.25 degrees each, with catchments shaped by the terrain) do not line up, so two files connect them:

- **`inpdim_test-mek_1deg.txt`**: a short text file describing the pairing: both grid sizes, their shared edges, how many runoff cells can feed one catchment (`input num`), and the matrix filename.
- **`inpmat_test-mek_1deg.bin`**: the **input matrix**. For each catchment it stores up to 4 overlapping runoff cells and their overlap areas. Every day the model multiplies each runoff depth by its overlap area and adds them up, giving the water entering that catchment (`LINTERP = .TRUE.`, `CINPMAT`). Without it, no runoff reaches the rivers.
- **Both** belong to this map and runoff grid, recorded in the name `test-mek_1deg`; a different runoff dataset or map needs a different pair. Tutorial02 reuses Tutorial01's pair because only the runoff file format changed, not its grid ([Tutorial01 Section 7](../tutorial01-get_started/manual_tutorial01-get_started.md#7-inspect-runoff-to-map-mapping)).

Look inside the descriptor:

```bash
cd "${cmf_root}"
cat map/mekong_15min/inpdim_test-mek_1deg.txt
```

#### Expected output

```text
        80     !! nXX
       120     !! nYY
        10     !! floodplain layer
        20     !! input nXX
        30     !! input nYY
         4     !! input num
inpmat_test-mek_1deg.bin
      90.000     !! west  edge
     110.000     !! east  edge
      35.000     !! north edge
       5.000     !! south edge
```

`nXX`/`nYY` give the river map's size, `input nXX`/`input nYY` the runoff grid's, and `input num` the maximum of 4 runoff cells per catchment.

### Learning Check

- [ ] I can say which runoff files in `inp/test-mek_1deg_nc/` the four-year run uses, and which ones in that folder it does not use.
- [ ] I can name the map file that lists the bifurcation paths, and say when the model reads it.
- [ ] Using the grid sizes in `inpdim_test-mek_1deg.txt`, I can explain why runoff needs `inpmat_test-mek_1deg.bin` to reach the river map.

## 3. Read the Default experiment

**Where are the settings that define an experiment, and what does each switch control?**

Default (`mek_default`) is defined by a single script. Open `tutorial/tutorial02-mekong_netcdf_4exp/mek_default.sh` in a plain-text editor such as `nano`, without saving changes. The user-settings block is at the top:

```text
# User settings
# ----------------------------------------------------------------------
PROJ="mek_default"                 # Experiment name and output directory.
START_YEAR=2000                # First calendar year (spin-up).
END_YEAR=2003                  # Last calendar year; exclusive model end is January 1, 2004.
OMP_NUM_THREADS=4              # OpenMP threads for this non-MPI sample.
DT=600                         # Model timestep [s].
LKINE=".FALSE."              # TRUE: Kinematic Wave; FALSE: Local Inertial routing.
LFPLAIN=".TRUE."            # TRUE: include floodplain storage representation.
LPTHOUT=".TRUE."           # TRUE: activate bifurcation routing.
LDAMOUT=".FALSE."               # TRUE: enable reservoir operation.
LFLDOUT=".TRUE."                # TRUE: enable high-water channel flow.
LSLPMIX=".FALSE."               # TRUE: use mixed kinematic/local-inertial routing.
LADPSTP=".TRUE."           # TRUE: adaptive timestep; FALSE: fixed DT.

# ----------------------------------------------------------------------
# User settings end here. Input paths and annual execution follow.
```

Four switches define the four experiments:

| Switch | In Default (`mek_default`) | What it controls | Type |
| --- | --- | --- | --- |
| `LKINE` | `.FALSE.` | Routing equation. `.FALSE.` is Local Inertial, which accounts for water-surface slope and can produce reverse flow (water flowing upstream); `.TRUE.` is Kinematic Wave, a simpler equation that keeps the slope positive, so it is not expected to represent reverse flow in the same way. | physical (what the model includes) |
| `LPTHOUT` | `.TRUE.` | Bifurcation flow: extra paths, read from `bifprm.nc`, that let water split between channels or spread overland. | physical (what the model includes) |
| `LFPLAIN` | `.TRUE.` | Floodplain storage: whether water can spread from the channel onto a floodplain. | physical (what the model includes) |
| `LADPSTP` | `.TRUE.` | Adaptive timestep: the model shortens its step when flow is fast. It does not add or remove anything in the river. | numerical (how the time step is chosen) |

`LFLDOUT` looks similar to `LFPLAIN` but controls water flowing across the floodplain, not floodplain storage; it stays `.TRUE.` in all four experiments.

Below the separator the script sets paths and writes a complete model namelist for each year. Two path lines matter:

```text
RUNDIR="${SCRIPT_DIR}/out/${PROJ}"
EXEC_CMF="${CMF_BASE}/out/bin/MAIN_cmf_netcdf"
```

`RUNDIR` is where results go. Only `PROJ` changes it, so a different `PROJ` keeps a different experiment's results apart. Inside the namelist, `LMAPCDF`, `CROFFREQ`, `LOUTCDF`, and `LRESTCDF` select NetCDF maps, yearly runoff files, NetCDF output, and NetCDF Restarts (starting states for the next year). One line of the namelist that `mek_default.sh` writes, which you will change in Section 5:

```text
CVARSOUT = "outflw,pthflw"   ! Daily means: grid discharge and bifurcation-path discharge [m3/s].
```

`CVARSOUT` lists what the model saves: river discharge (`outflw`) and the discharge along bifurcation paths (`pthflw`).

`DT=600` is the model's timestep: it moves the water forward 600 seconds (10 minutes) at a time. With adaptive stepping on (`LADPSTP=".TRUE."`), the model takes smaller steps when the water is moving fast; with it off, it always takes 10-minute steps.

> **Open question — timestep.** All four experiments finish without any errors. Does that mean a 10-minute step is right for all of them?
>
> <details>
> <summary>Think about it, then open</summary>
>
> Not necessarily: a run that finishes shows the model worked, not that its answers are accurate, and a step that is too long can distort results without an error.
>
> The Kinematic Wave experiment (`mek_kine`) and No Floodplain (`mek_nofld`) always take 10-minute steps, so in Part B some of the difference between No Bifurcation (`mek_nobif`) and the Kinematic Wave experiment may come from the time step.
>
> Whether 10 minutes is short enough is still an open question.
>
> </details>

### Learning Check

- [ ] I can find `LKINE`, `LFPLAIN`, `LPTHOUT`, `LADPSTP`, and `CVARSOUT` in `mek_default.sh` and give the value of each.
- [ ] I can say which of those four switches is a numerical setting (how the time step is chosen) rather than a physical one.
- [ ] I can explain how `PROJ` decides where an experiment's results go, using the `RUNDIR` line.

## 4. Run Default for 2000–2003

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

#### Expected output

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

Each year prints a block like this one for 2003, where `Exit status: 0` means the year ran without an error and `[SUCCESS]` names its discharge (`o_outflw`) and bifurcation-path discharge (`o_pthflw`) files. The last two lines confirm all four years finished and give the output folder.

**Find the output folder**

The run's last line, `Results: ...`, prints the folder, but you will often need to find an experiment's output without it. Work it out from the script. In Section 3 you saw:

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
├── o_outflw2000.nc
├── ...
├── o_outflw2003.nc
├── restart2001010100.nc
├── ...
└── restart2004010100.nc
```

</details>

<br>

There are two `out/` folders: `${cmf_root}/out/bin/` holds the executable, and each experiment's results are in the Tutorial02 folder's `out/`.

Every year has its own `o_outflw` file, namelist, and log; that is `COUTTAG` at work. `restart2001010100.nc` is the state at the end of the 2000 run. The logs are too long to read through, so use `grep`, which prints only the lines that contain a given text. From inside `out/mek_default/`:

```bash
grep "NetCDF Restart file" log_CaMa_2001.txt
```

#### Expected output

```text
 RESTART_UTIL_OPEN_READ_CDF: NetCDF Restart file: .../out/mek_default/restart2001010100.nc
```

The 2001 run starts from the Restart file that the 2000 run wrote:

```text
2000 run  --writes-->  restart2001010100.nc  --read by-->  2001 run
```

Try the same command on the other logs: the 2002 and 2003 logs name `restart2002010100.nc` and `restart2003010100.nc`, and `log_CaMa_2000.txt` prints nothing, because 2000 started cold (the spin-up year).

### 4.1 Timestamps in the output

Each output record is a daily mean, stamped at the **end** of the day it averages. The first record in `o_outflw2000.nc` is stamped 2000-01-02 00:00 but represents 1 January 2000; the last is stamped 2001-01-01 00:00 and represents 31 December 2000. With `.venv` active:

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

#### Expected output

```text
records: 366
first: 2000-01-02 00:00:00  last: 2001-01-01 00:00:00
```

Each of the 366 daily records is stamped at the end of the day it averages: the first (2 January) holds 1 January's mean, and the last (1 January 2001) holds 31 December's.

### Learning Check

- [ ] I can explain why the 2003 run does not start from scratch, and name the file that carries its starting state.
- [ ] Starting from the repository root, I can go to `tutorial/tutorial02-mekong_netcdf_4exp/out/mek_default/` and point to the 2001 discharge file and the 2001 log.
- [ ] I can say which day the first record of `o_outflw2000.nc` represents, and why it is stamped 2000-01-02.

## 5. Create the No Bifurcation experiment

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

   **Why this line too?** `pthflw` is discharge along bifurcation paths, which do not exist when `LPTHOUT=".FALSE."`, so the model stops before it runs and writes the reason to `log_CaMa.txt` (see Troubleshooting in Section 8). `CVARSOUT` is below the user settings because only the most often changed settings are at the top; after changing a switch, check that nothing further down depends on it.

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

**Check the result**

Save the file and compare it with `mek_default.sh`:

```bash
diff mek_default.sh mek_nobif.sh
```

`diff` (short for difference) prints only the lines that differ between the two files. `<` lines are from `mek_default.sh`, `>` lines from your copy, and `12c12` means line 12 changed; spacing before a `#` comment does not matter.

Which lines did you change, and which of those changes are required? Then open the box to compare.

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
143c143
< CVARSOUT = "outflw,pthflw"   ! Daily means: grid discharge and bifurcation-path discharge [m3/s].
---
> CVARSOUT = "outflw"          ! Daily mean river/floodplain discharge [m3/s].
170,171c170,171
<     printf '[SUCCESS] %s %s complete: %s/o_outflw%s.nc and %s/o_pthflw%s.nc\n' \
<         "$PROJ" "$YEAR" "$RUNDIR" "$YEAR" "$RUNDIR" "$YEAR"
---
>     printf '[SUCCESS] %s %s complete: %s/o_outflw%s.nc\n' \
>         "$PROJ" "$YEAR" "$RUNDIR" "$YEAR"
```

Lines 12 (`PROJ`), 19 (`LPTHOUT`), and 143 (`CVARSOUT`) are required; lines 2 and 170–171 are recommended. An extra or missing difference means an accidental or missed edit.

</details>

### Learning Check

- [ ] I can tell from my comparison whether I made an accidental edit.
- [ ] I can say what happens if `pthflw` stays in `CVARSOUT` with `LPTHOUT=".FALSE."`, and which file explains why.
- [ ] I can explain why I make `mek_nobif.sh` as a copy instead of editing `mek_default.sh`.

## 6. Create the Kinematic Wave experiment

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

2. Below `User settings end here`, remove `pthflw` from `CVARSOUT` (line 143), as in Section 5:

   ```text
   CVARSOUT = "outflw"          ! Daily mean river/floodplain discharge [m3/s].
   ```

**Recommended:**

3. Name `mek_kine` in the header comment, and change the success message as in Section 5, step 4 (keep `YEAR=$NEXT_YEAR`).

**Check the result**

Save the file and compare it with `mek_default.sh`:

```bash
diff mek_default.sh mek_kine.sh
```

Which experiment switches did you change, and on which lines? Then open the box to compare.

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
143c143
< CVARSOUT = "outflw,pthflw"   ! Daily means: grid discharge and bifurcation-path discharge [m3/s].
---
> CVARSOUT = "outflw"          ! Daily mean river/floodplain discharge [m3/s].
170,171c170,171
<     printf '[SUCCESS] %s %s complete: %s/o_outflw%s.nc and %s/o_pthflw%s.nc\n' \
<         "$PROJ" "$YEAR" "$RUNDIR" "$YEAR" "$RUNDIR" "$YEAR"
---
>     printf '[SUCCESS] %s %s complete: %s/o_outflw%s.nc\n' \
>         "$PROJ" "$YEAR" "$RUNDIR" "$YEAR"
```

The switches are `LKINE` (line 17), `LPTHOUT` (line 19), and `LADPSTP` (line 23). The other lines are `PROJ` (12), `CVARSOUT` (143), the header (2), and the success message (170–171), as in Section 5.

</details>

<br>

The Kinematic Wave experiment differs from No Bifurcation in both `LKINE` and `LADPSTP`, so comparing them does not isolate the routing equation.

### Learning Check

- [ ] I can list the four user settings that differ between `mek_kine.sh` and `mek_default.sh`, and say why `LPTHOUT` must be `.FALSE.`.

## 7. Create the No Floodplain experiment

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

2. Below `User settings end here`, remove `pthflw` from `CVARSOUT` (line 143), as in Section 5:

   ```text
   CVARSOUT = "outflw"          ! Daily mean river/floodplain discharge [m3/s].
   ```

**Recommended:**

3. Name `mek_nofld` in the header comment, and change the success message as in Section 5, step 4 (keep `YEAR=$NEXT_YEAR`).

Leave `LFLDOUT=".TRUE."`: it controls water flowing across the floodplain, which is separate from floodplain storage (`LFPLAIN`).

**Check the result**

Save the file and compare it with `mek_default.sh`:

```bash
diff mek_default.sh mek_nofld.sh
```

Which switches did you change, and which one is different from the Kinematic Wave experiment? Then open the box to compare.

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
143c143
< CVARSOUT = "outflw,pthflw"   ! Daily means: grid discharge and bifurcation-path discharge [m3/s].
---
> CVARSOUT = "outflw"          ! Daily mean river/floodplain discharge [m3/s].
170,171c170,171
<     printf '[SUCCESS] %s %s complete: %s/o_outflw%s.nc and %s/o_pthflw%s.nc\n' \
<         "$PROJ" "$YEAR" "$RUNDIR" "$YEAR" "$RUNDIR" "$YEAR"
---
>     printf '[SUCCESS] %s %s complete: %s/o_outflw%s.nc\n' \
>         "$PROJ" "$YEAR" "$RUNDIR" "$YEAR"
```

The switches are `LKINE`, `LFPLAIN`, and `LPTHOUT` (`17,19c17,19` means lines 17 to 19 changed) and `LADPSTP` (line 23). Only `LFPLAIN` is different from the Kinematic Wave experiment. The other lines are `PROJ` (12), `CVARSOUT` (143), the header (2), and the success message (170–171), as in Section 5.

</details>

<br>

Because `LFPLAIN` is the only setting that differs from the Kinematic Wave experiment, comparing the two isolates floodplain storage.

### Learning Check

- [ ] I can explain what happens to high water in `mek_kine.sh` that does not happen in `mek_nofld.sh`.
- [ ] I can say what `LFLDOUT` controls and why it stays `.TRUE.` in `mek_nofld`.

## 8. Run the three new experiments

**How do separate experiments keep their results apart?**

Each script writes only into its own folder, so the results of Default (`mek_default`) stay in place. Run the three new scripts one after another:

```bash
cd "${cmf_root}"
cd tutorial/tutorial02-mekong_netcdf_4exp
bash mek_nobif.sh
bash mek_kine.sh
bash mek_nofld.sh
```

#### Expected output

```text
[SUCCESS] mek_nofld completed for 2000-2003.
Results: .../tutorial/tutorial02-mekong_netcdf_4exp/out/mek_nofld
```

Each script ends with these two lines, with its own `PROJ`: all four years finished, and `Results:` gives the experiment's own folder.

**Check the result**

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

`mek_nobif/` has no `o_pthflw` files, because you removed `pthflw` from `CVARSOUT` in Section 5.

</details>

<br>

**Troubleshooting**

<details>
<summary>Run stops in 2000</summary>

If you set `LPTHOUT=".FALSE."` but did not change `CVARSOUT`, the run stops at the start of 2000:

```text
[STEP] Configure and run 2000
...
Exit status: 9
[ERROR] mek_kine failed in year 2000; see .../out/mek_kine/console_2000.log
```

`console_2000.log` only says `STOP 9`. The reason is in the model log `out/<PROJ>/log_CaMa.txt`:

```text
 CMF::OUTPUT_INIT: ERROR: pthflw requires LPTHOUT=.TRUE.
```

Fix `CVARSOUT` in that script (Section 5) and run it again; your other experiments are not affected.

</details>

<details>
<summary>Run keeps repeating 2000</summary>

If the script prints the 2000 step and its success message again and again, the `YEAR=$NEXT_YEAR` line under the success message was deleted, so the run never moves on to 2001.

Stop it with Ctrl+C, put `    YEAR=$NEXT_YEAR` back on the line after the two `printf` lines (Section 5, step 4), and check that your comparison with `mek_default.sh` ends with `170,171c170,171`. Then run the script again.

</details>

### Learning Check

- [ ] I can list the four experiment folders under `out/` and say which `PROJ` created each.
- [ ] I can explain how the files in `out/mek_nobif/` show that my `CVARSOUT` change worked.

**Part A is complete.** Continue with [Part B: draw and read the figures](tutorial02_results.md).

## Appendix: terms used in Tutorial02

Each term in plain words, in alphabetical order:

| Term | Meaning |
| --- | --- |
| Annual maximum discharge | The largest daily discharge at a place in one year, whichever way the water flows (Figure 4) |
| Bifurcation | A place where a river splits into two branches; in the model, an extra path that lets water leave a cell besides its main downstream link |
| Catchment (unit catchment) | The land whose water drains to one outlet; each model cell represents one |
| Cell (grid cell) | One 0.25-degree square of the model's regular grid |
| Cell center | The middle point of a cell; not the same place as its outlet |
| Channel bifurcation | A bifurcation that is a real side channel, carrying water even at normal flow |
| Cold start | Starting a run without a Restart file, from an artificial river state (2000 in this tutorial) |
| Discharge | The volume of water flowing past a point each second, in m³/s (`outflw`) |
| Downstream link | The connection from a cell to the cell its water flows into next (`nextxy`) |
| Floodplain storage | Land beside the river that holds water when the river overflows, like a basin that fills in a flood and drains back slowly |
| Headwater | A cell where a river begins, with no river flowing into it |
| Hydrograph | A graph of discharge through time at one place |
| Input matrix | The file that says how much of each runoff grid cell overlaps each catchment, so runoff reaches the rivers |
| Kinematic Wave | The simpler routing equation, in which water always flows downhill; not expected to represent reverse flow in the same way |
| Local Inertial | The default routing equation; it also uses the slope of the water surface, so it can simulate water flowing backwards |
| NetCDF | A common file format for gridded data that describes its own contents |
| Nonlocal (flexible) link | A downstream link to a cell that is not one of the eight cells around it |
| Outlet | The point where a catchment's river leaves it (`lonlat.nc`) |
| Overland bifurcation | A bifurcation that carries water only when the river rises and spreads across the land |
| Restart file | The river's state written at the end of one run, which the next run starts from, like a saved game |
| Reverse flow | Water flowing against its usual downstream direction; it shows as negative discharge |
| Routing equation | The rule the model uses to move water downstream through the river network |
| Runoff | Water draining off the land into the rivers; the model's input |
| Spin-up | The first year (2000), while the model's rivers fill up from an artificial start |
| Time step | How far the model moves the water forward in one calculation (10 minutes); an adaptive time step is shortened when the water moves fast |
| Upstream area (`uparea`) | The area of all the land upstream of a cell; it adds up as rivers join |

