# Record 04 — report: design check

| Field | Value |
| --- | --- |
| Tutorial | `tutorial03_deepen_river_channels` |
| Phase | 1 |
| Date | 2026-12-03 |
| Kind | report |
| Who | Agent AI |
| Related files | records 01–03; design A.1 |

## Content

Inspected: `src_main/cmf_ctrl_maps_mod.F90` (lines 1061, 1066), `src_main/cmf_calc_outflw_mod.F90:45`, `src_main/cmf_calc_fldstg_mod.F90:53`, `map/tools/script_params/s01-channel_params.sh:28–32`, `map/mekong_15min/netcdf/rivhgt.nc`, `inp/repo-mek_1deg/runoff2000.nc`, every Tutorial03 script.

Main corrections: the model reads channel depth only through `CRIVHGT`; bed = `elevtn − rivhgt` and `sfcelv = bed + rivdph` are verified in source; output times mark the end of each day.

Implementation tasks proposed for Phase 3: move the map output to `input/map/`, analysis to `out/analysis/`, figures to `out/figures/`; rename scripts to the guide's prefixes; merge the Control wrapper into `s02_run_control.sh`; make the downscaling input script a helper; add the reset script and solutions.

Blocked: none. Researcher decisions needed: approval of decisions 1–4 (design A.2).
