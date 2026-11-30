# Manual Design — Tutorial03: Modify the River-Depth Map

**Status:** AI-generated Manual Design, 2026-11-26, produced by following
Guide01 and the shared guides
([`how_to_develop_tutorials.md`](../../how_to_develop_tutorials.md),
[`agent_manual_authoring.md`](../../agent_manual_authoring.md)). It adapts the
Guide01 worked example's repository-informed Manual Design
(`guide01_workflow_example/design/manual_draft.md` and `manual_design.md`) to
Tutorial03. It adds the researcher's requests from Guide01
[Step 32](../../guide01_how_to_develop_tutorial/32chat_propose_manual_improvements.md)
(code-level explanation of Sections 3 and 4) and
[Step 33](../../guide01_how_to_develop_tutorial/33chat_learn_check_improvements.md)
(conceptual Learning Checks).

**Shared-guide version:** the shared guides are used as the maintainer wrote
them, before commit `b7ed82db` (2026-11-26). That commit added four rules from
the Tutorial02 work (say each thing once with an appendices folder, one shared
glossary, a main text limited to the current step, and figure descriptions in
captions); this Guide01-only baseline does not apply them.

**Scientific authority:** [`../tutorial_design.md`](../tutorial_design.md). This
document defines how to teach the workflow and must not override it.

**Learner manual:** `../manual_tutorial03-rivhgt_modification.md`, one file, as
in the Guide01 worked example.

## Purpose and audience

The manual guides new CaMa-Flood users and students through a controlled
sensitivity experiment on the Mekong 15-minute map. Learners have completed
Tutorial01, so they can build the model, set `cmf_root`, and read GOSH
settings. They are new to modifying map parameters, configuring a paired
experiment, and interpreting multi-variable sensitivity results.

The tutorial should help learners understand how to modify CaMa-Flood
themselves, not only run prepared scripts (Step 32). This is a model
sensitivity experiment, not observational validation or a prediction of a real
engineering intervention. The expected direction of change is a hypothesis;
the manual reports the measured response without making a predicted sign a
success criterion.

## Learning objectives

After completing the tutorial, a learner should be able to:

1. Explain how the default `rivhgt` map is generated and which calculation
   would produce a deeper channel.
2. Make and validate a tutorial-owned map-parameter variant while keeping the
   shared baseline `rivhgt` read-only.
3. Select a modified map parameter in a GOSH simulation script.
4. Configure two simulations so that the effect of one parameter change is
   isolated.
5. Explain how `rivhgt`, channel-bed elevation, `rivdph`, and `sfcelv` differ.
6. Read daily outputs while distinguishing interval-mean discharge from
   snapshot variables.
7. Interpret the physical changes after `rivhgt` is increased, and distinguish
   flooded fraction from flooded area.
8. Describe what one-minute postprocessing adds and what it does not establish.
9. State the limitations of a one-year cold-start sensitivity experiment and
   the absence of observational validation.

## Educational approach

Organize practical chapters around:

**Question → Concept → Run → Inspect → Interpret → Checkpoint**

Begin each chapter with a scientific question. Explain only the concepts
needed for that step, then give tested commands and name their inputs and
outputs. Ask learners to predict or explain what they see, while making clear
that a prediction is not a pass/fail test. End every major instructional
chapter with a `### Learning Check` of one to three checklist items
([`agent_manual_authoring.md`](../../agent_manual_authoring.md)).

Following the shared authoring guide:

- Establish `cmf_root` once after `pwd`; start each command chapter with
  `cd "${cmf_root}"` and a relative `cd`; show `pwd` before `ls -lhF`.
- Use copyable command blocks without prompt characters; label commands and
  output separately.
- Never invent terminal output. Expected-output blocks come from the
  Tutorial03 evidence run recorded in `manual_generation_log.md`. Values from the
  Guide01 reference run may be quoted when labelled as such, because the
  reference figures come from that run.
- Reference approved images in `sample_figure/`.
- Explain why each major step is needed, what to run, what should appear, and
  how to interpret the result; keep troubleshooting next to the step it
  belongs to, using only fixes the scripts themselves state.
- Link to the Tutorial Design for detailed technical specifications rather
  than duplicating them.

### Learning Checks (Step 33)

Checks should assess conceptual understanding and the ability to conduct and
interpret a parameter-sensitivity experiment, not recall of file paths. They
are grouped around four questions:

- How are river-map parameters created or modified? (Chapters 3)
- How is a modified map parameter selected in a GOSH script? (Chapter 4)
- How are two simulations configured and compared to isolate one parameter's
  effect? (Chapters 4–5)
- What physical changes follow from increasing `rivhgt`, and how should changes
  in river depth, water-surface elevation, discharge, and inundation be
  interpreted? (Chapters 5–9)

Keep essential file-ownership and reproducibility guidance in the main
explanations, even where it is removed from the checks.

