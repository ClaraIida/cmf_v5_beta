# Report: design check against the repository

**Record:** 07 · report · Phase 1, Step 1.3 · 2026-12-07
**By:** the AI as Agent AI, answering record 06. Branch `tutorial-guideline-redesign`. No simulation was run, no data or figures were made, nothing was committed.

## Files inspected

- Tutorial: `design/tutorial03_tutorial_design.md` (draft), records 01–06, `design/provided/scripts/*` (all seven), `design/provided/figures/*` (all six).
- Guide and rules: `tutorial/tutorial_development_guide.md`, `tutorial/templates/tutorialNN_tutorial_design.md`, `tutorial/AGENTS.md`, root `AGENTS.md`.
- Data: `inp/repo-mek_1deg/runoff2000.nc` (metadata, time range); `map/mekong_15min/netcdf/rivhgt.nc`, `rivhgt.bin`, `outclm.bin`, `elevtn.bin`, `uparea.bin`, `nxtdst.bin`, `nextxy.bin`, `nextxy_noedge.bin`, `diminfo_repo-mek_1deg.txt`, `1min/` listing.
- Model code: `src_main/cmf_ctrl_maps_mod.F90` (lines 37, 98, 1061–1079, 1134), `cmf_calc_fldstg_mod.F90` (line 101), `cmf_calc_outflw_mod.F90` (lines 118–149), `cmf_ctrl_boundary_mod.F90` (lines 271–302), `cmf_ctrl_nmlist_mod.F90` (lines 102–103, 144–145).
- Map tools: `map/tools/code/param_channel_calc_rivwth.F90`, `map/tools/script_params/s01-channel_params.sh`.
- Workflows: `gosh_test/README.md`, `gosh_test/mek01-default_run.sh`, `gosh_test/mek02-2year_netcdf.sh`; `etc/downscale_flddph/src/` listing.
- Metadata: `variable_table/output_variables.csv` (rows `outflw`, `rivdph`, `sfcelv`, `fldfrc`).
- Environment: `.venv` imports (`numpy`, `pandas`, `xarray`, `netCDF4`, `matplotlib`: present; `cmf_colormap`: missing); `gfortran` present; `src_main/MAIN_cmf` present.

## Checks run, with results

| Check | Result |
| --- | --- |
| Shared `rivhgt` equals max(1.0, 0.1 × √`outclm`) | Yes in all 6,566 river cells; maximum difference 0.0 m. 5,031 cells at 1.0 m; deepest 10.85 m. `rivhgt.nc` equals `rivhgt.bin` (after flipping latitude) |
| Runoff period | 366 daily records, 2000-01-01 12:00 to 2000-12-31 12:00 (centre of each day), mm/day |
| Cells routed by each river network | `nextxy_noedge.bin`: 3,453; `nextxy.bin`: 6,566 |
| Named points (provided coordinates → nearest routed cell, `nextxy_noedge`) | Vientiane → 102.625°E 17.875°N, 6.1 km away, 53 cells (about 1,685 km) above the mouth, depth 6.04 m. Phnom Penh → 104.875°E 11.625°N, 9.4 km away, 9 cells (about 325 km), depth 10.75 m. Can Tho → 105.875°E 10.125°N, 11.3 km away, 3 cells (about 91 km), depth 10.84 m |
| Same main stem | The path downstream from the Vientiane cell passes the Phnom Penh and Can Tho cells and ends at the mouth cell 106.375°E 9.625°N |
| Mouth cell | `elevtn` 0.0 m, `rivhgt` 10.85 m |

Not run (Blocked until Phase 3): the model run, output time convention, run time, NetCDF support of `MAIN_cmf`, the downscaler build.

## Main corrections to the draft

