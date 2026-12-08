# Record 45 — report: manual revised to the new guide

| Field | Value |
| --- | --- |
| Tutorial | `tutorial03_river_depth_sensitivity` |
| Phase | 4 (revision of Step 4.1 to the guide changes of record 42) |
| Date | 2026-12-08 |
| Kind | report |
| Who | Agent AI |
| Related files | `tutorial03_manual.md`; `design/tutorial03_manual_design.md`; evidence record 43; draft reasons record 44 |

## Content

Researcher: "use Yamazaki 2025 and update the tutorial now".

### Evidence

The workflow was rerun from a clean start (reset script, then every command) with every planned exercise command, 2026-12-08 11:38–11:45 (record 43, about 6 min in all; Control 113 s, Deep Channel 153 s). All results equal records 22 and 25. Every new command and its printed answer in the manual is copied from record 43:

| Manual | Exercise | Evidence |
| --- | --- | --- |
| §2 | Find — `ls -lhF` of `map/mekong_15min/netcdf/` (shown as a short tree) | `ex02_find_map_files.log` |
| §3 | Check the result — `ls -lhF input/map` | `ex03_list_input_map.log` |
| §4 | Find — `grep -n "RIVHGT" s02_run_control.sh` | `ex04_find_rivhgt_lines.log` |
| §5 | Check the result — `ls -lhF out` | `ex05_list_out.log` |
| §5 | Steps 1–4 (runs, listing, namelist diff) | `04_…`, `05_…`, `06_ls_out_control.log`, `06_diff_namelists.log` |
| §8 | Check the numbers — three points on the flood day | `ex08_three_points_flood_day.log` |
| §9 | Check the numbers — discharge both ways and the colour cap | `ex09_discharge_both_ways.log` |
| §9 | Think about it — yearly mean discharge at the three points | `ex09_yearly_mean_discharge.log` |
| §10 | Check the numbers — the delta study area on the flood day | `ex10_flooded_area_flood_day.log` |
| §11 | Check the numbers — the whole map over 2000 | `ex11_whole_map_over_2000.log` |

### Changes to the manual

- §1: opening question (which output changes most and least), answered in §11.
- §2: the map tool's settings lines (`map/tools/script_params/s01-channel_params.sh` lines 28–32); Find exercise; open question on the 1 m minimum.
- §3: Check the result (the new file); Think about it — the map edit against `HO=3.0` (4.0 m against 3.5 m for a 25 m³/s river).
- §4: Find exercise (`grep`).
- §5: Check the result (`ls out`); open question on the start from empty rivers; run times now from records 22 and 43 (113 s to 389 s).
- §6: table of the three points (model cell, distance, distance above the river mouth from record 07); Find exercise recalling Tutorial02's location map (`../tutorial02-mekong_netcdf_4exp/sample_figure/f01a-upstream_area.png`, tracked in Git). The answer's statement that Phnom Penh is "the cell just south of Prek Kdam, where the Tonle Sap river joins the Mekong" is from the researcher's modified manual; the agent has not checked Tutorial02's station list.
- §7: reason for the deep channels near the river mouth; Think about it — four times as much water against about 28 % more.
- §8: two discussion paragraphs with the reasons of record 44; Check the numbers (three points); the Phnom Penh calculation moved into its answer; open question kept.
- §9: reason for the lower water surface; Check the numbers (discharge both ways, colour cap); Think about it — Can Tho's extra water (+24 %).
- §10: reason for less flooding; Check the numbers (flood-day area, about a tenth less); Check the numbers (deepest pixel); open question on the box's edges.
- §11: Check the numbers answering the opening question (discharge +2 %, water surface −2.37 m, flooded area −30 %); summary table extended; the conclusion with Yamazaki (2025) in the researcher's wording; five open questions; Further reading.
- Learning Checks: §7, §9, §10 adjusted to the new reasons; the same changes are in the manual design.

### Rules checked

Every section that runs commands or explains, except the introduction, has at least one exercise; every figure section at least two (18 exercises). One to three Learning Checks per section; none in §1, §6, §11. Links and anchors resolve; no section shows or links a reference figure.

### Open

- The reasons and the two new findings (record 44) await the researcher's approval; the manual already uses them.
- The agent has not read Yamazaki (2025); the conclusion linked to it is the researcher's wording.
