# Tutorial 03: Mekong River-Depth Sensitivity — Modify the River-Depth Map

**Status:** v1 design, regenerated 2026-11-26 using the Tutorial02 design and
manual conventions as a guideline. The researcher-approved experiment is
unchanged from the Guide01 worked example and the AI-generated baseline
([`../Tutorial_03_original/`](../Tutorial_03_original/tutorial_design.md);
a copy of the baseline design is in [`../Tutorial_03_original/tutorial_design_old.md`](../Tutorial_03_original/tutorial_design_old.md)).
The scripts are copied unchanged. The baseline evidence run on 2026-11-26 used
these same scripts and reproduced the Guide01 reference run (Appendix A.3).
The learner start includes the working Control script and an editable map
script, and intentionally omits the modified map and the Deep Channel script.
This is a model sensitivity comparison, not an observational validation.
Scientific choices that remain provisional are listed in Appendix A.2.

Tutorial03 assumes Tutorial01 has compiled the shared `src_main/MAIN_cmf` with
NetCDF support (`UseCDF_CMF`) and Tutorial02 has set up the repository Python
environment `.venv` and taught copying a GOSH script with its own `PROJ`.
Tutorial03 reuses that executable and environment; it does not build a second
model executable.

## 1. Purpose and learning outcomes

This tutorial uses the CaMa-Flood v5 Mekong sample to demonstrate a controlled
sensitivity experiment on a **map parameter**. Learners deepen every river
channel in the map by 3 m, run the model for 2000 with the original and the
deeper channels, and compare how the rivers and floodplains respond.

By the end, learners should be able to:

1. Explain what the river-channel depth `rivhgt` means for the river (the
   depth of the channel below its bank top) and how the map tools calculate it
   from long-term mean discharge.
2. Explain why adding 3 m to the finished map gives different depths from
   changing the depth formula (`HO`), because of the minimum depth `HMIN`.
3. Create a tutorial-owned copy of a map parameter, leaving the shared map
   unchanged, and check that only the intended cells changed.
4. Point a copied experiment at the modified map through `RIVHGT` and
   `CRIVHGT`, and confirm from the written namelists that nothing else differs.
5. Distinguish discharge (daily mean) from channel water depth, water-surface
   elevation, and flooded fraction (end-of-day snapshots).
6. Use `sfcelv = elevtn − rivhgt + rivdph` to explain how water in a deeper
   channel can be deeper while its surface is lower.
7. Turn flooded fraction into flooded area with the catchment area `ctmare`,
   and explain why a regional total depends on the region and its edge rule.
8. Read Deep Channel − Control difference maps whose sign varies across the
   basin.
9. Explain what one-minute downscaling adds to a coarse flood result, and what
   it does not establish.
10. Explain why the comparison shows the model's sensitivity, not the effect of
    a real channel project.

## 1.1 Required learner activities

The learner starting point is the editable `s01-prepare_map.py`
(`RIVHGT_INCREMENT_M = 0.0`), the working Control script `run-experiment.sh`,
the analysis, downscaling, and plotting scripts, the shared map, runoff, and
input matrix, and the approved reference images in `sample_figure/`. The
distributed `map_modify/` and `figure/` folders contain no generated files.

Learners must (1) change the increment to `3.0` and run `s01-prepare_map.py`
to create `map_modify/rivhgt_deep.nc`, and (2) copy `run-experiment.sh` to
`run-deep-channel.sh` and change `PROJ` and `RIVHGT`. They then run both
experiments and the supplied analysis, downscaling, and figure workflow. The
transferable skill is making a map-parameter variant without touching shared
data, and building an isolated experiment that reads it. Completion is
observable when the map script's checks pass, the comparison of the copy with
`run-experiment.sh` shows only the two edited lines, the two namelists differ
only in `CRIVHGT` and the run folders, and the six figures are generated.

The complete map script, reference runner, reference map, and reference
analysis are retained under `design/`, which is excluded from the learner
package. `design/manual_design.md` defines the teaching sequence.

## 2. Experiment design

