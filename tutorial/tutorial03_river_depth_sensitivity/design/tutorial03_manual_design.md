# Tutorial03 Manual Design: Deepen every river channel by 3 m and compare the river and floods

**Status:** approved for implementation, 2026-12-07, Clara

This file plans `tutorial03_manual.md`. The experiment, scripts, and outputs are
defined in [`tutorial03_tutorial_design.md`](tutorial03_tutorial_design.md); this
file decides how learners are taught them. It contains no manual prose and no
results.

Files, commands, variables, and outputs named below are checked in Appendix A.1 (Step 2.3, record 16). The learner scripts do not exist yet: Phase 3 adapts them from `design/provided/scripts/`, so statements about them are Proposed, with the provided line that supports them.

## 1. Learners

- **Who they are:** researchers and students with basic hydrology who have done Tutorials 01 and 02.
- **They can already:** build `src_main/MAIN_cmf`, switch on the Python environment, set `cmf_root`, run a run script, keep experiments apart with `PROJ`, and open NetCDF output (tutorial design, Section 0).
- **Opening question (record 43):** After making every channel 3 m deeper, which output changes the most: discharge, water surface elevation, or flooded area? Which changes the least? Asked at the end of Section 1, answered in Section 11.
- **Research to cite:** none (record 54: Yamazaki (2025) removed by the researcher; the conclusion rests on the run's numbers).
- **New to them:** where CaMa-Flood's channel depth comes from; how to change a map parameter in a tutorial-owned copy and select it in an experiment; how the model's water surface elevation, water depth, discharge, and flooding respond when every channel is 3 m deeper.

## 2. How learners think

<!-- Copied word for word from design/records/tutorial03_11_chat_how_learners_think_correction.md,
     with "the mouth" → "the river mouth" at the researcher's request (record 32).
     Only the researcher changes this section. -->

```text
# How learners think: river-depth sensitivity

Learners already know:
- Discharge, hydrographs, floodplains, and how a flood wave travels.
- From Tutorials 01 and 02: how to build the model, run a run script, keep
  experiments apart with PROJ, and open NetCDF output.
- That a bigger channel carries more water before it overflows its banks.

What they will expect, correctly:
- A deeper channel holds more water before spilling, so the floodplain floods less.
- Lowering the channel bed lowers the water surface elevation.

The real puzzle of this tutorial:
- How much does the water surface elevation drop compared with the 3 m the bed was lowered,
  and why does that drop change from upstream to near the river mouth?

Likely confusions:
- Channel depth and water depth. Channel depth is the map setting learners
  change: from the bank top down to the bed. Water depth is what the model
  calculates: from the bed up to the water surface. Adding 3 m to the channel
  depth does not add 3 m of water.
- The channel water level may not necessarily drop by 3 m when the channel
  is deepened by 3 m.
- The water level at the river mouth. Learners may expect the sea to set it.
  This model is given no sea level: the water level just beyond the river
  mouth is held at the height of the river bank there (0.0 m), the same in
  both experiments.

The core concept, in my words:
- Deepening a channel increases its flow capacity, lowers the water surface elevation,
  and reduces flooding.
```

## AI's assumptions on how learner's think

<!-- At the researcher's request (record 10): the AI's first draft of the block above,
     before the researcher's corrections. Not used for planning; Section 2 is. -->

```text
# How learners think: river-depth sensitivity

Learners already know:
- Discharge, hydrographs, floodplains, and how a flood wave travels.
- From Tutorials 01 and 02: how to build the model, run a run script, keep
  experiments apart with PROJ, and open NetCDF output.
- That a bigger channel carries more water before it overflows its banks.

What they will expect, correctly:
- A deeper channel holds more water before spilling, so the floodplain floods less.
- Lowering the channel bed lowers the water surface.

The real puzzle of this tutorial:
- How much does the water surface drop compared with the 3 m the bed was lowered,
  and why does that drop change from upstream to near the river mouth?

Likely confusions:
- Channel depth and water depth. Channel depth is the map setting learners
  change: from the bank top down to the bed. Water depth is what the model
  calculates: from the bed up to the water surface. Adding 3 m to the channel
  depth does not add 3 m of water.
- Water depth and water surface. The bed drops, so water depth can rise while
  the water surface falls.
- The water level at the river mouth. Learners may expect the sea to set it.
  In this model it is held at the mouth cell's bank top (0.0 m) in both
  experiments.

The core concept, in my words:
- Deepening a channel increases its flow capacity and lowers the water surface.
```

## 3. Outcomes, sections, and checks

| Outcome (tutorial design, Section 1) | Taught in section | Learning Check that assesses it |
| --- | --- | --- |
| 1. Explain where the starting river depth of each channel comes from | 2. Read the river-depth map | S2: why most channels are 1.0 m deep; S7: why the deepest channels lie along the main river |
| 2. Create a river-depth map 3 m deeper in every river cell, without changing the shared map | 3. Deepen the river channels by 3 m | S3: make the deepened map; why the shared map is unchanged |
| 3. Create the Deep Channel experiment by copying and editing the Original Channel run script | 4. Copy and edit the run script | S4: make the experiment; why both `PROJ` and `RIVHGT` change |
| 4. Check that the experiments write to separate folders and differ only in the river-depth file | 5. Run both experiments | S5: show the namelists differ only in the river-depth file and folders |
| 5. Compare discharge, water depth, and water surface elevation at three points with the 3 m deepening | 8. Follow the water surface elevation at three points; 9 | S8: why the drop is or is not 3 m; how it changes towards the river mouth; S9: main river versus small rivers |
| 6. Explain how deepening changes the flooded area | 10. Measure and map the flooding | S10: fraction versus area; where the water goes; what the finer map adds |

## 4. Section plan

Synced with the approved manual on 2026-12-08 (record 53): one block per manual section, in order. Findings, reasons, activities, and ideas are carried over unchanged; questions, steps, exercises, and Learning Checks are read from the manual.

### Section 1: Set up the terminal

- **Kind:** do
- **Question:** none (do section; the title says what learners do)
- **Learners do:** read and answer the exercises
- **Ideas explained:** the two experiments, Original Channel (`control`) and Deep Channel (`deep_channel`), differ only in the river-depth map; all results are simulated (tutorial design, Section 6); the reference figures are mentioned once, in the Appendices table at the start, as the place to look if a figure is missing or looks different, and are never shown or linked in a section (record 18).
- **Exercises:** none (introduction)
- **Learning Checks:** none

### Section 2: Read the river-depth map

- **Kind:** explain
- **Question:** How deep is each channel at the start, and where does that depth come from?
- **Learners do:** Step 1 — run the script before changing it
- **Source shown:** `map/tools/script_params/s01-channel_params.sh` lines 28–32 (`HC`, `HP`, `HO`, `HMIN`).
- **Ideas explained:** channel depth is how far the bed lies below the bank top, set for every river cell by the map; it comes from the river's long-term mean discharge by the rule max(1.0 m, 0.1 × √Q), so small rivers sit at the 1.0 m minimum (tutorial design A.2 #6: one sentence, then Figure 2 later). Channel depth (the map setting) and water depth (what the model calculates) are two different depths, explained in one paragraph by the guide's "two things easy to mix up" pattern.
- **Figure:** 1 — channel cross-section (an explanation diagram, Section 5).
- **Exercises:** Find the river-depth map; Open question — the 1 m minimum
- **Learning Checks:**
  - I can explain why most channels are 1.0 m deep but those near the river mouth are 10.8 m, using the map tools' settings.
  - I can explain the difference between the channel depth and the water depth, using Figure 1.

### Section 3: Deepen the river channels

- **Kind:** do
- **Question:** none (do section; the title says what learners do)
- **Learners do:** Step 1 — set the deepening; Step 2 — make the Deep Channel river-depth map
- **Activity:** Activity 1 — starting file `s01_prepare_map.py`; edit: `RIVHGT_INCREMENT_M = 0.0` → `RIVHGT_INCREMENT_M = 3.0`; completion check: `[SUCCESS] Wrote …/input/map/rivhgt_deep.nc` and `[CHECK] +3.0 m on valid cells…`, and the file exists. How it is used later: Section 4 selects it.
- **Ideas explained:** a tutorial-owned copy keeps the shared map unchanged; the script checks the shared file is unchanged (its checksum line).
- **Exercises:** Think about it — add 3 m to the map, or to the formula?
- **Learning Checks:**
  - I can make a deeper river-depth map from the shared map (edit `RIVHGT_INCREMENT_M` in `s01_prepare_map.py`, run it, find the `[SUCCESS] Wrote` line).
  - I can explain how I know that the shared river-depth map did not change, using the script's `[CHECK]` lines.

### Section 4: Run both experiments

- **Kind:** do
- **Question:** none (do section; the title says what learners do)
- **Learners do:** Step 1 — copy the Original Channel run script; Step 2 — edit the copy; Step 3 — compare the two run scripts; Step 4 — run the Original Channel (`control`); Step 5 — run the Deep Channel (`deep_channel`); Step 6 — list the Original Channel output
- **Activity:** Activity 2 — starting file `s02_run_control.sh`; edits (a **Required:** list, script order): `PROJ="deep_channel"`; `RIVHGT` → the Deep Channel river-depth map in `input/map/`; completion check: `diff s02_run_control.sh s03_run_deep_channel.sh` shows only those two lines.
- **Ideas explained:** `PROJ` names the experiment and its output folder; `RIVHGT` is the river-depth map the script passes to the model (namelist `CRIVHGT`); the Deep Channel is a copy with those two lines changed; both runs start cold on 1 January 2000 with empty rivers.
- **Exercises:** Open question — a year that starts with empty rivers
- **Learning Checks:**
  - I can make an experiment that is different from the Original Channel only in the river depth (copy `s02_run_control.sh`, edit `PROJ` and `RIVHGT`, check with `diff`).
  - I can explain why the copy must change `PROJ` and `RIVHGT`, using the two output folders.

### Section 5: Analyse and plot the runs

- **Kind:** do
- **Question:** none (do section; the title says what learners do)
- **Learners do:** Step 1 — compare the two experiments; Step 2 — redraw the flood depth at finer resolution; Step 3 — draw the figures
- **Ideas explained:** the three river points; the flood day: the day the Original Channel water surface elevation at Phnom Penh is highest, used for both experiments (explained here, record 47); the figures appear in `out/figures/` only after this step.
- **Places shown:** the three points, in a table of model cells and distances (evidence `07_a01`). Their map is the right part of Figure 3, in Section 7 (records 60, 65). Tutorial02's location map is not used: Phnom Penh is not on it.
- **Exercises:** none
- **Learning Checks:** none

### Section 6: Compare channel depth

- **Kind:** read a figure
- **Question:** Where were the channels shallow or deep at the start, and what did the edit change?
- **Learners do:** read and answer the exercises
- **Ideas explained:** every river cell has a channel, so the maps are coloured almost everywhere on land; the depth rule explains where channels are deep.
- **Figure:** 2 — channel depth (tutorial design 4.3).
- **Findings (approved by the researcher 2026-12-08; AI-drafted at her request, records 29–32):**
  1. Most channels are at the 1.00 m minimum: 5,031 of the 6,566 river cells. The five deepest channels, 10.83 m to 10.85 m, all lie close to the river mouth, within 105.625–106.375°E, 9.625–10.125°N.
  2. Deep Channel adds exactly 3.00 m to every river cell, so channel depth runs from 4.00 m to 13.85 m instead of 1.00 m to 10.85 m.
  3. At the three points, channel depth goes from 6.04 m to 9.04 m at Vientiane, 10.75 m to 13.75 m at Phnom Penh, and 10.84 m to 13.84 m at Can Tho.
- **Reasons and new findings (AI-drafted, approved by the researcher 2026-12-08, records 44 and 46):**
  - Finding 1 **[new reason]:** the depth rule gives a deeper channel to a river that carries more water, max(1.0 m, 0.1 × √Q), so only rivers with a long-term mean discharge above 100 m³/s are deeper than 1.0 m. [map tool rule, record 07]
  - Finding 4 **[new]:** with the same width and length, a channel holds water in proportion to its depth before it spills, so a 1.00 m channel made 4.00 m deep holds four times as much, and the 10.85 m channel about 28 % more. [model relation: channel storage = length × width × depth, `cmf_ctrl_maps_mod.F90` line 1061, record 07]
- **Exercises:** Think about it — small and large rivers
- **Learning Checks:**
  - I can explain why the deepest channels are near the river mouth, using Figure 2 and the map tools' settings.
  - I can explain why 3 m matters more for a small river than for the main river, using the water each channel holds.

### Section 7: Follow the water surface elevation

- **Kind:** read a figure (the main section; two discussion paragraphs allowed)
- **Question:** Does the water surface elevation drop by the full 3 m at each point, and does the drop change towards the river mouth?
- **Learners do:** read and answer the exercises
- **Ideas explained:** discharge is a mean over the day; water depth and water surface elevation are values at the end of the day; the water surface elevation is the bed elevation plus the water depth (Figure 1 recalled); the water level just beyond the river mouth is held at the height of the river bank there, the same in both experiments (in words; no diagram, record 36).
- **Figure:** 1 — channel cross-section (recalled).
- **Figure:** 3 — the river through 2000 (tutorial design 4.3). Its map, on the right, shows where the three named points are; each row of graphs is labelled with the same name (record 60).
- **Findings (approved by the researcher 2026-12-08; AI-drafted at her request, records 29–32):**
  1. The water surface elevation drops at all three points, by less towards the river mouth: on the flood day (21 September 2000) by 4.20 m at Vientiane, 0.62 m at Phnom Penh, and 0.41 m at Can Tho; over 2000, by 2.91 m, 0.57 m, and 0.26 m on average.
  2. Only at Vientiane does it ever drop by the full 3 m or more (by up to 4.20 m). At Phnom Penh and Can Tho it drops by at most 2.04 m and 0.73 m, and on a few days, mostly in January, it is up to 0.23 m and 0.01 m higher.
  3. On the flood day the water depth is 1.20 m lower at Vientiane but 2.38 m and 2.59 m higher at Phnom Penh and Can Tho: downstream, more water fills the 3.00 m lower bed.
  4. On the flood day discharge is 2,331 m³/s lower at Vientiane and 2,447 m³/s and 6,547 m³/s higher at Phnom Penh and Can Tho.
- **In the manual (records 57–58, 2026-12-10):** the drop is a secondary idea, so the manual explains it once, here, and nowhere else. It gives the relation (water surface elevation = bed elevation + water depth, so the drop is 3 m minus the increase in water depth), one table of yearly means at the three points (water depth +0.09 m, +2.43 m, +2.74 m; drop 2.91 m, 0.57 m, 0.26 m), and two sentences of reason. Findings 2, 3, and 4 and the flood-day drops of finding 1 are not discussed; the flood-day numbers appear only in the Check the numbers exercise.
- **Reason (the researcher's chain, record 57):** deeper channel → less flood → more discharge on the same day further downstream → deeper water → the water surface elevation of the Deep Channel comes near the Original Channel. Upstream at Vientiane the yearly mean discharge does not change (5,055 m³/s in both experiments), so the water depth changes little and the yearly mean drop is almost the full 3 m. On the flood day the drop there is 4.20 m: the deeper channels pass the water earlier (Deep Channel discharge higher in June–July, lower August–October, same yearly mean), so on 21 September the discharge is 2,331 m³/s lower and the water 1.20 m shallower; the manual says this in the answer of the Check the numbers exercise (record 61). [record 28; `ex09_yearly_mean_discharge`; relation water surface elevation = bed elevation + water depth]
- **Replaced (record 57):** the earlier reasons for findings 1 and 3 ("the water level is held up by the water downstream").
- **Exercises:** Check the numbers — the three points on the flood day; Open question — the river mouth (how much of the small drop at Can Tho comes from the fixed level at the river mouth)
- **Learning Checks:**
  - I can explain why the water surface elevation does or does not drop by the full 3 m, using Figure 3 and the relation above.
  - I can find the point where the water surface elevation drops the least, using the water-surface-elevation graphs of Figure 3.

### Section 8: Map the flood day

- **Kind:** read a figure (two figures, each with its sentence before and discussion after)
- **Question:** Where in the basin is the water on the flood day, and where does the deepening change it?
- **Learners do:** read and answer the exercises
- **Ideas explained:** flooded fraction is a value at the end of the day; Deep Channel minus Original Channel; the colour scale of the differences is capped (how is given in the caption).
- **Figures:** 4 — Original Channel on the flood day, then 5 — differences on the flood day.
- **Findings (approved by the researcher 2026-12-08; AI-drafted at her request, records 29–32):**
  *Figure 4 (Original Channel):*
  1. On the flood day, 70 cells in the Original Channel are more than half flooded; the one fully flooded cell is at 103.875°E, 13.125°N.
  2. Discharge is largest, 62,660 m³/s, at 105.375°E, 11.875°N, and water depth is largest, 27.75 m, at 106.125°E, 12.625°N.
  2a. **[new, record 61]** The water-surface-elevation map follows the land height: from 0 m near the river mouth to 5,062 m in the mountains in the north, because the bed elevation is much larger than the water depth. It answers the first Learning Check below.
  *Figure 5 (Deep Channel minus Original Channel):*
  3. The water surface elevation is lower in 3,394 of the 3,453 simulated cells. It drops by about 3.00 m in 1,190 cells, by more than 3.00 m in 773, by less than 3.00 m in 1,431, and does not drop in 59; the change runs from 5.89 m lower to 0.19 m higher.
  4. Water depth and discharge change both ways: water depth is higher in 1,931 cells and lower in 1,439; discharge is lower in 2,140 cells and higher in 1,130. The flooded fraction is lower in 2,316 cells and higher in only 15.
- **Reasons and new findings (AI-drafted, approved by the researcher 2026-12-08, records 44 and 46):**
  - Finding 3 **[new reason]:** the water surface elevation is lower almost everywhere because the bed is 3.00 m lower and the water depth rises by at most 3.19 m on the flood day. [relation water surface elevation = bed elevation + water depth; record 28] Not in the manual: Section 7 already gives the relation (record 57).
  - Finding 5 **[new]:** over 2000, about a quarter more water passes Can Tho in the Deep Channel (yearly mean discharge 9,265 m³/s → 11,534 m³/s, +24 %), but 0 % more at Vientiane and 2 % more at Phnom Penh. Both experiments get the same runoff, so this water must reach the sea another way in the Original Channel, along another branch of the delta; which branch is an open question. [`ex09_yearly_mean_discharge`; water balance]
- **Exercises:** Check the numbers — discharge goes both ways; Think about it — where Can Tho's extra water comes from
- **Learning Checks:**
  - I can explain what the water-surface-elevation map of Figure 4 adds to its water-depth map, using the relation from Section 7.
  - I can find where the water surface elevation drops by less than 3 m on the flood day, using Figure 5.
  - I can explain why more water flows past Can Tho in the Deep Channel with the same runoff, using the yearly mean discharge.

### Section 9: Measure flooding in the delta

- **Kind:** read a figure (two figures, each with its sentence before and discussion after)
- **Question:** How does the deepening change the flooded area of the delta through 2000, and how does the flooded land look on the flood day?
- **Learners do:** read and answer the exercises
- **Ideas explained:** flooded fraction compared with flooded area (fraction × catchment area), by the "two things easy to mix up" pattern; the delta study area and the lower Mekong map area, each defined once with its corners; downscaling (redrawing the model's flood depth above the bank onto 1-minute land heights) adds no new physics.
- **Figures:** 6 — flooded area, then 7 — high-resolution flood depth.
- **Findings (approved by the researcher 2026-12-08; AI-drafted at her request, records 29–32):**
  *Figure 6 (the delta study area):*
  1. On the flood day, 34,383 km² of the delta study area is flooded in the Deep Channel against 38,149 km² in the Original Channel: 3,766 km² less.
  2. The flooded area shrinks faster after the peak in the Deep Channel: the difference grows to 8,775 km² on 15 November, and on 31 December 3,783 km² is still flooded against 9,443 km² in the Original Channel.
  3. Original Channel's flooded area peaks later and higher: 38,781 km² on 13 October, against 34,538 km² on 20 September in the Deep Channel.
  *Figure 7 (the lower Mekong map area):*
  4. On the flood day, 21,926 one-minute pixels are flooded in the Deep Channel against 23,645 in the Original Channel, of 95,543 pixels with a value in each; the deepest flood water is 16.00 m against 17.54 m.
- **Reasons and new findings (AI-drafted, approved by the researcher 2026-12-08, records 44 and 46):**
  - Finding 1 **[new reason]:** less of the delta study area floods because the deeper channels hold more water before it spills onto the floodplain. [model relation, record 07]
  - Finding 2 (faster shrinking after the peak): no reason added; the run does not show why.
- **Exercises:** Open question — the edges of the delta study area
- **Learning Checks:**
  - I can explain why I add the flooded areas (fraction × catchment area), not the fractions, for the delta study area, using Figure 6.
  - I can explain how long the delta study area stays flooded after the peak in each experiment, using the time series in Figure 6.
  - I can explain why Figure 7 shows the flooding as shapes on the land, not as a fraction of each cell, using Figures 6 and 7.

### Section 10: Summary and open questions

- **Kind:** —
- **Question:** What did the 3 m deepening of all channels do to the river and the floods, and what can this experiment not show?
- **Learners do:** read and answer the exercises
- **Ideas explained:** the core concept from Section 2, word for word; limits from tutorial design Section 6; open questions about model choices (no sea level given; one year, cold start); research cited in plain words.
- **Reasons and new findings (AI-drafted, approved by the researcher 2026-12-08, records 44 and 46):**
  - **[new]** Over 2000 and the whole map, deeper channels change discharge least and flooded area most: the mean discharge of all cells rises 2 % (493.79 m³/s → 501.55 m³/s), the mean water surface elevation drops 2.37 m, and the mean flooded area falls 30 % (37,582 km² → 26,125 km²). [`ex11_whole_map_over_2000`]
  - (Removed, record 54: the link to Yamazaki (2025).)
- **Exercises:** Check the numbers — the whole map over 2000
- **Learning Checks:** none

## 5. Explanation diagrams

Each diagram is a figure in the manual, numbered with the other figures and captioned "*Figure N.*" (2026-12-15).

| Figure | Idea it explains | Used in section | File |
| --- | --- | --- | --- |
| 1 | Channel cross-section: bank top, bed, channel depth, water depth, water surface; the bed 3 m lower in the Deep Channel | 2 (recalled in 7) | `appendices/reference_figures/tutorial03_diagram01_channel_cross_section.svg` |

## 6. Names used throughout

One name for each thing, used in every section, caption, and check.

| Thing | Name in the manual |
| --- | --- |
| `PROJ="control"` | Original Channel (`control`) |
| `PROJ="deep_channel"` | Deep Channel (`deep_channel`) |
| `map/mekong_15min/netcdf/rivhgt.nc` | the shared river-depth map |
| `input/map/rivhgt_deep.nc` | the Deep Channel river-depth map |
| `rivhgt` | channel depth |
| `rivdph` | water depth |
| `sfcelv` | water surface elevation |
| `outflw` | discharge |
| `fldfrc` | flooded fraction |
| `fldfrc × ctmare` | flooded area |
| 102.625°E, 17.875°N; 104.875°E, 11.625°N; 105.875°E, 10.125°N | Vientiane, Phnom Penh, Can Tho |
| The day of the highest Original Channel water surface elevation at Phnom Penh | the flood day |
| The last cell of the Mekong (106.375°E, 9.625°N), where the river leaves the model | the river mouth |
| 104–108°E, 8–13°N | the delta study area |
| 102–108°E, 9–15°N | the lower Mekong map area |

## Appendix A. Verification and open decisions

### A.1 Verification table

| Statement | Evidence (file, script, setting, or run) | Status |
| --- | --- | --- |
| Learner scripts `s01_prepare_map.py`, `s02_run_control.sh`, `a01_analyze_outputs.py`, `s04_downscale_event.sh`, `v01_plot_results.py`; learner-created `s03_run_deep_channel.sh` | tutorial design Section 5; adapted in Phase 3 from `design/provided/scripts/` | Proposed |
| `s01_prepare_map.py` reads `map/mekong_15min/netcdf/rivhgt.nc` | provided `s01-prepare_map.py` line 16 | Verified (provided) |
| `RIVHGT_INCREMENT_M = 0.0` at the start; the script stops until it is 3.0 | provided `s01-prepare_map.py` lines 19 and 31–33 | Verified (provided) |
| Completion lines `[SUCCESS] Wrote …` and `[CHECK] +3.0 m on valid cells; missing mask, grid, and dtype preserved.` | provided `s01-prepare_map.py` lines 120–126 | Verified (provided); the path printed becomes `input/map/rivhgt_deep.nc` (Proposed) |
| The script checks the shared file's checksum is unchanged | provided `s01-prepare_map.py` lines 98 and 122 | Verified (provided) |
| `PROJ` and `RIVHGT` are user settings in `s02_run_control.sh` | provided `run-experiment.sh` lines 19–20 hold them; `s02-run_control.sh` only calls it | Proposed (Phase 3 merges them) |
| `RIVHGT` is written to the namelist as `CRIVHGT` | provided `run-experiment.sh` line 91 | Verified (provided) |
| The two `input_cmf.nam` files differ only in `CRIVHGT`, `CRESTDIR`, `COUTDIR` | provided `run-experiment.sh`: only lines 91, 97, 117 of the namelist use `$RIVHGT` or `$RUNDIR`; `RUNDIR="$SCRIPT_DIR/out/$PROJ"` (line 21) | Verified (provided); confirmed by the Phase 3 run |
| Each run writes `out/<PROJ>/input_cmf.nam` and prints `[SUCCESS] <PROJ> completed…` | provided `run-experiment.sh` lines 49, 145 | Verified (provided) |
| Both runs start cold on 1 January 2000 | provided namelist `LRESTART = .FALSE.`, `SYEAR = 2000`, `SMON = 1`, `SDAY = 1` | Verified (provided) |
| `a01` prints the flood day | provided `a01-analyze_outputs.py` line 148 (`event=<date>`) and line 220 | Verified (provided); its "PROVISIONAL" labels must go, since the choices are decided (Proposed, Phase 3) |
| The two areas | provided `a01` line 25 (104–108°E, 8–13°N); provided `s04` lines 14–17 (102–108°E, 9–15°N) | Verified (provided) |
| `s04` compiles the downscaler with `gfortran` and prints `[CHECK]` and `[SUCCESS]` per experiment | provided `s04-downscale_event.sh` lines 39, 79, 81; `gfortran` present | Verified (provided) |
| `v01` writes one figure per function and prints `[SUCCESS] Wrote …` | provided `v01-plot_results.py` lines 62, 65–192 | Verified (provided); writes to `out/figures/` (Proposed) |
| Each figure's data and script | tutorial design 4.3 (renumbered in the manual's order, record 17) | Verified against 4.3 |
| Discharge is a daily mean; water depth, water surface elevation, flooded fraction are end-of-day values | `variable_table/output_variables.csv` `temporal_type` | Verified |
| `s01_prepare_map.py` prints a few values of the shared map before it stops | researcher decision (record 17); a Phase 3 change to the provided script | Proposed |

### A.2 Open decisions

| # | Decision | Options and trade-offs | Blocks the manual? | Decided (date, choice) |
| --- | --- | --- | --- | --- |
| 1 | Figure grouping | Figures 3 and 6 share the flood-day section; Figures 5 and 7 share the flooding section; the three-point section comes first after Figure 2, so learners meet the real puzzle before the basin maps | No | Researcher, 2026-12-07: 11 sections (record 14) |
| 2 | Diagram 2 (river profile) | Planned: it explains the fixed water level at the river mouth from Section 2, which the real puzzle depends on. The researcher approves each diagram in Phase 4 | No | Researcher, 2026-12-08: not needed; removed (record 36) |
| 3 | Length | One manual of 11 sections | No | Researcher, 2026-12-07 (record 14) |
| 4 | Learning Checks in figure sections 8–10 | Marked provisional: they must match the findings the researcher writes in Phase 3 | No | 2026-12-08: finalised from the approved findings (record 40) |
| 5 | Figure numbers | The manual numbers figures in the order learners see them: tutorial design figures 1, 3, 2, 5, 4, 6 become manual Figures 2–7. Proposed: Phase 3 names the reference figures `tutorial03_fig02_…` to `tutorial03_fig07_…` in the manual's order, and the tutorial design's 4.3 table is updated to match (a recorded design change) | No | Researcher, 2026-12-07: renumber in the manual's order; tutorial design 4.3 updated (record 17) |
| 6 | How learners see the `rivhgt.nc` excerpt (Section 2) | `ncdump` is not installed. Options: (a) a short `python -c` line with `netCDF4` (no new file, but code in the manual); (b) `s01_prepare_map.py` prints a few source values before it checks the increment (a script change, no extra command); (c) `cdo info` (installed; prints statistics, not values) | Yes (Section 2's first step) | Researcher, 2026-12-07: (b) `s01_prepare_map.py` prints a few values first (record 17) |
