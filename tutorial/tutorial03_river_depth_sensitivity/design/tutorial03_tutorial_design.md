# Tutorial03: Deepen every river channel by 3 m and compare the river and floods

**Status:** approved for implementation, 2026-12-07, Clara

Learners see briefly how the river-depth map is made, make a copy in which every river channel of the Mekong is 3 m deeper, then copy the Original Channel run script and edit it into a Deep Channel experiment that selects the new map. Both experiments run for 2000 from a cold start. Learners compare discharge, water depth, and water surface elevation at three named river points from upstream to near the river mouth, the flooded area in the delta study area, and a high-resolution flood map on one flood day. This is a model sensitivity experiment: one map parameter changes, and nothing is compared with observations.

Provided starting material: the scripts and six figures in `design/provided/` (record 05). Phase 3 adapts them to this layout.

## 0. Starting state and prerequisites

Learners have done Tutorials 01 and 02 (record 03). What must exist:

| Requirement | How to check it | Where it comes from |
| --- | --- | --- |
| Model executable `src_main/MAIN_cmf`, built with NetCDF support | `ls -l src_main/MAIN_cmf` (Verified: present in this checkout). NetCDF support shows only when a run reads `.nc` maps (Blocked until the Phase 3 run) | [Tutorial 01](../../tutorial01-get_started/) is one way to get it |
| Python environment `.venv/`, switched on, with `numpy`, `pandas`, `xarray`, `netCDF4`, `matplotlib` | `source .venv/bin/activate` (Verified: all five import in `.venv`) | root `README.md` |
| Fortran compiler `gfortran` (the downscaler is compiled on first use) | `which gfortran` (Verified: present) | root `README.md` |
| Shared Mekong map `map/mekong_15min/` | `ls map/mekong_15min/netcdf/rivhgt.nc` (Verified) | repository |
| Shared runoff `inp/repo-mek_1deg/runoff2000.nc` | `ls inp/repo-mek_1deg/runoff2000.nc` (Verified) | repository |
| 1-minute map layers for the high-resolution flood map: `map/mekong_15min/1min/1min.{catmxy,flddif,rivwth,downxy}.bin` | `ls map/mekong_15min/1min/` (Verified: present) | repository |

## 1. Purpose and learning outcomes

By the end, learners should be able to:

1. Explain where the starting river depth of each channel comes from, using the map rule and the channel-depth figure.
2. Create a river-depth map 3 m deeper in every river cell, without changing the shared map.
3. Create the Deep Channel experiment by copying the Original Channel run script and editing its experiment name and river-depth file.
4. Check that the two experiments write to separate folders and differ only in the river-depth file.
5. Compare discharge, water depth, and water surface elevation at the three named points with the 3 m deepening, from upstream to near the river mouth.
6. Explain how deepening the channels changes the flooded area, using the delta-study-area and high-resolution flood figures.

| Outcome | Learner activity (1.1) | How the learner checks it |
| --- | --- | --- |
| 1 | Activity 1 (reading the rule before editing the map) | Exercise answer, compared with Figure 2 |
| 2 | Activity 1 | The script's printed `[SUCCESS]` and `[CHECK]` lines; `input/map/rivhgt_deep.nc` exists |
| 3 | Activity 2 | `diff s02_run_control.sh s03_run_deep_channel.sh` shows only `PROJ` and `RIVHGT` |
| 4 | Activity 2, then running both | `out/control/` and `out/deep_channel/` exist; `diff` of the two run scripts shows only `PROJ` and `RIVHGT` (the namelist comparison was removed, record 48) |
| 5 | Running the analysis and plotting scripts | Figures 3 and 5 appear in `out/figures/`; answers to the water-surface questions |
| 6 | Running the downscaling and plotting scripts | Figures 4, 6, and 7 appear in `out/figures/`; answers to the flooding questions |

### 1.1 Required learner activities

