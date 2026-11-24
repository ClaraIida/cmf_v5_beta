# Manual Design — Tutorial02: Mekong Four-Experiment Comparison

**Status:** expanded draft, 2026-11-16, built on the maintainer's earlier outline (activity sequence, package requirements, and three general Learning Checks, all retained below). A draft learner manual now exists (Parts A and B, 2026-11-17), with some expected outputs still placeholders until the evidence run; this document defines its audience, teaching sequence, required demonstrations, and section Learning Checks. Items that still need a decision or evidence are listed under [Gaps to resolve before generating the manual](#gaps-to-resolve-before-generating-the-manual).

**Manual files:** `../tutorial02_manual.md` (Part A, running the experiments) and `../tutorial02_results.md` (Part B, interpreting the results) (researcher decisions, 2026-11-16). Both sit in the Tutorial02 directory, not in `design/`, so that they are included in the learner package.

**Scientific authority:** [`../tutorial_design.md`](../tutorial_design.md) defines the experiment, settings, sites, figures, and verification evidence. This document defines how to teach that workflow and must not change its scientific meaning. Shared evidence and writing rules are in [`../../agent_manual_authoring.md`](../../agent_manual_authoring.md); the learner-activity summary is the T02 row of [`../../tutorial_requirements.csv`](../../tutorial_requirements.csv).

## Audience and prior knowledge

The manual is for learners who have completed [Tutorial01](../../tutorial01-get_started/manual_tutorial01-get_started.md) and can therefore edit a shell script. From Tutorial01 they can already:

- obtain the repository from the default GitHub branch, find its root, and set `cmf_root="$(pwd)"`;
- run `s01-setup_fortran.sh`, activate `config/Mkinclude`, and build with `make all`;
- read the user settings of a GOSH script and match settings to map, runoff, and input-matrix files;
- run a sample experiment, recognize its success message, and locate its output directory and `log_CaMa.txt`;
- open a script in a plain-text editor such as `nano`.

They are new to: the NetCDF-enabled executable, NetCDF map/runoff/output files, multi-year runs with Restart handoffs, creating an experiment by copying and editing a configuration, Python-based figure generation, and interpreting model-configuration comparisons.

Tutorial01 lets learners decline the Python environment (`s02-python_setup.sh`, answer `n`). Tutorial02 requires it, so the manual must not assume `.venv/` exists.

This is a model-sensitivity comparison, not an observational validation. The six locations are sampling points for simulated discharge; GRDC and MRC metadata only locate the model cells.

## Learning outcomes

The manual covers all 13 learning outcomes in Section 1 of the Tutorial Design. Learners should be able to:

1. Find the map, runoff, input-matrix, experiment, and output directories used by a v5 run.
2. Read the experiment settings in a GOSH script and explain the main physical switches (`LKINE`, `LFPLAIN`, `LPTHOUT`) and the numerical switch `LADPSTP`.
3. Run annual NetCDF runoff, model-output, and Restart workflows.
4. Carry model state across annual runs and retain each year's results.
5. Create independent experiment variants by copying and editing a configuration.
6. Extract discharge at selected Mekong gauge locations and compare model simulations.
7. Compare 2001 spatial and network patterns of annual maximum absolute daily-mean discharge.
8. Compare the 2000 spin-up-year seasonal hydrograph with 2001–2003, recognizing that initial conditions and annual runoff both differ and the plot cannot establish spin-up completion.
9. Examine the Mun River tributary, Tonle Sap flow-reversal potential, and Tien and Hau/Bassac delta bifurcation sensitivity at selected model cells.
10. Identify major river channels from upstream drainage area stored in `uparea`.
11. Explain that `nextxy` can connect non-adjacent grid cells and why rasterized network lines may appear discontinuous.
12. Distinguish computational grid-cell centers from unit-catchment outlet coordinates, and identify main-channel, channel-bifurcation, and overland-bifurcation connections.
13. Explain how high-resolution `catmxy` pixels are assigned to coarse unit catchments and how each unit catchment is associated with its mapped outlet.