1. **How the starting depth is made** is now Verified: depth = max(1.0 m, 0.1 × Q^0.5), with Q the long-term mean discharge, from the maintained map tool. The shared map matches it exactly.
2. **What deepening does in the model** is now Verified: the bank top (`elevtn`) stays; the bed (`elevtn − rivhgt`) drops by 3 m; the water surface is bed + water depth; the channel holds more water before it spills.
3. **The outlet**: there is no sea-level input in this configuration. The level beyond the mouth is fixed at the mouth cell's bank top, 0.0 m, in both experiments. The draft's "sea level" wording is replaced by this.
4. **The provided run script is not the maintained sample**: it writes its own namelist. Compared with `gosh_test/mek02-2year_netcdf.sh`, two settings differ that can change results: the river network (`nextxy_noedge` vs `nextxy`) and `DT` (600 s vs 3600 s). The guide requires a tutorial copy to give the same results as the maintained sample, so these are now researcher decisions (A.2 #4, #5).
5. **Only 3,453 of the 6,566 deepened cells are simulated** with the provided river network (`nextxy_noedge`), because networks cut by the map edge are left out. Figure 1 shows +3 m in all 6,566 cells.
6. **Output meaning** is Verified: `outflw` is a daily mean; `rivdph`, `sfcelv`, `fldfrc` are end-of-day snapshots.
7. **Downscaling** is Verified to use the maintained `etc/downscale_flddph/src/downscale_flddph_trib.F90` and the repository's 1-minute layers; it writes only under the tutorial's `out/`.
8. **Layout gaps in the provided scripts** (Proposed fixes for Phase 3): they write to `map_modify/`, `analysis/`, `figure/` instead of `input/map/`, `out/analysis/`, `out/figures/`; the run settings sit in a helper the learner would not copy; names use `-`.
9. **Colour map**: `cmf_colormap` is missing from `.venv`, so the provided plotting script would fall back silently to `viridis`.

## Researcher decisions still needed (blocking first)

1. Named points: approve Vientiane, Phnom Penh, Can Tho (A.2 #1) — proposed by the AI as delegated.
2. Flood day rule: Control water-surface peak at Phnom Penh, or a fixed date (A.2 #2).
3. Delta study area: one box or two named boxes (A.2 #3).
4. River network: `nextxy_noedge` or `nextxy` (A.2 #4).
5. Time step: 600 s or 3600 s (A.2 #5).
6. Non-blocking: how briefly to show the depth rule (A.2 #6); what to do if the run exceeds 5 minutes (A.2 #7); the colour map (A.2 #8).

## Proposed implementation tasks for Phase 3

1. Copy `s01-prepare_map.py` to `s01_prepare_map.py`; write to `input/map/rivhgt_deep.nc`; keep the 0.0 start, the stop message, and the checks.
2. Merge `run-experiment.sh` into `s02_run_control.sh` with `PROJ` and `RIVHGT` in a user-settings block; apply the A.2 #4 and #5 decisions.
3. Write the reference `design/reference/s03_run_deep_channel.sh` and `design/reference/s01_prepare_map.py` (3.0 m).
4. Adapt `a01` to the approved points, flood day, and area; write to `out/analysis/` as NetCDF.
5. Adapt `a02` and `s04` to read `input/map/` and `out/analysis/`, and the approved area.
6. Adapt `v01` to write `out/figures/tutorial03_fig0N_<topic>.png` and to read `out/analysis/`; check methods against `visualization/`; settle the colour map.
7. Write `design/reference/tutorial03_reset.sh`, `.gitignore` entries (`/input/map/rivhgt_deep.nc`, `/s03_run_deep_channel.sh`), and READMEs.
8. Run the workflow from a clean start, save evidence, record the run time, and check that the experiments are kept apart.

## Out-of-scope finding (reported, not fixed)

`src_main/cmf_ctrl_nmlist_mod.F90` line 144 writes the value of `LSEALEV` under the label "LMEANSL:" in the model log. It does not affect this tutorial's runs. For the maintainer.

## Guide gaps

- Step 1.3: the guide asks the copy of a GOSH script to "give the same results as the maintained sample" (Section 6), but the provided material was written before that rule and differs in settings that can change results. The guide does not say whether the researcher's provided script or the maintained sample wins; recorded as decisions A.2 #4 and #5.
- Step 1.3: the guide does not say whether the agent may run small read-only data checks (such as recomputing the depth rule from map files). These were run; they create no files.