| Setting | Control (`control`) | Deep Channel (`deep_channel`) |
| --- | --- | --- |
| River-depth map (`CRIVHGT`) | `map/mekong_15min/netcdf/rivhgt.nc` | `map_modify/rivhgt_deep.nc`: valid cells + 3.0 m |
| Routing and storage | Local Inertial (`LKINE=.FALSE.`), floodplain storage (`LFPLAIN=.TRUE.`), bifurcation (`LPTHOUT=.TRUE.`), floodplain flow (`LFLDOUT=.TRUE.`) | Same |
| Time step | Adaptive (`LADPSTP=.TRUE.`), `DT=600` s | Same |
| Period and start | 2000-01-01 to 2001-01-01, cold start (`LRESTART=.FALSE.`) | Same |
| Runoff and input matrix | `inp/repo-mek_1deg/runoff2000.nc`; `inpmat_repo-mek_1deg.bin` | Same |
| Output | Daily NetCDF `outflw`, `rivdph`, `sfcelv`, `fldfrc` | Same |
| Script and output folder | `run-experiment.sh` (provided), `out/control/` | `run-deep-channel.sh` (learner-created), `out/deep_channel/` |

The two runs differ only in the static channel-depth map. The physics settings
are the Tutorial02 Default (`mek_default`) settings run for one year. The
shared map is read-only; the modified map is generated inside this tutorial
and is never written or linked into `map/mekong_15min/`.

**What the change does to the river.** In `src_main/cmf_ctrl_maps_mod.F90`,
the channel bed is at `D2RIVELV = D2ELEVTN − D2RIVHGT`. Adding 3 m to `rivhgt`
lowers the bed by 3 m and leaves the bank top (`elevtn`) unchanged, so each
channel holds more water before it overflows onto the floodplain. In
`src_main/yos_cmf_diag.F90`, the water surface is
`D2SFCELV = elevtn − rivhgt + rivdph`; at the same cell,
`Δsfcelv = Δrivdph − 3 m`.

## 3. Domain and input data

### 3.1 River map and the river-depth parameter

The map is `map/mekong_15min/`: an 80 × 120 grid at 0.25° covering 90–110°E
and 5–35°N (`params.txt`), read as individual NetCDF files
(`LMAPCDF=.FALSE.`). `netcdf/rivhgt.nc` holds Float32 `rivhgt(lat, lon)` in
metres with `_FillValue` and `missing_value` −9999: 6,566 river cells and 3,034
missing cells. The `nextx` mask matches the `rivhgt` mask; valid river-mouth
codes (−9, −10) mean a `nextx > 0` test would wrongly drop valid cells, so the
scripts use the source missing mask.

**How the map tools make `rivhgt`.** `map/tools/script_params/s01-channel_params.sh`
first calculates long-term mean discharge `Q` (`outclm`) from annual-mean
runoff, then (`map/tools/code/param_channel_calc_rivwth.F90`):

```text
rivhgt = max(HMIN, HC × Q^HP + HO)      defaults HC = 0.1, HP = 0.50, HO = 0.00, HMIN = 1.0 m
```

The sample map matches this exactly: for all 6,566 cells,
`rivhgt = max(1.0, 0.1 × √outclm)` from `netcdf/outclm.nc` (maximum absolute
difference 5.7 × 10⁻⁷ m). 5,031 cells (77%) sit at the 1.0 m minimum
(`Q < 100 m³/s`); the median is 1.00 m and the deepest channel is 10.85 m, in
the delta near the river mouth (106.375°E, 9.625°N).

**Map edit versus formula change.** Tutorial03 adds 3.0 m to the finished map.
Setting `HO = 3.0` instead gives the same depth only where
`HC × Q^HP ≥ HMIN`. At the 77% of cells on the minimum, the map edit gives
4.0 m while `HO = 3.0` gives 3.0–4.0 m. The map tools also write their products
into the shared map folder, which this tutorial must not change.