Tutorial02 is more advanced than Tutorial01: Learning Checks may ask learners to explain what a setting or figure shows, not only to locate files. They must not ask learners to judge model accuracy, predict the sign or size of discharge differences, or settle any item under [Open questions shown to learners](#open-questions-shown-to-learners).

## Teaching guidance

Introduce the experiment table and each switch before asking learners to edit it. The exercise is configuration literacy: duplicate a known-good run definition, change only the settings the experiment requires, isolate outputs with `PROJ`, and compare the resulting model behavior. Do not ask learners to invent scientific settings or predict the sign of the response.

The provided visualization scripts require all four experiments, so the normal sequence must make the three absent variants before visualization. Explain annual NetCDF Runoff and Restart handoffs at the level needed to run the supplied Default; the tutorial does not require learners to rewrite the year loop.

Organize each practical section as:

**Question → Concept → Run or inspect → Expected output → Interpret → Learning Check**

Start each section with the question it answers, explain only the concepts needed for that step, give the tested commands, show real expected output, and ask learners to describe what they see. Do not force the pattern onto the introduction or summary.

## Manual format at a glance

One-page summary of how both learner files are laid out and written (researcher request, 2026-11-18). The detailed rules, with their reasons and dates, are in [Manual-wide conventions](#manual-wide-conventions), [Writing style](#writing-style), [Terminology for learner text](#terminology-for-learner-text), and the [rules for writing checks](#learning-check-answer-key); if this summary and a detailed rule ever differ, update both together.

**Page structure**

| Element | Format | Example |
| --- | --- | --- |
| Part opening | Two-sentence summary, then "By the end of Tutorial02 you will be able to:" with six plain bullets, then the two parts as a linked, numbered outline of every section, then the "simulated" statement | Top of Part A |
| Part B opening | One-sentence link to Part A, then "In Part B you will:" with five plain bullets, one per figure step, then the "simulated" statement | Top of Part B |
| Section | `## 1.` / `## 13.` heading, numbered on from Part A into Part B (see [Section numbering and headings](#section-numbering-and-headings)), then the section question in bold on its own line | `## 5. Create the No Bifurcation experiment` |
| Subsection | `### ` + section number and subsection number | `### 1.1 Build the NetCDF executable`, `### 4.1 Timestamps in the output` |
| Exercise | Bold label on its own line: **Check the result** (checking something just done, or the learner's own figure in Part B), **Find …** (going to find something), or **Check the numbers** (testing a figure against printed or saved values, Part B); task sentence; hidden commands and expected result in a `Check your answer` box | **Find the output folder** |
| Expected output | `#### Expected output`, the output block, then one or two sentences on what it shows (including anything specific about what was left out); the general meaning of `...` is explained once per part | §1 build |
| Troubleshooting | Bold **Troubleshooting** label at the end of the subsection it belongs to (or of the section, if it has none); one collapsed box per problem, the summary naming the problem | ▸ Build error: `config/Mkinclude` is missing |
| Open question | Quoted box: bold **Open question — topic.** and a plain question, then a collapsed "Think about it, then open" explanation of at most three sentences | §3 timestep |
| Learning Check | `### Learning Check` (unnumbered), one to three `- [ ] I can …` items, at least one conceptual | End of every section except §0, §9, §16 |
| Section order | Question → concept → run or inspect → expected output → interpret → exercise → troubleshooting → Learning Check. Part B figure sections: make the figure → expected output → reference figure and explanation → **Check the result** → **Check the numbers** → open questions → Learning Check | — |

**Boxes and spacing**

- Collapsed boxes use `<details><summary>…</summary>`, with a blank line after the summary line (a quoted `>` line inside an open-question box). Use `<code>` for file names in a summary line, because Markdown is not processed there.
- Put a `<br>` line after a closed box when text or a table follows it, not a heading.
- File listings inside a box are file trees with `...` for omitted entries; comparisons of scripts are shown in full.
- In exercise commands: `cd "${cmf_root}"`, a relative `cd`, then `pwd` before `ls -lhF`. Scripts are run by changing into their folder and running `bash <script>`.

**Tables and figures**

- One short sentence before every table or figure says what it shows; a heading, caption, or box does not count.
- Figures are reference images from `sample_figure/` with an italic caption giving the period, place, variable and units, the comparison, and "Reference figure from the maintainer's run."

**Names and wording**

- Experiments: short name first, `PROJ` name in brackets at the first mention in each section ("No Bifurcation (`mek_nobif`)"), then the short name; headings use the same order. Use the `PROJ` name alone only for a script, folder, `PROJ` value, or header text. Write "the Kinematic Wave experiment" for `mek_kine`.
- Technical terms get a two-to-five-word plain gloss in brackets at first use ("runoff (water draining off the land)").
- Section openings are plain; switch names and values go in the editing steps.
- In sentences, name what a tool does ("the differences"), not the tool's output ("the `diff` output"); say what a name stands for at first use ("`diff` (short for difference)").
- Titles name the topic and never start with "If" or "When".
- Precise verbs: a run *starts from* a Restart file, which the previous run *wrote*; `.venv` is *activated*, `cmf_root` is *set*.
- Physical switches change "what the model includes"; `LADPSTP` changes "how the time step is chosen".

**Length**

- Sentences about 30 words or fewer, one idea each.
- Notes and explanations after outputs: at most two sentences. Concept paragraphs and open-question explanations: at most three.
- Keep only what the learner needs for the step or that section's Learning Check.

**Editing steps**

- Each new script: copy `mek_default.sh`, then a numbered **Required** list (user settings; the `CVARSOUT` line shown in its own step) and a **Recommended** list (header comment; success message, keeping `YEAR=$NEXT_YEAR`), each in script order.

## Manual-wide conventions

- **Reuse Tutorial01, do not repeat it.** Do not re-teach obtaining the repository, `ls -lF` markers, the Fortran setup script, `config/Mkinclude` activation, or the standard `make all` build. Link to the relevant Tutorial01 section. Briefly restate `cmf_root` and that commands start from the repository root.
- **No tools beyond Tutorial01 and the standard shell.** Assume only what Tutorial01 introduced (`cd`, `pwd`, `ls`, `cat`, `cp`, a plain-text editor, the Fortran toolchain checked by `s01-setup_fortran.sh`) plus the repository `.venv` Python created in Section 1. Repository scripts may be used because they ship with the checkout. Inspect NetCDF files with the `.venv` Python, not `ncdump`. Compare scripts with the standard `diff` command; do not rely on `git`, because Tutorial01 allows a ZIP download without Git. Use the standard `grep` command, explained in one sentence at first use (§4), to find one line in a large model log instead of opening it in an editor.
- **Navigation.** Begin each major command section with `cd "${cmf_root}"`, then use a relative `cd` when needed. **To run a script, `cd` into the folder that contains it, then run it with `bash <script>`** (researcher decision, 2026-11-17): `cd gosh_test` then `bash compile_netcdf.sh`; the repository root for `bash s02-python_setup.sh`; `cd tutorial/tutorial02-mekong_netcdf_4exp` then `bash mek_default.sh`, the three learner scripts, and `bash v00-visualize_all.sh`. Every script resolves its paths from its own location, so this gives the same result as running it from elsewhere.
- **Navigation exercises (researcher decisions, 2026-11-16).** Wherever learners visit a folder (§1 executable, §2 inputs, §4 Default output, §8 experiment folders, §9 figures and analysis files, §13 station CSV), write the task under a bold exercise label, giving the folder's path or a clue from the script, followed by the exact commands in a collapsed `<details><summary>Check your answer</summary>` block, so learners try first but cannot get stuck. Write the exercise label as a bold line on its own, not a heading, named by the task (researcher decisions, 2026-11-18): **Check the result** when learners check the outcome of something they just did (§1 build, §5–7 edits, §8 runs, §9 figures), **Find …** when they go and look for something (**Find the input folders** in §2, **Find the output folder** in §4, **Find the site's cell** in §13), and **Check the numbers** when they test what a figure shows against the printed or saved values (Part B). Do not use "Your turn". In the hidden commands, show `pwd` before each `ls`, and list with `ls -lhF` (researcher decision, 2026-11-17, following the shared authoring rules). Commands that run scripts or Python stay shown directly. The collapsed block renders on GitHub; in a plain-text viewer it simply appears as normal text. Always leave a blank line after the `<summary>…</summary>` line (inside an open-question box, a quoted blank line `>`), so the contents render as Markdown (researcher request, 2026-11-17). When text or a table follows the closed block (not a heading), put a `<br>` line between them, so the next paragraph does not sit directly under the "Check your answer" line.
- **Concise expected output (researcher request, 2026-11-16).** For folder listings, show only a few example files that should be there ("you should see, among others"), not a full listing. When the listing has several files, show it as a file tree inside the **Check your answer** block, with `...` for omitted entries (researcher request, 2026-11-17). Cut long logs (build, Python setup, model runs, figure scripts) to their key lines, with `...` for the rest. Explain once, at the top of each part, that `...` in expected output marks lines left out or parts that differ on each computer (paths, user and computer names, dates and times). Do not repeat this after each output (researcher request, 2026-11-18); put anything specific to one output, such as an expected warning or which block is shown, in the one or two explanation sentences after it. Keep `diff` outputs in full, because learners check their edits against them line by line; keep short program outputs (the runoff summary, the `inpdim` descriptor, the extraction) in full.
- **Learning Checks (researcher requests, 2026-11-16 and 2026-11-17).** Write every check by the [rules for writing checks](#learning-check-answer-key) in the answer key: test the idea and name the evidence, be specific, use plain direct wording with no double meanings, use only what the learner has already seen, and keep it answerable from its own section, one to three per section. Each section that teaches a concept has at least one conceptual check ("I can explain why…" or "what happens…") (researcher request, 2026-11-17).
- **Explain every output (researcher request, 2026-11-17).** Follow every expected-output block with one or two short sentences saying what it shows and what the learner should notice, for example which line proves a step worked. Keep only what the learner needs to read the output or answer that section's Learning Check; drop restatements of the output itself (researcher request, 2026-11-17: make explanations after outputs more concise). Where a quick extra command makes the point clearer, such as the same check on another year, test it on the evidence run and give it with its result. A placeholder is not finished until its real output and this explanation are both in place.
- **Checking your own work is a Check the result exercise (researcher requests, 2026-11-17 and 2026-11-18).** When an expected output is there so learners can check their own work, such as the comparison of an edited script with its source or the listing of a folder they found, do not show it under **Expected output**. Instead, explain how to read the output, give a question about it under a bold **Check the result** label (see Navigation exercises), and put the expected output and the answer in a collapsed `<details><summary>Check your answer</summary>` block. Outputs that only show a command worked (build, setup, model-run, and figure-script logs, and Python prints) stay visible under **Expected output**.
- **Plain intros, technical detail where it is used (researcher request, 2026-11-17).** Open each section and subsection in plain words: what the experiment or step does and why, as a learner would say it ("a simpler routing equation", "fixed 10-minute steps", "bifurcation switched off"). Save switch names, values, and namelist variables for the script-editing steps (the lists of lines to change and the code excerpts) and for the occasional explanation where naming the setting really helps. Do not stack several switch names and values in one introductory sentence.
- **Hydrology wording first (researcher request, 2026-11-18).** In concept text, explanations after outputs, exercise questions, and answers, say first what happens to the water or the river (discharge, flood peak, hydrograph, downstream cell, reverse flow, side channel, catchment, drainage area, floodplain storage), then name the file, variable, or code that shows it. Programming words (array, index, row and column, variable, print, script, values) belong in procedural steps and commands, only where the learner needs them to act. Instead of "`nextxy` stores the column and row of the next cell", write "`nextxy` records which cell each cell's water flows into next"; instead of "print each year's largest value", write "compare each year's flood peak".
- **Explaining technical terms (researcher request, 2026-11-18).** Use five tools together:
  1. **Glossary:** "Appendix: terms used in Tutorial02" at the end of Part A, one plain sentence per term; §0 and §9 link to it. Keep it in step with [Terms to explain at first use](#terms-to-explain-at-first-use).
  2. **Everyday comparisons, sparingly:** one for each of the hardest ideas only (Restart as a saved game, §4; floodplain storage as a basin beside the river, §7; width layers as steps up a riverbank, §11).
  3. **Where to see it:** right after a term that appears on a figure, say which symbol shows it (for example, "the orange arrows in Figure 1b").
  4. **Short first, detail in a dropdown:** give the plain idea in the text and put technical detail in `<details><summary>More detail: …</summary>` (§10 special `nextxy` values; §11 width layers and the `width_1` rule). Answers a Learning Check needs may sit in the dropdown, because it is in the same section.
  5. **Teaching diagrams for hard ideas (researcher request, 2026-11-19).** Some ideas about how the model stores the river are hard to see on the figure the scripts make, because the symbol is small, crowded, or mixed in with others (for example, a nonlocal link in Figure 1b). For an idea like that, add a small hand-made SVG in `explanation_figure/` that shows only that idea. Use the same symbols and colors as the figure it explains; put it right after the paragraph that introduces the idea, with one introducing sentence and alt text; name it after its topic, `<topic>.svg`, not the section number (numbers change when sections move); and list it below and in the package list. A diagram is a sketch: it does not replace a figure the scripts make, and it shows no model results. When adding one, consider whether another hard idea in the manual would benefit from the same treatment. Current diagrams:
     - `downstream_links.svg` (cells, centers, downstream and nonlocal links; §10, same symbols as Figure 1b);
     - `outlets_bifurcations.svg` (catchments, outlets, main channel, channel and overland bifurcations, headwater guide; §11, same symbols as Figure 1c).
- **Figures: read, not made to order (researcher decision, 2026-11-18).** The deliverables (Tutorial Design Section 1) are reading and interpreting the figures the supplied scripts generate. Do not teach changing a figure's appearance or size (the `FIG_WIDTH`, `FIG_HEIGHT`, and `DPI` settings are not part of the learner text).
- **Part B is hands-on (researcher request, 2026-11-18). Learners make each figure in the Part B section that reads it, then work with their own result. Each figure section has, in order: (1) the command that runs its script (`python v01-network_maps.py` in §10 for Figures 1a–1d, `v02` in §12, `v03` in §14, `v04` in §15; §11 reuses §10's figures) with its expected output; (2) the reference figure and its explanation; (3) a **Check the result** task on the learner's own PNG in `figure/`; (4) a **Check the numbers** task using the script's printed output or a short `.venv` Python command on `out/analysis/` (§13 uses the model output directly). Both tasks have a hidden answer from a real run, and neither may give away a Learning Check answer (rule 8). §9 no longer runs `v00`; it introduces the scripts and points to Part B.
- **Troubleshooting is always collapsed (researcher request, 2026-11-18).** Put every "what to do if this goes wrong" message, including reassurances about harmless messages such as compiler warnings, under a bold **Troubleshooting** label on its own line (not a heading), with each problem in its own collapsed `<details>` block whose summary names the problem (for example `<summary>Build error: config/Mkinclude is missing</summary>`, `<summary>Run stops in 2000</summary>`). Most learners will not need it, so it should not interrupt the main steps: put it at the end of the subsection it belongs to, after any **Check the result**, or at the end of the section when the section has no subsections (researcher decisions, 2026-11-18). Current blocks: end of §1 subsection 1.1 (build shows `Warning: Unused module variable` lines; build error: `config/Mkinclude` is missing) and end of §8 (run stops in 2000; run keeps repeating 2000).
- **Introduce every table and figure (researcher request, 2026-11-17).** Put one short sentence before each table or figure saying what it shows and why the learner needs it. A heading, a figure caption, or a closed **Check your answer** or **More detail** block is not an introduction. Never place two figures or diagrams one after another: there must always be running text between them (researcher request, 2026-11-19), even when the second follows from the first.
- **Numbered subheadings (researcher requests, 2026-11-18).** Number the content subheadings inside each section with the section number: `### 1.1 Build the NetCDF executable`, `### 1.2 Set up Python` in §1. Section headings carry the number alone (`## 1.`, `## 13.`; researcher request, 2026-11-19: no part letters). The recurring `### Learning Check` is not numbered. Exercise labels (**Check the result**, **Find …**) and **Troubleshooting** are not subheadings: write them as a bold line on its own, followed by the task or the collapsed blocks.
- **Titles name the topic (researcher request, 2026-11-17).** Headings, subheadings, and bold labels say what the section contains, not when to read it: no titles that start with "If", "When", or a similar condition, and no reading-order titles such as "Before you start", "Getting started", or "Next steps" (researcher requests, 2026-11-17 and 2026-11-18). Name the problem or topic instead: "Run stops in 2000", not "If a run stops in 2000"; "§0. The four experiments", not "§0. Before you start". Questions as titles ("Why this line too?") are fine.
- **Human wording for tool terms (researcher request, 2026-11-17).** Use a command's name only when it is the command itself (`diff mek_default.sh mek_nobif.sh`). In sentences, say what it does in everyday words: "compare the two files", "the differences", "the changed lines", not "the `diff` output" or "hunks". At first use, say what the name stands for, for example "`diff` (short for difference)".
- **Length limits for explanations (researcher request, 2026-11-17).** Every explanation in learner text must stay within these limits. When text is over a limit, cut it rather than splitting it into a second note.
  - Notes (such as **Why this line too?**) and explanations after outputs: at most two sentences.
  - Open-question explanations: at most three sentences. Use one each for why the obvious conclusion does not follow, how it affects later comparisons (only where relevant), and that the question is still open.
  - Concept paragraphs: at most three sentences.
  - Sentences: about 30 words or fewer, one idea each.
  - Keep only what the learner needs for the step in front of them or for that section's Learning Check. Cut background, restatements of what the output or code already shows, and details that are obvious once the idea is understood.
  - Before finishing a section, check every note and explanation against these limits.
- **Real evidence only.** Expected output blocks must come from actual runs of the exact command shown. Do not copy values from Tutorial Design Appendix A.3 into the manual as if the learner will see them; capture them when the manual is generated and record the environment in `design/manual_generation_log.md`. Explain that dates, run times, and paths vary by computer.
- **Experiment names (researcher decisions, 2026-11-17; see [Terminology](#terminology-for-learner-text)).** In each section, define an experiment at its first mention in running text: its short name, then its `PROJ` name in brackets, for example "No Bifurcation (`mek_nobif`)". After that, call it by the short name ("No Bifurcation") in that section. Use the `PROJ` name only when pointing to a specific script, folder, `PROJ` value, or header text (`mek_nobif.sh`, `out/mek_nobif/`, `PROJ="mek_nobif"`). The short names are the figure labels, so Parts A and B use the same names. Headings use the same order ("Create No Bifurcation (`mek_nobif`)"); Learning Checks keep their current wording.
- **Physical versus numerical settings.** Wherever the four experiments are compared, distinguish physical formulation switches (`LKINE`, `LPTHOUT`, `LFPLAIN`) from the time-stepping choice (`LADPSTP`), and say which comparisons isolate one change and which do not (Tutorial Design Section 2). In learner text, "physical" and "numerical" may be used, each with its plain meaning in brackets where it first appears: physical (what the model includes) and numerical (how the time step is chosen) (researcher decisions, 2026-11-16 and 2026-11-17; see [Terminology](#terminology-for-learner-text)).
- **Simulated, not observed.** State near the start, and again in each comparison section, that no observed discharge is used and that the comparisons are not an accuracy ranking.
- **Interval-ending timestamps.** When learners first inspect an output file, explain that a daily mean is stamped at the end of its interval: the first record is stamped 2000-01-02 00:00 and represents 2000-01-01.
- **Open-question boxes.** Where a figure or result touches an unresolved item from Tutorial Design Appendix A.2, add a short box labeled **Open question** stating what is unresolved and what learners should not conclude. Do not offer an answer.
- **Open questions as think-about-it questions (researcher decision, 2026-11-16).** Write every open-question box as a plain-language question learners consider first, followed by a collapsed `<details><summary>Think about it, then open</summary>` explanation inside the box. Before the box, explain any term the question needs in plain words (for example, `DT` in §3). The explanation avoids technical terms; says why the obvious conclusion does not follow; says, where relevant, how the question affects later comparisons; and ends by saying the question is still open. It must not answer the question or hint at an answer. The questions asked are listed in [Open questions shown to learners](#open-questions-shown-to-learners).
- **Figures.** Display approved reference images from `../sample_figure/`, labeled as references from the maintainer's run. *Temporary (researcher request, 2026-11-18):* while the edited figure scripts await the script owner's permission, Part B shows previews from `../updated_figure/`, captioned "Preview figure from the updated figure scripts."; see `design/figure_script_edits.md` to undo. Learners' own figures are written to `../figure/`; tell them to compare the two and expect only rendering differences.
- **Run time.** Give an approximate total for the four multi-year runs from the evidence run, stated as machine-dependent. Do not give per-year timings.

### Writing style

Tutorial02-specific additions (researcher request, 2026-11-17). The shared rules in [Authoring Tutorial Manuals](../../agent_manual_authoring.md) still apply; this subsection only adds to them. Learning Checks follow the [rules for writing checks](#learning-check-answer-key) in the answer key, not this subsection. Where a rule already exists in the conventions above, it is named here, not restated.

**Sentences**

1. **Use precise verbs.** A run *starts from* a Restart file (not "reads"). The previous run *wrote* or *created* it (not "saved"). `.venv` is *activated*; `cmf_root` is *set*.
   - Instead of: "The 2001 run read the state saved at the end of 2000."
   - Write: "The 2001 run starts from the Restart file that the 2000 run wrote."
2. **Prefer short sentences; give the fact, then the cause.** Avoid long chains of clauses. See also the sentence limit in [Length limits for explanations](#manual-wide-conventions).
   - Instead of: "`mek_kine` switches to Kinematic Wave and, as an approved choice about how the model calculates, uses a fixed timestep, because adaptive stepping is recommended only for Local Inertial routing."
   - Write: "`mek_kine` uses a fixed time step, because shortening the step is recommended only for the default equation."
3. **Name the file an excerpt comes from** in the sentence before it.
   - Instead of: "One namelist line you will change in Section 5:"
   - Write: "One line of the namelist that `mek_default.sh` writes, which you will change in Section 5:"
4. **Say physical versus numerical in plain words.** This adds wording to the [Physical versus numerical settings](#manual-wide-conventions) convention: the physical switches (`LKINE`, `LPTHOUT`, `LFPLAIN`) change *what the model includes*; the numerical switch (`LADPSTP`) changes *how the time step is chosen* (researcher decision, 2026-11-17: this wording wins over "represents" / "steps through time").
   - Instead of: "`LADPSTP` is a numerical setting."
   - Write: "`LADPSTP` changes how the time step is chosen; it does not change what the model includes."

## Terminology for learner text

Use these names and words in both learner files (researcher decisions, 2026-11-16 and 2026-11-17). When a new term or naming choice is settled, add it here before changing the manual. Developer-facing parts of this design and the Tutorial Design may keep their technical wording.

### Experiment names

| Experiment (`PROJ`) | Script | Output folder | Label in the figures | What changes from `mek_default` |
| --- | --- | --- | --- | --- |
| `mek_default` | `mek_default.sh` (provided) | `out/mek_default/` | Default | — |
| `mek_nobif` | `mek_nobif.sh` (learner-created) | `out/mek_nobif/` | No Bifurcation | bifurcation off |
| `mek_kine` | `mek_kine.sh` (learner-created) | `out/mek_kine/` | Kinematic Wave | Kinematic Wave routing, bifurcation off, fixed timestep |
| `mek_nofld` | `mek_nofld.sh` (learner-created) | `out/mek_nofld/` | No Floodplain | as `mek_kine`, plus floodplain storage off |

- **Define once per section, then use the short name** (researcher request, 2026-11-17; replaces the earlier rule of using `PROJ` names throughout Part A). At the first mention in each section's running text, write the short name with the `PROJ` name in brackets: "No Bifurcation (`mek_nobif`)". After that, write "No Bifurcation". Use this same order everywhere, in headings and text (researcher request, 2026-11-17). The short names are the figure labels, so Part A and Part B match.
- **Keeping the `PROJ` name:** only when pointing to a specific script, folder, `PROJ` value, or header text, for example "copy `mek_default.sh`", "`out/mek_nobif/`", `PROJ="mek_nobif"`. Headings give the short name first and the `PROJ` name in brackets: "Create No Bifurcation (`mek_nobif`)", "No Floodplain (`mek_nofld`)".
- **Tables and headings count as the definition:** the §0 and §9 tables show both names side by side, and a heading that already gives the short name ("Kinematic Wave (`mek_kine`)", "No Floodplain (`mek_nofld`)") defines it for that section. Do not repeat the name in brackets in the text below it (researcher request, 2026-11-17). Write the short names with capitals everywhere, including headings: Default, No Bifurcation, Kinematic Wave, No Floodplain.
- **"Kinematic Wave" and "Local Inertial"** also name the routing equations. For the `mek_kine` experiment, write "the Kinematic Wave experiment" (not "the Kinematic Wave model", because "the model" means CaMa-Flood), and for the equation, "the Kinematic Wave equation"; avoid "Kinematic Wave" alone except as a figure label in Part B (researcher request, 2026-11-17).

### Plain wording instead of technical terms

| Instead of | Say | Where it applies |
| --- | --- | --- |
| physical switch or setting (`LKINE`, `LPTHOUT`, `LFPLAIN`), on its own | "physical (what the model includes)"; later just "changes what the model includes" | §3 switch table, §6, §7 |
| numerical switch or setting (`LADPSTP`), on its own | "numerical (how the time step is chosen)"; "does not add or remove anything in the river" | §3 switch table, §6, §3 Learning Check |
| "only Default reads `bifprm.nc`" in §2 | "read only when bifurcation is switched on", with the switch introduced in §3 | §2, before learners have seen the switches |

"Stable", "accurate", and "assessed independently" may be used in learner text (researcher decision, 2026-11-17). Do not use "input" for what a switch changes: "input" already means the map, runoff, and input-matrix files (§2).

### Terms to explain at first use

**Bracketed plain gloss (researcher request, 2026-11-17).** When a technical concept first appears in learner text (in Part A, and again at its first use in Part B), follow it with a plain gloss in brackets of a few words, for example "the routing equation (how water moves downstream)". Keep the gloss to about two to five words; a longer explanation, where needed, comes later in the section that teaches the term. Where the text already explains the term in plain words in the same sentence, no bracket is needed.

| Term | Section | Bracket gloss at first use | Plain explanation |
| --- | --- | --- | --- |
| routing equation | §0 | how water moves downstream | The rule the model uses to move water along the rivers |
| Kinematic Wave | §0 | water always flows downhill | The simpler routing equation; its slope is kept positive, so it is not expected to represent reverse flow in the same way (Tutorial Design Section 4.2) |
| Local Inertial | §0 (named), §14 | also uses water-surface slope | The default routing equation; can simulate reverse flow |
| time step | §0 | how often it calculates | How far the model moves the water forward at a time: 600 seconds (10 minutes) (`DT`, §3) |
| NetCDF-enabled executable | §1 | model program | The model program built with NetCDF support, `out/bin/MAIN_cmf_netcdf`; it reads and writes NetCDF files instead of Binary |
| NetCDF | §1 | a common gridded-data file format | — |
| `.venv` | §1 | — (explained in the sentence) | The repository's own Python environment; it must be activated in each new terminal, like `cmf_root` |
| namelist | §2 | the model's list of settings | The settings the script writes for each yearly model call |
| input matrix | §2 | — (explained in the bullet) | The file that tells the model which runoff cells overlap each catchment, and by how much |
| bifurcation | §0 | side channels | Extra channels where river water can split |
| reverse flow | §3 | water flowing upstream | Appears as negative discharge |
| adaptive timestep (`LADPSTP`) | §3 | — (explained in the table) | Taking smaller steps when the water moves fast |
| Restart | §3 (named), §4 | starting state for the next year | The model state one run writes at its end, which the next run starts from |
| spin-up | §4 | — (explained in the sentence) | The first year (2000), which starts from an artificial state |
| interval-ending timestamp | §4 | — (explained in the paragraph) | A daily mean is stamped at the end of the day it averages |
| downstream link | §10 | — (explained in the sentence) | The connection from a cell to the cell its water flows into next, drawn as an arrow in Figure 1b; define it before the word "link" is used (researcher request, 2026-11-18) |
| nonlocal link | §10 | — (explained in the sentence) | A downstream link that skips past the eight cells around a cell; Figure 1b's legend and `v01`'s output call it *flexible*, so say both names are the same |
| outlet, unit catchment | §11 | — (explained in the sentence) | The area that drains through one grid cell, and the point it drains to |

## File ownership

Tell learners which files they read, which they create, and which the workflow generates.

| File or directory | Role | Git status |
| --- | --- | --- |
| `map/mekong_15min/` (including `netcdf/`, `1min/`, `inpdim_test-mek_1deg.txt`, `inpmat_test-mek_1deg.bin`) | Shared map and input matrix; read-only input | Tracked; do not edit |
| `inp/test-mek_1deg_nc/runoff2000.nc`–`runoff2003.nc` | Shared annual runoff; read-only input | Tracked; do not edit |
| `out/bin/MAIN_cmf_netcdf` | NetCDF-enabled executable used by every Tutorial02 run | Ignored (root `out/`) |
| `.venv/` | Repository Python environment created by `s02-python_setup.sh` | Ignored |
| `tutorial/tutorial02-mekong_netcdf_4exp/tutorial02_manual.md`, `tutorial02_results.md` | Learner manual, Parts A and B | Tracked once committed |
| `tutorial/tutorial02-mekong_netcdf_4exp/mek_default.sh` | Default experiment; learners read, run, and copy it | Tracked; do not edit |
| `mek_nobif.sh`, `mek_kine.sh`, `mek_nofld.sh` (in the Tutorial02 directory) | Learner-created experiment scripts | Ignored by the tutorial `.gitignore` |
| `tutorial/tutorial02-mekong_netcdf_4exp/out/<PROJ>/` | Model output, Restarts, namelists, and logs for each experiment | Ignored (tutorial `out/`) |
| `tutorial/tutorial02-mekong_netcdf_4exp/out/analysis/` | Processed data saved by the figure scripts | Ignored (tutorial `out/`) |
| `tutorial/tutorial02-mekong_netcdf_4exp/figure/*.png` | Figures generated by the learner | Ignored; `figure/` starts empty |
| `tutorial/tutorial02-mekong_netcdf_4exp/sample_figure/` | Approved reference figures | Tracked; do not edit |
| `tutorial/tutorial02-mekong_netcdf_4exp/design/` | Developer references, reset script, and evidence | Not part of the learner package; the manual must not link to it |

## Learning sequence and required learner actions

This is the maintainer's activity outline; the manual sections below expand it.

| Section | Learner operation | Starting material | Learner-created artifact | Observable completion |
| --- | --- | --- | --- | --- |
| Inspect the default experiment | Read `mek_default.sh` and identify its project name and model options. | Working Default script. | None yet. | Correctly identify `PROJ`, `LPTHOUT`, `LKINE`, and output location. |
| Create a No Bifurcation experiment | Copy the Default script, give it a unique name and `PROJ`, and set `LPTHOUT` false while preserving the other approved settings. | `mek_default.sh`. | Learner-created `mek_nobif.sh`. | Script has a distinct project output path and only the intended scheme change. |
| Create a Kinematic Wave experiment | Copy the Default script and edit the required routing and adaptive timestep settings; use a new project name. | `mek_default.sh`. | Learner-created `mek_kine.sh`. | Script carries the approved `mek_kine` settings and isolated output path. |
| Create a No Floodplain experiment | Copy the Default script, apply the Kinematic Wave settings, and disable floodplain storage representation; use a new project name (researcher decision, 2026-11-17; earlier copied from `mek_kine.sh`). | `mek_default.sh`. | Learner-created `mek_nofld.sh`. | Script carries the approved `mek_nofld` settings and isolated output path. |
| Run and compare | Run all four experiments, then run the provided visualization workflow. | Default plus three learner-created scripts and shared sample inputs. | Four independent output directories and figures under `figure/`. | All annual runs finish; comparison figures exist and correspond to the four named configurations. |

The three completed alternative scripts remain in `design/reference_mek_*.sh` for developer use and are excluded from the learner package. The design preserves all four scientific configurations and existing verified results. It does not claim that simulated differences validate observations or that the 2000 spin-up is sufficient.

### Edits required beyond the experiment switches

The scripts are not changed for the tutorial, so the manual must teach every edit a working copy needs. Copying `mek_default.sh` and changing only the user-settings block is not enough when `LPTHOUT` becomes `.FALSE.`:

The manual groups the edits under **Required** and **Recommended**; within each group, list them in script order (line numbers in `mek_default.sh`), so the Recommended header comment (line 2) comes before the success message (researcher request, 2026-11-17).

| Location in the copy | Edit | Status | Reason to give learners |
| --- | --- | --- | --- |
| `PROJ` (user settings, line 12) | `mek_nobif`, `mek_kine`, or `mek_nofld` | **Required** | Selects the output directory `out/<PROJ>/`; the figure scripts find experiments by these exact names. |
| Experiment switches (user settings, lines 17–23) | Values from Tutorial Design Section 2 | **Required** | Defines the experiment. |
| `CVARSOUT` in the `&NOUTPUT` namelist block, below "User settings end here" (line 143) | `"outflw,pthflw"` → `"outflw"` | **Required** whenever `LPTHOUT=".FALSE."` | `pthflw` is bifurcation-path discharge, which exists only with bifurcation on. The output registry marks it as requiring `LPTHOUT=.TRUE.`, and the model stops during output initialization if it is requested without bifurcation. |
| Header comment (line 2) | Name the new experiment | Recommended | Keeps the file self-describing. |
| Success message near the end of the year loop (lines 170–171) | Remove the `o_pthflw` filename from the `printf`; keep `YEAR=$NEXT_YEAR` (line 172) | Recommended | Otherwise each year reports an `o_pthflw` file that is never written. Show the `YEAR=$NEXT_YEAR` line under the two `printf` lines and say to keep it: deleting it makes the run repeat 2000 forever, which happened in the researcher's walkthrough (2026-11-17). |
| Cleanup `rm -f` line (line 43) | Leave unchanged | Not needed | Do not mention it in the manual: learners do not edit it, and the detail is too technical (researcher request, 2026-11-17). Developer note: removing a nonexistent `o_pthflw*.nc` does nothing. |

Explain why `CVARSOUT` sits outside the user-settings block: the script writes a full model namelist, and only the most commonly changed settings are collected at the top. Learners therefore need to check that a switch change does not conflict with a setting further down.

At the end of the run section, add a bold **Troubleshooting** label with a collapsed `<details><summary>Run stops in 2000</summary>` block, because most learners will not need it (researcher requests, 2026-11-17 and 2026-11-18; see [Troubleshooting is always collapsed](#manual-wide-conventions)). It covers a forgotten `CVARSOUT` change: the script prints `[ERROR] <PROJ> failed in year 2000; see .../console_2000.log` and stops with exit status 9; the reason is written to `out/<PROJ>/log_CaMa.txt` as `CMF::OUTPUT_INIT: ERROR: pthflw requires LPTHOUT=.TRUE.`. Fix the copy and rerun that script; other experiments are unaffected. Add a second collapsed block, `<summary>Run keeps repeating 2000</summary>`: the script prints the 2000 step and success message again and again because `YEAR=$NEXT_YEAR` was deleted; stop it with Ctrl+C, put the line back under the success message, check that the comparison ends with `170,171c170,171`, and run again (researcher decision, 2026-11-17). Reproduced on 2026-11-17 with `mek_kine.sh` (Gap 2): `console_2000.log` contains only `STOP 9`, so say that the reason is in `log_CaMa.txt`.

This conflicts with Tutorial Design Section 1.1, which says learners change "only the approved model switches shown in Section 2". The manual follows the reference scripts and Section 4.1 (the three variants "do not request" `pthflw`); the maintainer may wish to update Section 1.1 to match.

## Manual sections

The manual is split into two files (researcher decision, 2026-11-16) so that each is about the length of Tutorial01 and learners have a natural break after the runs:

- **Part A, [`../tutorial02_manual.md`](../tutorial02_manual.md): run the four experiments.** Section 0, which introduces both parts, then the run sections. Ends when all four experiments have finished.
- **Part B, [`../tutorial02_results.md`](../tutorial02_results.md): draw and read the figures.** Opens with a setup section, then one section per figure step, then the summary and an appendix.

Each part links to the other at its start and end.

### Section numbering and headings

Researcher request, 2026-11-19. The rule describes a pattern, not a fixed list, so sections can be added, split, merged, or moved without rewriting it:

- **One number sequence across both files.** Sections are numbered 0, 1, 2, … in reading order, and Part B carries on from where Part A stops; there are no part letters. Section 0 introduces the whole tutorial. When a section is added, removed, split, or merged, renumber everything after it and update every cross-reference and link (search both manual files and this file for `Section N` and `§N`).
- **Parts group sections; they are not numbered.** Each file's title names its part as a task: `Part A: Run the four experiments`, `Part B: Draw and read the figures`.
- **Section titles name the task in plain words:** a verb and what it acts on ("Locate the NetCDF inputs", "Create the No Bifurcation experiment"), following [Titles name the topic](#manual-wide-conventions). Use experiment short names, not `PROJ` names or other code, in titles; the `PROJ` name comes at its first mention in the text. When a section reads a figure, end the title with it in brackets: "(Figure 2)", "(Figures 1a–1b)". The setup and summary sections may use a plain noun title ("The four experiments", "Summary and open questions").
- **Subsections** take the section number: `### 1.1`, `### 1.2`. Learning Checks, exercise labels, and Troubleshooting are not numbered.
- **Cross-references** in learner text say "Section 7"; because numbers are unique across both files, the part is not needed, but a reference to the other file is a link.
- **Outline at the top of Part A.** After the two parts are named in the Part A opening, list every section under its part as a linked, numbered outline, taken from the headings. Keep it in step with the headings whenever they change; do not copy the outline into this file.

The current outline, for orientation only (the manual headings are authoritative): Part A has §0–§8 (§0 introduces both parts); Part B has §9 setup and figure scripts, §10–§15 one per figure step (§13 extracts one site's discharge as the hands-on step before §14's Figure 3), and §16 summary. In this file, `§N` means manual Section N.

**Conciseness (researcher request, 2026-11-16):** shorten wording without removing content. Merge sections that repeat one skill (the old B4, which was split again into §13 and §14 on 2026-11-19; §6 was also merged, then split again into §6 and §7 on 2026-11-17); show each new script's full comparison with `mek_default.sh` (researcher request, 2026-11-17; replaces describing changes already shown in §5 by reference); replace long listings with short excerpts where a table already names every file; and move the Figure 1 map-data tables to an appendix of Part B. Every concept, command, Learning Check, and open question stays.

### Part A: Run the four experiments — `tutorial02_manual.md`

### 0. The four experiments

**Question:** What does Tutorial02 build on, and what will it compare?

Before §0, after the opening paragraph of Part A, list in five plain bullets what learners will be able to do by the end, drawn from the 13 learning outcomes (researcher decision, 2026-11-17; README principle 5). Write them by the wording rules (bracketed gloss at first use, the mechanism stated directly, what changes for the water); current wording (researcher-approved, 2026-11-18, after review). Keep the list to what the learner can do, in the order they do it; do not repeat the opening paragraph; say "a few settings", not "switches", because `CVARSOUT` must change too; do not describe Kinematic Wave as only an equation change here (it also changes the time step); gloss only terms learners will not know (runoff); keep "what the figures cannot show" as its own bullet. The opening paragraph says the model state passes from one year to the next. Current wording:

  - create the three experiments yourself (No Bifurcation, Kinematic Wave, No Floodplain) by copying the Default script and changing a few settings;
  - find where each run reads its river map and runoff (water draining off the land), and where it writes its results;
  - run all four experiments for 2000–2003;
  - compare them in figures: daily discharge at six sites, and each experiment's largest daily discharge in 2001 across the basin, with the differences between neighboring experiments;
  - read the river-network maps to see how the model links grid cells into rivers;
  - say what the figures show about the model, and what they cannot show about the real rivers.

Link to Tutorial01 and state that Tutorial02 uses the same checkout. Restate setting `cmf_root` at the repository root. Before the table, summarize each experiment in one plain bullet: what it is, and what comparing it with its neighbor shows (researcher request, 2026-11-17). Then give one short table of the four experiments: name, `PROJ`, and what changes from Default. State that the learner creates three of the four scripts, that the tutorial has two parts (running, then interpreting), that results are simulated model sensitivity rather than validation, and roughly how long the runs take.

**Expected output:** none.

**Learning Check:** none (introduction).

### 1. Prepare the NetCDF executable and Python environment

**Question:** What does Tutorial02 need that Tutorial01 did not?

**Concept:** Tutorial02 runs the NetCDF-enabled executable `out/bin/MAIN_cmf_netcdf`, not Tutorial01's `src_main/MAIN_cmf`; the run scripts copy it into each experiment directory. The figures need the Python packages and the bundled `cmf_colormap` package, which `s02-python_setup.sh` installs into `.venv/`.

**Run or inspect:**

- Build the NetCDF executable with `cd gosh_test` then `bash compile_netcdf.sh` (researcher decision, 2026-11-16; see Gap 1). Explain that it compiles a separate copy of `src_main/` with NetCDF support and writes `out/bin/MAIN_cmf_netcdf`, leaving Tutorial01's `src_main/MAIN_cmf` unchanged. It needs `config/Mkinclude` from Tutorial01 and NetCDF-Fortran (`nf-config`), which `s01-setup_fortran.sh` checks. Show what happens if `config/Mkinclude` is missing (the script stops with `ERROR: v5 build configuration is missing`), because a fresh checkout does not include it; put it under the bold **Troubleshooting** label at the end of subsection 1.1, with a second block for the harmless `Warning: Unused module variable` lines, in a collapsed `<summary>Build error: config/Mkinclude is missing</summary>` block.
- List `out/bin/MAIN_cmf_netcdf` under a bold **Check the result** label, with the expected file inside the collapsed block; say that `ls -F` marks an executable with `*`.
- From the repository root, run `bash s02-python_setup.sh`. Tell learners who answered `n` in Tutorial01 to answer `y` this time, and show the real prompt and response. Then `source .venv/bin/activate`.
- Explain that `.venv` must be activated again in each new terminal, like `cmf_root`.
- Mention the existing-environment alternative in one sentence with a link to the Tutorial02 README.

**Expected output:** yes — build completion, executable listing, setup prompt and response, and evidence that `.venv` is active (a prompt excerpt starting with `(.venv)`, captured in the evidence run; researcher decision, 2026-11-17).

**Learning Check:**
- [ ] I can get a new terminal ready for Tutorial02 (set `cmf_root`, activate `.venv`).
- [ ] I can say which executable Tutorial02 runs, where it is, and why it differs from Tutorial01's.

### 2. Locate the NetCDF inputs

**Question:** Which map, runoff, and input-matrix files does this experiment read?

**Concept:** The map is the same `map/mekong_15min/` as Tutorial01, now read as individual NetCDF files (`LMAPCDF=.FALSE.`). Runoff is one NetCDF file per calendar year. The runoff-to-map descriptor and input matrix are still the text/Binary pair from Tutorial01.

**Runoff-to-map files (researcher requests, 2026-11-16):** open with one sentence saying the runoff grid (1°, 20 × 30) and the river map (0.25°, 80 × 120) do not line up, then summarize each file in a bullet point instead of a question-led paragraph: `inpdim_test-mek_1deg.txt` describes the pairing (both grid sizes, shared edges, `input num = 4`, matrix filename); `inpmat_test-mek_1deg.bin` stores, for each catchment, up to four overlapping runoff cells and their overlap areas, and the model uses it every day to turn runoff into water entering the rivers (`LINTERP=.TRUE.`, `CINPMAT`; `FORCING_UTIL_ROFF_INTERP`), so without it no runoff reaches the rivers; and a third bullet saying the pair belongs to one map/runoff-grid combination, recorded in its name, and that Tutorial02 reuses Tutorial01's pair because only the runoff file format changed. Then show the descriptor with `cat`. Link to Tutorial01's mapping section rather than re-teaching its details.

**Run or inspect:** One exercise, **Find the input folders** (researcher requests, 2026-11-16 and 2026-11-18): give the three folders as paths taken from the script (`MAPDIR`/`MAP_NETCDF_DIR`, `RUNOFF_DIR`, and the `INPDIM`/`INPMAT` location), ask learners to go to each and list it, and show only a few example files that should appear in each. Hide the exact commands in one collapsed answer. Then name the nine files the run reads (Tutorial Design Section 3.1) in a table with their namelist settings and roles, plus `bifprm.nc`, described as needed only when bifurcation is switched on (do not say which experiment uses it here; the switch and the experiments come in §3), and `cat` the descriptor. With `.venv` active, run one short Python loop over `runoff2000.nc`–`runoff2003.nc` that prints each file's variable dimensions, shape, units, and first and last time, so learners see one file per calendar year (researcher decision, 2026-11-16; replaces a single-file summary).

**Expected output:** yes — real listings and the summary excerpt.

**Interpret:** 2000 has 366 daily records because it is a leap year; the model calendar includes February 29 (`LLEAPYR=.TRUE.`).

**Learning Check:**
- [ ] I can say which runoff files in `inp/test-mek_1deg_nc/` the four-year run uses, and which ones in that folder it does not use.
- [ ] I can name the map file that lists the bifurcation paths, and say when the model reads it.
- [ ] Using the grid sizes in `inpdim_test-mek_1deg.txt`, I can explain why runoff needs `inpmat_test-mek_1deg.bin` to reach the river map.

### 3. Read the Default experiment

**Question:** Where are the settings that define an experiment, and what does each switch control?

**Concept:** `mek_default.sh` keeps its experiment switches in the user-settings block. Below "User settings end here", it sets input paths and runs one model call per year, writing a full namelist each time.

**Run or inspect:** Show the user-settings block, the `RUNDIR` and `EXEC_CMF` lines, and the `CVARSOUT` namelist line; name the other NetCDF selections (`LMAPCDF`, `CROFFREQ`, `LOUTCDF`, `LRESTCDF`) in one sentence. Explain each of the four experiment switches in one or two sentences. Point out `CVARSOUT = "outflw,pthflw"` here, because Section 5 changes it. Explain `DT` in plain words and add the `DT=600` open question as a question with a collapsed explanation (see Manual-wide conventions).

**Expected output:** yes — short actual excerpts.

**Learning Check:**
- [ ] I can find `LKINE`, `LFPLAIN`, `LPTHOUT`, `LADPSTP`, and `CVARSOUT` in `mek_default.sh` and give the value of each.
- [ ] I can say which of those four switches is a numerical setting (how the time step is chosen) rather than a physical one.
- [ ] I can explain how `PROJ` decides where an experiment's results go, using the `RUNDIR` line.

### 4. Run Default for 2000–2003

**Question:** How does a four-year run carry model state from one year to the next?

**Concept:** The script makes one model call per calendar year. 2000 is a cold start without a Restart (`LRESTART=.FALSE.`; describe it as a cold start, not an all-zero state). 2001–2003 each read the previous year's final NetCDF Restart. Each year's results are kept separately: the namelist sets `COUTTAG="$YEAR"`, so the model writes `o_outflw2000.nc`, `o_outflw2001.nc`, and so on, and the script saves a year-specific namelist and log (`log_CaMa_2000.txt`, …) instead of overwriting them.

**Run or inspect:** From the Tutorial02 folder, run `bash mek_default.sh`. Show the per-year and final success messages.

Then give a **Find the output folder** exercise: learners work out Default's output folder themselves from `RUNDIR="${SCRIPT_DIR}/out/${PROJ}"`, where `SCRIPT_DIR` is the folder containing the script and `PROJ="mek_default"`; go there with `cd`; confirm with `pwd`; and list it. The clue names `RUNDIR`, `SCRIPT_DIR`, and `PROJ` but not the path. The hidden answer is `cd "${cmf_root}"`, `cd tutorial/tutorial02-mekong_netcdf_4exp/out/mek_default`, `pwd`, `ls -lhF`. After the exercise, point out the four annual output files, the dated Restarts, and the year-specific logs, and show the `COUTTAG` line of the namelist. After the exercise, add one sentence saying there are two `out/` folders: `${cmf_root}/out/bin/` holds the executable, and each experiment's results are in the Tutorial02 folder's `out/` (researcher decision, 2026-11-17). Show where the 2001 log in that folder reports reading `restart2001010100.nc`. Show the real `COUTTAG = "$YEAR"` line from the namelist in `mek_default.sh` where the intro explains year-specific files (researcher decision, 2026-11-17). With `.venv` active, print the first and last timestamps of `o_outflw2000.nc` and explain interval-ending timestamps.

**Expected output:** yes — run excerpt, the `pwd` result and output listing (shown after the hidden answer), Restart-read log line, and timestamp excerpt.

**Learning Check:**
- [ ] I can explain why the 2003 run does not start from scratch, and name the file that carries its starting state.
- [ ] Starting from the repository root, I can go to `tutorial/tutorial02-mekong_netcdf_4exp/out/mek_default/` and point to the 2001 discharge file and the 2001 log.
- [ ] I can say which day the first record of `o_outflw2000.nc` represents, and why it is stamped 2000-01-02.

### 5. Create the No Bifurcation experiment

**Question:** How do you make a new experiment without changing the original?

**Concept:** A new experiment is an independent copy of a working script with a new `PROJ` and the changed settings; the original stays unchanged so the other experiments can be compared with it. Turning bifurcation off also removes the bifurcation-path output, so `CVARSOUT` must change too.

**Run or inspect:** In the Tutorial02 directory, copy `mek_default.sh` to `mek_nobif.sh` and edit it in a plain-text editor using [Edits required beyond the experiment switches](#edits-required-beyond-the-experiment-switches). Run `diff mek_default.sh mek_nobif.sh`.

**Expected output:** yes — the actual differences from a correctly edited copy. Say that `diff` is short for difference and explain how to read `<`, `>`, and `12c12` before the result, then give a **Check the result** question (which lines changed, and which changes are required) with the full differences and the required/recommended answer in a collapsed **Check your answer** block (see [Checking your own work](#manual-wide-conventions)).

**Learning Check:**
- [ ] I can tell from my comparison whether I made an accidental edit.
- [ ] I can say what happens if `pthflw` stays in `CVARSOUT` with `LPTHOUT=".FALSE."`, and which file explains why.
- [ ] I can explain why I make `mek_nobif.sh` as a copy instead of editing `mek_default.sh`.

### 6. Create the Kinematic Wave experiment

**Question:** How do you change the routing equation, and what else must change with it?

**Concept:** Kinematic Wave changes `LKINE` and, as an approved numerical choice, `LADPSTP`. The model stops if Kinematic Wave is combined with bifurcation, so `LPTHOUT` must also be `.FALSE.`, which again requires the `CVARSOUT` edit. Like every new experiment, it is copied from `mek_default.sh` (researcher decision, 2026-11-17: each new script is copied from Default and has its own section).

**Run or inspect:** Copy `mek_default.sh` to `mek_kine.sh`, make the edits, and run `diff mek_default.sh mek_kine.sh`. Use the same numbered **Required** / **Recommended** list as §5: Required step 1 gives the user-setting lines, Required step 2 shows the `CVARSOUT` line itself (line 143), and one Recommended item points to the header and success-message changes in §5 without explaining them again (researcher decisions, 2026-11-17; the walkthrough showed that a `CVARSOUT` change mentioned only in a sentence is missed).

**Expected output:** yes — the actual differences as a **Check the result** question, with the result and answer in a collapsed **Check your answer** block. Show the result in full, including the `CVARSOUT` and success-message changes (researcher request, 2026-11-17). Leave out the `rm -f` line change that `design/reference_mek_kine.sh` contains, because learners do not edit that line. After the box, say in one sentence that the Kinematic Wave experiment differs from No Bifurcation in both `LKINE` and `LADPSTP`, so that comparison does not isolate the routing equation.

**Learning Check:**
- [ ] I can list the four user settings that differ between `mek_kine.sh` and `mek_default.sh`, and say why `LPTHOUT` must be `.FALSE.`.

### 7. Create the No Floodplain experiment

**Question:** How do you turn off floodplain storage, and what does that change for high water?

**Concept:** No Floodplain has the same settings as Kinematic Wave, with floodplain storage turned off (`LFPLAIN=.FALSE.`), so comparing the two isolates floodplain storage. It is copied from `mek_default.sh`, like the other new scripts. Say what this changes for high water: in `mek_kine`, water that rises above the channel spreads onto floodplain storage; in `mek_nofld`, all water stays in the river channel (source: `cmf_ctrl_nmlist_mod.F90`, "false: only river channel"). `LFLDOUT` stays `.TRUE.`; it controls water flowing across the floodplain (source: "floodplain flow (high-water channel flow)"), which is separate from floodplain storage (`LFPLAIN`) (researcher decision, 2026-11-17).

**Run or inspect:** Copy `mek_default.sh` to `mek_nofld.sh`, make the edits, and run `diff mek_default.sh mek_nofld.sh`. Use the same numbered **Required** / **Recommended** list as §5 and §6, with the `CVARSOUT` line shown in its own Required step.

**Expected output:** yes — as in §6, the full differences in a **Check your answer** block, without the `rm -f` line change in `design/reference_mek_nofld.sh`.

**Learning Check:**
- [ ] I can explain what happens to high water in `mek_kine.sh` that does not happen in `mek_nofld.sh`.
- [ ] I can say what `LFLDOUT` controls and why it stays `.TRUE.` in `mek_nofld`.

### 8. Run the three new experiments

**Question:** How do separate experiments keep their results apart?

**Concept:** Each experiment writes only to its own `out/<PROJ>/` directory, so running one does not overwrite another.

**Run or inspect:** From the Tutorial02 folder, run `bash mek_nobif.sh`, `bash mek_kine.sh`, and `bash mek_nofld.sh`. List `tutorial/tutorial02-mekong_netcdf_4exp/out/` to show four experiment directories, then list one variant directory. Show the expected result in the **Check your answer** block as a file tree of `out/` with a few example files inside `mek_nobif/`, followed by one sentence on why there are no `o_pthflw` files (researcher request, 2026-11-17). Include the **Troubleshooting** section (**Run stops in 2000**).

**Expected output:** yes — success messages and listings.

**Learning Check:**
- [ ] I can list the four experiment folders under `out/` and say which `PROJ` created each.
- [ ] I can explain how the files in `out/mek_nobif/` show that my `CVARSOUT` change worked.

End Part A, after §8, with a link to Part B.

### Part B: Draw and read the figures — `tutorial02_results.md`

**Part B opening (researcher request, 2026-11-19):** mirror Part A. After the title, one sentence links to Part A and says learners make each figure themselves, then "In Part B you will:" lists the contents in five plain bullets, in section order (§10–11, §12, §13–14, §15, §16) without section numbers, written by the wording rules (hydrology first, bracketed gloss at first use in Part B). The bullets replace the earlier list of contents in the opening sentence. Current wording:

  - read the river-network maps to see how the model links grid cells into rivers: where each cell's water flows next, where it splits into side channels (bifurcations), and which land drains into each cell;
  - compare the spin-up year (2000, when the model's rivers are still filling up) with the three years that follow;
  - take the daily discharge at one site out of the model output, then compare the four experiments' hydrographs (discharge through time) at six sites;
  - compare each experiment's largest daily discharge in 2001 across the basin, with the differences between neighboring experiments;
  - sum up what each comparison shows about the model, and which questions stay open.

Then the "simulated" statement and the draft-status notes, as now.

### 9. The figure scripts and your setup

Merged on 2026-11-19 (researcher decision) from the old A9 ("The figure scripts", end of Part A) and B0 ("Your setup for Part B"); each figure is still made in the section that reads it.

**Question:** What do you need from Part A, and how are the figures made from the saved outputs?

**Concept:** Four scripts turn map data and all four experiments' outputs into figures. Figures go to `figure/` and the plotted numbers to `out/analysis/`; the approved references in `sample_figure/` are not touched.

**Run or inspect:** First the setup: link to Part A; learners need all four experiments run (Section 8), `cmf_root` set, `.venv` active, and the Tutorial02 folder as the working directory; restate the three commands, the four-experiment reference table, and the glossary link. Then the scripts; nothing is run here (researcher decision, 2026-11-18: each figure is made in its own section). Say that four scripts make the figures, that each runs in the section that reads its figure, that each saves its figure to `figure/` and steps 2–4 save the plotted numbers to `out/analysis/` (named after the script, so `v03_station_discharge.nc` belongs to Figure 3), and that Figures 2–4 need all four experiments. Mention in one sentence that `bash v00-visualize_all.sh` makes all seven at once; do not teach its size and resolution settings (see Figures: read, not made to order). Give a short introduced table of the four figure steps: figure file, the script that makes it, and the section that reads it (Learning Check 1 is answered from it). Say where the preview figures shown in Part B come from, and that learners' own figures should match them.

**Expected output:** none.

**Learning Check:**
- [ ] I can name the figure file for the six-site hydrographs and the script that made it.
- [ ] I can explain how the numbers in the file names link a script, its figure, and its analysis file.
- [ ] I can explain why `v00-visualize_all.sh` can only run after all four experiments have finished.

### 10. Read the drainage area and river network (Figures 1a–1b)

**Question:** How does a regular grid store where rivers are and where water goes next?

**Concept:** `uparea` is the area of all the land upstream of each cell; it adds up as rivers join, so major channels appear as lines of large values (researcher wording, 2026-11-18). `nextxy` stores, for each cell, the one-based indices of its downstream cell; it is not a geographic offset, so a link can join cells that are not neighbors (a nonlocal link). Because the network is a set of cell-to-cell links rather than drawn river lines, a river traced through the raster can look broken where flow jumps to a non-adjacent cell or where the real channel runs between cell centers. Explain the special values `-9`, `-10` (terminal/boundary), and `-9999` (missing).

**Run or inspect:** Run `python v01-network_maps.py`, which makes Figures 1a–1d; show its key printed lines (grid, links, bifurcations, the `Wrote` and `Panel (b)`/`Panel (d)` lines) and say the map-edge `WARNING` is expected. Show Figures 1a and 1b, and link to the panel (a) and (b) rows of the map-data table in the Part B appendix. **Check the result** (researcher decision, 2026-11-19; replaces "are Vientiane's station cross and grid-cell centre in the same place", which was misleading because the two are about 6 km apart and look identical at basin scale, and because the text had not yet explained the symbols): on their own Figure 1a, which has more land draining to it, Ubon Ratchathani on the Mun River or Stung Treng on the Mekong downstream, and how does the map show it (Stung Treng: a darker cell, because it lies on the mainstream below where the Mun and other tributaries join, so all the land above Ubon Ratchathani also drains past it; `station_map_locations.csv` gives about 638,000 km² vs 107,000 km², about six times more). Do not ask learners to trace the whole mainstream here; that is Learning Check 1. The gauge-versus-cell distinction is taught in §13. **Check the numbers:** from the printed lines, how many downstream links and how many nonlocal (3,150; 128, about 4%).

**Expected output:** no terminal output; figures and table.

**Learning Check** (from Tutorial Design Section 4.3):
- [ ] I can explain why the main rivers stand out in Figure 1a, and trace the Mekong mainstream on it.
- [ ] On Figure 1b, I can point to one nonlocal link and say why `nextxy` allows it.
- [ ] Apart from nonlocal links, I can give one reason the river network in Figure 1b can look broken.

### 11. Read the outlets, bifurcations and catchments (Figures 1c–1d)

**Question:** Where on the map is a unit catchment's outlet, and how do high-resolution pixels build a coarse catchment?

**Concept:** A grid-cell center and a unit catchment's outlet (`lonlat.nc`) are different locations; network arrows join outlets, not centers. Besides the main channel from `nextxy`, `bifprm.nc` lists extra bifurcation paths. A path whose first-layer width `width_1` is greater than zero is a channel bifurcation; zero or less is an overland bifurcation. The 1-minute `catmxy` map assigns each high-resolution pixel to one coarse cell, so a unit catchment is an irregular group of pixels rather than a square. Station coordinates, grid centers, outlets, and bifurcation endpoints are not interchangeable.

**Run or inspect:** No new run; Figures 1c and 1d were made in §10. **Check the result:** on their own Figure 1c, how many bifurcation arrows start at Can Tho's outlet (two: path 338, a channel bifurcation, and path 337, overland; Tutorial Design Section 4.2). **Check the numbers:** from §10's printed lines, the channel and overland bifurcation counts (77; 305) and the number of catchments in Figure 1d (102). Show Figures 1c and 1d, and link to the panel (c) and (d) rows of the map-data table in the Part B appendix. Explain that headwater guides in 1c are visual aids, not resolved flow paths. Add the outlet/catchment-mismatch **Open question** box.

**Expected output:** no terminal output; figures and table.

**Learning Check** (from Tutorial Design Section 4.3):
- [ ] On Figure 1c, I can point to a grid-cell center, its outlet, a main-channel arrow, a channel bifurcation, and an overland bifurcation.
- [ ] I can state the `width_1` rule that separates channel from overland bifurcations.
- [ ] On Figure 1d, I can explain why one coarse catchment has an irregular shape, using `catmxy`, and say where its outlet comes from.

### 12. Compare the spin-up year (Figure 2)

**Question:** How does the cold-start year differ from the following years?

**Concept:** The 2000 curve is the cold-start year. Differences from 2001–2003 mix initial-condition effects with different annual runoff.

**Run or inspect:** Run `python v02-spinup_comparison.py` (prints one `Wrote` line). Show Figure 2. Explain the common seasonal axis and the omitted February 29. **Check the result:** on their own Figure 2, in which months Prek Kdam's discharge is below zero (about June to September or early October). **Check the numbers:** a short `.venv` command printing each year's peak at each site from `out/analysis/v02_spinup_station_discharge.nc`; question: at which sites is the 2000 peak the largest (four of six: Ubon Ratchathani, Prek Kdam, My Thuan, Can Tho), with one sentence that this does not show spin-up is unfinished. Add the spin-up **Open question** box.

**Expected output:** no terminal output; figure.

**Learning Check:**
- [ ] At one site in Figure 2, I can describe one way the 2000 curve differs from 2001–2003.
- [ ] I can explain why Figure 2 cannot show whether spin-up is complete.

### 13. Extract discharge at one site

Split from the old B4 on 2026-11-19 (researcher decision; both §13 and §14 are required, so outcome 6 stays covered).

**Question:** How do you get one site's hydrograph out of the model output?

**Concept:** Each `o_outflwYYYY.nc` stores `outflw(time, lat, lon)` for the whole grid. A site's hydrograph is the discharge in its model cell over time. `station_map_locations.csv` gives each site's model cell twice: one-based map indices (`map_x_1based`, `map_y_1based`, as used by CaMa-Flood) and zero-based Python indices (`python_array_column_0based`, `python_array_row_0based`). `v03-discharge_comparison.py` does exactly this extraction (`outflw[day, iy-1, ix-1]`) for Figure 3 in §14. A site's cell is a 0.25-degree model cell, not the gauge point; the CSV lists the station coordinate and the cell center separately. Negative `outflw` can mean reverse flow in Local Inertial runs; the Kinematic Wave equation does not represent reversal the same way.

**Run or inspect:** Start with the bold **Find the site's cell** exercise (the CSV and the two index sets) and show the CSV row for Prek Kdam. Then one subheading, `### 13.1 Prek Kdam's 2001 hydrograph`: with `.venv` active, extract its 2001 daily `outflw` from `out/mek_default/o_outflw2001.nc` and from one other experiment with a short Python command (Gap 4), and print the first few values and the number of negative days. Optionally open `out/analysis/v03_station_discharge.nc` to show that the figure script saved the same kind of series. After the extraction, **Check the numbers** asks learners to change `row, col` to another site from the CSV and run it again (hidden example: Stung Treng, row 85, col 63; 2001 largest daily discharge 61,770 m³/s in Default and 61,374 m³/s in No Bifurcation; not Can Tho or My Thuan, which the §14 Learning Check asks about); its answer points ahead to that site's panel in Figure 3 (§14). Add the **Open question** box on site representativeness.

**Expected output:** yes — CSV excerpt and the actual extraction output.

**Learning Check:**
- [ ] I can explain why the CSV gives each site two sets of cell numbers, and use the right ones to print Prek Kdam's 2001 discharge.
- [ ] I can say which of my two extracted experiments shows negative discharge, using my own printed counts.

### 14. Compare discharge at six sites (Figure 3)

Split from the old B4 on 2026-11-19 (researcher decision).

**Question:** How do the four experiments differ at a tributary, the Tonle Sap, and the two delta branches?

**Concept:** Figure 3 shows the same kind of series as §13 for the four experiments from 2001-05-01 to 2002-03-31 at Vientiane, Ubon Ratchathani (Mun), Stung Treng, Prek Kdam (Tonle Sap), My Thuan (Tien), and Can Tho (Hau/Bassac). Ubon Ratchathani is on the Mun River, a tributary, in a cell separate from the Mekong mainstream. Negative discharge can mean reverse flow in Local Inertial runs; the Kinematic Wave equation does not represent reversal the same way.

**Run or inspect:** Run `python v03-discharge_comparison.py`, show its expected output, Figure 3, and a compact version of the Tutorial Design Section 4.2 site table (name, river, what to look at). **Check the result:** on their own Figure 3, which experiment has the sharpest spikes at Vientiane (No Floodplain). Add the **Open question** box for the Prek Kdam and delta results.

**Expected output:** yes — the script's printed lines; then the figure and table.

**Learning Check:**
- [ ] On Figure 3, I can describe how Ubon Ratchathani (Mun) compares with Stung Treng, and how Default and No Bifurcation differ at My Thuan and Can Tho.

### 15. Compare annual maximum discharge (Figure 4)

**Question:** Where across the basin does each configuration change alter the largest flows?

**Concept:** Figure 4 shows 2001 maximum absolute daily-mean discharge on the grid and network, and differences between adjacent configurations. Absolute values hide flow direction, and maxima need not occur on the same day.

**Run or inspect:** Run `python v04-annual_max_discharge.py` and show Figure 4. **Check the result:** on their own Figure 4, the colour of most links in the right-hand row 3 map (blue: Kinematic Wave − No Floodplain is negative, so No Floodplain's largest flows are bigger). **Check the numbers:** a short `.venv` command finding, within the row 3 map area (102–108°E, 8–15°N), the main link with the largest Default − No Bifurcation change in `out/analysis/v04_annual_max_discharge.nc` (−23,500 m³/s at 105.50°E, 10.32°N, a delta channel), and asking learners to find it on row 3. Explain the three rows, the column order, and that each Row 3 map compares the two panels it sits between. Note that No Bifurcation versus Kinematic Wave changes two settings.

**Expected output:** no terminal output; figure.

**Learning Check:**
- [ ] For each row 3 map in Figure 4, I can name the two experiments it compares and the settings that differ.
- [ ] I can explain why only Default's row 2 panel shows bifurcation lines.
- [ ] I can explain why Figures 2–4 compare model configurations rather than validate the model against real rivers.

### 16. Summary and open questions

**Question:** What did each comparison isolate, and what remains unresolved?

Give a recap table of the four experiments and the three adjacent comparisons. Collect all open questions in one list. End with a link back to Part A.

**Expected output:** none.

**Learning Check:** none (summary). The general checks below are distributed across Sections 3, 5–9, and 15 and need not be repeated here.

### Appendix to Part B: what each map file controls in Figure 1

A reduced Tutorial Design Section 4.3 "Required Map Data" table (panel, product, what it controls in the figure), linked from §10 and §11.

### General Learning Checks from the maintainer outline

These must be covered by the section checks above:

- Can the learner identify which settings distinguish the four configurations? (Sections 3, 5–7)
- Does each copied script use a unique `PROJ` so outputs remain isolated? (Sections 5–8)
- Can the learner locate the generated comparison figures and identify which configurations they compare? (Sections 9, 15)

### Learning-outcome coverage

| Outcome | Sections |
| --- | --- |
| 1 Directories | §2, §3, §4 |
| 2 Settings and switches | §3, §5–7 |
| 3 Annual NetCDF and Restart workflow | §4, §8 |
| 4 State carried across years; each year's results kept | §4 |
| 5 Create variants | §5–8 |
| 6 Extract and compare site discharge | §13–14 |
| 7 Annual maximum patterns | §15 |
| 8 Spin-up comparison | §12 |
| 9 Mun, Tonle Sap, delta sites | §14 |
| 10 `uparea` | §10 |
| 11 Nonlocal `nextxy` links and discontinuous lines | §10 |
| 12 Centers vs outlets; connection types | §11 |
| 13 `catmxy` catchments and outlets | §11 |

All 13 outcomes are required; none is optional.

## Learning Check answer key

Developer-only; do not copy it into the learner manual. Every Learning Check in the manual must appear here with its expected answer and the place in the same section where a learner finds it (researcher request, 2026-11-16). When a check is added or changed, update this table first.

**Rules for writing checks** (researcher feedback, 2026-11-16 and 2026-11-17; rules 13–17 added 2026-11-17). Apply them to every new or revised check, and record a new check here before adding it to the manual.

1. **Test the idea, then name the evidence.** Lead with the concept the section teaches, usually as "I can explain why…" or "I can say what… does", and attach one concrete file, folder, setting, value, or figure feature that shows it. The concept should come from the section's learning outcome.
2. **Avoid recall trivia.** Do not ask learners to repeat a detail they could copy from the page without understanding it, such as a name plus a date, or a single year chosen at random. Do not explain details that become obvious once the idea is understood, such as the date in a Restart file name.
3. **Be specific.** Name the actual thing ("`restart2003010100.nc`", "`out/mek_default/`", "Figure 1b", "using the `RUNDIR` line"), not "a file", "the output", or "the line that makes this happen".
4. **Plain, direct wording.** Say it the way a learner would. Avoid double contrasts ("changes how the model calculates, rather than what the model includes"). Technical terms are allowed when the section has introduced them and their plain meaning is in brackets at first use, for example "a numerical setting (how the time step is chosen)". Follow [Terminology for learner text](#terminology-for-learner-text).
4a. **Figure-analysis checks may be technical** (researcher decision, 2026-11-17). Checks that analyze figures in Part B may use the technical terms the section teaches, such as `width_1`, `nextxy`, `catmxy`, outlet, and validate, and should stay close to the Tutorial Design Section 4.3 wording where one exists. Plain wording (rule 4) applies mainly to the procedural checks in Part A.
5. **No word with two meanings.** Check every word for a second reading. For example, "the moment it was written" could mean model time or clock time; "input" already means the map and runoff files.
6. **Only what the learner has seen.** Use only names, switches, and experiments introduced in that section or earlier. For example, §2 cannot ask "which experiment reads `bifprm.nc`" because the experiments and `LPTHOUT` come in §3; ask "when does the model read it" instead.
7. **Answerable from its own section.** The answer is in that section, or in an earlier one it explicitly refers back to, never a later one. If it is not, add the missing sentence to the section or change the check.
8. **Do not give the answer away.** The check should not be answerable by reading the line directly above it.
9. **One clear answer, or a stated kind of answer.** For figure-reading checks with no single right answer, state what a good answer contains.
10. **No prediction or judgment.** Do not ask learners to predict a result, rank accuracy, or settle an open question.
11. **Answers from the learner's own run are marked.** Where the answer depends on output, mark it *from the run* and fill the expected value from the evidence run (Gap 5) before finalizing.
12. **One to three per section.**
13. **At least one conceptual check per section** (researcher request, 2026-11-17). Every section that teaches a concept has at least one check that asks the learner to explain why something happens or what a setting does to the water, not only to find or name something. Sections 2, 4, and 10–15 already met this; §1, §3, §5, §6, §7, and §9 have one since 2026-11-17 (§6 and §7 were one section until it was split). §8 keeps only its locating checks because its idea (separate `PROJ` folders) is tested in §3.
14. **Say the mechanism directly** (researcher feedback, 2026-11-17). Describe how a setting causes the result, in positive terms: "how `PROJ` decides where an experiment's results go", not a side effect such as "why a new `PROJ` keeps results apart".
15. **Write procedural checks as tasks.** Name the task first and put the concrete steps in brackets: "I can get a new terminal ready for Tutorial02 (set `cmf_root`, activate `.venv`)."
16. **Compare experiments by what the water does.** When a check contrasts two experiments, ask what happens in the river ("what happens to high water in `mek_kine.sh` that does not happen in `mek_nofld.sh`"), not which switch differs; the switch becomes part of the answer.
17. **One idea per check.** Avoid lists of tasks in one check ("point to…, name…, and name…"), and do not repeat an idea already tested in another section.

**Examples from revisions:**

| § | Before | After | Rule |
| --- | --- | --- | --- |
| §4 | I can name the Restart file the 2003 run reads and the moment it was written. | I can explain why the 2003 run does not start from scratch, and name the file that carries its starting state. | 1, 2, 5 |
| §2 | I can name the runoff file the 2002 run reads and the folder it is in. | I can say which runoff files in `inp/test-mek_1deg_nc/` the four-year run uses, and which ones in that folder it does not use. | 1, 2 |
| §2 | I can name the map file that only Default reads and the switch that makes the model read it. | I can name the map file that lists the bifurcation paths, and say when the model reads it. | 6, 7 |
| §3 | I can say which of those four switches changes how the model calculates, rather than what the model includes. | I can say which of those four switches is a numerical setting (how the time step is chosen) rather than a physical one. | 4 |
| §3 | I can name Default's output folder and the two variables listed in `CVARSOUT`. | I can point to the line that sets the output folder, name the setting that changes it, and name the two variables listed in `CVARSOUT`. | 7, 8 (the path is worked out in §4) |
| §5 | I can say what happens if `pthflw` stays in `CVARSOUT` with `LPTHOUT=".FALSE."`, and which file records the reason. | I can say what happens if `pthflw` stays in `CVARSOUT` with `LPTHOUT=".FALSE."`, and which file explains why. | 4 ("records the reason" is indirect) |
| §7 | I can name the one switch that differs between `mek_kine.sh` and `mek_nofld.sh`. | I can explain what happens to high water in `mek_kine.sh` that does not happen in `mek_nofld.sh`. | 1, 13, 16 |
| §3 | I can explain why giving an experiment a new `PROJ` keeps its results apart, and point to the line that makes this happen. | I can explain how `PROJ` decides where an experiment's results go, using the `RUNDIR` line. | 3, 14 |
| §1 | I can say where `MAIN_cmf_netcdf` is and how it differs from Tutorial01's `src_main/MAIN_cmf`. | I can say which executable Tutorial02 runs, where it is, and why it differs from Tutorial01's. | 1, 4 |
| §10 | I can give one reason the river network in Figure 1b can look broken. | Apart from nonlocal links, I can give one reason the river network in Figure 1b can look broken. | 17 (the nonlocal-link reason repeated check 2) |
| §10 | I can follow a major channel by larger `uparea`. | On Figure 1a, I can trace the Mekong mainstream by following the largest `uparea` values. | 3 |

| § | Learning Check | Expected answer | Where answered |
| --- | --- | --- | --- |
| §1 | Which executable Tutorial02 runs, where it is, and why it differs from Tutorial01's | `MAIN_cmf_netcdf` in `out/bin/`; built with NetCDF support by `gosh_test/compile_netcdf.sh`, so it reads and writes NetCDF; Tutorial01's executable uses Binary and is unchanged | §1 intro and "Build" |
| §1 | Get a new terminal ready for Tutorial02 (set `cmf_root`, activate `.venv`) | At the repository root: `cmf_root="$(pwd)"` and `source .venv/bin/activate`; the prompt shows `(.venv)` | §0; §1 "Set up Python" |
| §2 | Which runoff files the run uses and which it does not | Uses `runoff2000.nc`–`runoff2003.nc`; does not use `runoff2004.nc`, `runoff2005.nc` | §2 "Find the input folders" listing and §2 "Runoff" |
| §2 | The map file that lists bifurcation paths, and when the model reads it | `bifprm.nc`; only when bifurcation is switched on (the switch, `LPTHOUT`, is introduced in §3) | §2 "The nine map files" |
| §2 | Why runoff needs the input matrix, using `inpdim` grid sizes | Runoff is 20 × 30 at 1°, the map is 80 × 120 at 0.25°; the matrix gives each catchment up to 4 overlapping runoff cells and their areas; without it no runoff reaches the rivers | §2 "Runoff-to-map files" |
| §3 | The value of `LKINE`, `LFPLAIN`, `LPTHOUT`, `LADPSTP`, `CVARSOUT` in `mek_default.sh` | `.FALSE.`, `.TRUE.`, `.TRUE.`, `.TRUE.`, `"outflw,pthflw"` | §3 settings block, switch table, and `CVARSOUT` line |
| §3 | Which switch is a numerical setting (how the time step is chosen) rather than a physical one | `LADPSTP` | §3 switch table |
| §3 | How `PROJ` decides where an experiment's results go, using the `RUNDIR` line | `RUNDIR="${SCRIPT_DIR}/out/${PROJ}"`: results go to `out/<PROJ>/` next to the script, so each `PROJ` gets its own folder. The actual path is worked out in §4, so §3 does not give it | §3 `RUNDIR` line and the sentence after it |
| §4 | Why the 2003 run does not start from scratch, and the file that carries its starting state | It reads a Restart (`LRESTART=".TRUE."` for 2001–2003): the river state saved at the end of the 2002 run, so it continues from there. The file is `restart2003010100.nc` | §4 intro; the Restart `grep` and its "try the same command" sentence |
| §4 | Go to `tutorial/tutorial02-mekong_netcdf_4exp/out/mek_default/` and point to the 2001 discharge file and log | `cd tutorial/tutorial02-mekong_netcdf_4exp/out/mek_default`; `o_outflw2001.nc`, `log_CaMa_2001.txt` (confirmed in the 2026-11-17 run) | §4 "Find the output folder" |
| §4 | Which day the first record of `o_outflw2000.nc` represents | 1 January 2000; daily means are stamped at the end of their interval, so it is stamped 2000-01-02 00:00 | §4 "Timestamps" |
| §5 | Telling from the comparison whether an accidental edit was made | The comparison should show only lines 2, 12, 19, 143, and 170–171; any other changed line is an accidental edit, and a missing one is a missed edit | §5 edit list and "Check your answer" box |
| §5 | What happens if `pthflw` stays in `CVARSOUT` with `LPTHOUT=".FALSE."`, and which file explains why | The model stops at the start of 2000 before simulating; the reason, `pthflw requires LPTHOUT=.TRUE.`, is in `out/<PROJ>/log_CaMa.txt` (confirmed in the 2026-11-17 run) | §5 "Why this line too?" (§8 Troubleshooting shows the messages) |
| §5 | Why `mek_nobif.sh` is a copy instead of an edit of `mek_default.sh` | Default must stay unchanged because the other experiments are compared with it; the copy's own `PROJ` sends its results to a separate folder | §5 intro |
| §6 | The four user settings that differ between `mek_kine.sh` and Default, and why `LPTHOUT` is `.FALSE.` | `PROJ`, `LKINE`, `LPTHOUT`, `LADPSTP`; the model refuses Kinematic Wave combined with bifurcation | §6 intro and "Check your answer" box |
| §7 | What happens to high water in `mek_kine.sh` that does not happen in `mek_nofld.sh` | In `mek_kine`, water that rises above the channel spreads onto floodplain storage; in `mek_nofld` (`LFPLAIN=".FALSE."`, the only switch that differs), all water stays in the river channel | §3 switch table; §7 intro |
| §7 | What `LFLDOUT` controls and why it stays `.TRUE.` | Water flowing across the floodplain (high-water flow); it is separate from floodplain storage (`LFPLAIN`), and No Floodplain changes only `LFPLAIN` | §3; §7 intro |
| §8 | The four folders under `out/` and the `PROJ` that made each | `mek_default/`, `mek_nobif/`, `mek_kine/`, `mek_nofld/`, each named by the `PROJ` of the same name | §8 "Check the result" |
| §8 | How the files in `out/mek_nobif/` show that the `CVARSOUT` change worked | The model writes only the variables listed in `CVARSOUT`: there are `o_outflw` files but no `o_pthflw` files, because `CVARSOUT = "outflw"` | §8 "Check the result" (builds on §5) |
| §9 | The six-site hydrograph figure and its script | `f03-discharge_comparison.png`, made by `v03-discharge_comparison.py` | §9 table |
| §9 | How the numbers in the file names link a script, its figure, and its analysis file | The step number is shared: `v03-discharge_comparison.py` makes `figure/f03-discharge_comparison.png` and saves `out/analysis/v03_station_discharge.nc` | §9 text and table |
| §9 | Why `v00-visualize_all.sh` can only run after all four experiments have finished | The figure scripts read the outputs in all four `out/<PROJ>/` folders; each figure compares the experiments, so a missing one leaves the comparison incomplete | §9 text |
| §10 | Why the main rivers stand out in Figure 1a, and tracing the Mekong mainstream | `uparea` is the area of all the land upstream of each cell; it adds up as rivers join, so it is largest along the main rivers, which show up as lines of large values; the trace follows the continuous line of the largest values from the north of the domain to the delta | §10 Figure 1a text |
| §10 | Point to a nonlocal link on Figure 1b and say why `nextxy` allows it | A link that skips neighboring cells; `nextxy` names the downstream cell itself, not a compass direction, so that cell need not be a neighbor | §10 Figure 1b text |
| §10 | Apart from nonlocal links, one reason the river network in Figure 1b can look broken | The real channel can run between cell centers, while the links join the centers, so the drawn river does not follow the real one | §10 Figure 1b text ("the real channel may run between cell centers") |
| §11 | Point to a center, an outlet, a main-channel arrow, and both bifurcation types on Figure 1c | Figure reading: arrows start and end at outlets, not centers; channel and overland bifurcations are drawn differently, as the legend shows | §11 Figure 1c text |
| §11 | The `width_1` rule | `width_1 > 0` is a channel bifurcation; `width_1 <= 0` is overland | §11 Figure 1c text |
| §11 | Why a coarse catchment on Figure 1d is irregular, and where its outlet comes from | `catmxy` assigns each 1-minute pixel to one coarse cell, so a catchment is the group of pixels assigned to it, shaped by the terrain; its outlet position is stored separately in `lonlat.nc` (design check (d), outcome 13; researcher decision, 2026-11-17) | §11 intro and Figure 1d text |
| §12 | One way the 2000 curve differs from 2001–2003 at one site | Figure reading: any observed difference in timing, size, or shape, described without saying why it happens | §12 |
| §12 | Why Figure 2 cannot show whether spin-up is complete | 2000 started cold, and each year had different runoff; the figure cannot separate the two | §12 text and open-question box |
| §13 | Why the CSV gives two sets of cell numbers, and using the right ones to print Prek Kdam's 2001 discharge | One set counts from 1, as CaMa-Flood does (60, 93); the other counts from 0, as Python does (column 59, row 92). Python uses the 0-based ones: `outflw[:, 92, 59]` from `out/<PROJ>/o_outflw2001.nc` | §13–14 "Extract one site" |
| §13 | Which of the two extracted experiments shows negative discharge, from the printed counts | *From the run* (2026-11-18): `mek_default`, with 105 days of negative discharge in 2001; `mek_kine` has 0 | §13–14 extraction output |
| §14 | Ubon Ratchathani vs Stung Treng, and Default vs No Bifurcation at My Thuan and Can Tho, on Figure 3 | Figure reading: a description of the visible differences, with no claim about which is correct (record typical features after the evidence run) | §13–14 "Compare six sites" |
| §15 | The two experiments and changed settings for each row 3 map | Default − No Bifurcation: `LPTHOUT`; No Bifurcation − Kinematic Wave: `LKINE` and `LADPSTP`; Kinematic Wave − No Floodplain: `LFPLAIN` | §15 "Row 3" |
| §15 | Why only Default's row 2 panel shows bifurcation lines | Only Default has `LPTHOUT=".TRUE."`; the others have no bifurcation paths, so this is a configuration difference, not missing data | §15 "Row 2" |
| §15 | Why Figures 2–4 compare configurations rather than validate the model | No observed discharge is used; they compare four settings of the same model | §15; Part B introduction |

## Figure plan

| Figure | Section | Question answered | Produced by | Inputs | Notes |
| --- | --- | --- | --- | --- | --- |
| 1a Upstream area | §10 | Where are the major channels? | `v01-network_maps.py` | `uparea.nc`, `params.txt` | Map data only |
| 1b Grid network | §10 | How is downstream connectivity stored? | `v01-network_maps.py` | `uparea.nc`, `nextxy_noedge.nc` | Shows nonlocal links |
| 1c Outlets and bifurcations | §11 | How do grid cells, outlets, and bifurcations relate? | `v01-network_maps.py` | `nextxy`, `lonlat`, `bsncol`, `bifprm`, 1-minute `catmxy` | Reference may be out of date (Gap 3) |
| 1d Delta catchments | §11 | How do high-resolution pixels form unit catchments? | `v01-network_maps.py` | 1-minute `catmxy`, `uparea`, `lonlat`, `nextxy`, `bifprm` | Reference may be out of date (Gap 3) |
| 2 Spin-up comparison | §12 | How does 2000 differ from 2001–2003? | `v02-spinup_comparison.py` | Default `o_outflw2000`–`2003` | Open question: spin-up adequacy |
| 3 Discharge comparison | §14 | How do the four configurations differ at six sites? | `v03-discharge_comparison.py` | All four experiments, 2001–2002; `station_map_locations.csv` | Open questions: sites, Prek Kdam, delta |
| 4 Annual maximum discharge | §15 | Where do configuration changes alter peak flows? | `v04-annual_max_discharge.py` | All four 2001 `outflw`, Default 2001 `pthflw`, 1-minute `elevtn` | Row 3 compares main channels only |

Every caption should state the period, domain or sites, variable and units, the comparison shown, and that the image is a reference from the maintainer's run.

## Experiment facts that the manual may summarize

With a link back to the Tutorial Design for detail:

- Experiments: `mek_default`, `mek_nobif`, `mek_kine`, `mek_nofld`, with the switch values in Tutorial Design Section 2.
- Period: 2000-01-01 00:00 to 2004-01-01 00:00 exclusive, one model call per calendar year; 2000 is a cold start, 2001–2003 read the previous year's NetCDF Restart.
- `DT=600` seconds for all; `LLEAPYR=.TRUE.`; `LFLDOUT=.TRUE.`, `LSLPMIX=.FALSE.`, and reservoir operation off for all.
- Map: individual NetCDF files in `map/mekong_15min/netcdf/` with `LMAPCDF=.FALSE.`; text/Binary `inpdim_test-mek_1deg.txt` and `inpmat_test-mek_1deg.bin`.
- Runoff: `inp/test-mek_1deg_nc/runoffYYYY.nc`, daily `mm day-1`, `DROFUNIT=86400000`, `CROFFREQ="YEAR"`.
- Output: daily-mean `outflw` in NetCDF for all four; Default also writes `pthflw`. Files are `out/<PROJ>/o_outflwYYYY.nc`.
- Executable: `out/bin/MAIN_cmf_netcdf`.

Do not reproduce the whole Tutorial Design, the full shell script, or the Appendix A.3 run statistics, and do not present simulated values as validated.

## Open questions shown to learners

The manual presents these Tutorial Design Appendix A.2 items as unresolved, in an **Open question** box where each first matters. It must not answer them or imply an answer.

| Item | Section | Question asked | Why it matters to the learner | What learners should not conclude |
| --- | --- | --- | --- | --- |
| Timestep and scientific suitability of `DT=600` | §3 | Does finishing without errors mean a 10-minute step is right for all four? | All four runs use it, and all finish | That a run finishing without errors proves stability or accuracy. |
| Outlet and high-resolution catchment mismatches (143 of 6,507 outlets) | §11 | Is every outlet inside its own catchment across the whole map? | Figure 1 shows outlets and catchments together | That the mismatches are errors to correct, or that a nearby cell is the "right" one. |
| Spin-up adequacy | §12 | Does Figure 2 show whether one year of spin-up was enough? | Figure 2 invites a judgment about the cold start | That the 2000 cold start is, or is not, long enough. |
| Interpretation of the six selected sites | §13 | Is the discharge in a site's model cell the same as at the real gauge? | Every hydrograph comparison depends on these cells | That a 0.25-degree cell represents the real gauge channel or reach contrast. |
| Negative Prek Kdam flow and large delta differences | §14 | Is the backward flow and the delta split what really happens in the Mekong? | These are the most striking results in Figure 3 | That the simulated reverse flow or delta partition matches reality. |

## Package and developer requirements

- Include `mek_default.sh`, visualization scripts (`v00`–`v04`, `figure_settings.py`, `station_csv.py`), the learner README, approved figures under `sample_figure/`, and the teaching diagrams under `explanation_figure/`.
- Exclude the three completed alternative GOSH scripts, `design/`, `out/`, `nohup.out`, and generated images under `figure/`.
- Keep `figure/` present without generated PNGs at package start.
- Provide a developer reset under `design/`; it must confirm before deleting only named experiment outputs, learner-created variant scripts, and generated figures.
- A draft learner manual (Parts A and B) exists, but some expected outputs are placeholders. Package reproducibility stays partial until the evidence run fills them and a learner follows the manual in a clean staging copy.

## Gaps to resolve before generating the manual

1. **NetCDF build script must be restored in the repository.** The researcher chose `./gosh_test/compile_netcdf.sh` as the learner build route. The script was removed in commit `fc97d485` but is still cited by Tutorial Design Appendix A.3 and `src_main/README.md`. It has been restored unchanged from the preceding version (last changed in `f3e3c3ab`) in the working checkout only, and is not yet committed. Learners will not have it until it is committed and accepted by the maintainer.
2. **Reproduce the `CVARSOUT` failure.** *Resolved 2026-11-17:* `bash mek_kine.sh` with `pthflw` still in `CVARSOUT` printed `Exit status: 9` and `[ERROR] mek_kine failed in year 2000; see .../console_2000.log` after 1 second; `console_2000.log` contains only `STOP 9`, and `log_CaMa.txt` contains `CMF::OUTPUT_INIT: ERROR: pthflw requires LPTHOUT=.TRUE.`. Original note: the stop when `pthflw` is requested with `LPTHOUT=.FALSE.` is established from source (`src_main/cmf_ctrl_output_mod.F90`, `CMF_OUTPUT_INIT` and `OUTPUT_UTIL_CHECK_OPTION`; `variable_table/output_variables.csv`, `required_option=LPTHOUT`) but has not been run. Capture the real console and `log_CaMa.txt` output before writing the Section 8 troubleshooting text, and confirm whether `console_2000.log` contains anything useful.
3. **Reference figures out of date after the 2026-11-18 title and label edits.** At the researcher's request, and pending the script owner's permission, one set of text-only edits was made to `v01`–`v04` (see the generation log); every image in `sample_figure/` now differs from what the scripts produce in titles, axis labels, and the hydrograph zero line. A second set of edits the same day (not yet approved by the script owner; undo record in `design/figure_script_edits.md`) added `FIG_WIDTH`/`FIG_HEIGHT`/`DPI` settings to `v00`, full-canvas saving, map-height colorbars, and fixed tick intervals, which also change image size and margins. Regenerate, check the new PNGs, and replace the references, reporting this to the maintainer. Earlier note: **Figure 1 reference may be out of date.** Tutorial Design Appendix A.1 records that updated Figure 1 rendering was pending. Regenerate and compare with `sample_figure/f01*.png` before using them; report any mismatch to the maintainer rather than replacing the references.
4. **NetCDF inspection command.** The short `.venv` Python commands for Sections 2, 4, and 13 (runoff summary, output timestamps, site extraction) must be written, checked against the packages installed from `requirements.txt` (`netCDF4`, `xarray`), and their output captured.
5. **Evidence must be captured on a real run.** *Still needed (2026-11-18):* the printed output of `python v03-discharge_comparison.py` (§14) and `python v04-annual_max_discharge.py` (§15). Original note: Expected outputs for Sections 1–9 and 13–14 require building the executable, setting up Python, running Default and the three learner-created scripts, and running `v00-visualize_all.sh` on a current checkout. Record the revision, environment, and results in `design/manual_generation_log.md`, including the approximate total run time.
6. **Tutorial Design Section 1.1 wording (maintainer).** It says learners change only the Section 2 switches; the required `CVARSOUT` edit contradicts this. Flag for the maintainer; the manual follows this design meanwhile.

## Finalization and learner validation

Write the learner manual only after each cited command has been run from its documented starting directory and the resulting files have been inspected. Then:

1. Check all relative links, script names, file paths, settings, and output names against the repository, confirm that neither part links into `design/`, and confirm that Parts A and B link to each other.
2. Confirm that each learner-created script differs from its source only as [Edits required beyond the experiment switches](#edits-required-beyond-the-experiment-switches) specifies, and that it matches the corresponding `design/reference_mek_*.sh` apart from the cleanup line.
3. Confirm the interval-ending time convention and the 2000 leap day in the actual output.
4. Regenerate each figure from saved outputs and compare it with the reference in `sample_figure/`.
5. Check that every Learning Check appears in the [answer key](#learning-check-answer-key) and can be answered from its own section; fill the *from the run* answers from the evidence run.
6. Review the T02 row of `tutorial_requirements.csv` (`manual_design_check`, `package_check`, `remaining_issues`) against this design.
7. Have a student who has completed Tutorial01 follow the manual from a learner snapshot without extra help; record where they get stuck and correct the instructions based on what was observed.
8. Check that both learner files follow [Terminology for learner text](#terminology-for-learner-text): experiment names, plain wording, and a plain explanation at each term's first use.
9. Keep this design, the generation log, and the learner manual distinct.
