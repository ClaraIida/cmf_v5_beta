# Tutorial03: Deepen the river channels and compare two runs

**Status:** checked against repository; drafted for researcher approval, 2026-12-03, approval pending

Learners make a copy of the Mekong river map in which every river channel is 3 m deeper, run the model for 2000 with the original map (Control) and with the deeper map (Deep Channel), and compare discharge, water depth, water-surface elevation, and flooding between the two runs. This is a model sensitivity experiment: it shows how the model responds to deeper channels, not how accurate the model is. No observations are used.

## 0. Starting state and prerequisites

| Requirement | How to check it | Where it comes from |
| --- | --- | --- |
| Model executable `src_main/MAIN_cmf`, built with NetCDF | `ls -l src_main/MAIN_cmf` lists the file | Phase 0 of the Tutorial Development Guide; root `README.md` "Getting Started for Developers" |
| Python environment `.venv/` with `netCDF4`, `xarray`, `pandas`, `matplotlib` | `.venv/bin/python -c "import netCDF4, xarray, pandas, matplotlib"` prints nothing | `./s02-python_setup.sh` (root `README.md`) |
| Fortran compiler `gfortran`, for the downscaler | `gfortran --version` | Build guide, `config/README.md` |
| Shared Mekong map, NetCDF layers | `ls map/mekong_15min/netcdf/rivhgt.nc` | Repository |
| Shared runoff for 2000 and its input matrix | `ls inp/repo-mek_1deg/runoff2000.nc map/mekong_15min/inpmat_repo-mek_1deg.bin` | Repository |
| One-minute map layers for downscaling | `ls map/mekong_15min/1min/1min.catmxy.bin` | Repository |

## 1. Purpose and learning outcomes

By the end, learners should be able to:

1. Explain how the map tools set each river channel's depth, using the channel formula in `map/tools/script_params/s01-channel_params.sh`.
2. Create a Deep Channel map in which every river channel is 3 m deeper, without changing the shared map.
3. Create the Deep Channel experiment from the Control script by changing two lines, and show that the two runs differ only in the channel-depth map.
4. Explain why the water surface drops by less than 3 m where the water gets deeper, using `sfcelv = elevtn − rivhgt + rivdph` and the three sites' time series.
5. Compare flooding in the two runs as flooded area over the delta study area and on the one-minute map, and state what the results cannot show.

| Outcome | Learner activity (1.1) | How the learner checks it |
| --- | --- | --- |
| 1 | Reading the formula and the map summary (no file created) | Explains why most cells have a depth of exactly 1 m |
| 2 | Activity 1 | The script's `[CHECK]` lines: +3.0 m on every river cell, shared map checksum unchanged |
| 3 | Activity 2 | `diff` of the two scripts shows only lines 19–20; `diff` of the two namelists shows only `CRIVHGT`, `CRESTDIR`, `COUTDIR` |
| 4 | Running both experiments and the analysis | Uses printed values at Phnom Penh: surface change = depth change − 3 m |
| 5 | Running the analysis, downscaling, and figure scripts | Reads the flooded areas from the printed values and Figures 4 and 6 |

### 1.1 Required learner activities

| | Activity 1: Deep Channel map | Activity 2: Deep Channel experiment |
| --- | --- | --- |
| Starting material (present at start) | `s01_prepare_map.py` with `RIVHGT_INCREMENT_M = 0.0` on line 19; it stops with a message until the value is 3.0 | `s02_run_control.sh`, the Control experiment |
| Intentionally absent artifact | `input/map/rivhgt_deep.nc` | `s03_run_deep_channel.sh` |
| What the learner does | Changes line 19 to `RIVHGT_INCREMENT_M = 3.0` and runs the script | Copies `s02_run_control.sh` to `s03_run_deep_channel.sh` and changes line 19 to `PROJ="deep_channel"` and line 20 to `RIVHGT="$SCRIPT_DIR/input/map/rivhgt_deep.nc"` |
| Transferable skill | Change a map parameter in a tutorial-owned copy, leaving shared data unchanged | Create an isolated experiment that selects a modified map |
| Completion check | `[CHECK] +3.0 m on valid cells` and an unchanged source checksum | `diff` shows only lines 19–20; the run ends with `[SUCCESS] deep_channel completed` |

Complete reference solutions are kept in `design/reference/` and excluded from the learner package.

### 1.2 Questions the tutorial examines

- Does the water surface drop by the full 3 m everywhere?
- Does discharge change, and where?
- Does the flooded area become smaller, and in which months most?
- Does the one-minute map show less flooded land?

## 2. Experiment design