**The modified map.** `s01-prepare_map.py` keeps the dimensions, coordinates,
variable name, units, and missing-value attributes. It adds 3.0 m only to
valid cells and checks that the source checksum is unchanged, that the mask is
unchanged, and that every valid cell changed by exactly 3.0 m (Float32
precision). The `CRIVHGT` reader uses the path as given, so the Deep Channel
script builds an absolute path from its own folder (`$SCRIPT_DIR`).

### 3.2 Runoff

`inp/repo-mek_1deg/runoff2000.nc`, daily `mm day⁻¹` on the 20 × 30, 1° runoff
grid (`CROFFREQ="YEAR"`, `IFRQ_INP=24`, `CVNROF="runoff"`,
`DROFUNIT=86400000`). The runoff reaches the river map through the input
matrix `map/mekong_15min/inpmat_repo-mek_1deg.bin` and its descriptor
`diminfo_repo-mek_1deg.txt`, as in Tutorial02.

### 3.3 Simulation period and initial state

One model call per experiment, 2000-01-01 00:00 to 2001-01-01 00:00
(exclusive), with `LLEAPYR=.TRUE.`. Both runs are cold starts from the same
configured initial state, with no spin-up. This reproduces the Tutorial02
Default configuration, not its Restart-connected state. Cold-start effects
remain in the results, and a deeper channel also fills differently after the
start.

## 4. Output and comparison methods

### 4.1 Model output

`COUTTAG="2000"`, `LOUTCDF=.TRUE.`, `IFRQ_OUT=24`,
`CVARSOUT="outflw,rivdph,sfcelv,fldfrc"`. Files are `out/<PROJ>/o_<var>2000.nc`
with 366 records on `(time, lat, lon) = (366, 120, 80)`. Time stamps mark the
end of each day: the first is 2000-01-02 00:00 and represents 1 January.

| Variable | Meaning | Time meaning (`variable_table/output_variables.csv`) | Units |
| --- | --- | --- | --- |
| `outflw` | River + floodplain discharge | Daily mean | m³/s |
| `rivdph` | Channel water depth above the bed | Snapshot | m |
| `sfcelv` | Water-surface elevation | Snapshot | m |
| `fldfrc` | Flooded fraction of a unit catchment | Snapshot | 1 |

### 4.2 Selected model locations and event

`a01-analyze_outputs.py` selects the nearest valid cell to three reference
points, marked provisional:

| Site | Reference point | Model cell (ix, iy) | Cell centre | Distance |
| --- | --- | --- | --- | --- |
| Vientiane | 102.613°E, 17.929°N | (51, 69) | 102.625°E, 17.875°N | 6.1 km |
| Phnom Penh | 104.932°E, 11.562°N | (60, 94) | 104.875°E, 11.625°N | 9.4 km |
| Can Tho | 105.79775°E, 10.058°N | (64, 100) | 105.875°E, 10.125°N | 11.3 km |

The **event** is the earliest record with the largest Control `sfcelv` at the
Phnom Penh cell: stored 2000-09-22 00:00, representing 21 September 2000,
12.50 m. Both experiments use this date.

### 4.3 Flooded fraction and area

Regional flooded area is `Σ(fldfrc × ctmare) / 10⁶` km² over 104–108°E,
8–13°N, with catchments included by cell centre and the east and north edges
excluded (210 cells). This rectangle is provisional and is not an official
delta boundary.

### 4.4 Spatial differences

`analysis/difference_at_event.nc` stores Deep Channel − Control for the four
outputs on the event day. Figure 5 uses symmetric colour limits capped at each
field's 98th percentile of absolute differences.

### 4.5 One-minute downscaling

`s04-downscale_event.sh` builds the existing tributary downscaler
(`etc/downscale_flddph/src/downscale_flddph_trib.F90`) under `out/bin/` with
`gfortran`. For each experiment, `a02-prepare_downscale_input.py` derives the
floodplain depth `max(rivdph − rivhgt, 0)` for the event and writes one Float32
Binary grid; the unchanged downscaler writes a 360 × 360 one-minute depth grid
for 102–108°E, 9–15°N (with a five-cell buffer). This is postprocessing on
terrain, not a one-minute simulation.

### 4.6 Figures

