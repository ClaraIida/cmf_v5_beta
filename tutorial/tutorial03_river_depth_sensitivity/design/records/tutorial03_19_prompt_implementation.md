# Prompt: implementation

**Record:** 19 · prompt · Phase 3, Step 3.1 · 2026-12-07
**Drafted by:** the AI as Chat AI, from the Phase 3 tasks in record 07 and the decisions in records 08, 14, 16, 17, and 18. For the researcher to read and correct before Step 3.2. Exact prompt text follows.

```text
Task: implement tutorial/tutorial03_river_depth_sensitivity/ from its two approved
designs. Adapt the provided scripts in design/provided/scripts/; do not write new
tools where a provided script or a maintained tool already does the job. Add no
scientific setting that is not in design/tutorial03_tutorial_design.md.

Scripts (names under the guide's naming rules; reads and writes from Section 5
of the tutorial design):

1. s01_prepare_map.py — from provided s01-prepare_map.py.
   Reads map/mekong_15min/netcdf/rivhgt.nc (shared, read-only).
   Writes input/map/rivhgt_deep.nc (not map_modify/).
   Learner activity 1: provided starting state RIVHGT_INCREMENT_M = 0.0. When run
   with 0.0, it first prints a few values of the shared river-depth map (variable,
   units, number of river cells, how many are at the 1.0 m minimum, the largest
   depth, and a short sample of values, each with its unit), then stops with a
   clear message asking the learner to set RIVHGT_INCREMENT_M to 3.0. Keep the
   existing checks (checksum of the shared file, mask, grid, dtype, +3.0 m) and
   the [SUCCESS] and [CHECK] lines; keep --force for replacing its own output.
   Complete solution: design/reference/s01_prepare_map.py with 3.0.

2. s02_run_control.sh — merge provided s02-run_control.sh and run-experiment.sh
   into one script the learner can copy. A "User settings" block near the top
   holds PROJ="control" and RIVHGT (the shared map), with short inline comments,
   following the shell conventions in the root AGENTS.md. Keep every other
   setting of the provided namelist unchanged, including
   CNEXTXY = nextxy_noedge.nc and DT = 600 (record 08), the period
   2000-01-01 to 2001-01-01, cold start, and CVARSOUT. Writes only out/$PROJ/.
   Keep the --force behaviour and the [STEP], [SUCCESS], [ERROR] messages.

3. s03_run_deep_channel.sh — learner-created (activity 2): a copy of
   s02_run_control.sh with PROJ="deep_channel" and RIVHGT pointing to
   input/map/rivhgt_deep.nc. Do not put it at the top of the folder. Complete
   solution: design/reference/s03_run_deep_channel.sh.

4. a01_analyze_outputs.py — from provided a01-analyze_outputs.py.
   Points (record 08): Vientiane, Phnom Penh, Can Tho, as in the provided SITES.
   Flood day: the day of the highest Control water surface at Phnom Penh.
   Flooded-area sum: the delta study area, 104–108°E, 8–13°N, cells by centre.
   Writes to out/analysis/ (not analysis/), as NetCDF with coordinates, units,
   period, source files, and processing notes (guide Section 6): the daily
   outflw, rivdph, sfcelv at the three points in both experiments; the daily
   flooded area of the delta study area in both experiments; the flood day and
   the Deep Channel minus Control maps on it. A small CSV with the flood day may
   stay if a02 needs it. Remove every "PROVISIONAL" label from printed lines and
   file attributes: these choices are decided. Print the flood day's date.

5. a02_prepare_downscale_input.py — from the provided file. Reads the flood day
   from out/analysis/ and the Deep Channel map from input/map/rivhgt_deep.nc.

6. s04_downscale_event.sh — from the provided file. Keeps the lower Mekong map
   area 102–108°E, 9–15°N (record 08) and the maintained downscaler
   etc/downscale_flddph/src/downscale_flddph_trib.F90. Writes only out/bin/ and
   out/downscaling/<PROJ>/; links to map/mekong_15min without writing to it.

7. v01_plot_results.py — from the provided file. Reads out/analysis/,
   out/downscaling/, and the two river-depth maps. Writes out/figures/ (not
   figure/), in the manual's order (record 17):
     tutorial03_fig01_channel_depth.png
     tutorial03_fig02_water_at_three_points.png
     tutorial03_fig03_control_flood_day.png
     tutorial03_fig04_flood_day_differences.png
     tutorial03_fig05_flooded_area.png
     tutorial03_fig06_flood_depth_fine.png
   Before changing a figure, read the README.md summaries in visualization/ and
   follow its rules. Colour map (tutorial design A.2 #8, open): do not install
   anything; report whether cmf_colormap can be used and what happens without it.

Also:
- design/reference/tutorial03_reset.sh: deletes only the generated paths it
  names (out/ except out/README.md, input/map/rivhgt_deep.nc,
  s03_run_deep_channel.sh) and returns s01_prepare_map.py to 0.0 if changed;
  keeps everything else.
- .gitignore: /input/map/rivhgt_deep.nc and /s03_run_deep_channel.sh.
- READMEs updated in the same change: the tutorial folder (one row per script),
  input/ (and input/map/), out/ (each subfolder), design/reference/.
- Reference figures are not shown in the manual (record 18); do not copy any
  figure to appendices/reference_figures/ now — that is Step 3.4.

Commands: give the exact commands, in order, from a clean start, each with the
folder to run it from, what it should print or create, and roughly how long it
takes. Include running s01_prepare_map.py once before the edit. Do not run the
workflow: that is Step 3.3.
```
