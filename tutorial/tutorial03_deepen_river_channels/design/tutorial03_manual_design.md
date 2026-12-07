# Tutorial03 Manual Design: Deepen the river channels and compare two runs

**Status:** checked against repository; drafted for researcher approval, 2026-12-03, approval pending

This file plans `tutorial03_manual.md`. The experiment, scripts, and outputs are
defined in [`tutorial03_tutorial_design.md`](tutorial03_tutorial_design.md); this
file decides how learners are taught them. It contains no manual prose and no
results.

## 1. Learners

- **Who they are:** researchers and students with basic hydrology.
- **They can already:** build the model and run a sample (Section 0 of the tutorial design), use a terminal, and edit a text file.
- **New to them:** how CaMa-Flood stores a river channel's depth, how a run selects a map file, and how to compare two runs.

## 2. How learners think

<!-- Drafted by the agent for researcher approval (record 06). Only the researcher changes this section. -->

Learners already know:
- A river channel holds water up to its banks; above that, water spills onto the floodplain.
- Discharge, water depth, and a flood hydrograph.

What they will expect, correctly:
- Deeper channels carry more water before spilling, so the water surface drops and there is less flooding.

The real puzzle of this tutorial:
- The water surface does not drop by the full 3 m everywhere: in the lower basin the water gets deeper, so the surface drops by much less.

Likely confusions:
- Channel depth (`rivhgt`, fixed in the map) and water depth (`rivdph`, from the run): both are "depth" in metres.
- Water depth and water-surface elevation (`sfcelv`, height above sea level): the depth can rise while the surface drops.

The core concept, in my words:
- Deepening a channel lowers its bed; the water surface drops by the bed's drop minus any gain in water depth.

## 3. Outcomes, sections, and checks

| Outcome (tutorial design, Section 1) | Taught in section | Learning Check that assesses it |
| --- | --- | --- |
| 1. Explain how the map tools set channel depth | 2 | Why most channels are exactly 1 m deep |
| 2. Create the Deep Channel map | 3 | Which line, which file, and which checks show only channels changed |
| 3. Create the Deep Channel experiment | 4 | What the two `diff` outputs show |
| 4. Explain why the surface drops by less than 3 m | 8 | Using `sfcelv = elevtn − rivhgt + rivdph` and Figure 3 |
| 5. Compare flooding and state the limits | 9, 11, 12 | Flooded area in Figure 4; what Figure 6 adds; what the runs cannot show |

## 4. Section plan

### Section 1: Introduction and terminal set-up

- **Question:** What changes between the two runs, and what will you compare?
- **Learners do:** set `cmf_root`; switch on the Python environment.
- **Ideas explained:** the two experiments (table); results are simulated.
- **Learning Checks:** none (introduction).

### Section 2: The channel depth in the map

- **Question:** How deep is each river channel in the map, and where does that depth come from?
- **Learners do:** print lines 28–32 of `map/tools/script_params/s01-channel_params.sh`; print a summary of `rivhgt.nc`.
- **Ideas explained:** `H = max(HMIN, HC × Q^HP + HO)`; most channels sit at the 1 m minimum; the bed is the bank top minus the channel depth (`elevtn − rivhgt`); channel depth vs water depth.
- **Diagram:** 1
- **Learning Checks:**
  - Why are most river channels in the map exactly 1 m deep?
  - Which of `rivhgt` and `rivdph` changes during a run, and which is read once from the map?

### Section 3: Make the Deep Channel map

- **Question:** How do you make every channel 3 m deeper without changing the shared map?
- **Learners do:** run `s01_prepare_map.py` once (it stops); change line 19; run it again; read its output.
- **Activity:** Activity 1 — starting file `s01_prepare_map.py`; edit: line 19 `RIVHGT_INCREMENT_M = 0.0` → `3.0`; completion check: `[CHECK] +3.0 m on valid cells` and the source checksum.
- **Ideas explained:** the script reads the shared map and writes a copy to `input/map/`.
- **Learning Checks:**
  - How do the script's checks show that only river channels changed, and that the shared map is unchanged?