| | Activity 1 — make the deeper map | Activity 2 — make the Deep Channel experiment |
| --- | --- | --- |
| Starting material (present at start) | `s01_prepare_map.py` with `RIVHGT_INCREMENT_M = 0.0` (Verified: provided `s01-prepare_map.py` line 19; it raises "Edit RIVHGT_INCREMENT_M to 3.0…" until the value is 3.0); Proposed (record 17): before that stop, it prints a few values of the shared river-depth map, so learners see the map before they change it | `s02_run_control.sh` with `PROJ="control"` and `RIVHGT="$MAP_NC/rivhgt.nc"` in its user settings (Proposed: in the provided files these settings are in `run-experiment.sh`, which `s02-run_control.sh` only calls; Phase 3 merges them so the learner copies one file) |
| Intentionally absent artifact | `input/map/rivhgt_deep.nc` (Proposed: the provided script writes `map_modify/rivhgt_deep.nc`) | `s03_run_deep_channel.sh` |
| What the learner does | Changes `RIVHGT_INCREMENT_M` from 0.0 to 3.0 and runs the script | Copies `s02_run_control.sh` to `s03_run_deep_channel.sh`; sets `PROJ="deep_channel"` and `RIVHGT` to the new map |
| Transferable skill | Change a map parameter in a tutorial-owned copy, leaving shared data unchanged | Make an isolated experiment that differs from another in one setting |
| Completion check | `[SUCCESS] Wrote …/rivhgt_deep.nc` and `[CHECK] +3.0 m on valid cells; missing mask, grid, and dtype preserved.` (Verified: provided script lines 120–126); the script also checks that the shared file's checksum did not change | `diff` shows two changed lines; the run prints `[SUCCESS] deep_channel completed` (Verified: provided `run-experiment.sh`) |

Complete solutions are kept in `design/solutions/` and excluded from the learner package.

### 1.2 Questions the tutorial examines

Expectations to test, written as questions. They are not required results. In the researcher's words (record 02):

- Does the water surface drop by the full 3 m everywhere, or by more or less in some places?
- Does this change from upstream to near the river mouth?

## 2. Experiment design