| Setting | Control (`control`) | Deep Channel (`deep_channel`) |
| --- | --- | --- |
| Channel depth (`CRIVHGT`) | `map/mekong_15min/netcdf/rivhgt.nc` | `input/map/rivhgt_deep.nc`: every river cell +3.0 m |
| Physics | Local Inertial (`LKINE = .FALSE.`), floodplains on, bifurcations on, adaptive time step | Same |
| Period and start | 2000-01-01 00:00 to 2001-01-01 00:00, cold start (`LRESTART = .FALSE.`) | Same |
| Forcing | `inp/repo-mek_1deg/runoff2000.nc` | Same |
| Output | `outflw`, `rivdph`, `sfcelv`, `fldfrc`, daily, NetCDF | Same |
| Script and output folder | `s02_run_control.sh` (provided), `out/control/` | `s03_run_deep_channel.sh` (learner-created), `out/deep_channel/` |

Reused configuration: the namelist written by `s02_run_control.sh`; the two experiments differ only in `PROJ` and `RIVHGT` (lines 19–20).

What the change does in the model (Verified):

- The river bed is set at `D2RIVELV = D2ELEVTN − D2RIVHGT` (`src_main/cmf_ctrl_maps_mod.F90:1066`): a deeper channel puts the bed 3 m lower.
- The channel holds `D2RIVSTOMAX = D2RIVLEN × D2RIVWTH × D2RIVHGT` before water spills onto the floodplain (`cmf_ctrl_maps_mod.F90:1061`, `cmf_calc_fldstg_mod.F90:53`): a deeper channel holds more water.
- The water surface is `D2SFCELV = D2RIVELV + D2RIVDPH` (`src_main/cmf_calc_outflw_mod.F90:45`), so `sfcelv = elevtn − rivhgt + rivdph`.

## 3. Domain and input data

### 3.1 Map

`map/mekong_15min/`: 0.25° grid, 80 × 120 cells (90.125°E–109.875°E, 5.125°N–34.875°N, cell centres), 6,566 river cells. NetCDF layers in `netcdf/` are read; nothing in `map/` is changed. Channel depth `rivhgt` (m) was made by `map/tools/script_params/s01-channel_params.sh` with `H = max(HMIN, HC × Q^HP + HO)`, `HC = 0.1`, `HP = 0.50`, `HO = 0.00`, `HMIN = 1.0 m`.

### 3.2 Forcing

`inp/repo-mek_1deg/runoff2000.nc`, variable `runoff` (mm day⁻¹), 1° grid, 366 daily records; mapped to catchments by `inpmat_repo-mek_1deg.bin`.

### 3.3 Period and initial state

2000-01-01 to 2001-01-01, both runs cold-started from the same artificial state. Early-January values include spin-up.

## 4. Outputs and analysis methods

### 4.1 Model output

| Variable | Meaning | Units | Interval mean or snapshot | Time-coordinate convention |
| --- | --- | --- | --- | --- |
| `outflw` | Discharge | m³/s | Interval mean | Interval end: 2000-01-02 00:00 is 1 January (`a01_analyze_outputs.py`) |
| `rivdph` | Water depth in the channel | m | Snapshot | Interval end |
| `sfcelv` | Water-surface elevation | m | Snapshot | Interval end |
| `fldfrc` | Flooded fraction of the catchment | 0–1 | Snapshot | Interval end |

### 4.2 Derived data

All written by `a01_analyze_outputs.py` to `out/analysis/`, so figures can be redrawn without recalculating:

- `provisional_sites.csv`: the model cell nearest each of three places (Vientiane, Phnom Penh, Can Tho).
- `event_selection.csv`: the flood day, the day of Control's highest water surface at the Phnom Penh cell.
- `provisional_timeseries.csv`: daily discharge, water depth, and water-surface elevation for both runs at the three cells.
- `provisional_flooded_area.csv`: daily flooded area (fraction × catchment area `ctmare`) summed over the cells whose centres lie in 104–108°E, 8–13°N.
- `difference_at_event.nc`: Deep Channel minus Control maps of the four variables on the flood day.
- `output_summary.csv`: minimum, mean, and maximum of each variable and difference.

`a02_downscale_event.sh` writes one-minute flood depth for the flood day to `out/downscaling/<run>/`, from `max(rivdph − rivhgt, 0)` (`prepare_downscale_input.py`), using the existing downscaler `etc/downscale_flddph/src/downscale_flddph_trib.F90` over 102–108°E, 9–15°N.

### 4.3 Figures

| Figure | Question it answers | Data it reads | Script |
| --- | --- | --- | --- |
| 1 | Where did the channels get deeper? | `rivhgt.nc`, `input/map/rivhgt_deep.nc` | `v01_plot_results.py` |
| 2 | What does the river look like in Control on the flood day? | `out/control/` | same |
| 3 | How do discharge, water depth, and surface change through the year at three places? | `provisional_timeseries.csv` | same |
| 4 | How much land floods in the delta study area in each run? | `out/*/o_fldfrc2000.nc`, `provisional_flooded_area.csv` | same |
| 5 | Where do the runs differ on the flood day? | `difference_at_event.nc` | same |
| 6 | What does flooding look like on a one-minute map? | `out/downscaling/*/flddph_1min_provisional.bin` | same |