### Section 4: Create and run the two experiments

- **Question:** How does an experiment choose its channel-depth map, and how do you make a second experiment?
- **Learners do:** print lines 18–20 of `s02_run_control.sh`; copy it to `s03_run_deep_channel.sh`; change lines 19–20; `diff` the two scripts; run both; `diff` the two namelists.
- **Activity:** Activity 2 — starting file `s02_run_control.sh`; edit: lines 19–20; completion check: `diff` shows only lines 19–20, and the run ends with `[SUCCESS]`.
- **Ideas explained:** `PROJ` names the run and its output folder; `RIVHGT` becomes `CRIVHGT` in the namelist.
- **Learning Checks:**
  - Why must `PROJ` change as well as `RIVHGT`?
  - What do the three differing namelist lines show about the two runs?

### Section 5: Make the analysis data and figures

- **Question:** What do the analysis scripts calculate, and where do they save it?
- **Learners do:** run `a01_analyze_outputs.py --validate-only`, then `a01_analyze_outputs.py`, `a02_downscale_event.sh`, `v01_plot_results.py`.
- **Ideas explained:** the flood day; the three sites; the delta study area; all provisional.
- **Learning Checks:**
  - Which file would you open to redraw Figure 4 without recalculating?

### Section 6: Figure 1, the channel-depth change

- **Question:** Where did the channels get deeper?
- **Figure:** 1 — question it answers: where did the channels get deeper?
- **Findings (researcher, written in Phase 3):** see record 15 (drafted for approval).
  - Every one of the 6,566 river cells is 3.0 m deeper; cells without a river are unchanged.
  - Control's channel depths run from 1.00 m to 10.85 m, with a median of 1.00 m: 77% of river cells are at the 1 m minimum.
  - Deep Channel's run from 4.00 m to 13.85 m.
- **Learning Checks:**
  - Why is the right-hand panel a single colour wherever there is a river?

### Section 7: Figure 2, Control on the flood day

- **Question:** What does the river look like in Control on the flood day?
- **Figure:** 2 — question it answers: what does the river look like in Control on the flood day?
- **Findings (researcher, written in Phase 3):**
  - On the flood day (21 September 2000) discharge reaches 62,700 m³/s and water depth 27.8 m in Control.
  - Most catchments have little flooding: the median flooded fraction is 0.001, and 2% of river cells are more than half flooded.
- **Learning Checks:**
  - Why does the water-surface panel look like a map of terrain height?

### Section 8: Figure 3, the river through the year

- **Question:** Why does the water surface drop by less than 3 m in the lower basin?
- **Diagram:** 1 (repeated)
- **Figure:** 3 — question it answers: how do discharge, water depth, and surface change through the year at three places?
- **Findings (researcher, written in Phase 3):**
  - At Vientiane, yearly mean discharge is the same in both runs (5,055 m³/s), water depth is 0.09 m greater, and the surface is 2.91 m lower.
  - At Phnom Penh, water depth is 2.43 m greater and the surface 0.57 m lower over the year; on the flood day, depth 19.95 m → 22.33 m and surface 12.50 m → 11.88 m.
  - At Can Tho, water depth is 2.74 m greater and the surface 0.26 m lower; yearly mean discharge is 2,269 m³/s (24.5%) higher.
  - In each case the surface change equals the water-depth change minus 3 m.
- **Learning Checks:**
  - Using `sfcelv = elevtn − rivhgt + rivdph` and Figure 3, why does the surface drop by almost 3 m at Vientiane but by about 0.6 m at Phnom Penh?
  - Why are the three sites labelled provisional?

### Section 9: Figure 4, flooded area in the delta study area

- **Question:** How much less land floods with deeper channels, and when?
- **Figure:** 4 — question it answers: how much land floods in the delta study area in each run?
- **Findings (researcher, written in Phase 3):**
  - On the flood day, 38,149 km² is flooded in Control and 34,383 km² in Deep Channel (9.9% less), over the 210 catchments of the delta study area.
  - Deep Channel's flooded area is smaller on 355 of 366 days; yearly mean 14,847 km² → 11,995 km².
  - The difference is largest in November (8,192 km² less, monthly mean) and December (7,090 km² less), when the flooded area is falling in both runs (monthly means, October to November: Control 37,502 km² → 25,244 km², Deep Channel 31,866 km² → 17,052 km²).