| Setting | Original Channel (`control`) | Deep Channel (`deep_channel`) |
| --- | --- | --- |
| River depth (`RIVHGT` → namelist `CRIVHGT`) | `map/mekong_15min/netcdf/rivhgt.nc` (shared) | `input/map/rivhgt_deep.nc`: shared depth + 3.0 m in every river cell |
| River network (`CNEXTXY`) | `map/mekong_15min/netcdf/nextxy_noedge.nc`: 3,453 routed cells; river systems cut by the map edge are left out, the whole Mekong (1,079 cells) is kept (researcher decision, record 08; as in Tutorial 02's `mek_default.sh` line 110) | Same |
| Time step (`DT`) | 600 s, with adaptive stepping (`LADPSTP = .TRUE.`) (researcher decision, record 08; as in Tutorial 02's `mek_default.sh` line 16) | Same |
| Other physics | Floodplain on, bifurcation on, dams off, `PMANRIV = 0.03`, `PMANFLD = 0.10` (Verified: provided `run-experiment.sh` namelist; same values as `gosh_test/mek02-2year_netcdf.sh` lines 34–40) | Same |
| Period and start | 1 January 2000 00:00 to 1 January 2001 00:00; cold start, `LRESTART = .FALSE.` (Verified: provided namelist `&NSIMTIME`, `&NRUNVER`) | Same |
| Forcing | `inp/repo-mek_1deg/runoff2000.nc`, daily, `IFRQ_INP = 24` (Verified) | Same |
| Output | `outflw`, `rivdph`, `sfcelv`, `fldfrc`, daily (`IFRQ_OUT = 24`), NetCDF `o_<var>2000.nc` (Verified: provided `CVARSOUT`, `LOUTCDF`) | Same |
| Downstream boundary | No sea-level input: `LMEANSL` and `LSEALEV` default to `.FALSE.` and are not set (Verified: `src_main/cmf_ctrl_nmlist_mod.F90` lines 102–103) | Same |
| Script and output folder | `s02_run_control.sh`, `out/control/` | `s03_run_deep_channel.sh` (learner-created), `out/deep_channel/` |

Reused configuration: the maintained NetCDF sample `gosh_test/mek02-2year_netcdf.sh` (Verified: same map folder, runoff, input matrix, roughness, and switches). The tutorial has its own run script, because reading and editing a run script is the learner's task (guide, Section 6 exception). The provided `run-experiment.sh` differs from `mek02` in: one year instead of 2000–2001, a cold start for the only year, four output variables instead of eight, outputs in the tutorial's `out/<PROJ>/`, and two settings that can change results: the river network (`nextxy_noedge.nc` instead of `nextxy.nc`) and `DT` (600 s instead of 3600 s). These two follow Guide 01 and Tutorial 02's `mek_default.sh`, which learners have used (researcher decision, record 08). This departs from the guide's rule that a tutorial copy gives the same results as the maintained sample; the departure is recorded in record 08.

What the change does in the model (all Verified):

- The bank top of each channel is the map's `elevtn`; the channel bed is `elevtn − rivhgt` (`src_main/cmf_ctrl_maps_mod.F90` line 1066, `D2RIVELV = D2ELEVTN − D2RIVHGT`). Adding 3 m to `rivhgt` lowers the bed by 3 m and leaves the bank top where it is.
- The channel holds `rivlen × rivwth × rivhgt` of water before it spills onto the floodplain (`cmf_ctrl_maps_mod.F90` line 1061), so a 3 m deeper channel holds more water before flooding.
- The water surface elevation is the bed elevation plus the water depth (`sfcelv = rivelv + rivdph`; `src_main/cmf_calc_fldstg_mod.F90` line 101).
- At the river mouth, the water level downstream of the last cell is set to that cell's bank-top elevation, `elevtn` (`src_main/cmf_ctrl_maps_mod.F90` line 1077, used in `cmf_calc_outflw_mod.F90` line 121). The Mekong mouth cell (106.375°E, 9.625°N) has `elevtn` = 0.0 m (Verified: `map/mekong_15min/elevtn.bin`). Deepening does not change this downstream level.

How the starting depth is made (Verified): `map/tools/code/param_channel_calc_rivwth.F90` line 202 sets depth = max(HMIN, HC × Q^HP + HO), with Q the long-term mean discharge (`outclm`); `map/tools/script_params/s01-channel_params.sh` lines 28–32 give HC = 0.1, HP = 0.5, HO = 0.0, HMIN = 1.0 m. The shared `rivhgt.bin` equals max(1.0, 0.1 × √`outclm.bin`) in all 6,566 river cells (maximum difference 0.0 m); 5,031 of the 6,566 cells are at the 1.0 m minimum, and the deepest is 10.85 m. `netcdf/rivhgt.nc` holds the same values.

## 3. Domain and input data

### 3.1 Map

`map/mekong_15min/`: 80 × 120 cells of 0.25°, 90–110°E, 5–35°N (Verified: `diminfo_repo-mek_1deg.txt`). `netcdf/rivhgt.nc`: variable `rivhgt`, units m, missing value −9999, 6,566 valid cells, latitude stored north to south (Verified). Shared and read-only. The tutorial writes only `input/map/rivhgt_deep.nc`.

### 3.2 Forcing

`inp/repo-mek_1deg/runoff2000.nc`: variable `runoff`, units mm day⁻¹ (daily mean), 20 × 30 cells of 1°, 366 daily records from 1 January to 31 December 2000, missing value −999 (Verified). Mapped to the model grid with `map/mekong_15min/inpmat_repo-mek_1deg.bin`; `DROFUNIT = 86400000` converts mm/day to m/s (Verified: provided namelist and `mek02` line 44).

### 3.3 Period and initial state

1 January 2000 to 1 January 2001, cold start with no restart file (record 03; Verified in the provided namelist). The run starts with empty rivers, so early 2000 includes the model filling up; how long that lasts is Blocked until the Phase 3 run.

## 4. Outputs and analysis methods

### 4.1 Model output

From `variable_table/output_variables.csv` (Verified):

| Variable | Meaning | Units | Interval mean or snapshot | Time-coordinate convention |
| --- | --- | --- | --- | --- |
| `outflw` | discharge, river plus floodplain | m³/s | interval mean | Blocked until the run (provided `a01` expects daily times from 2000-01-02 to 2001-01-01, each the end of the day it represents) |
| `rivdph` | water depth in the channel | m | snapshot | same |
| `sfcelv` | water-surface elevation | m | snapshot | same |
| `fldfrc` | flooded fraction of the unit catchment | 1 | snapshot | same |

Missing value 1.0 × 10²⁰ for all four (Verified).

### 4.2 Derived data

Written to `out/analysis/` as NetCDF where practical (guide, Section 6; Proposed: the provided scripts write CSV and NetCDF to `analysis/`):

- `a01_analyze_outputs.py`: daily `outflw`, `rivdph`, `sfcelv` at the three named points in both experiments; the daily flooded area (fraction × catchment area) of the delta study area in both experiments; the flood day; Deep Channel minus Original Channel maps of the four variables on the flood day.
- `a02_prepare_downscale_input.py`: flood depth above the bank on the flood day, max(`rivdph` − `rivhgt`, 0), for each experiment (Verified: provided script line 63).
- `s04_downscale_event.sh`: compiles and runs the maintained downscaler `etc/downscale_flddph/src/downscale_flddph_trib.F90` to give 1-minute flood depth for each experiment in `out/downscaling/<PROJ>/` (Verified: provided script; source file present). It writes nothing to `map/`; it links to `map/mekong_15min` from its work folder (Verified).

### 4.3 Figures

The six provided figures set the plan (record 05). Each is remade from this tutorial's run in Phase 3. Figures are numbered in the order the manual shows them (record 17); the explanation diagram in Section 2 is Figure 1, so the result figures are Figures 2–7 (2026-12-15); the reference files are `tutorial03_fig02_…` to `tutorial03_fig07_…` in this order.

| Figure | Question it answers | Data it reads | Provided figure |
| --- | --- | --- | --- |
| 2 — channel depth | Where are channels shallow or deep at the start, and what did the learner's edit change? | shared `rivhgt.nc`; `input/map/rivhgt_deep.nc` | `f01-rivhgt_map_change.png` |
| 3 — the river through 2000 | Where are the three named points, and how do discharge, water depth, and water surface elevation there differ between the experiments, from upstream to near the river mouth? A map on the right shows the named points on the upstream drainage area; each row of graphs is labelled with the same name (record 60) | `out/analysis/`; shared `uparea.nc` | `f03-river_timeseries.png` |
| 4 — Original Channel on the flood day | Where is the water in the Original Channel experiment on the flood day: discharge, channel water depth, water surface elevation, flooded fraction? | `out/control/` | `f02-model_fields.png` |
| 5 — differences on the flood day | Where across the basin do discharge, water depth, water surface elevation, and flooded fraction change on the flood day? | `out/analysis/` | `f05-event_sensitivity.png` |
| 6 — flooded area | How does deepening change the flooded fraction and the flooded area of the delta study area through 2000? | `out/control/`, `out/deep_channel/`, `out/analysis/` | `f04-flood_fraction_and_cell_area.png` |
| 7 — high-resolution flood depth | How does the flooded land around the lower river look in each experiment at high resolution on the flood day? | `out/downscaling/` | `f06-one_minute_inundation.png` |

All six are drawn by `v01_plot_results.py` (Verified: provided script has one function per figure). Phase 3 checks the methods against `visualization/` (guide, Section 6). The provided script uses the `shade_rainbow` colour map from `cmf_colormap` and falls back silently to `viridis`; `cmf_colormap` does not import in this checkout's `.venv` (Verified). The researcher approves the figures at the end of Phase 3.

### 4.4 Where the scripts and figures come from

Added 2026-12-16 from records 05, 20, 32, 38, 60, and 65 (the template gained this section after this design was approved). Originals are in `design/provided/`, copied unchanged on 2026-12-07 from `tutorial/archive/guide01_workflow_example/` (record 05).

| Script or figure | Reused, adapted, or new | Source (path, or what was searched) | What changes | Approved (researcher, date) |
| --- | --- | --- | --- | --- |
| `s01_prepare_map.py` | adapted | `design/provided/scripts/s01-prepare_map.py` | writes `input/map/`; prints the shared map's values first; stops until `RIVHGT_INCREMENT_M` is set (record 20) | Clara, 2026-12-08 (record 32) |
| `s02_run_control.sh` | adapted | `design/provided/scripts/s02-run_control.sh` and `run-experiment.sh`, merged | one script with a "User settings" block (`PROJ`, `RIVHGT`); namelist values unchanged (record 20) | Clara, 2026-12-08 (record 32) |
| `s03_run_deep_channel.sh` | new (learner-created) | copy of `s02_run_control.sh`; solution in `design/solutions/` | `PROJ` and `RIVHGT` | Clara, 2026-12-08 (record 32) |
| `a01_analyze_outputs.py` | adapted | `design/provided/scripts/a01-analyze_outputs.py` | writes NetCDF to `out/analysis/`; flood day as a date; "Original Channel" in printed output (records 20, 65) | Clara, 2026-12-08 (record 32); names 2026-12-16 (record 65) |
| `a02_prepare_downscale_input.py` | adapted | `design/provided/scripts/a02-prepare_downscale_input.py` | reads the flood day from `out/analysis/`; `--output` required (record 20) | Clara, 2026-12-08 (record 32) |
| `s04_downscale_event.sh` | adapted | `design/provided/scripts/s04-downscale_event.sh` | "User settings" block; writes `out/bin/`, `out/downscaling/` (record 20) | Clara, 2026-12-08 (record 32) |
| `v01_plot_results.py` | adapted | `design/provided/scripts/v01-plot_results.py` | correct water-depth label, shared scales, `[WARNING]` for `viridis` (record 20); point map, legibility, true map shape, layouts (records 60–63, 65) | Clara, 2026-12-08 (record 32); figures again 2026-12-15/16 (records 61–63, 65) |
| Figure 1 — channel cross-section diagram | new | drawn for this tutorial in Phase 4 (records 35–38); no search for an existing diagram is on record | — | Clara, 2026-12-08 (record 38) |
| Figures 2, 4–7 | adapted | `design/provided/figures/f01`, `f02`, `f05`, `f04`, `f06` (table 4.3) | remade from this tutorial's run; layouts in records 61–63, 65 | Clara, 2026-12-08 (record 32); 2026-12-16 (records 61–63) |
| Figure 3 — the river through 2000 | adapted | `design/provided/figures/f03-river_timeseries.png` | its own map of the three points on the upstream drainage area added (records 60, 65) | Clara, 2026-12-15 (record 65) |

## 5. Workflow, files, and deliverables

| Step | Script | Reads | Writes | Learner edits? |
| --- | --- | --- | --- | --- |
| 1 | `s01_prepare_map.py` | `map/mekong_15min/netcdf/rivhgt.nc` | `input/map/rivhgt_deep.nc` | yes: `RIVHGT_INCREMENT_M` 0.0 → 3.0 |
| 2 | `s02_run_control.sh` | shared map, runoff, input matrix | `out/control/` | no |
| 3 | `s03_run_deep_channel.sh` | shared map, `input/map/rivhgt_deep.nc`, runoff | `out/deep_channel/` | learner creates it from step 2 |
| 4 | `a01_analyze_outputs.py` | `out/control/`, `out/deep_channel/`, `map/mekong_15min/netcdf/ctmare.nc` | `out/analysis/` | no |
| 5 | `a02_prepare_downscale_input.py` (called by step 6) | `out/analysis/`, `o_rivdph2000.nc`, both river-depth maps | `out/downscaling/<PROJ>/input/` | no |
| 6 | `s04_downscale_event.sh` | `out/downscaling/`, `map/mekong_15min/1min/`, `nextxy.bin`, `uparea.bin` | `out/bin/` (compiled downscaler), `out/downscaling/<PROJ>/` | no |
| 7 | `v01_plot_results.py` | map files, `out/analysis/`, `out/downscaling/` | `out/figures/` | no |

Names fixed for this tutorial (Proposed; the provided names with `-` become `_`, guide Section 3):

- Folder: `tutorial/tutorial03_river_depth_sensitivity/`
- Manual: `tutorial03_manual.md` (one manual; a longer tutorial becomes two tutorials)
- Scripts: `s01_prepare_map.py`, `s02_run_control.sh`, `s03_run_deep_channel.sh` (learner-created), `a01_analyze_outputs.py`, `a02_prepare_downscale_input.py`, `s04_downscale_event.sh`, `v01_plot_results.py`
- Inputs: provided: none; learner-created `input/map/rivhgt_deep.nc` (in `.gitignore` as `/input/map/rivhgt_deep.nc`)
- Experiments (`PROJ`, also the `out/<runname>/` folder): `control`, `deep_channel`
- Derived data: `out/analysis/`, `out/downscaling/`; learner figures: `out/figures/`

## 6. Scope and limits

- All results are simulated. Nothing is compared with observations: the tutorial shows how the model responds to deeper channels, not how real rivers would.
- One region (Mekong), one year (2000), one runoff dataset.
- Cold start: early 2000 includes the model filling from empty.
- One change only: 3 m added to every river cell. Other amounts, or deepening only some rivers, are not tested.
- Three named points show three places on the main stem, not the whole river network; one flood day shows one moment of the flood season.
- Two analysis areas (record 08): 104–108°E, 8–13°N, where the flooded area is summed (Figure 6), and 102–108°E, 9–15°N, where flood depth is redrawn at high resolution (Figure 7). Cells are chosen by their centre. Each area gets one name in the manual design.
- Only the 3,453 routed cells are simulated (`nextxy_noedge.nc`); river systems cut by the map edge are blank in result maps, although Figure 2 shows them deepened.
- No sea-level input: the water level beyond the river mouth is held at the bank-top elevation of the river-mouth cell (0.0 m) in both experiments, with no tides or sea-level change.
- The high-resolution flood map redraws each experiment's flood depth above the bank onto 1-minute terrain; it adds no new physics.

## Appendix A. Verification and open decisions

### A.1 Verification table

| Statement | Evidence (file, function, setting, or run) | Status |
| --- | --- | --- |
| Runoff covers 1 January–31 December 2000, daily, mm/day | `inp/repo-mek_1deg/runoff2000.nc` metadata | Verified |
| The shared river-depth map is `map/mekong_15min/netcdf/rivhgt.nc`, read through `CRIVHGT` | `src_main/cmf_ctrl_maps_mod.F90` lines 37, 1134; provided `run-experiment.sh` | Verified |
| Starting depth = max(1.0 m, 0.1 × Q^0.5), Q = long-term mean discharge | `map/tools/code/param_channel_calc_rivwth.F90` line 202; `s01-channel_params.sh` lines 28–32; recomputed from `outclm.bin` for all 6,566 cells | Verified |
| Bed = bank top − depth; water surface elevation = bed elevation + water depth | `cmf_ctrl_maps_mod.F90` line 1066; `cmf_calc_fldstg_mod.F90` line 101 | Verified |
| Downstream level at the mouth = mouth cell's bank top (0.0 m for the Mekong mouth) | `cmf_ctrl_maps_mod.F90` line 1077; `cmf_calc_outflw_mod.F90` line 121; `elevtn.bin` | Verified |
| `outflw` interval mean; `rivdph`, `sfcelv`, `fldfrc` snapshots | `variable_table/output_variables.csv` | Verified |
| Output time coordinate is the end of each day | provided `a01` expects it; not run | Blocked (Phase 3 run) |
| The provided run script matches `mek02` apart from listed settings | comparison of namelists | Verified, with two differences (A.2 #4, #5) |
| `nextxy_noedge.nc` routes 3,453 cells; `nextxy.nc` routes 6,566 | count of valid cells in `nextxy_noedge.bin` and `nextxy.bin` | Verified |
| The three named points lie on one main-stem path to the mouth | traced through `nextxy_noedge.bin` from the Vientiane cell | Verified |
| Downscaling inputs exist and nothing is written to `map/` | `map/mekong_15min/1min/`, `etc/downscale_flddph/src/`; provided `s04` | Verified |
| The whole workflow runs in under 5 minutes | needs a run | Blocked (Phase 3 run) |
| The executable reads NetCDF maps | needs a run | Blocked (Phase 3 run) |

### A.2 Open decisions

| # | Decision | Options and trade-offs | Blocks implementation? | Evidence that will settle it | Decided (date, choice) |
| --- | --- | --- | --- | --- | --- |
| 1 | The three named points | Proposed by the AI (delegated, record 03): keep the provided Vientiane, Phnom Penh, and Can Tho. Their nearest river cells are 102.625°E 17.875°N (about 1,685 km above the mouth), 104.875°E 11.625°N (about 325 km), and 105.875°E 10.125°N (about 91 km), all on one main-stem path, so they run upstream → middle → near the mouth. Alternative: add a point further upstream, at the cost of a fourth row in Figure 3 | Yes | Researcher approval in Step 1.4 | 2026-12-07, approved: Vientiane, Phnom Penh, Can Tho (record 08) |
| 2 | The flood day | (a) the provided rule: the day of the highest Original Channel water surface elevation at Phnom Penh, picked by `a01` — follows the run, but the date is known only after it; (b) a fixed date the researcher chooses — stable text, but may miss the peak | Yes | Researcher decision in Step 1.4 | 2026-12-07: Original Channel water-surface peak at Phnom Penh (record 08) |
| 3 | The delta study area | The provided scripts use two boxes: 104–108°E, 8–13°N (flooded-area sum, Figure 6) and 102–108°E, 9–15°N (high-resolution map, Figure 7). The guide wants one name per area. Options: (a) one box for both; (b) two boxes with two names | Yes | Researcher decision in Step 1.4 | 2026-12-07: two boxes, as in Guide 01; 104–108°E, 8–13°N for Figure 6, 102–108°E, 9–15°N for Figure 7; names fixed in Phase 2 (record 08) |
| 4 | River network | (a) `nextxy_noedge.nc` (provided; also used by maintained `mek01`): leaves out river networks cut by the map edge, so only 3,453 of the 6,566 deepened cells are simulated; (b) `nextxy.nc` (maintained `mek02`): all 6,566 cells, matching the NetCDF sample the guide asks a tutorial copy to match | Yes | Researcher decision in Step 1.4 | 2026-12-07: `nextxy_noedge.nc`, as in Guide 01 and Tutorial 02 (record 08) |
| 5 | Time step `DT` | (a) 600 s (provided); (b) 3600 s (maintained `mek02`). Both use adaptive stepping, which may shorten the step. (b) matches the maintained sample; any effect on results or run time is unknown until a run | Yes | Researcher decision in Step 1.4; Phase 3 run time | 2026-12-07: 600 s, as in Guide 01 and Tutorial 02 (record 08) |
| 6 | How briefly to show where the starting depth comes from | Proposed: one sentence with the rule, max(1.0 m, 0.1 × Q^0.5), and Figure 2; learners do not run the map tool | No | Researcher approval in Step 1.4 | 2026-12-07: one sentence with the rule and Figure 2 (record 09) |
| 7 | Run time over 5 minutes | If the two runs plus downscaling exceed 5 minutes: fewer output variables are already used; other options are a longer `DT` (#5) or more threads | No | Phase 3 run | 2026-12-08: 4 threads; about 11.5 min on the test machine accepted; 8 threads was slower (records 23, 26, 27) |
| 8 | Colour map for figures | Install `cmf_colormap` in `.venv`, or accept the `viridis` fallback. The figures must not change colour map silently between computers | No | Phase 3, before reference figures are approved | 2026-12-07: existing `.venv`, nothing installed; `viridis`, with a printed warning (record 21) |

### A.3 Execution evidence

None yet. Phase 3 adds `records/tutorial03_<number>_report_<topic>.md` and `records/tutorial03_<number>_evidence_<YYYYMMDD>/`.

## Appendix B. Learner package

Follows the learner-package table in the Tutorial Development Guide. Tutorial-specific entries:

| Included (provided files in `input/`) | Excluded (learner-created files in `input/`) |
| --- | --- |
| none | `input/map/rivhgt_deep.nc` |

Files written outside `out/`: `input/map/rivhgt_deep.nc`, the learner's task (guide, "Where scripts write"). Nothing is written to `map/` or `inp/` (Verified for all provided scripts: `s01` checks the shared file's checksum; `s04` writes to `out/` and only links to `map/mekong_15min`).