| Figure | File | Shows |
| --- | --- | --- |
| 1 | `figure/f01-rivhgt_map_change.png` | Control and Deep Channel `rivhgt` on one colour scale, and their difference |
| 2 | `figure/f02-model_fields.png` | Control's four outputs on the event day |
| 3 | `figure/f03-river_timeseries.png` | Both experiments' `outflw`, `rivdph`, `sfcelv` at the three sites through 2000 |
| 4 | `figure/f04-flood_fraction_and_cell_area.png` | `fldfrc`, `fldfrc × ctmare`, and the regional flooded-area series |
| 5 | `figure/f05-event_sensitivity.png` | Deep Channel − Control for the four outputs on the event day |
| 6 | `figure/f06-one_minute_inundation.png` | Downscaled flood depth for both experiments on the event day |

`v01-plot_results.py` uses the `cmf_colormap` Shade-Rainbow palette for maps
when the package is installed and silently falls back to Matplotlib's
`viridis` otherwise; the plotted values are the same.

## 5. Tutorial structure and deliverables

| Step | Script | Writes | Figures |
| --- | --- | --- | --- |
| Map | `s01-prepare_map.py` (learner edits one line) | `map_modify/rivhgt_deep.nc` | 1 |
| Control | `run-experiment.sh` (or `s02-run_control.sh`) | `out/control/` | — |
| Deep Channel | `run-deep-channel.sh` (learner-created) | `out/deep_channel/` | — |
| Analysis | `a01-analyze_outputs.py` (`--validate-only` first) | `analysis/` CSV and NetCDF products | 2–5 |
| Downscaling | `s04-downscale_event.sh` (calls `a02-prepare_downscale_input.py`) | `out/bin/`, `out/downscaling/<PROJ>/` | 6 |
| Figures | `v01-plot_results.py` | `figure/f01`–`f06` | 1–6 |

The derived data behind Figures 2–6 are saved in `analysis/` and
`out/downscaling/`; the shared guidance prefers `out/analysis/`, which would
need a script change (Appendix A.2, item 6). The learner manual is planned as
one file, `Tutorial_03_Manual (modified).md`, with an appendices folder
(`design/manual_design.md`).

## Appendix A. Technical verification and open questions

### A.1 Verification table

| Requirement | Verified behaviour | Evidence | Status |
| --- | --- | --- | --- |
| `rivhgt` formula | Sample map equals `max(1.0, 0.1 × √outclm)` on all 6,566 cells | `netcdf/rivhgt.nc`, `netcdf/outclm.nc`; `param_channel_calc_rivwth.F90` | Data- and code-verified |
| Map variant | +3.0 m on 6,566 cells; mask, grid, type preserved; source checksum unchanged | `s01-prepare_map.py` checks; SHA-256 values in A.3 | Runtime-verified |
| `CRIVHGT` path | Reader opens the given path directly; absolute path from `$SCRIPT_DIR` works from the run folder | `src_main/cmf_ctrl_maps_mod.F90`; namelist and `[STEP]` line in A.3 | Code- and runtime-verified |
| Matched experiments | Written namelists differ only in `CRIVHGT`, `CRESTDIR`, `COUTDIR` | `diff` of `input_cmf_2000.nam` | Runtime-verified |
| Outputs | 366 records, `(366, 120, 80)`, interval-end times 2000-01-02 to 2001-01-01, units as registry | Output inspection | Runtime-verified |
| Elevation relation | `Δsfcelv = Δrivdph − 3` at all three sites on every day (max deviation 1.5 × 10⁻⁵ m) | `analysis/provisional_timeseries.csv` | Output-verified |
| Downscaling input | `flddph = max(rivdph − rivhgt, 0)`, masks honoured | `design/test_downscale_input.py` (passes); `[CHECK]` lines | Test- and runtime-verified |
| Figures | Six figures written from saved products | `v01-plot_results.py` output | Runtime-verified; colours depend on `cmf_colormap` |

### A.2 Decisions and unresolved prerequisites

1. **Sites and event:** the nearest-valid-cell rule and the Phnom Penh event
   date are provisional. Tutorial02's gauge-based `station_map_locations.csv`
   also includes Vientiane and Can Tho, but its cells could differ.