## File ownership

| File or directory | Role |
| --- | --- |
| `map/mekong_15min/netcdf/rivhgt.nc` | Shared baseline; read-only; used by Control |
| Shared map, runoff, input matrix, `src_main/MAIN_cmf` | Repository/sample inputs; not edited |
| `s01-prepare_map.py`, `run-experiment.sh`, `s02-run_control.sh`, `a01`, `a02`, `s04`, `v01` | Tutorial-owned scripts |
| `map_modify/rivhgt_deep.nc` | Learner-generated input used only by Deep Channel |
| `run-deep-channel.sh` | Learner-created Deep Channel runner |
| `out/`, `analysis/`, `figure/` | Generated outputs, derived products, figures |
| `sample_figure/` | Reference figures from the Guide01 reference run |
| `design/` | Developer references; excluded from the learner package; the manual does not link to it |

## Manual chapters

### 1. What might a deeper river channel change?

**Question:** If the mapped river depth increases by 3 m, how might discharge,
channel water depth, water-surface elevation, and inundation respond?

Introduce the Control and Deep Channel comparison, the learning objectives,
the two learner activities, and the sensitivity-versus-validation
distinction. Invite learners to write down plausible responses before viewing
results.

No Learning Check (introduction).

### 2. Prepare the repository and environment

**Question:** Are the software environment and the input data ready for two
reproducible runs?