## 5. Workflow, files, and deliverables

| Step | Script | Reads | Writes | Learner edits? |
| --- | --- | --- | --- | --- |
| 1 | `s01_prepare_map.py` | `map/mekong_15min/netcdf/rivhgt.nc` | `input/map/rivhgt_deep.nc` | Yes, line 19 |
| 2 | `s02_run_control.sh` | shared map, runoff, input matrix | `out/control/` | No |
| 3 | `s03_run_deep_channel.sh` (learner copy) | as step 2, with `input/map/rivhgt_deep.nc` | `out/deep_channel/` | Created by the learner |
| 4 | `a01_analyze_outputs.py` | `out/control/`, `out/deep_channel/`, `ctmare.nc` | `out/analysis/` | No |
| 5 | `a02_downscale_event.sh` (calls `prepare_downscale_input.py`) | `out/*/o_rivdph2000.nc`, both channel-depth maps, one-minute layers | `out/bin/`, `out/downscaling/` | No |
| 6 | `v01_plot_results.py` | the above | `out/figures/` | No |

Names fixed for this tutorial:

- Folder: `tutorial/tutorial03_deepen_river_channels/`
- Manual: `tutorial03_manual.md`
- Scripts: `s01_prepare_map.py`, `s02_run_control.sh`, `s03_run_deep_channel.sh` (learner-created), `a01_analyze_outputs.py`, `a02_downscale_event.sh`, `v01_plot_results.py`; helper `prepare_downscale_input.py`
- Inputs: learner-created `input/map/rivhgt_deep.nc` (listed in `.gitignore`)
- Experiments (`PROJ`, also the `out/<runname>/` folder): `control`, `deep_channel`
- Derived data: `out/analysis/`; learner figures: `out/figures/`

## 6. Scope and limits

- One region (the Mekong), one year (2000), cold start: early-January values include spin-up.
- No observations: results show the model's sensitivity to channel depth, not which run is closer to the real river.
- +3 m on every channel is a test of sensitivity, not a realistic dredging scenario.
- The three sites, the flood day, and the delta study area are provisional choices, made by simple rules in `a01_analyze_outputs.py`.
- The one-minute map spreads the coarse result over finer terrain; it is not a finer model run.

## Appendix A. Verification and open decisions

### A.1 Verification table

| Statement | Evidence (file, function, setting, or run) | Status |
| --- | --- | --- |
| Bed is `elevtn − rivhgt` | `src_main/cmf_ctrl_maps_mod.F90:1066` | Verified |
| Channel capacity is `rivlen × rivwth × rivhgt`; spill above it | `cmf_ctrl_maps_mod.F90:1061`, `cmf_calc_fldstg_mod.F90:53` | Verified |
| `sfcelv = rivelv + rivdph` | `src_main/cmf_calc_outflw_mod.F90:45` | Verified |
| Channel formula and constants | `map/tools/script_params/s01-channel_params.sh:28–32` | Verified |
| 6,566 river cells; 77% at the 1 m minimum | `rivhgt.nc`, run report (record 14) | Verified |
| Runs differ only in lines 19–20 | `design/reference/s03_run_deep_channel.sh` vs `s02_run_control.sh` | Verified |
| Output time stamps mark the interval end | `a01_analyze_outputs.py` (366 records, 2000-01-02 to 2001-01-01) | Verified |

### A.2 Open decisions

| # | Decision | Options and trade-offs | Blocks implementation? | Evidence that will settle it | Decided (date, choice) |
| --- | --- | --- | --- | --- | --- |
| 1 | How to deepen: edit the map, or set `HO = 3.0` in the formula | Map edit keeps shared data unchanged; `HO` would rewrite the shared map | Yes | — | 2026-12-03, map edit (drafted; researcher to confirm) |
| 2 | Site cells | Nearest river cell to each city; another rule may pick another branch | No | Figure 3 | 2026-12-03, keep nearest cell, labelled provisional (drafted) |
| 3 | Flood day | Control's highest water surface at the Phnom Penh cell | No | Figure 3 | 2026-12-03, keep, labelled provisional (drafted) |
| 4 | Delta study area | Cell centres in 104–108°E, 8–13°N | No | Figure 4 | 2026-12-03, keep, labelled provisional (drafted) |

### A.3 Execution evidence

`records/tutorial03_14_report_run_20261203.md`, `records/tutorial03_13_evidence_20261203/`.

## Appendix B. Learner package

Follows the learner-package table in the Tutorial Development Guide. Tutorial-specific entries:

| Included (provided files in `input/`) | Excluded (learner-created files in `input/`) |
| --- | --- |
| none (only `input/README.md`, `input/map/README.md`) | `input/map/rivhgt_deep.nc` |

External changes outside the tutorial folder: none. `a02_downscale_event.sh` compiles the existing downscaler into `out/bin/`.