2. **Flooded-area region:** the rectangle and its edge rule are provisional.
3. **Downscaling crop:** 102–108°E, 9–15°N is provisional.
4. **Uniform +3 m:** with 77% of cells at `HMIN`, the researcher may want to
   confirm that a uniform map edit, not a formula change, is the intended
   experiment.
5. **Learner script name:** learners create `run-deep-channel.sh`; Guide01 Step
   32 suggested an `s02` → `s03` pair, and the developer reference is named
   `s03-run_deep_channel_reference.sh`. The manual can run Control as
   `bash run-experiment.sh` so that the Control and Deep Channel commands match.
6. **Derived-data folder:** `analysis/` versus the shared `out/analysis/`
   convention (script change).
7. **Figure improvements** from Guide01 Step 31 (for example a difference view
   for Figure 6) are not applied; scripts are unchanged.
8. **Prerequisite:** this design assumes Tutorial02 has been completed.
9. **Reset script:** `design/workflow-example-reset.sh` does not restore
   `RIVHGT_INCREMENT_M = 0.0` or remove `run-deep-channel.sh`.

### A.3 Execution record

From the baseline evidence run of these same scripts, 2026-11-26
([`../Tutorial_03_original/design/manual_generation_log.md`](../Tutorial_03_original/design/manual_generation_log.md)):
Linux (WSL2), GNU Fortran 15.2.0, Python 3.14.4, `OMP_NUM_THREADS=4`.

- Map: source SHA-256 `be3f737d…a424bb5e`, output `629d61b7…a198d408`, both
  identical to the Guide01 reference run.
- Runs: Control 18 s, Deep Channel 19 s; no warnings or errors in the model
  logs.
- Event-day values at the three sites (Control → Deep Channel): Vientiane
  discharge 11,410 → 9,079 m³/s, depth 9.85 → 8.65 m, surface 161.71 → 157.51 m;
  Phnom Penh 54,900 → 57,347 m³/s, 19.95 → 22.33 m, 12.50 → 11.88 m; Can Tho
  20,106 → 26,653 m³/s, 13.12 → 15.72 m, 2.98 → 2.58 m.
- Event-day differences over 3,453 valid cells: discharge higher in 1,130 and
  lower in 2,140; channel water depth higher in 1,931 and lower in 1,439; water
  surface lower in 3,394; flooded fraction lower in 2,316 and higher in 15.
- Regional flooded area: 38,149 km² (Control) and 34,383 km² (Deep Channel) on
  the event day; Deep Channel lower on 355 of 366 days, by up to 8,775 km²
  (15 November).
- Downscaling: 129,600 pixels, 95,543 assigned per case; maximum depth
  17.5362 m (Control), 16.0039 m (Deep Channel). The first build printed four
  `-Wconversion` warnings.
- Limits: one year, cold start, provisional sites, event, region, and crop; no
  observations. These are simulated sensitivity results.

## Appendix B. Development and distribution

### B.1 GitHub and learner package

The GitHub checkout keeps the complete references under `design/`. The learner
start has the editable `s01-prepare_map.py` (increment `0.0`) and
`run-experiment.sh`, but no `map_modify/rivhgt_deep.nc`, no
`run-deep-channel.sh`, no `out/`, no `analysis/` products, and no figures in
`figure/`. `.gitignore` excludes the generated files. No tutorial package
assembler exists; package checks can only use a temporary learner snapshot.

### B.2 Relationship to the other Tutorial03 versions

| Folder or file | Role |
| --- | --- |
| `../guide01_workflow_example/` | Guide01's worked example and development record; unchanged |
| `../Tutorial_03_original/` | AI-generated baseline following Guide01 only |
| This folder (`tutorial03-rivhgt_modification_v1/`) | v1, regenerated with the Tutorial02 conventions |
| `../Tutorial_03_original/tutorial_design_old.md`, `../Tutorial_03_original/manual_tutorial03-rivhgt_modification_old.md` | Copies of the baseline design and manual, kept with the original |
