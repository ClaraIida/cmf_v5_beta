# Tutorial03 scripts

All paths are relative to the Tutorial03 folder unless they start with `map/`, `inp/`, `etc/`, or `src_main/` (the repository root). Each script finds its files from its own location, so it works from any folder.

| Script | What it does | Reads | Writes | Used in section |
| --- | --- | --- | --- | --- |
| `s01_prepare_map.py` | Adds `RIVHGT_INCREMENT_M` (line 19) to every river cell's channel depth; stops until it is 3.0 | `map/mekong_15min/netcdf/rivhgt.nc` | `input/map/rivhgt_deep.nc` | 3 |
| `s02_run_control.sh` | Writes the namelist and runs Control for 2000 | `src_main/MAIN_cmf`, `map/mekong_15min/`, `inp/repo-mek_1deg/runoff2000.nc` | `out/control/` | 4 |
| `s03_run_deep_channel.sh` | Your copy of `s02_run_control.sh`, with lines 19–20 changed; runs Deep Channel | as above, with `input/map/rivhgt_deep.nc` | `out/deep_channel/` | 4 |
| `a01_analyze_outputs.py` | Checks the two runs match; picks the sites and the flood day; calculates time series, flooded area, and flood-day differences | `out/control/`, `out/deep_channel/`, `map/mekong_15min/netcdf/ctmare.nc` | `out/analysis/` | 5 |
| `a02_downscale_event.sh` | Builds the existing downscaler and makes one-minute flood depth for the flood day | `out/analysis/event_selection.csv`, `out/*/o_rivdph2000.nc`, both channel-depth maps, `map/mekong_15min/1min/`, `etc/downscale_flddph/src/downscale_flddph_trib.F90` | `out/bin/`, `out/downscaling/` | 5 |
| `prepare_downscale_input.py` | Helper, not run directly: called by `a02_downscale_event.sh` to make each run's flood depth, `max(rivdph − rivhgt, 0)` | as above | `out/downscaling/<run>/input/` | 5 |
| `v01_plot_results.py` | Draws Figures 1–6 | `out/analysis/`, `out/*/`, `out/downscaling/`, both channel-depth maps | `out/figures/` | 5–11 |

Scripts that run the model or write a map stop rather than replace earlier results; add `--force` to replace them.
