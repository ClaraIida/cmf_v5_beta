# Tutorial03 scripts

[Back to the manual](../tutorial03_manual.md)

All scripts are in the Tutorial03 folder and find their files from their own location.

| Script | What it does | Reads | Writes | Used in section |
| --- | --- | --- | --- | --- |
| `s01_prepare_map.py` | prints values of the shared river-depth map; with `RIVHGT_INCREMENT_M = 3.0`, makes the Deep Channel river-depth map | `map/mekong_15min/netcdf/rivhgt.nc` | `input/map/rivhgt_deep.nc` | 2, 3 |
| `s02_run_control.sh` | runs Original Channel for 2000 | shared map, runoff, and input matrix | `out/control/` | 4 |
| `s03_run_deep_channel.sh` | runs Deep Channel for 2000; you make it from `s02_run_control.sh` | shared map, `input/map/rivhgt_deep.nc`, runoff, input matrix | `out/deep_channel/` | 4 |
| `a01_analyze_outputs.py` | compares the two runs: three points, delta study area, flood day | `out/control/`, `out/deep_channel/`, `map/mekong_15min/netcdf/ctmare.nc` | `out/analysis/three_points.nc`, `flooded_area.nc`, `flood_day_differences.nc` | 5 |
| `s04_downscale_event.sh` | compiles the downscaler and redraws each experiment's flood depth on the flood day at 1-minute resolution | `out/analysis/`, both runs' `o_rivdph2000.nc`, both river-depth maps, `map/mekong_15min/1min/` | `out/bin/`, `out/downscaling/<PROJ>/` | 5 |
| `a02_prepare_downscale_input.py` | helper, not run directly: called by `s04_downscale_event.sh` to work out flood depth above the bank | `out/analysis/flood_day_differences.nc`, `out/<PROJ>/o_rivdph2000.nc`, the experiment's river-depth map | `out/downscaling/<PROJ>/input/` | 5 |
| `v01_plot_results.py` | draws the six figures | both river-depth maps, `out/<PROJ>/`, `out/analysis/`, `out/downscaling/` | `out/figures/tutorial03_fig02_…` to `tutorial03_fig07_…` | 5 |
