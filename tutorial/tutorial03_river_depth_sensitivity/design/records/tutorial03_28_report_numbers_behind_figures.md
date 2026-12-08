# Record 28 — report: numbers behind the figures

| Field | Value |
| --- | --- |
| Tutorial | `tutorial03_river_depth_sensitivity` |
| Phase | 3 (Step 3.4, Step 2) |
| Date | 2026-12-08 |
| Kind | report |
| Who | Agent AI |
| Related files | `out/analysis/*.nc`, `out/<PROJ>/o_*2000.nc`, `out/downscaling/*/flddph_1min.bin`, both river-depth maps, from the run in records 25–26 (results identical to records 22–23) |

## Content

The researcher allowed the agent to use Guide 01's tutorial (`tutorial/archive/guide01_workflow_example/`: `manual_workflow_example.md`, `tutorial_design.md`) to choose which numbers to print: "ok for these i will allow you to look at guide 01 tutorial template as that was developed by Dai and he would know best". Guide 01's manual reports, per figure: the map check counts (Figure 1); the flood-day rule and date (Figures 2–3); the delta study area's flooded area of each experiment on the flood day (Figure 4 there, 5 here); the 1-minute pixel counts and depth ranges (Figure 6). For the time series and difference maps it gives no numbers, only cautions that responses differ by place and sign. The values below add those the agent proposed in its previous reply. Numbers only; no description or interpretation.

The four numbers Guide 01's manual prints are the same in this run: 38,149 km² and 34,383 km² (flooded area on the flood day), 95,543 assigned pixels, and 17.54 m and 16.00 m (largest 1-minute depths); the flood day is 21 September 2000 in both.

```text
== Figure 1: channel depth
Shared map: 6566 river cells; 3034 missing cells; depth 1.00 m to 10.85 m; 5031 cells at 1.00 m
Deep Channel map: depth 4.00 m to 13.85 m; difference 3.00 m to 3.00 m
  Vientiane: channel depth 6.04 m (Control), 9.04 m (Deep Channel)
  Phnom Penh: channel depth 10.75 m (Control), 13.75 m (Deep Channel)
  Can Tho: channel depth 10.84 m (Control), 13.84 m (Deep Channel)

== Figure 2: three points (flood day 21 September 2000)
-- sfcelv (m)
  Vientiane: flood day Control 161.71 m, Deep Channel 157.51 m, difference -4.20 m; difference over 2000: mean -2.91 m, smallest -4.20 m (21 Sep), largest -1.20 m (14 Jul)
  Phnom Penh: flood day Control 12.50 m, Deep Channel 11.88 m, difference -0.62 m; difference over 2000: mean -0.57 m, smallest -2.04 m (29 Dec), largest +0.23 m (31 Jan)
  Can Tho: flood day Control 2.98 m, Deep Channel 2.58 m, difference -0.41 m; difference over 2000: mean -0.26 m, smallest -0.73 m (08 Dec), largest +0.01 m (01 Feb)
  Vientiane: Control water surface highest on 09 September (166.16 m)
  Phnom Penh: Control water surface highest on 21 September (12.50 m)
  Can Tho: Control water surface highest on 27 September (3.05 m)
-- rivdph (m)
  Vientiane: flood day Control 9.85 m, Deep Channel 8.65 m, difference -1.20 m; difference over 2000: mean +0.09 m, smallest -1.20 m (21 Sep), largest +1.80 m (14 Jul)
  Phnom Penh: flood day Control 19.95 m, Deep Channel 22.33 m, difference +2.38 m; difference over 2000: mean +2.43 m, smallest +0.96 m (29 Dec), largest +3.23 m (31 Jan)
  Can Tho: flood day Control 13.12 m, Deep Channel 15.72 m, difference +2.59 m; difference over 2000: mean +2.74 m, smallest +2.27 m (08 Dec), largest +3.01 m (01 Feb)
-- outflw (m³/s)
  Vientiane: flood day Control 11409.99 m³/s, Deep Channel 9079.28 m³/s, difference -2330.70 m³/s; difference over 2000: mean +0.00 m³/s, smallest -2330.70 m³/s (21 Sep), largest +3379.44 m³/s (14 Jul)
  Phnom Penh: flood day Control 54899.85 m³/s, Deep Channel 57347.24 m³/s, difference +2447.39 m³/s; difference over 2000: mean +344.77 m³/s, smallest -4953.48 m³/s (30 Oct), largest +5354.75 m³/s (22 Jun)
  Can Tho: flood day Control 20106.24 m³/s, Deep Channel 26653.34 m³/s, difference +6547.10 m³/s; difference over 2000: mean +2268.81 m³/s, smallest -837.60 m³/s (30 Dec), largest +6572.61 m³/s (23 Sep)

== Figure 3: Control on the flood day (21 September 2000)
  outflw: -17498.29 to 62659.67 m³/s (largest at 105.375°E, 11.875°N)
  rivdph: 0.00 to 27.75 m (largest at 106.125°E, 12.625°N)
  sfcelv: -0.00 to 5061.52 m (largest at 90.625°E, 33.875°N)
  fldfrc: 0.00 to 1.00  (largest at 103.875°E, 13.125°N)
  cells with flooded fraction > 0.5: 70

== Figure 4: Deep Channel minus Control on the flood day
  outflw: smallest -5010.641 m³/s at 105.875°E 13.125°N; largest +6547.100 m³/s at 105.875°E 10.125°N; cells lower 2140, higher 1130, equal 183 of 3453
  rivdph: smallest -2.887 m at 106.375°E 13.375°N; largest +3.186 m at 100.125°E 17.125°N; cells lower 1439, higher 1931, equal 83 of 3453
  sfcelv: smallest -5.887 m at 106.375°E 13.375°N; largest +0.186 m at 100.125°E 17.125°N; cells lower 3394, higher 16, equal 43 of 3453
  fldfrc: smallest -0.414  at 94.625°E 16.875°N; largest +0.009  at 100.125°E 17.125°N; cells lower 2316, higher 15, equal 1122 of 3453
  water surface change: drop of more than 3.00 m in 773 cells; 2.995–3.005 m in 1190; drop less than 3.00 m in 1431; no drop or a rise in 59 cells (of 3453)

== Figure 5: flooded area of the delta study area
  control: 38,149 km² on the flood day; highest 38,781 km² on 13 October; 9,443 km² on 31 December
  deep_channel: 34,383 km² on the flood day; highest 34,538 km² on 20 September; 3,783 km² on 31 December
  Deep Channel minus Control: -3,766 km² on the flood day; largest reduction -8,775 km² on 15 November; cells in the area: 210

== Figure 6: 1-minute flood depth, lower Mekong map area
  control: 129600 pixels; 95543 assigned; 23645 with flood depth > 0 m; depth 0.00 m to 17.54 m
  deep_channel: 129600 pixels; 95543 assigned; 21926 with flood depth > 0 m; depth 0.00 m to 16.00 m
```