Set `cmf_root`, inspect the tutorial directory (`ls -lhF`), name the shared
inputs, check that `src_main/MAIN_cmf` exists (link to Tutorial01's build), and
prepare `.venv` with `s02-python_setup.sh`. Explain that the scripts call
`.venv/bin/python` by absolute path and that `s04` needs `gfortran`.

**Learning Check:**
- [ ] I can prepare a new terminal for Tutorial03 (set `cmf_root`, activate `.venv`) and confirm that the model executable exists.

### 3. Create the Deep Channel map

**Question:** How can one map parameter be changed without altering the
shared map or its missing-cell pattern?

Step 32 requires that learners understand enough to design their own
map-parameter modification. Cover, in this order:

1. **Where the default `rivhgt` comes from:** `map/tools/script_params/s01-channel_params.sh`
   (coefficient lines and formula comment), and the Fortran line in
   `param_channel_calc_rivwth.F90`. Explain `rivhgt` as channel depth in metres
   and the bed elevation `elevtn − rivhgt`.
2. **Two ways to make a deeper channel:** change the formula (`HO=3.0`) and
   regenerate, or add 3 m to the existing map. Show a two-row example of the
   `HMIN` difference. Explain why the tutorial chooses the second: one
   parameter changed by a known amount, and shared map products not
   overwritten.
3. **Why the shared map stays unchanged:** it is Control's baseline and is
   used by other tutorials; the variant goes in `map_modify/`.
4. **What `s01-prepare_map.py` does:** show its essential sections (paths and
   increment; valid mask; adding the increment only on valid cells; the
   checks). Compare explicitly with the map-tool formula: what differs, why,
   and what stays unchanged.
5. **Learner edit and run:** change `RIVHGT_INCREMENT_M` to `3.0`; run the
   script; read the `[SUCCESS]` and `[CHECK]` lines.
6. **Verification:** how the printed checks show +3 m only on valid cells,
   the unchanged mask, and the unchanged source checksum.

Show Figure 1 here, because it shows the map change.

**Learning Check:**
- [ ] I can explain how the map tools calculate the default `rivhgt`, and which part of that calculation I would change to make channels deeper.
- [ ] I can explain why adding 3 m to the existing map gives different depths from setting `HO=3.0`, using the `HMIN` minimum.
- [ ] I can explain why the increment is added only where the source map is valid, and how the script's checks confirm it.

### 4. Run the two simulations

**Question:** Which conditions must be matched to interpret a paired run as a
sensitivity comparison?

Step 32 requires the exact GOSH and namelist lines. Show:

- the `RIVHGT` and `PROJ` settings at the top of `run-experiment.sh`;
- the `CRIVHGT = "$RIVHGT"` line in the `&NMAP` block of the written namelist;
- that the model reads the `CRIVHGT` path directly, and why the Deep Channel
  path is built from `$SCRIPT_DIR`;
- a before-and-after comparison of the two lines learners change.

Learners copy `run-experiment.sh` to `run-deep-channel.sh`, edit `PROJ` and
`RIVHGT`, and compare the files with `diff`. They run Control with
`s02-run_control.sh` and Deep Channel with their copy. Verification: compare
the two generated `input_cmf_2000.nam` files; check the `[SUCCESS]` lines, the
four outputs, and the 366 daily records with interval-end timestamps. Explain
the one-year cold-start limitation. Summarize the shared namelist settings in
one paragraph and link to the Tutorial Design for the full list. Give the
script's error messages and their fixes next to the run commands.

**Learning Check:**
- [ ] I can explain how `run-experiment.sh` tells the model which river-depth map to read, using the `RIVHGT` and `CRIVHGT` lines.
- [ ] I can explain why every setting except the river-depth map must match between Control and Deep Channel, and show from the two namelists that it does.

### 5. Read the four model outputs

**Question:** What does each output variable measure, and is it an interval
mean or a snapshot?

Introduce the four variables with their units and time semantics; give a
verified Python inspection command; show Figure 2. Explain the represented
day versus the interval-end timestamp.

**Learning Check:**
- [ ] I can explain why the daily discharge and the daily water-level values in Figure 2 are not the same kind of daily value.
- [ ] I can explain the difference between channel water depth (`rivdph`) and water-surface elevation (`sfcelv`).

### 6. Compare river response through time

**Question:** Does a deeper channel necessarily produce a higher water-surface
elevation?

Explain `sfcelv = elevtn − rivhgt + rivdph` and `Δsfcelv = Δrivdph − 3 m`.
Run `a01-analyze_outputs.py --validate-only` and then without the option;
explain the provisional site selection and the event rule. Show Figure 3. Use
the reference values at Phnom Penh on the event day as a worked example.

**Learning Check:**
- [ ] I can use `sfcelv = elevtn − rivhgt + rivdph` to explain how `rivdph` can increase while `sfcelv` decreases.
- [ ] I can explain why the selected cells are provisional and what that means for interpreting Figure 3.

### 7. Interpret flooded fraction and area

**Question:** Is a flooded fraction the same as flooded area?

Explain `fldfrc × ctmare`, the km² conversion, the provisional region and its
boundary rule. Show Figure 4 and the reference event-day totals.

**Learning Check:**
- [ ] I can explain why two cells with the same `fldfrc` can contribute different flooded areas.
- [ ] I can explain why the region and its boundary rule must accompany a regional flooded-area number.

### 8. Read spatial differences and one-minute downscaling

**Questions:** Does the effect of the map change have the same sign
everywhere? What extra spatial detail does one-minute postprocessing provide?

Explain the signed convention (Deep Channel − Control) and the 98th-percentile
colour cap; show Figure 5. Explain the implemented downscaling: the Python
adapter, `flddph = max(rivdph − rivhgt, 0)`, the unchanged Fortran
downscaler, the common Control-selected event, the crop and buffer; run
`s04-downscale_event.sh` and `v01-plot_results.py`; show Figure 6. Do not
claim the two downscaled results are identical or nearly identical.

**Learning Check:**
- [ ] I can explain why the river response in Figure 5 can be positive in one place and negative in another.
- [ ] I can explain how floodplain depth is derived from `rivdph` and `rivhgt` before downscaling, and why it is clipped at zero.
- [ ] I can explain what one-minute postprocessing adds and what it does not validate.

### 9. Discussion: what can this experiment establish?

**Question:** Which conclusions follow from this comparison, and which would
go beyond its evidence?

Summarize the measured responses and the limitations: one year, cold start,
provisional sites, event, region and crop, downscaling assumptions, no
observations. Include short exercises based on the results.

**Learning Check:**
- [ ] I can give two reasons why these results are a sensitivity example rather than a validated prediction.
- [ ] I can name one provisional choice I would review before using the workflow in a new study, and explain why.

### Reproduce the complete workflow

A final command block listing every step in order. No Learning Check.

## Figure plan

| Figure | Chapter | Question answered |
| --- | --- | --- |
| 1 River-depth map change | 3 | What was modified? |
| 2 Four model fields | 5 | What do the outputs represent? |
| 3 River time series | 6 | How do the matched runs respond through time? |
| 4 Fraction and flooded area | 7 | How is flooded area derived and aggregated? |
| 5 Spatial sensitivity | 8 | Where and how do the event fields differ? |
| 6 One-minute event | 8 | What spatial detail does postprocessing add? |

Every caption states the date or period, domain, units, time meaning,
comparison convention, and material limitation (as in the Guide01 Manual
Design).

## Finalization and learner validation

1. Run every cited command from its documented directory in a clean Tutorial03
   start and record the run in `manual_generation_log.md`. *Done 2026-11-26.*
2. Check links, script names, paths, settings, and output names. *Done
   2026-11-26.*
3. Confirm that the two namelists differ only as intended and that leap-day
   coverage and the time convention hold. *Done 2026-11-26.*
4. Regenerate the figures and compare them with `sample_figure/`. *Done
   2026-11-26, visually; colours differed because `cmf_colormap` was missing
   from `.venv`.*
5. Have a new user follow the manual from a learner snapshot and record where
   they get stuck. *Not done.*
6. Review the T03 row of [`tutorial_requirements.csv`](../../tutorial_requirements.csv).
