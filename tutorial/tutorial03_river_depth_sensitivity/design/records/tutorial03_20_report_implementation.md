# Report: implementation

**Record:** 20 · report · Phase 3, Step 3.2 · 2026-12-07
**By:** the AI as Agent AI, answering record 19. Branch `tutorial-guideline-redesign`. Nothing was run except syntax checks; nothing was committed.

## Files created or changed

In `tutorial/tutorial03_river_depth_sensitivity/`:

| File | What and why |
| --- | --- |
| `s01_prepare_map.py` | From provided `s01-prepare_map.py`. Writes `input/map/rivhgt_deep.nc` (was `map_modify/`). New: always prints a few values of the shared map first (`[MAP]` lines: variable and units, river cells, cells at the 1.0 m minimum, median and largest depth, the five deepest channels with their positions), then, while `RIVHGT_INCREMENT_M` is not 3.0, prints a `[STOP]` line and exits with status 1 (no traceback). Checks kept: shared-map checksum, mask, grid, dtype, +3.0 m. `--force` kept. |
| `s02_run_control.sh` | Provided `s02-run_control.sh` and `run-experiment.sh` merged. A "User settings" block (root AGENTS.md shell conventions) holds `PROJ="control"` and `RIVHGT`. Every namelist value is unchanged, including `nextxy_noedge.nc` and `DT=600`. Messages: `[STEP 1/1]`, `[SUCCESS]`, `[ERROR]`. The provided check for the Python executable was dropped: this script does not use Python. |
| `a01_analyze_outputs.py` | From the provided file. Writes NetCDF to `out/analysis/`: `three_points.nc` (experiment × point × day: `outflw`, `rivdph`, `sfcelv`; cell positions and distances), `flooded_area.nc` (experiment × day, km²), `flood_day_differences.nc` (four Deep Channel minus Control maps; the flood day in attributes). The flood day and model time are attributes of all three. No "PROVISIONAL" labels. Prints the three cells, the flood day as a date, and the delta study area. The provided CSVs and `output_summary.csv` are no longer written; the provided checks of the first and last model times and of the flooded-fraction range were dropped (the run report checks the time coordinate instead). Points are chosen among routed cells (cells with model output), not cells with a catchment area; for the three points the result is the same cells (record 07). |
| `a02_prepare_downscale_input.py` | From the provided file. Reads the flood day from `out/analysis/flood_day_differences.nc` and the Deep Channel map from `input/map/`. `--output` is now required (always given by `s04`). |
| `s04_downscale_event.sh` | From the provided file. The lower Mekong map area and resolution are in a "User settings" block. Reads the flood day from `out/analysis/`; writes `out/bin/` and `out/downscaling/<PROJ>/flddph_1min.bin` (was `…_provisional.bin`); the "provisional" warning line removed. |
| `v01_plot_results.py` | From the provided file. Reads `out/analysis/` NetCDF; writes `out/figures/tutorial03_fig01_channel_depth.png` … `tutorial03_fig06_flood_depth_fine.png` in the manual's order. Changes: (1) the water-depth panel was labelled "River-channel depth snapshot", a different quantity: now "Water depth, end of day"; (2) the two flooded-area maps in Figure 5 now share one colour scale (visualization guideline, "Comparability"), as the provided version gave each its own; (3) a `[WARNING]` line when `cmf_colormap` is missing, instead of a silent switch to `viridis`; (4) titles name the quantity and the day, with no "provisional" wording; (5) Figure 5's maps are titled by experiment and quantity, its time series names the delta study area. |
| `design/reference/s01_prepare_map.py` | Solution to activity 1 (`RIVHGT_INCREMENT_M = 3.0`). |
| `design/reference/s03_run_deep_channel.sh` | Solution to activity 2: differs from `s02_run_control.sh` in `PROJ` and `RIVHGT` only. |
| `design/reference/tutorial03_reset.sh` | Removes everything in `out/` except `out/README.md`, `input/map/rivhgt_deep.nc`, `s03_run_deep_channel.sh`; sets `RIVHGT_INCREMENT_M` back to 0.0. |
| `.gitignore` | `/input/map/rivhgt_deep.nc`, `/s03_run_deep_channel.sh`. |
| `README.md`, `input/README.md`, `input/map/README.md` (new), `out/README.md`, `design/reference/README.md` | One row per script or file; `out/` subfolders listed. |

