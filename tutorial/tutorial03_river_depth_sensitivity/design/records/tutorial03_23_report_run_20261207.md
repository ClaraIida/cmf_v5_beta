# Record 23 — report: run from a clean start, 2026-12-07

| Field | Value |
| --- | --- |
| Tutorial | `tutorial03_river_depth_sensitivity` |
| Phase | 3 (Step 3.3) |
| Date | 2026-12-07 |
| Kind | report |
| Who | Agent AI |
| Related files | evidence record 22 (`tutorial03_22_evidence_20261207/`); commands from record 20 |

## Content

### Revision and environment

Git `1ebc3add` on `tutorial-guideline-redesign`; the tutorial folder is untracked and the guide and templates have uncommitted changes. WSL2 Linux x86_64, 8 processors; Python 3.14.4 (`.venv`) with numpy 2.5.5, pandas 3.1.1, xarray 2026.9.0, netCDF4 1.7.5.1.post1, matplotlib 3.11.2; GNU Fortran 15.2.0; `src_main/MAIN_cmf` of 2026-11-24 (`environment.txt`).

### Commands and results

All from `tutorial/tutorial03_river_depth_sensitivity/`, Python environment switched on.

| # | Command | Result | Wall time | Log |
| --- | --- | --- | --- | --- |
| 0 | learner starting state | `out/` and `input/map/` hold only README.md; no `s03_run_deep_channel.sh`; `RIVHGT_INCREMENT_M = 0.0` | — | `00_start_state.log` |
| 1 | `python s01_prepare_map.py` (0.0) | `[MAP]` lines; `[STOP] RIVHGT_INCREMENT_M is 0.0 m…`; exit status 1; no file written | < 1 s | `01_…` |
| 2 | edit to 3.0; `python s01_prepare_map.py` | `[SUCCESS] Wrote …/input/map/rivhgt_deep.nc`; 6566 river cells, 3034 missing; shared map checksum unchanged | < 1 s | `02_…` |
| 3 | copy, two edits, `diff` | lines 16 (`PROJ`) and 19 (`RIVHGT`) only; identical to `design/reference/s03_run_deep_channel.sh` | — | `03_…` |
| 4 | `bash s02_run_control.sh` | `[SUCCESS] control completed in 389 s` | 6 min 31 s | `04_…` |
| 5 | `bash s03_run_deep_channel.sh` | `[SUCCESS] deep_channel completed in 171 s` | 2 min 55 s | `05_…` |
| 6 | `diff` of the namelists | `CRIVHGT`, `CRESTDIR`, `COUTDIR` only | — | `06_…` |
| 7 | `python a01_analyze_outputs.py` | three points at 102.625°E 17.875°N (6.1 km), 104.875°E 11.625°N (9.4 km), 105.875°E 10.125°N (11.3 km); flood day 21 September 2000 (Control water surface at Phnom Penh 12.50 m); delta study area 210 cells; three NetCDF files | 53 s | `07_…` |
| 8 | `bash s04_downscale_event.sh` | downscaler compiled (with `-Wconversion` warnings); both experiments 129600 pixels, 95543 assigned | 29 s | `08_…` |
| 9 | `python v01_plot_results.py` | `[WARNING] cmf_colormap is not installed…`; six figures written to `out/figures/` | 37 s | `09_…` |

Total wall time of commands 1–9: about 11 min 30 s.

### Checks

| Check | Result | Log |
| --- | --- | --- |
| Model outputs: variables, units, time | All 8 files: dims (time, lat, lon), 366 × 120 × 80; units `m3/s`, `m`, `m`, `1`; time "seconds since 2000-01-01 00:00", first 2000-01-02 00:00, last 2001-01-01 00:00 (end of each day); missing value 1.0 × 10²⁰; 3453 cells with values | `10_…` |
| Data the figures plot saved in `out/analysis/` | `three_points.nc` (experiment 2 × point 3 × day 366), `flooded_area.nc` (2 × 366), `flood_day_differences.nc` (120 × 80, four variables); days 2000-01-01 to 2000-12-31; flood day in attributes. Figure 1 reads the two maps; Figures 3 and 5 also read `fldfrc` from `out/<PROJ>/` directly; Figure 6 reads `out/downscaling/` | `10_…` |
| Nothing written outside the named places | No file changed in the repository outside the tutorial folder; inside it, outside `out/` and `design/records/`, only `s01_prepare_map.py` (the learner's edit), `s03_run_deep_channel.sh`, `input/map/rivhgt_deep.nc` | `12_…` |
| Shared inputs unchanged | `rivhgt.nc`, `runoff2000.nc`, `nextxy_noedge.nc`, `ctmare.nc`: checksums OK | `11_…` |
| Experiments kept apart | rerun without `--force` stops with `[ERROR] Outputs already exist…`; with `--force` (88 s) Control outputs and an unrelated `out/unrelated_check/keep.txt` unchanged (checksums OK); test file removed afterwards | `13_…` |
| Rerun reproduces the analysis | the analysis recomputed after the rerun gives identical sums for every variable | `14_…` |
| Reset | in a temporary copy: `out/` back to README.md only, `input/map/rivhgt_deep.nc` and `s03_run_deep_channel.sh` removed, `RIVHGT_INCREMENT_M = 0.0`; unrelated `input/unrelated_note.txt` and `learner_notes.txt` kept; copy deleted afterwards | `15_…` |
| Figures render | six PNGs written; Figures 2 and 5 opened: axis labels, units, legend, shared colour scale of the two flooded-area maps, dashed delta study area | — |

### Warnings, failures, and checks not done

- **Run time over the limit.** The researcher asked for runs under 5 minutes (record 03). The Control run took 389 s and the whole workflow about 11 min 30 s. Deep Channel took 171 s, and 88 s when rerun; Control and Deep Channel use the same settings, so the spread suggests machine load, but this run cannot show the cause. Each run writes a 46 MB `log_CaMa.txt`. Tutorial design A.2 #7 is open.
- **Reset not run at the start.** The permission check gave no verdict for the reset script twice. The starting state was checked read-only instead (command 0), and the reset was tested later in a temporary copy.
- **Colour map.** `cmf_colormap` is not installed (record 21): the figures use `viridis`, with the printed warning.
- **Compiler warnings.** `gfortran -Wall` printed conversion warnings for the maintained downscaler source (`etc/downscale_flddph/src/downscale_flddph_trib.F90`); the build and both runs completed.
- **File modes.** `input/map/rivhgt_deep.nc` and the downscaler input files are written with mode 0600 (owner only), from the temporary-file step of `s01` and `a02`. The runs read them without problems.
- Not done: comparison with the maintained `mek02` sample (the settings differ by decision, record 08); any judgement of the scientific results.

### State left for Step 3.4

The real tutorial folder holds the full run: `s01_prepare_map.py` at 3.0, `s03_run_deep_channel.sh`, `input/map/rivhgt_deep.nc`, and `out/`. The researcher approves figures from `out/figures/`; the folder is reset to the learner start after the reference figures are copied.