- **Learning Checks:**
  - Why is flooded fraction converted to area before adding up the delta study area?

### Section 10: Figure 5, differences on the flood day

- **Question:** Where do the two runs differ on the flood day?
- **Figure:** 5 — question it answers: where do the runs differ on the flood day?
- **Findings (researcher, written in Phase 3):**
  - The surface is lower in 98% of the 3,453 river cells, with a median change of −3.00 m; in 20% of cells (675) it dropped by less than 1 m, and these are exactly the 675 cells where water depth rose by more than 2 m.
  - Water depth changed by less than 0.5 m in 63% of cells and rose by more than 2 m in 20%.
  - Flooded fraction is lower in 67% of cells and never more than 0.009 higher; catchments with any flooding fall from 2,328 to 1,030.
  - Discharge rises most at the Can Tho cell (+6,547 m³/s) and falls most at 105.875°E, 13.125°N (−5,011 m³/s).
- **Learning Checks:**
  - Which cells' surfaces drop by close to 3 m, and which by much less, according to the water-depth panel?

### Section 11: Figure 6, flood depth on the one-minute map

- **Question:** What does the one-minute map add?
- **Figure:** 6 — question it answers: what does flooding look like on a one-minute map?
- **Findings (researcher, written in Phase 3):**
  - Both runs assign the same 95,543 one-minute pixels; flooded pixels fall from 23,645 to 21,926 (7.3% fewer).
  - The deepest flood falls from 17.54 m to 16.00 m, and the mean depth of flooded pixels from 2.66 m to 2.39 m.
- **Learning Checks:**
  - Why is the one-minute map not a finer model run?

### Section 12: Summary and open questions

- **Question:** What did you do, and what can the runs not tell you?
- **Ideas explained:** the limits in Section 6 of the tutorial design.
- **Learning Checks:** none (summary).

## 5. Explanation diagrams

| # | Idea it explains | Used in section | File |
| --- | --- | --- | --- |
| 1 | The bed is the bank top minus the channel depth; the surface is the bed plus the water depth, in Control and Deep Channel | 2, 8 | `appendices/reference_figures/tutorial03_diagram01_channel_cross_section.svg` |

## 6. Names used throughout

| Thing | Name in the manual |
| --- | --- |
| `control` | Control |
| `deep_channel` | Deep Channel |
| Cell centres in 104–108°E, 8–13°N | the delta study area |
| 21 September 2000 (time stamp 2000-09-22 00:00) | the flood day |
| `rivhgt` | channel depth |
| `rivdph` | water depth |
| `sfcelv` | water-surface elevation (the water surface) |
| `outflw` | discharge |
| `fldfrc` | flooded fraction |

## Appendix A. Verification and open decisions

### A.1 Verification table

| Statement | Evidence (file, script, setting, or run) | Status |
| --- | --- | --- |
| Lines 28–32 of `s01-channel_params.sh` hold the formula and constants | file | Verified |
| `s01_prepare_map.py` line 19 is `RIVHGT_INCREMENT_M = 0.0` | file | Verified |
| `s02_run_control.sh` lines 19–20 are `PROJ` and `RIVHGT` | file | Verified |
| Namelists differ in `CRIVHGT`, `CRESTDIR`, `COUTDIR` only | record 13 evidence `s06_diff_nam.txt` (earlier run) | Verified for the earlier run; recheck in 3.3 |
| Every number in Section 4 | `out/analysis/` of the earlier run (record 14) | Verified for the earlier run; recheck in 3.3 |

### A.2 Open decisions

| # | Decision | Options and trade-offs | Blocks the manual? | Decided (date, choice) |
| --- | --- | --- | --- | --- |
| 1 | Researcher approval of Section 2 and all findings | — | Yes | Pending |