Outside the tutorial: `tutorial/templates/tutorialNN_name_of_activity/out/README.md` — the `figures/` row no longer says "compare with `appendices/reference_figures/`", to match record 18.

## Checks run

- `sh -n` on `s02_run_control.sh`, `s04_downscale_event.sh`, `design/reference/s03_run_deep_channel.sh`, `design/reference/tutorial03_reset.sh`: all passed.
- Python `compile()` (no files written) on all five Python files: all passed.
- `diff` of each solution against its learner file: only the intended lines differ.
- Not done: running any script; `pyflakes` (not installed).

## Commands, in order, from a clean start

From the repository root, with `cmf_root` set. Times are unknown until Step 3.3.

| # | Folder | Command | Should print or create |
| --- | --- | --- | --- |
| 0 | repository root | `source .venv/bin/activate` | the Python environment switched on |
| 1 | `tutorial/tutorial03_river_depth_sensitivity` | `python s01_prepare_map.py` | `[MAP]` lines, then `[STOP] RIVHGT_INCREMENT_M is 0.0 m…`; exit status 1; no file |
| 2 | same | edit `RIVHGT_INCREMENT_M = 0.0` → `3.0`, then `python s01_prepare_map.py` | `[MAP]` lines, `[SUCCESS] Wrote …/input/map/rivhgt_deep.nc`, `[CHECK]` lines |
| 3 | same | `cp s02_run_control.sh s03_run_deep_channel.sh`; edit `PROJ` and `RIVHGT`; `diff s02_run_control.sh s03_run_deep_channel.sh` | `diff` shows lines 16 and 19 only |
| 4 | same | `bash s02_run_control.sh` | `[STEP 1/1] Running control…`, `[SUCCESS] control completed in <n> s`; `out/control/` |
| 5 | same | `bash s03_run_deep_channel.sh` | the same for `deep_channel`; `out/deep_channel/` |
| 6 | same | `diff out/control/input_cmf.nam out/deep_channel/input_cmf.nam` | `CRIVHGT`, `CRESTDIR`, `COUTDIR` only |
| 7 | same | `python a01_analyze_outputs.py` | `[POINT]` × 3, `[FLOOD DAY]`, `[AREA]`, `[SUCCESS]`; three files in `out/analysis/` |
| 8 | same | `bash s04_downscale_event.sh` | `[STEP] Compiling…` (first time), `[STEP 1/2]`, `[STEP 2/2]`, a `[CHECK]` and `[SUCCESS]` per experiment; `out/downscaling/` |
| 9 | same | `python v01_plot_results.py` | possibly `[WARNING] cmf_colormap…`; six `[SUCCESS] Wrote …` lines; `out/figures/` |

## Colour map (tutorial design A.2 #8)

`cmf_colormap` lives in `visualization/cmf_colormap/` and does not import in `.venv` (record 07). The tutorial README's Tutorial02 section installs it with `python -m pip install -e ./visualization/cmf_colormap`. Without it, `v01` prints a `[WARNING]` and uses `viridis`. Nothing was installed. The researcher decides before approving reference figures.

## What could not be implemented as written

- `a02_prepare_downscale_input.py` is a helper called by `s04`, but the approved tutorial design names it with a step prefix. The guide (Section 2) says helpers have no prefix. Kept as named; marked "helper, not run directly" in the README. Researcher decision: rename (for example `prepare_downscale_input.py`) or keep.
- The lower Mekong map area is set in `s04` and repeated in `v01` (`LOWER_MEKONG_MAP_AREA`, `FINE_SHAPE`); the delta study area is set in `a01` and repeated in `v01`. A change in one place needs the other.

## Guide gaps

- Section 6 says `tutorialNN_reset.sh` "keeps the learner's settings and inputs", but Section 2 and Step 3.3 use it to return to the learner starting state. The approved prompt (record 19) asked for the starting state, so the reset removes the learner's map and script and sets `RIVHGT_INCREMENT_M` back to 0.0.
- Step 3.2 Step 2 again uses `git diff` on a folder not yet in Git.
