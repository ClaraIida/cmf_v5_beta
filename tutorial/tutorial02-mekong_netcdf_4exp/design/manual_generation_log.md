# Tutorial02 Manual Generation and Validation Log

Developer record for the learner manual: Part A [`../tutorial02_manual.md`](../tutorial02_manual.md) (run the experiments) and Part B [`../tutorial02_results.md`](../tutorial02_results.md) (interpret the results). Keep machine-specific commands, environment details, execution results, and limits here rather than in the learner manual.

## Figure scripts: guideline settings and layout (second edit)

- **Date:** 2026-11-18. **Authority:** made at the researcher's request but **without permission from the script owner yet**; uncommitted, tracked with an undo patch in [`figure_script_edits.md`](figure_script_edits.md). The researcher asked for a second set of edits, scoped to "settings + guideline fixes" (keep file names and the `v00` entry point; no gallery restructuring). Afterwards the scripts are frozen again.
- **Changes:** new `figure_settings.py` (shared, so each setting is kept in one place) reads `FIG_WIDTH`, `FIG_HEIGHT`, `DPI` from `v00-visualize_all.sh`, which now has a user-settings block (defaults `0`, `0`, `200`) and `[STEP n/4]`/`[SUCCESS]` banners. All four scripts: `figure_size()` from those settings (both `0` = Dai's designed sizes), `save_full_canvas()` instead of `bbox_inches="tight"` (DPI was 240 in v01, 180 elsewhere; now 200), and one longitude/latitude tick interval per map (5°, 2°, 1°, or 0.5° from the shorter side). v01 f01a/f01d and v04 colorbars now start and end with the map area (were `shrink` 0.72/0.8 or 84% of the panel box). v02's three-line title is kept inside the canvas.
- **Checks run:** `sh -n v00-visualize_all.sh`; `python3 -m py_compile` on all five Python files; the size and tick helpers tested on their own. The figures themselves have not been rendered (the researcher runs `v00`). Without trimming, check each PNG for clipped labels, excess margins, and colorbar alignment.

## Figure scripts: one-time edits to match the gallery

- **Date:** 2026-11-18. **Authority:** made at the researcher's request, without permission from the script owner yet (see [`figure_script_edits.md`](figure_script_edits.md)); small edits to Dai's `v01`–`v04` on the `Tutorial2-Edits` branch only, to bring the figures closer to the examples in `visualization/river_map/figure/` and `visualization/output_analysis/figure/` and to `visualization/figure_making_guideline.md`. After these edits the scripts are frozen again.
- **Edits (text only; no data, calculation, colour, or layout-geometry changes):** titles start with an ID, method, and option as the guideline requires (`t02-f01a Raster River Map: Upstream Area`, `t02-f01b Line River Map: Connect Type`, `t02-f01c Vector River Map: Outlet Bifurcation`, `t02-f01d River Map Catchment: Delta Pixels`, `t02-f02 Discharge Hydrograph: Spin-up Comparison`, `t02-f03 Discharge Hydrograph: Four Experiments`, `t02-f04 Discharge Map: Annual Maximum Absolute Daily-Mean Discharge (2001)`); map axes say `Longitude` and `Latitude` (v01, v04); the hydrographs (v02, v03) draw a dashed zero line and add "Negative values indicate flow opposite to the model-defined direction", as the gallery hydrograph does. 20 lines changed; all four files pass `python3 -m py_compile`.
- **Not yet checked:** the figures have not been regenerated. After `v00-visualize_all.sh`, check the saved PNGs for title wrapping and overlap (v02's suptitle is now three lines). `sample_figure/` still holds the old references; replacing them is part of the evidence run and should be reported to the maintainer.

## Technical terms made easier (five tools)

- **Date:** 2026-11-18. **Decision (researcher):** use a glossary, everyday comparisons, "where to see it" sentences, short text with "More detail" dropdowns, and teaching diagrams; convention "Explaining technical terms" added to `manual_design.md` first.
- **Changes:** Part A ends with "Appendix: terms used in Tutorial02" (26 terms), linked from the top of Part A and from B0. Comparisons: Restart as a saved game (A4), floodplain storage as a basin beside the river (A7), width layers as steps up a riverbank (B2 dropdown). B1 says which arrows in Figure 1b are downstream and nonlocal links; B2 names every symbol in Figure 1c. Dropdowns: B1 special `nextxy` values; B2 width layers and the `width_1` rule. New hand-made diagrams `manual_figure/b1-downstream_links.svg` and `manual_figure/b2-outlets_bifurcations.svg`, using Figure 1b/1c symbols and colours.
- **Not checked:** no SVG renderer is installed, so the diagrams were checked as valid XML only; the researcher previews them in VS Code.

## Scope kept to the figure deliverables; hydrology wording

- **Date:** 2026-11-18. **Decisions (researcher):** teach only reading the generated figures, as Tutorial Design Section 1 sets out (A9 no longer mentions the `FIG_WIDTH`/`FIG_HEIGHT`/`DPI` settings); and use hydrology wording rather than coding wording. `manual_design.md` gained the conventions "Hydrology wording first" and "Figures: read, not made to order" before the manual was changed.
- **Changes:** explanations, task questions, and answers now lead with the water or river (downstream cell, flood peak, hydrograph, side channels, reverse flow) and name the file or code second: A3 `CVARSOUT`, A9 opening, B1 counts and `nextxy`, B1–B2 numbers answers, B3 saved-discharge sentence and peak question, B4 site-hydrograph sentence, extraction explanation, and "your choice" task, B5 numbers question. Commands, editing steps, and Learning Checks are unchanged; the B4 explanation of the two cell numberings stays because B4 Learning Check 1 tests it.

## Part B makes all figures once with v00

- **Date:** 2026-11-25. **Decision (researcher):** learners run `bash v00-visualize_all.sh` once in Part B §1 instead of one `python v0N-….py` per section; Part B starts with blank image boxes that fill in with the learner's own figures. Partly reverses the 2026-11-18 entry below: the Check the result / Check the numbers tasks stay, but now refer to "Figure N above" and to the lines printed under `[STEP n/4]`. `manual_design.md` was updated first (section order, §B1–§B7 entries, the Part B images and Figures rules, appendix list).
- **Changes:** §1 runs `v00` with an expected-output block (the `[STEP 1/4]` lines and the counts sentence moved there from §2; `v03`/`v04` lines still placeholders); run blocks removed from §2, §4, §6, §7; the `v02` saved-data sentence moved into §4's Check the numbers task. New appendix page `Tutorial02_Appendices/reference_figures.md` shows the seven `sample_figure/` images (the researcher replaces them at the end); linked from both parts' appendix tables, §1, and `figure_scripts.md`, whose closing paragraph now explains rerunning one script.
- **Not run:** no scripts were run for this change; the `v00` expected output is assembled from earlier real `v01`/`v02` output and the `[STEP]`/`[SUCCESS]` lines in `v00-visualize_all.sh`, so capture it from a real `v00` run.

## Part B made hands-on; A9 no longer runs the figures

- **Date:** 2026-11-18. **Decision (researcher):** each Part B figure section runs its own script and adds a **Check the result** task (learner's own PNG) and a **Check the numbers** task (printed output, `out/analysis/`, or model output). A9 became "The figure scripts" and runs nothing. `manual_design.md` was updated first. Figures are now `<img>` tags with widths 450 (1a–1d, set by the researcher), 750 (2, 3), and 100% (4).
- **Evidence:** B1 `v01` output from the researcher's 13:49 run log (`~/t02_figures.log`); B3 `v02` output (one `Wrote` line) from the same log. The B3 and B5 data-task outputs, the B4 Prek Kdam extraction (Default 105 negative days, Kinematic Wave 0; fills the earlier placeholder), and the B4 Stung Treng example (61,770 vs 61,374 m³/s) were produced by running those exact read-only `.venv` Python commands on the saved files on 2026-11-18. The B5 search was limited to the row 3 map area (102–108°E, 8–15°N) because the unrestricted maximum (95.0°E, 16.3°N) lies outside the figure.
- **Still placeholders:** the printed output of `v03` (B4) and `v04` (B5).
- **Known overlap:** the B3 **Check the numbers** answer (2000 has the largest peak at four sites) also answers B3 Learning Check 1; left for the researcher to decide (current checks are kept).

## Figures in Part B (previews)

- **Date:** 2026-11-18. The researcher ran `bash v00-visualize_all.sh` at 13:56 JST after all four experiments finished (not saved with `tee`); all seven figures and the three `out/analysis/` files were written. They were copied to `updated_figure/`, which Part B now links to (see `figure_script_edits.md`). Checked by eye: titles, `Longitude`/`Latitude`, dashed zero lines, map-height colorbars (f01a, f04 all rows), and 5°/2° ticks are as intended; Figure 3 shows negative Prek Kdam flow only in Default and No Bifurcation and opposite My Thuan/Can Tho changes without bifurcation, consistent with B4. Remaining: extra white space from saving the full canvas (f01a margins; about 1 inch under the f02 title and the f03 legend). f01b–f01d not yet inspected.

## All four experiments complete; A0 run time

- **Date:** 2026-11-18. `mek_kine` was rerun after its fixes (13:51–13:52 JST), so all four experiments now have 2000–2003 `o_outflw` files and Restarts, each year with `Exit status: 0`. Model time from the `Elapsed:` lines in `run_time_YEAR.log`: Default 64 s, No Bifurcation 67 s, Kinematic Wave 46 s, No Floodplain 133 s; 310 s in total (WSL2, `OMP_NUM_THREADS=4`). A0 now says "about 5 minutes"; the 2026-11-17 `mek_nobif` attempt that repeated 2000 is excluded.

## `.venv` prompt (Section A1)

- **Date:** 2026-11-18. **Evidence:** the researcher ran `source .venv/bin/activate` at the repository root in WSL2; the prompt then began `(.venv)`. The A1 placeholder now shows `(.venv) ...$`, with the user name, computer name, and folder shortened to `...` (they differ for every learner and identify the researcher's machine).

## `CVARSOUT` failure reproduced (Gap 2)

- **Date:** 2026-11-17, 16:27 JST. **Run:** the researcher ran `bash mek_kine.sh 2>&1 | tee ~/t02_cvarsout_fail.log` with a learner-made `mek_kine.sh` that still had `CVARSOUT = "outflw,pthflw"`.
- **Result:** `Exit status: 9` after 1 second and `[ERROR] mek_kine failed in year 2000; see .../out/mek_kine/console_2000.log`. `console_2000.log` contains only `STOP 9`; `out/mek_kine/log_CaMa.txt` line 227 is `CMF::OUTPUT_INIT: ERROR: pthflw requires LPTHOUT=.TRUE.`. Both A8 troubleshooting placeholders were replaced with these lines (path shortened to `...`).
- **Learner-walkthrough finding:** all three learner scripts made in this session had lost `YEAR=$NEXT_YEAR` (line 172) while the success message was edited, so `mek_nobif.sh` repeated 2000 indefinitely (each pass about 80 s, from 15:12 to after 16:23). The comparison showed `170,172c…` instead of `170,171c170,171`. `mek_kine.sh` and `mek_nofld.sh` were also missing the `CVARSOUT` change. Manual fix (researcher decision): A5 step 4 now shows `YEAR=$NEXT_YEAR` under the two `printf` lines with a note to keep it, and A8 Troubleshooting has a second item, "Run keeps repeating 2000".
- **Second walkthrough finding (16:35):** `mek_nofld.sh` stopped at 2000 again because line 143 still had `pthflw`; A6 and A7 had mentioned the `CVARSOUT` change only in a sentence before a code block of switches. Both sections now use A5's numbered Required / Recommended list, with the `CVARSOUT` line in its own step (researcher decision). The same file also had a `>` copied from the comparison at the start of line 171; a note about this is proposed.
- **Runs (16:4x–16:52 JST):** `mek_nobif` finished 2000–2003 (model time 18 + 16 + 14 + 19 s); `mek_nofld` finished 2000–2003 (33 + 57 + 25 + 18 s). The A8 placeholder now shows the real closing lines of the `mek_nofld` run, with the path shortened. The `mek_nofld` per-year success lines did not print because the stray `>` on line 171 redirected them into a file named `mek_nofld` in the Tutorial02 folder; the model results are unaffected. `mek_kine` still needs a corrected rerun, and `v00-visualize_all.sh` has not been run.

## Researcher review and restructuring

- **Date:** 2026-11-17. **Source:** researcher review session; `manual_design.md` was updated before each manual change. No new model or figure run; no new evidence except the `COUTTAG` line and the comparison outputs noted below.
- **Structure:** each new script is now copied from `mek_default.sh` and has its own section. Part A is now A0–A9: A5 No Bifurcation, A6 Kinematic Wave, A7 No Floodplain (new), A8 run the three experiments (was A7), A9 figures (was A8). Part B link updated to `#a8-run-the-three-new-experiments`. A five-bullet learning-outcomes list was added at the top of Part A.
- **Evidence used:** the A6 and A7 comparison outputs come from `diff mek_default.sh design/reference_mek_kine.sh` and `diff mek_default.sh design/reference_mek_nofld.sh`, with the `rm -f` line change removed because learners do not edit that line. The A4 `COUTTAG` excerpt is line 144 of `mek_default.sh`. The A2 and A4 file trees match real listings; the A8 tree's 2001–2002 entries and the A9 tree follow the naming rules in `tutorial_design.md` and still need checking against the evidence run.
- **Conventions added to `manual_design.md`:** conceptual Learning Check per section (rule 13) and rules 14–17; Writing style (sentences); length limits; plain intros; bracketed glosses at first use; human wording for tool terms; self-checks as **Your turn** with collapsed answers and file trees; introduce every table and figure; titles name the topic; experiment naming (short name first, `PROJ` in brackets, defined once per section); `pwd` before `ls` and `ls -lhF` in exercises.
- **Wording decisions:** physical/numerical keeps "what the model includes" / "how the time step is chosen"; `LFLDOUT` is described as floodplain flow, separate from floodplain storage (`LFPLAIN`); Kinematic Wave gloss "(water always flows downhill)" and "not expected to represent water flowing backwards in the same way"; the A3 timestep open question no longer says "matters most".
- **Learning Checks changed:** A3 check 3 (`PROJ` and `RUNDIR`), A4 check 2 (full tutorial path), A5 checks 1–2, A6/A7 split, A8 check 2, A9 checks, B2 check 3 (adds the outlet, design check (d)), and B4 check 2. The answer key holds every current check.
- **Status text updated:** `tutorial_design.md` (three sentences saying no manual exists), the `tutorial/README.md` index, and the T02 row of `tutorial_requirements.csv` (`development_status`, `remaining_issues`).
- **Placeholders still to fill from a real run:** A0 run time; A1 `(.venv)` prompt; A8 run output and both troubleshooting outputs; A9 figure-script output; B4 extraction. Gaps 1–5 in `manual_design.md` remain open.

## Split into two parts and condensed

- **Date:** 2026-11-16. **Decision (researcher):** split the manual into Part A (`tutorial02_manual.md`, Sections A0–A8) and Part B (`tutorial02_results.md`, Sections B0–B6 plus an appendix), and make it more concise without removing content. `manual_design.md` was updated first.
- **Changes:** former Sections 6–7 merged into A6 and former 13–14 into B4; the Kinematic Wave `diff` now shows its distinct hunks and refers to Section A5 for the identical `CVARSOUT` and success-message hunks; the map-folder listing in A2 is a short excerpt, since the nine-file table names every file; the A3 namelist excerpt is reduced to the `CVARSOUT` line, with the other NetCDF selections named in a sentence; the Figure 1 map-data tables moved to the Part B appendix. The previous single file was 6,805 words; Parts A and B together are 6,475 (4,169 and 2,306).
- **Evidence:** no new evidence; existing real excerpts were carried over unchanged. Placeholder locations are now A0, A1, A4, A7, A8, and B4.
- **Validation:** relative links and anchors in both parts, including cross-part links, resolved; neither part links into `design/`; `git diff --check` passed.

## First draft from the expanded Manual Design

- **Date:** 2026-11-16.
- **Base revision:** `cmf_v5_beta` `main` at `fc97d485` (initial_cleanup-2), working branch `Tutorial2-Edits`; edits uncommitted.
- **Specifications used:** [`../tutorial_design.md`](../tutorial_design.md) and [`manual_design.md`](manual_design.md) (expanded 2026-11-16 from the maintainer's outline). Researcher decisions: learner scripts named `mek_nobif.sh`, `mek_kine.sh`, `mek_nofld.sh`; `mek_nofld.sh` copied from the learner's `mek_kine.sh`; option A edits (required `PROJ`, switches, `CVARSOUT`; recommended success message and header; cleanup line unchanged); tutorial scripts not modified; manual named `tutorial02_manual.md` in the Tutorial02 directory; run-output blocks left as placeholders; build step left as a placeholder pending the researcher's decision.
- **Environment:** Linux (WSL2). No NetCDF executable built, no `.venv` created, and no model or figure script run.

### Evidence included in the draft

- **Input listings (Section 2):** `ls -lhF` of `map/mekong_15min/netcdf/` (selected files), `inp/test-mek_1deg_nc/`, and the `inpdim`/`inpmat` pair, run in the clean checkout. Owners and dates are elided in the manual.
- **Runoff summary (Section 2):** the exact Python command shown was run with the system `python3` and netCDF4 1.7.4, not the repository `.venv`, which does not exist yet. Output: `('time', 'latitude', 'longitude') (366, 30, 20) mm day-1`, 366 records, first `2000-01-01 12:00:00`, last `2000-12-31 12:00:00`. Re-run under `.venv` before finalizing.
- **Script excerpts (Section 3):** copied from `mek_default.sh` at the base revision.
- **`diff` output (Sections 5–7):** the three learner copies were made in a scratch directory outside the repository by copying `mek_default.sh` and applying the option A value edits; the outputs of `diff mek_default.sh mek_nobif.sh`, `diff mek_default.sh mek_kine.sh`, and `diff mek_kine.sh mek_nofld.sh` are reproduced unchanged. Each copy differs from its `reference_mek_*.sh` only in the cleanup `rm -f` line, as intended, and passes `sh -n`.
- **Station CSV (Section 13):** header and Prek Kdam row from `station_map_locations.csv`.
- **`CVARSOUT` failure (Section 8):** described from source only — `src_main/cmf_ctrl_output_mod.F90` (`CMF_OUTPUT_INIT` calls `OUTPUT_UTIL_CHECK_OPTION`, which calls `OUTPUT_UTIL_FATAL` → `STOP 9`, logged to `log_CaMa.txt`) and `variable_table/output_variables.csv` (`pthflw` `required_option=LPTHOUT`). Not reproduced; output blocks are placeholders.

### Placeholders still to fill from a real run

Section 0 run time; Section 1 build, executable listing, and Python setup; Section 4 run output, output listing, Restart-read log line, and timestamps; Section 8 run output, listings, and the `CVARSOUT` failure; Section 9 figure-script output and listings; Section 13 extraction output. The Section 4 and 13 Python commands have not been executed.

### Not yet checked

- Figure 1 references in `sample_figure/` against a fresh `v01` run (Tutorial Design A.1 notes rendering was pending).
- Whether `console_2000.log` contains any useful text after the `CVARSOUT` failure.
- Rendering of the manual's embedded images.
- A learner walk-through by someone who has completed Tutorial01.

### Validation run

Documentation only: relative links and image paths resolved, and `git diff --check` passed. No model build, run, or figure generation.

### Build route

- **Decision (researcher, 2026-11-16):** learners build with `./gosh_test/compile_netcdf.sh`.
- **Restoration:** the script was removed in `fc97d485`. It was restored in the working checkout with `git show fc97d485^:gosh_test/compile_netcdf.sh`; `cmp` confirmed it is identical to that version (last changed in `f3e3c3ab`), and `sh -n` passed. It is untracked and not committed.
- **Missing-configuration message (Section 1):** the two `ERROR:` lines in the manual are copied from the script's source text, not captured from a run. Replace or confirm them from a real run.
- **Build run (2026-11-16, 14:07):** the researcher created `config/Mkinclude` with `s01-setup_fortran.sh` and ran `./gosh_test/compile_netcdf.sh 2>&1 | tee ~/build_netcdf.log` at base revision `fc97d485` plus the restored script. Environment: Linux 6.6.87.2 (WSL2), GNU Fortran 15.2.0 (Ubuntu 15.2.0-16ubuntu1), netCDF-Fortran 4.6.2. The 110-line log has all three `[STEP n/3]` lines and ends with `[SUCCESS] NetCDF-enabled executable built`. It shows 7 `-Wunused-variable` warnings (`nx`, `ny`, `lrosplit`, `dtin`, `ihour`, `iyyyymmdd`, `lheatlink`) and no errors. `ls -lhF out/bin/MAIN_cmf_netcdf` shows a 634K executable. The Section A1 excerpts are taken from this log and listing; the repository path is replaced by `...` and the compiler lines are abbreviated.

### Default run (Section A4)

- **Run (2026-11-17, 10:41–10:42 JST):** the researcher ran `bash mek_default.sh` from `tutorial/tutorial02-mekong_netcdf_4exp/` with the restored `gosh_test/compile_netcdf.sh` build of `out/bin/MAIN_cmf_netcdf` and the researcher-created `config/Mkinclude`. `mek_default.sh`, model source, and data were unchanged from `fc97d485`. The terminal output was not saved with `tee`; the researcher pasted the 2003 block and the final lines, and the rest of the evidence was read from the output folder.
- **Result:** all four years returned `Exit status: 0` (elapsed 18, 17, 15, and 14 s, about 1 minute in total on this WSL2 machine). `out/mek_default/` contains `o_outflw2000.nc`–`o_outflw2003.nc` (5.2–5.3 MB), `o_pthflw2000.nc`–`o_pthflw2003.nc`, `restart2001010100.nc`–`restart2004010100.nc`, `input_cmf_2000.nam`–`input_cmf_2003.nam`, `log_CaMa_2000.txt`–`log_CaMa_2003.txt` (43–46 MB each), `run_time_*.log`, `mapdata.txt`, and `MAIN_cmf`. This confirms the A4 "you should see" file names.
- **Restart continuity:** `grep "NetCDF Restart file" log_CaMa_2001.txt` returns `RESTART_UTIL_OPEN_READ_CDF: NetCDF Restart file: .../out/mek_default/restart2001010100.nc`, and the same log records writing `./restart2002010100.nc`.
- **Timestamps:** the A4 Python command, run with the repository `.venv`, printed `records: 366`, `first: 2000-01-02 00:00:00`, and `last: 2001-01-01 00:00:00`, matching the interval-ending convention.
- **Other years:** the same `grep` on `log_CaMa_2002.txt` and `log_CaMa_2003.txt` returned `restart2002010100.nc` and `restart2003010100.nc`; on `log_CaMa_2000.txt` it printed nothing (exit status 1). The manual's "try the same command" sentence states these results.
- **Explanations (researcher request, 2026-11-17):** a plain explanation was added after the A4 run, Restart, and timestamp outputs, and `manual_design.md` now requires one after every output block.
- **Console logs:** all four `console_YEAR.log` files are empty (0 bytes); the model writes to `log_CaMa.txt`. This supports telling learners to read `log_CaMa.txt` after a failure (Gap 2). Whether `console_2000.log` is also empty after the `CVARSOUT` failure is still to be checked.
- **Manual changes:** the A4 run excerpt (the pasted 2003 block and final lines, with the path replaced by `...`), the Restart-read line and its `grep` command, and the timestamp output replace three placeholders. `manual_design.md` now allows `grep` with a one-sentence explanation.

### Run commands: change into the script's folder, then `bash`

- **Decision (researcher, 2026-11-17):** every script is run by changing into the folder that contains it and then running `bash <script>`. The changes are A1 (`cd gosh_test`, `bash compile_netcdf.sh`; `bash s02-python_setup.sh` at the root), A4 and A7 (`cd tutorial/tutorial02-mekong_netcdf_4exp`, `bash mek_*.sh`), and A8 (`bash v00-visualize_all.sh`).
- **Check:** `compile_netcdf.sh`, `mek_default.sh`, and `v00-visualize_all.sh` set their paths from `$(dirname "$0")`, and the `v0*.py` scripts from `Path(__file__)`, so the working directory does not change what they read or write. The A1 build evidence was captured with `./gosh_test/compile_netcdf.sh` from the root. Its printed lines contain no working-directory-dependent text, so the excerpt still applies, but re-capture it with the new command when convenient.

### Section A2 runoff summary covers all four years

- **Decision (researcher, 2026-11-16):** replace the single-file `runoff2000.nc` summary with one loop over `runoff2000.nc`–`runoff2003.nc`, keeping the dimensions, shape, and units in each line, to show one file per year.
- **Evidence:** the exact command in the manual was run with the repository `.venv` Python (Python 3.14.4, netCDF4 1.7.5.1.post1) from the repository root. The 8-line output is reproduced unchanged: shapes `(366, 30, 20)` for 2000 and `(365, 30, 20)` for 2001–2003, units `mm day-1`, and each year from 01-01 12:00 to 12-31 12:00. This replaces the earlier single-file evidence, which was run with the system `python3`.

### Exercises, concise output, and specific Learning Checks across both parts

- **Decision (researcher, 2026-11-16):** apply the A2 approach to all expected output, and make the Learning Checks more specific. `manual_design.md` conventions were updated first (navigation exercises, concise expected output, specific Learning Checks), and its section Learning Checks were replaced with the same items as the manual.
- **Navigation exercises added:** A1 (`out/bin/`), A7 (`out/` and `out/mek_nobif/`), A8 (`figure/` and `out/analysis/`), and B4 (`station_map_locations.csv`), joining A2 and A4. Each has a "you should see, among others" list and a collapsed answer. The A1 and B4 answers were run in this checkout: `out/bin/` contains `MAIN_cmf_netcdf*`, and the CSV has six station rows.
- **Expected filenames not yet observed:** the example files in A4 (`o_outflw2000.nc`–`o_outflw2003.nc`, `restart2001010100.nc`, `log_CaMa_2001.txt`), A7 (the four `mek_*` folders, `o_outflw2001.nc`, `restart2002010100.nc`, no `o_pthflw`), and A8 (`f03-discharge_comparison.png`, `v03_station_discharge.nc`) come from the script source, `tutorial_design.md` Sections 3.3, 4.1, and 5, and `README.md`, not from a run. Confirm them after the runs.
- **Shortened logs:** the A1 build excerpt keeps only the step and success lines (from `~/build_netcdf.log`). The A1 Python excerpt keeps the prompt, step, and success lines; the `Create` step text is from the script source, and the `Reuse` alternative and other lines are from the researcher's run. The A4, A7, and A8 run placeholders now ask only for key lines.
- **Kept in full:** the A5–A6 `diff` outputs, which learners use to check their edits line by line, and the short outputs (runoff summary, `inpdim` descriptor, CSV row).
- **Learning Checks:** every section check was rewritten to name a specific file, setting, value, or figure feature, still one to three per section. "Why this is not a validation" moved from B4 to B5, where it covers Figures 2–4.
- **Length:** Part A 4,239 words, Part B 2,397.

### Section A2 navigation exercise

- **Decision (researcher, 2026-11-16):** learners find the input folders themselves, given the folder paths and only a few example files, and the section is more concise. `manual_design.md` was updated first.
- **Change:** the three full listings were replaced by one **Your turn** table (folder, example files) with the commands in a collapsed answer; the `ls -lhF` expected-output blocks were removed. The nine-file table, runoff summary, and runoff-to-map explanation were kept but tightened. A2 went from 851 to 745 words.
- **Check:** the hidden-answer command sequence, including the `cd ..` and `cd ../map/mekong_15min` steps, was run in this checkout. It reached each folder and found every example file named in the table.

### Python setup (Section A1)

- **Run (2026-11-16, after the build):** the researcher ran `./s02-python_setup.sh` from the repository root and answered `y`; the terminal output was pasted into the session. `.venv` already existed (created at 13:35) and was active, so the run took the reuse path: `Repository environment: [OK] .../.venv (Python 3.14.4)`, `Selected action: reuse the existing isolated .venv ...`, `[STEP 1/3] Reuse ...`, all requirements `already satisfied`, `cmf-colormap 1.0.0` reinstalled in editable mode, and `[SUCCESS] Python environment ready.` Python 3.14.4; netCDF4 1.7.5.1.post1; numpy 2.5.5; matplotlib 3.11.2.
- **Manual excerpt:** the reuse-path lines come from this run, with paths and repeated requirement lines abbreviated. The first-run prompt lines (`Selected interpreter for .venv: python3 (...)`, `Packages will be installed only inside .venv ...`) come from Tutorial01's recorded run, and `[STEP 1/3] Create the repository-local virtual environment.` is from the script's source text (`s02-python_setup.sh`, line 234). It is labeled as such in the manual.
- **Not captured:** a first-time `.venv` creation with package downloads on this machine. Capture one in a fresh checkout before the manual is final.

### Issues noted for the researcher or maintainer

- `gosh_test/compile_netcdf.sh` was removed in `fc97d485`; Tutorial Design A.3 and `src_main/README.md` still cite it. It is restored only locally; the maintainer needs to accept it back into the repository before learners have it.
- Tutorial Design §1.1 says learners change only the Section 2 switches; the required `CVARSOUT` edit contradicts it.
- The Tutorial02 README points learners to `design/manual_design.md`, which is excluded from the learner package; it should point to `tutorial02_manual.md` once the manual is ready.
- Tutorial01's manual in this repository still tells learners to clone `CaMa-Flood_v4`, where v5 is now archived under `v5_dev/`; Tutorial02 inherits Tutorial01's checkout.
- `tutorial_requirements.csv` row T02 (`manual_design_check`, `remaining_issues`) predates the expanded Manual Design and this draft.

### Limits

Successful listings and file comparisons are documentation evidence only. Nothing here establishes that the workflow runs on this machine or that the simulated results are scientifically valid.
