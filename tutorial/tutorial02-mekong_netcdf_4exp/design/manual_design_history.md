# Manual Design history — kept for the reasons behind each rule

*This is the full manual design as it stood on 2026-12-02, before it was restructured into writing rules, building blocks, section specs, and adaptation steps. It is not used to write the manual: [manual_design.md](manual_design.md) is. Keep it for the dates and reasons behind each decision.*

---

# Manual Design — Tutorial02: Mekong Four-Experiment Comparison

**Status:** expanded draft, 2026-11-16, built on the maintainer's earlier outline (activity sequence, package requirements, and three general Learning Checks, all retained below). A draft learner manual now exists (Parts A and B, 2026-11-17), with some expected outputs still placeholders until the evidence run; this document defines its audience, teaching sequence, required demonstrations, and section Learning Checks. Items that still need a decision or evidence are listed under [Gaps to resolve before generating the manual](#gaps-to-resolve-before-generating-the-manual).

**Manual files:** `../Tutorial_02_Manual_Part_A.md` (Part A, running the experiments) and `../Tutorial_02_Manual_Part_B.md` (Part B, interpreting the results) (researcher decisions, 2026-11-16). Both sit in the Tutorial02 directory, not in `design/`, so that they are included in the learner package. Look-up material lives in `../Tutorial02_Appendices/`, one file per topic, so the two manual files stay concise (researcher requests, 2026-11-24; see [Appendices folder](#manual-wide-conventions)).

**Scientific authority:** [`../tutorial_design.md`](../tutorial_design.md) defines the experiment, settings, sites, figures, and verification evidence. This document defines how to teach that workflow and must not change its scientific meaning. Shared evidence and writing rules are in [`../../agent_manual_authoring.md`](../../agent_manual_authoring.md); the learner-activity summary is the T02 row of [`../../tutorial_requirements.csv`](../../tutorial_requirements.csv).

## Audience and prior knowledge

The manual is for learners who have completed [Tutorial01](../../tutorial01-get_started/manual_tutorial01-get_started.md) and can therefore edit a shell script. They have a basic understanding of hydrology (discharge, hydrographs, floodplains, how a flood wave travels downstream); what is new to them is how CaMa-Flood represents rivers. Questions may ask them to reason hydrologically. From Tutorial01 they can already:

- obtain the repository from the default GitHub branch, find its root, and set `cmf_root="$(pwd)"`;
- run `s01-setup_fortran.sh`, activate `config/Mkinclude`, and build with `make all`;
- read the user settings of a GOSH script and match settings to map, runoff, and input-matrix files;
- run a sample experiment, recognize its success message, and locate its output directory and `log_CaMa.txt`;
- open a script in a plain-text editor.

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
| Part opening | Two-sentence summary, then "By the end of Tutorial02 you will be able to:" with six plain bullets (one short sentence each; wording in the Part A §1 spec), then the two parts as a linked, numbered outline of every section, then the "simulated" statement | Top of Part A |
| Part B opening | One-sentence link to Part A, then "In Part B you will:" with five plain bullets, one per figure step, then the "simulated" statement | Top of Part B |
| Section | `## 1.` / `## 13.` heading, numbered on from Part A into Part B (see [Section numbering and headings](#section-numbering-and-headings)), then the section question in bold on its own line | `## 5. Create the No Bifurcation experiment` |
| Subsection | `### ` + section number and subsection number | `### 2.1 Check the executable`, `### 5.1 Timestamps in the output` |
| Exercise | Bold label on its own line, type then topic: **Check the result — topic** (checking something just done, or the learner's own figure in Part B), **Find …** (going to find something; the label already names the topic), or **Check the numbers — topic** (testing a figure against printed or saved values, Part B); task sentence; any command to run; hidden answer in a `Check your answer` box (see [One format for exercises and open questions](#manual-format-at-a-glance)) | **Check the result — Can Tho's bifurcations**, **Find the output folder** |
| Expected output | A collapsed box, `<details><summary>Expected output</summary>`, holding only the output block (researcher request, 2026-11-25: full blocks took up too much space; learners already have their own output on screen), then a `<br>` line and, visible, one or two sentences on what it shows (including anything specific about what was left out); the general meaning of `...` is explained once per part | §2 build |
| Troubleshooting | One line at the end of the subsection it belongs to (or of the section, if it has none): bold **Troubleshooting:** then a link per problem to its heading in `Tutorial02_Appendices/troubleshooting.md`, separated by ` · ` | **Troubleshooting:** [Run stops in 2000](…) · [Run keeps repeating 2000](…) |
| Open question | Same layout as an exercise, no quoted box: bold **Open question — topic** on its own line, a plain question, then a collapsed "Think about it, then open" explanation of one paragraph, at most three sentences | §4 timestep |
| Learning Check | `### Learning Check` (unnumbered), one to three `- [ ] I can …` items, at least one conceptual | End of every section except the introduction, §B1, §B8 |
| Section order | Question → concept → run or inspect → expected output → interpret → exercise → troubleshooting → Learning Check. Part B: §B1 runs `bash v00-visualize_all.sh` once and shows its expected output; then every figure section has figure and explanation → **Check the result** → **Check the numbers** → open questions → Learning Check, the same order in each | — |

**Boxes and spacing**

- **One format for exercises and open questions (researcher request, 2026-11-25).** Exercises and open questions share one skeleton, in this order: bold label on its own line (**Type — topic**, or **Find …**); the question in plain sentences; any command to run, in a code block; the collapsed box (`Check your answer` for exercises, `Think about it, then open` for open questions); a `<br>` line unless a heading follows. No quoted (`>`) boxes. Inside the box, any expected output block comes first, then **one paragraph** that starts with the direct answer ("Two:", "No:", "Not quite.") and gives the reason in one or two sentences. For an open question, that paragraph also says what not to conclude and that the question is still open, in the same paragraph, not as separate one-line paragraphs.
- **Multi-part questions as bullets (researcher requests, 2026-11-27).** When an exercise or open question asks more than one thing, write a short lead-in ending in a colon, then one bullet per part, and each bullet is a complete question ending in "?": "In Figure 1a:" → "- Which site has more land draining to it?", "- How does the map show this?". No bare "Why" bullets (full questions: researcher request, 2026-11-30, all tutorials). Bold section questions are not split.
- Collapsed boxes use `<details><summary>…</summary>`, with a blank line after the summary line. Use `<code>` for file names in a summary line, because Markdown is not processed there.
- Put a `<br>` line after a closed box when text, a table, or another exercise follows it, not a heading.
- File listings inside a box are file trees with `...` for omitted entries; comparisons of scripts are shown in full.
- In exercise commands: `cd "${cmf_root}"`, a relative `cd`, then `pwd` before `ls -lhF`. Scripts are run by changing into their folder and running `bash <script>`.

**Tables and figures**

- One short sentence before every table or figure says what it shows; a heading, caption, or box does not count.
- Figures are reference images from `sample_figure/` with an italic caption giving the period, place, variable and units, the comparison, and "Reference figure from the maintainer's run."

**Names and wording**

- Experiments: short name first, `PROJ` name in brackets at the first mention in each section ("No Bifurcation (`mek_nobif`)"), then the short name; headings use the same order. Use the `PROJ` name alone only for a script, folder, `PROJ` value, or header text. Write "the Kinematic Wave experiment" for `mek_kine`.
- Model and software terms get a two-to-five-word plain gloss in brackets at first use ("executable (model program)"). Basic hydrology terms (runoff, discharge, floodplain, drainage area) get no gloss: learners know them (researcher request, 2026-11-30).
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
- **No tools beyond Tutorial01 and the standard shell.** Assume only what Tutorial01 introduced (`cd`, `pwd`, `ls`, `cat`, `cp`, a plain-text editor, the Fortran toolchain checked by `s01-setup_fortran.sh`) plus the repository `.venv` Python created in Section 2. Repository scripts may be used because they ship with the checkout. Inspect NetCDF files with the `.venv` Python, not `ncdump`. Compare scripts with the standard `diff` command; do not rely on `git`, because Tutorial01 allows a ZIP download without Git. Use the standard `grep` command, explained in one sentence at first use (§5), to find one line in a large model log instead of opening it in an editor.
- **Navigation.** Begin each major command section with `cd "${cmf_root}"`, then use a relative `cd` when needed. **To run a script, `cd` into the folder that contains it, then run it with `bash <script>`** (researcher decision, 2026-11-17): the repository root for `bash s02-python_setup.sh`; `cd tutorial/tutorial02-mekong_netcdf_4exp` then `bash mek_default.sh`, the three learner scripts, and `bash v00-visualize_all.sh`. Every script resolves its paths from its own location, so this gives the same result as running it from elsewhere.
- **Working folder in every section (researcher request, 2026-12-01).** The first command block of every section that runs commands starts with `cd "${cmf_root}"` and `cd tutorial/tutorial02-mekong_netcdf_4exp` (or the folder it needs), so a learner who opens a new terminal or skips ahead runs from the right folder. Repeat the pair when a command follows one that moved into another folder. Added 2026-12-01 to §B4 and §B7, which had none.
- **Navigation exercises (researcher decisions, 2026-11-16).** Wherever learners visit a folder (§2 executable, §3 inputs, §5 Default output, §9 experiment folders), write the task under a bold exercise label, giving the folder's path or a clue from the script, followed by the exact commands in a collapsed `<details><summary>Check your answer</summary>` block, so learners try first but cannot get stuck. Write the exercise label as a bold line on its own, not a heading, named by the task (researcher decisions, 2026-11-18): **Check the result** when learners check the outcome of something they just did (§2 build, §6–8 edits, §9 runs, §B2–§B7 figures), **Find …** when they go and look for something (**Find the input folders** in §3, **Find the output folder** in §5), and **Check the numbers** when they test what a figure shows against the printed or saved values (Part B). Do not use "Your turn". In the hidden commands, show `pwd` before each `ls`, and list with `ls -lhF` (researcher decision, 2026-11-17, following the shared authoring rules). Commands that run scripts or Python stay shown directly. The collapsed block renders on GitHub; in a plain-text viewer it simply appears as normal text. Always leave a blank line after the `<summary>…</summary>` line, so the contents render as Markdown (researcher request, 2026-11-17). When text or a table follows the closed block (not a heading), put a `<br>` line between them, so the next paragraph does not sit directly under the "Check your answer" line.
- **Concise expected output (researcher request, 2026-11-16).** For folder listings, show only a few example files that should be there ("you should see, among others"), not a full listing. When the listing has several files, show it as a file tree inside the **Check your answer** block, with `...` for omitted entries (researcher request, 2026-11-17). Cut long logs (build, Python setup, model runs, figure scripts) to their key lines, with `...` for the rest. Explain once, at the top of Part A, that `...` in expected output marks lines left out or parts that differ on each computer (paths, user and computer names, dates and times); Part B does not repeat it (researcher request, 2026-11-24: say it once). Do not repeat this after each output (researcher request, 2026-11-18); put anything specific to one output, such as an expected warning or which block is shown, in the one or two explanation sentences after it. Keep `diff` outputs in full, because learners check their edits against them line by line; keep short program outputs (the runoff summary, the `diminfo` descriptor, the extraction) in full.
- **Learning Checks (researcher requests, 2026-11-16 and 2026-11-17).** Write every check by the [rules for writing checks](#learning-check-answer-key) in the answer key: test the idea and name the evidence, be specific, use plain direct wording with no double meanings, use only what the learner has already seen, and keep it answerable from its own section, one to three per section. Each section that teaches a concept has at least one conceptual check ("I can explain why…" or "what happens…") (researcher request, 2026-11-17).
- **Explain every output (researcher request, 2026-11-17).** Follow every expected-output block with one or two short sentences saying what it shows and what the learner should notice, for example which line proves a step worked. Keep only what the learner needs to read the output or answer that section's Learning Check; drop restatements of the output itself (researcher request, 2026-11-17: make explanations after outputs more concise). Where a quick extra command makes the point clearer, such as the same check on another year, test it on the evidence run and give it with its result. A placeholder is not finished until its real output and this explanation are both in place.
- **Checking your own work is a Check the result exercise (researcher requests, 2026-11-17 and 2026-11-18).** When an expected output is there so learners can check their own work, such as the comparison of an edited script with its source or the listing of a folder they found, do not show it under **Expected output**. Instead, explain how to read the output, give a question about it under a bold **Check the result** label (see Navigation exercises), and put the expected output and the answer in a collapsed `<details><summary>Check your answer</summary>` block. Outputs that only show a command worked (build, setup, model-run, and figure-script logs, and Python prints) go in a collapsed **Expected output** box, with the sentences that explain them left visible below it.
- **Plain intros, technical detail where it is used (researcher request, 2026-11-17).** Open each section and subsection in plain words: what the experiment or step does and why, as a learner would say it ("a simpler routing equation", "fixed 10-minute steps", "bifurcation switched off"). Save switch names, values, and namelist variables for the script-editing steps (the lists of lines to change and the code excerpts) and for the occasional explanation where naming the setting really helps. Do not stack several switch names and values in one introductory sentence.
- **Hydrology wording first (researcher request, 2026-11-18).** In concept text, explanations after outputs, exercise questions, and answers, say first what happens to the water or the river (discharge, flood peak, hydrograph, downstream cell, reverse flow, side channel, catchment, drainage area, floodplain storage), then name the file, variable, or code that shows it. Programming words (array, index, row and column, variable, print, script, values) belong in procedural steps and commands, only where the learner needs them to act. Instead of "`nextxy` stores the column and row of the next cell", write "`nextxy` records which cell each cell's water flows into next"; instead of "print each year's largest value", write "compare each year's flood peak".
- **Explaining technical terms (researcher request, 2026-11-18).** Use five tools together:
  1. **Glossary:** the glossary shared by all tutorials, `../glossary.md` (`tutorial/glossary.md`; researcher request, 2026-11-24, replacing `Tutorial02_Appendices/glossary.md`), one plain sentence per term. Both parts link to it in one sentence at the end of the `## Appendices` block, and §B1 also links to it. Add every term Tutorial02 needs to that file, in general wording: values that belong to Tutorial02 (the years 2000–2003, the 10-minute step, figure numbers, the 0.25-degree grid) stay in the manual text, not in the glossary. Keep it in step with [Terms to explain at first use](#terms-to-explain-at-first-use).
  2. **Everyday comparisons, sparingly:** one for each of the hardest ideas only (Restart as a saved game, §5; the riverbank comparison for width layers in §B3 was removed with its dropdown on 2026-11-24).
  3. **Where to see it:** right after a term that appears on a figure, say which symbol shows it (for example, "the orange arrows in Figure 1b").
  4. **No `More detail` dropdowns (researcher request, 2026-11-24).** Detail beyond the plain idea is either removed, if learners do not need it, or moved to an appendix page, if it is look-up material. Anything a Learning Check or an expected output needs stays in the main text as one short sentence. Applied: "where the network ends" (special `nextxy` values) removed; the Figure 1 map-file rows moved to `Tutorial02_Appendices/map_files.md`, section "Map files behind Figure 1", linked once from §B2; the width-layer dropdown removed, and §B3 states the rule as a lead-in plus two bullets in the researcher's wording (2026-11-24): `width_1` is the width at the river-channel level; greater than zero is a channel bifurcation, zero is an overland bifurcation (all 305 overland paths in this map have exactly zero), which the §B2 output (`width layer 1 > 0`) and the `width_1` Learning Check need.
  5. **Teaching diagrams for hard ideas (researcher request, 2026-11-19).** Some ideas about how the model stores the river are hard to see on the figure the scripts make, because the symbol is small, crowded, or mixed in with others (for example, a nonlocal link in Figure 1b). For an idea like that, add a small hand-made SVG in `explanation_figure/` that shows only that idea. Use the same symbols and colors as the figure it explains; put it right after the paragraph that introduces the idea, with one introducing sentence and alt text; name it after its topic, `<topic>.svg`, not the section number (numbers change when sections move); and list it below and in the package list. A diagram is a sketch: it does not replace a figure the scripts make, and it shows no model results. When adding one, consider whether another hard idea in the manual would benefit from the same treatment. Current diagrams:
     - `downstream_links.svg` (cells, centers, downstream and nonlocal links; §B2, same symbols as Figure 1b);
     - `outlets_bifurcations.svg` (catchments, outlets, main channel, channel and overland bifurcations; §B3, same symbols as Figure 1c; the headwater guide was removed on 2026-11-24 with the figure's).
- **Main text holds only what the learner needs at that step (researcher request, 2026-11-24; shared rule in [`agent_manual_authoring.md`](../../agent_manual_authoring.md)).** Keep the action, one or two sentences of why or what the result means, and anything a Learning Check or later step relies on; name a look-up topic briefly and link to its appendix page. Applied so far: the nine map files (§3) and the Figure 1 map files (§B2) → `map_files.md`; the full Default settings page (`default_script.md`) → removed 2026-11-30, as Tutorial03's Control settings page was (§4 already holds what learners need, and they can open the script themselves); figure-script explanation and table (§B1) → `figure_scripts.md`; troubleshooting → `troubleshooting.md`; figure descriptions → captions; `nextxy` special values and the riverbank comparison → removed.
- **Concise throughout (researcher request, 2026-11-30, mirrored from Tutorial03).** Say each point once, in the fewest sentences; no lead-in that repeats a table, caption, or the answer just above; drop sentences that restate the one before.
- **Say it once (researcher request, 2026-11-24; shared rule in [`agent_manual_authoring.md`](../../agent_manual_authoring.md)).** Each table, explanation, and note appears once, where the learner uses it, and other places link to it. Part B links back to Part A instead of repeating it: no four-experiment table in §B1, no `...` note at the top of Part B, and §B6 gives only a one-line reminder of reverse flow with a link to §4. Allowed repeats: the outline and the `## Appendices` block at the start of each part; the code excerpts in §7 and §8 that learners type into each copy (their explanations are in §6 and referred to); and the simulated-not-observed statement, which [Simulated, not observed](#manual-wide-conventions) requires near the start and in each comparison section.
- **Appendices folder, concise core (researcher requests, 2026-11-24).** The two manual files hold only the steps learners follow in order; look-up material goes in `Tutorial02_Appendices/`, one Markdown file per topic, named after the topic. A page earns its own file only when the material is long enough or used from several places to need one (researcher request, 2026-11-24); there are no collapsed `More detail` dropdowns; detail is removed or moved here (see Explaining technical terms, tool 4). Current pages qualify because they are tables or lists learners look up from several places. Main steps, exercises with their **Check your answer** blocks, open questions, and anything a Learning Check needs stay in the manual. Each appendix page has a title that names its content and a first line linking back to Part A and Part B; a page with several topics gives each a `##` heading and a line saying which section it comes from. Both parts list every page near the start, under an unnumbered `## Appendices` heading (researcher wording, 2026-11-24): one sentence saying the pages cover both parts and are in `Tutorial02_Appendices/`, then a two-column table, **Appendix** (the linked page title) and **Read it when you want to know…** (one short phrase), then one sentence linking to the shared glossary. Place it in Part A right after the section outline, and in Part B right after the "In Part B you will" list. Use relative links only (`Tutorial02_Appendices/<page>.md`, `../glossary.md`), with the file names' exact capitals, so they work on GitHub; a new page must be committed before its link works there. Where moved material used to be, leave one line linking to it. When a page is added, renamed, or removed, update both lists and this file. **Draft status note:** a file carries it only while it still has an `[EXPECTED OUTPUT …]` placeholder (Part A has none since 2026-11-24, so its note was removed; the troubleshooting page and Part B keep it). Current pages:
  - `Tutorial02_Appendices/map_files.md`: the nine map files the model reads (from §3), and the map files behind each panel of Figure 1 (from §B2);
  - `Tutorial02_Appendices/figure_scripts.md`: figure files and scripts, how the figure scripts work, which script makes each figure, where files are saved, and the Part B section that reads each (see §B1);
  - `Tutorial02_Appendices/reference_figures.md`: the seven reference figures from `../sample_figure/`, so learners can check that their own figures look right (researcher decision, 2026-11-25; the researcher replaces the images in `sample_figure/` at the end);
  - `Tutorial02_Appendices/troubleshooting.md`: executable not found and no NetCDF line (§2.1), run stops in 2000 and run keeps repeating 2000 (§9) (see Troubleshooting on its own page).
- **Part B shows the learner's own figures (researcher decision, 2026-11-25; replaces the temporary 2026-11-24 review setup).** The seven `<img>` links point to `figure/*.png`, which `v00` writes in §B1, so Part B starts with empty image boxes that fill in once learners have run it. `figure/*.png` is ignored by Git, so the images are also blank on GitHub; §B1 says this in one sentence. Captions describe only the figure; where figures are saved is said once, in §B1 (researcher request, 2026-11-24). Reference figures for comparison are on the appendix page `reference_figures.md`, not in the manual.
- **Figures: read, not made to order (researcher decision, 2026-11-18).** The deliverables (Tutorial Design Section 1) are reading and interpreting the figures the supplied scripts generate. Do not teach changing a figure's appearance or size (the `FIG_WIDTH`, `FIG_HEIGHT`, and `DPI` settings are not part of the learner text).
- **Part B makes all figures once, then reads them (researcher decision, 2026-11-25; replaces the 2026-11-18 rule of one script run per section).** §B1 runs `bash v00-visualize_all.sh`, which runs `v01`–`v04` in turn under `[STEP 1/4]`…`[STEP 4/4]` headings, and shows its expected output. Each figure section then has, in order: (1) the figure and a discussion of its findings (2026-12-01, see below); (2) a **Check the result** task, unless the discussion answers it on the figure shown above, which is the learner's own ("In Figure 1a above, …"); (3) a **Check the numbers** task using the lines `v00` printed under that script's `[STEP n/4]` heading, or a short `.venv` Python command on `out/analysis/` (§B5 uses the model output directly); (4) any open questions. Both tasks have a hidden answer from a real run, and neither may give away a Learning Check answer (rule 8). Learners stay hands-on through these tasks and §B5's extraction, not by running each script.
- **Troubleshooting on its own page (researcher requests, 2026-11-18 and 2026-11-24).** Put every "what to do if this goes wrong" message, including reassurances about harmless messages such as compiler warnings, on `Tutorial02_Appendices/troubleshooting.md`, one `##` heading per problem named after the problem (for example "Run stops in 2000"), with a line saying which section it comes from. Under each heading, use the same three bold labels, each starting its own paragraph, in this order (researcher request, 2026-11-24): **Symptom:** what the learner sees (the message, or what the run does), with the real output in a block; **Likely cause:** why it happens, with the log line that shows it when there is one; **Fix:** what to do, with commands in a block. Most learners will not need it, so in the manual it is one line, not a block: at the end of the subsection it belongs to, after any **Check the result**, or at the end of the section when the section has no subsections, write **Troubleshooting:** followed by a link to each problem's heading. Current problems: §2.1 executable not found; no NetCDF line in `config/Mkinclude`; §9 run stops in 2000; run keeps repeating 2000. (Until 2026-11-24 these were collapsed `<details>` blocks under a bold **Troubleshooting** label in the manual.)
- **Figure descriptions go in the caption (researcher request, 2026-11-24).** The italic caption says what is plotted: variable and units, color scale, symbols and colors, period, place, and which experiment is which line. (2026-12-01: Clara asked again for more descriptive captions; each caption now also names every panel in order and gives every line's color, as in Figures 2 and 3.) Captions name the experiment(s) but not output file paths; Figure 1a's caption adds "Made from the river map; no model run is used." The files each script reads are in the **Reads** column of the table on `Tutorial02_Appendices/figure_scripts.md` (researcher decision, 2026-11-24). The sentence before the figure only says why it is shown, in a few words; the text after it explains the hydrology and does not describe the figure again. Interpretation notes that are not descriptions (for example why only Default shows bifurcation lines in Figure 4) stay in the text.
- **Units after every number (researcher request, 2026-12-01).** in text, tables,
  and printed output, every number carries its unit ("Control 38149 km2,
  Deep Channel 34383 km2", "6,300 m³/s to 7,700 m³/s"), not a unit in a
  label or header such as "Flooded area (km2): 38149".
- **Discussing each figure's findings (researcher requests, 2026-12-01: after first asking for per-panel explanations, Clara asked for the results to be "interpreted in more of a hydrology approach", as Yamazaki (2025) discusses each figure and its findings right after it).** For Figures 2–4, right after the figure: one to three short paragraphs saying what the figure shows, with the run's numbers, and the hydrological reason in plain words. Exercises the discussion answers are removed (§B4 Prek Kdam months; §B6 Vientiane spikes and the delta-branches open question; §B7 sign of row 3); §B6 gets a new **Think about it** on why No Bifurcation sends more water into Tonle Sap lake. Figures 1a–1d keep their explanations of how the map is stored. When text explains several panels or rows of a figure (for example in Figure 1), write one lead sentence, then one bullet per panel in figure order (left to right, top to bottom) with a bold label naming it ("**Row 1 (model grid).**"), then any line that applies to all panels. Explain what would confuse a learner who expects rivers drawn as lines: why every land cell is coloured (every cell has a river channel), where colours stop at the end of the scale, and what blank or gray cells are. Leave out what a Check the result question asks.
- **No map extents in captions (researcher request, 2026-11-25).** A map's longitude and latitude axes already show its extent, so captions do not repeat it (for example "104.5–106.8°E, 9.4–11.8°N"). Name the place in words where it helps, in the sentence before the figure ("zooms in on the delta"). The plotted extent stays in `tutorial_design.md`, where the script takes it from.
- **Introduce every table and figure (researcher request, 2026-11-17).** Put one short sentence before each table or figure saying what it shows and why the learner needs it. A heading, a figure caption, or a closed **Check your answer** block is not an introduction. Never place two figures or diagrams one after another: there must always be running text between them (researcher request, 2026-11-19), even when the second follows from the first.
- **Numbered subheadings (researcher requests, 2026-11-18).** Number the content subheadings inside each section with the section number: `### 2.1 Check the executable`, `### 2.2 Set up Python` in §2. Section headings carry the number alone (`## 1.`, `## 13.`; researcher request, 2026-11-19: no part letters). The recurring `### Learning Check` is not numbered. Exercise labels (**Check the result**, **Find …**) and **Troubleshooting** are not subheadings: write them as a bold line on its own, followed by the task or the collapsed blocks.
- **Bullet points start with a capital letter (researcher request, 2026-11-24).** In learner text, every bullet starts with a capital, including list items that continue a lead-in sentence ("By the end of Tutorial02 you will be able to:" → "- Create the three experiments yourself …"). Bullets that start with code (`` `mek_default` ``) keep the code as written.
- **Titles name the topic (researcher request, 2026-11-17).** Headings, subheadings, and bold labels say what the section contains, not when to read it: no titles that start with "If", "When", or a similar condition, and no reading-order titles such as "Before you start", "Getting started", or "Next steps" (researcher requests, 2026-11-17 and 2026-11-18). Name the problem or topic instead: "Run stops in 2000", not "If a run stops in 2000"; "Introduction and Terminal Set-up", not "Before you start". Questions as titles ("Why this line too?") are fine.
- **Human wording for tool terms (researcher request, 2026-11-17).** Use a command's name only when it is the command itself (`diff mek_default.sh mek_nobif.sh`). In sentences, say what it does in everyday words: "compare the two files", "the differences", "the changed lines", not "the `diff` output" or "hunks". At first use, say what the name stands for, for example "`diff` (short for difference)". *Python environment (researcher request, 2026-11-25):* in sentences, call `.venv` "the Python environment" and say it is "switched on", never "with `.venv` active". The name `.venv` appears only in commands, in the `(.venv)` prompt, in the setup script's own output, and once in §2.2, where the folder is introduced.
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
- **Open questions.** Where a figure or result touches an unresolved item from Tutorial Design Appendix A.2, add a short block labeled **Open question** stating what is unresolved and what learners should not conclude. Do not offer an answer.
- **Open questions as think-about-it questions (researcher decision, 2026-11-16).** Write every open question as a plain-language question learners consider first, followed by a collapsed `<details><summary>Think about it, then open</summary>` explanation, in the shared format under [Boxes and spacing](#manual-format-at-a-glance). Before the question, explain any term the question needs in plain words (for example, `DT` in §4). The explanation avoids technical terms; says why the obvious conclusion does not follow; says, where relevant, how the question affects later comparisons; and ends by saying the question is still open, all in one paragraph. Questions ask learners to reason about why (why a choice was made, why a result depends on it, why a figure cannot settle it), not yes/no questions with an obvious "not necessarily" answer; the explanation gives that reasoning and still does not settle the open item (researcher request, 2026-11-30, all tutorials). The questions asked are listed in [Open questions shown to learners](#open-questions-shown-to-learners).
- **Figures.** Part B shows the learner's own figures from `../figure/` (see [Part B shows the learner's own figures](#manual-wide-conventions)). Reference images from `../sample_figure/` are on the appendix page `Tutorial02_Appendices/reference_figures.md`, labeled as references from the maintainer's run; tell learners to compare their figures with them and expect only small rendering differences.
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
   - Instead of: "One namelist line you will change in Section 6:"
   - Write: "One line of the namelist that `mek_default.sh` writes, which you will change in Section 6:"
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
- **Tables and headings count as the definition:** the introduction table shows both names side by side, and a heading that already gives the short name ("Kinematic Wave (`mek_kine`)", "No Floodplain (`mek_nofld`)") defines it for that section. Do not repeat the name in brackets in the text below it (researcher request, 2026-11-17). Write the short names with capitals everywhere, including headings: Default, No Bifurcation, Kinematic Wave, No Floodplain.
- **"Kinematic Wave" and "Local Inertial"** also name the routing equations. For the `mek_kine` experiment, write "the Kinematic Wave experiment" (not "the Kinematic Wave model", because "the model" means CaMa-Flood), and for the equation, "the Kinematic Wave equation"; avoid "Kinematic Wave" alone except as a figure label in Part B (researcher request, 2026-11-17).

### Plain wording instead of technical terms

| Instead of | Say | Where it applies |
| --- | --- | --- |
| physical switch or setting (`LKINE`, `LPTHOUT`, `LFPLAIN`), on its own | "physical (what the model includes)"; later just "changes what the model includes" | §4 switch table, §7, §8 |
| numerical switch or setting (`LADPSTP`), on its own | "numerical (how the time step is chosen)"; "does not add or remove anything in the river" | §4 switch table, §7, §4 Learning Check |
| "only Default reads `bifprm.nc`" in §3 | "read only when bifurcation is switched on", with the switch introduced in §4 | §3, before learners have seen the switches |

"Stable", "accurate", and "assessed independently" may be used in learner text (researcher decision, 2026-11-17). Do not use "input" for what a switch changes: "input" already means the map, runoff, and input-matrix files (§3).

### Terms to explain at first use

**Bracketed plain gloss (researcher request, 2026-11-17).** When a technical concept first appears in learner text (in Part A, and again at its first use in Part B), follow it with a plain gloss in brackets of a few words, for example "the routing equation (how water moves downstream)". Keep the gloss to about two to five words; a longer explanation, where needed, comes later in the section that teaches the term. Where the text already explains the term in plain words in the same sentence, no bracket is needed.

| Term | Section | Bracket gloss at first use | Plain explanation |
| --- | --- | --- | --- |
| routing equation | Introduction | how water moves downstream | The rule the model uses to move water along the rivers |
| Kinematic Wave | Introduction | water always flows downhill | The simpler routing equation; its slope is kept positive, so it is not expected to represent reverse flow in the same way (Tutorial Design Section 4.2) |
| Local Inertial | Introduction (named), §B6 | also uses water-surface slope | The default routing equation; can simulate reverse flow |
| time step | Introduction | how often it calculates | How far the model moves the water forward at a time: 600 seconds (10 minutes) (`DT`, §4) |
| NetCDF-enabled executable | §2 | model program | Tutorial01's model program `src_main/MAIN_cmf`, built with NetCDF support turned on (`DCDF = -DUseCDF_CMF` in `config/Mkinclude`), so it can read and write NetCDF files as well as Binary |
| NetCDF | §2 | a common gridded-data file format | — |
| `.venv` | §2 | — (explained in the sentence) | The repository's own Python environment; it must be activated in each new terminal, like `cmf_root` |
| namelist | §3 | the model's list of settings | The settings the script writes for each yearly model call |
| input matrix | §3 | — (explained in the bullet) | The file that tells the model which runoff cells overlap each catchment, and by how much |
| bifurcation | Introduction | side channels | Extra channels where river water can split |
| reverse flow | §4 | water flowing upstream | Appears as negative discharge |
| adaptive timestep (`LADPSTP`) | §4 | — (explained in the table) | Taking smaller steps when the water moves fast |
| Restart | §4 (named), §5 | starting state for the next year | The model state one run writes at its end, which the next run starts from |
| spin-up | §5 | — (explained in the sentence) | The first year (2000), which starts from an artificial state |
| interval-ending timestamp | §5 | — (explained in the paragraph) | A daily mean is stamped at the end of the day it averages |
| downstream link | §B2 | — (explained in the sentence) | The connection from a cell to the cell its water flows into next, drawn as an arrow in Figure 1b; define it before the word "link" is used (researcher request, 2026-11-18) |
| nonlocal link | §B2 | — (explained in the sentence) | A downstream link that skips past the eight cells around a cell; Figure 1b's legend and `v01`'s output call it *flexible*, so say both names are the same |
| outlet, unit catchment | §B3 | — (explained in the sentence) | The area that drains through one grid cell, and the point it drains to |

## File ownership

Tell learners which files they read, which they create, and which the workflow generates.

| File or directory | Role | Git status |
| --- | --- | --- |
| `map/mekong_15min/` (including `netcdf/`, `1min/`, `diminfo_repo-mek_1deg.txt`, `inpmat_repo-mek_1deg.bin`) | Shared map and input matrix; read-only input | Tracked; do not edit |
| `inp/repo-mek_1deg/runoff2000.nc`–`runoff2003.nc` (the folder holds `runoff1979.nc`–`runoff2010.nc`) | Shared annual runoff; read-only input | Tracked; do not edit |
| `src_main/MAIN_cmf` | Tutorial01's executable, built with NetCDF support; every Tutorial02 run copies it into `out/<PROJ>/` | Ignored build product |
| `.venv/` | Repository Python environment created by `s02-python_setup.sh` | Ignored |
| `tutorial/tutorial02-mekong_netcdf_4exp/Tutorial_02_Manual_Part_A.md`, `Tutorial_02_Manual_Part_B.md` | Learner manual, Parts A and B | Tracked once committed |
| `tutorial/tutorial02-mekong_netcdf_4exp/Tutorial02_Appendices/` | Appendix pages for both parts (Default script settings, figure files and scripts, map files, troubleshooting) | Tracked once committed |
| `tutorial/glossary.md` | Glossary shared by all tutorials; Tutorial02 adds its terms here | Tracked once committed |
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

Line numbers below are for `mek_default.sh` after the maintainer's executable-path change (`c6263d37`, merged into Tutorial2-Edits 2026-11-24), which added one comment line above `EXEC_CMF`; every line from 33 onward moved down by one. Re-check them with `diff` whenever `mek_default.sh` changes.

| Location in the copy | Edit | Status | Reason to give learners |
| --- | --- | --- | --- |
| `PROJ` (user settings, line 12) | `mek_nobif`, `mek_kine`, or `mek_nofld` | **Required** | Selects the output directory `out/<PROJ>/`; the figure scripts find experiments by these exact names. |
| Experiment switches (user settings, lines 17–23) | Values from Tutorial Design Section 2 | **Required** | Defines the experiment. |
| `CVARSOUT` in the `&NOUTPUT` namelist block, below "User settings end here" (line 144) | `"outflw,pthflw"` → `"outflw"` | **Required** whenever `LPTHOUT=".FALSE."` | `pthflw` is bifurcation-path discharge, which exists only with bifurcation on. The output registry marks it as requiring `LPTHOUT=.TRUE.`, and the model stops during output initialization if it is requested without bifurcation. |
| Header comment (line 2) | Name the new experiment | Recommended | Keeps the file self-describing. |
| Success message near the end of the year loop (lines 171–172) | Remove the `o_pthflw` filename from the `printf`; keep `YEAR=$NEXT_YEAR` (line 173) | Recommended | Otherwise each year reports an `o_pthflw` file that is never written. Show the `YEAR=$NEXT_YEAR` line under the two `printf` lines and say to keep it: deleting it makes the run repeat 2000 forever, which happened in the researcher's walkthrough (2026-11-17). |
| Cleanup `rm -f` line (line 44) | Leave unchanged | Not needed | Do not mention it in the manual: learners do not edit it, and the detail is too technical (researcher request, 2026-11-17). Developer note: removing a nonexistent `o_pthflw*.nc` does nothing. |

Explain why `CVARSOUT` sits outside the user-settings block: the script writes a full model namelist, and only the most commonly changed settings are collected at the top. Learners therefore need to check that a switch change does not conflict with a setting further down.

At the end of the run section, add a **Troubleshooting:** line linking to two problems on `Tutorial02_Appendices/troubleshooting.md`, because most learners will not need them (researcher requests, 2026-11-17, 2026-11-18 and 2026-11-24; see [Troubleshooting on its own page](#manual-wide-conventions)). "Run stops in 2000" covers a forgotten `CVARSOUT` change: the script prints `[ERROR] <PROJ> failed in year 2000; see .../console_2000.log` and stops with exit status 9; the reason is written to `out/<PROJ>/log_CaMa.txt` as `CMF::OUTPUT_INIT: ERROR: pthflw requires LPTHOUT=.TRUE.`. Fix the copy and rerun that script; other experiments are unaffected. The second problem, "Run keeps repeating 2000": the script prints the 2000 step and success message again and again because `YEAR=$NEXT_YEAR` was deleted; stop it with Ctrl+C, put the line back under the success message, check that the comparison ends with `171,172c171,172`, and run again (researcher decision, 2026-11-17). Reproduced on 2026-11-17 with `mek_kine.sh` (Gap 2): `console_2000.log` contains only `STOP 9`, so say that the reason is in `log_CaMa.txt`.

This conflicts with Tutorial Design Section 1.1, which says learners change "only the approved model switches shown in Section 2". The manual follows the reference scripts and Section 4.1 (the three variants "do not request" `pthflw`); the maintainer may wish to update Section 1.1 to match.

## Manual sections

The manual is split into two files (researcher decision, 2026-11-16) so that each is about the length of Tutorial01 and learners have a natural break after the runs:

- **Part A, [`../Tutorial_02_Manual_Part_A.md`](../Tutorial_02_Manual_Part_A.md): run the four experiments.** Section 1, the introduction, which introduces both parts, then the run sections (2–9). Ends when all four experiments have finished.
- **Part B, [`../Tutorial_02_Manual_Part_B.md`](../Tutorial_02_Manual_Part_B.md): draw and read the figures.** Opens with a setup section, then one section per figure step, then the summary. Neither part has an appendix section; look-up material is in `../Tutorial02_Appendices/`.

Each part links to the other at its start and end.

### Section numbering and headings

Researcher request, 2026-11-19. The rule describes a pattern, not a fixed list, so sections can be added, split, merged, or moved without rewriting it:

- **Each part numbers its own sections (researcher request, 2026-11-24; replaces one sequence running through both files).** Part A numbers its sections 1–9, starting with "1. Introduction and Terminal Set-up", which introduces the whole tutorial (researcher request, 2026-11-24; there is no Section 0), and Part B starts again at 1. When a section is added, removed, split, or merged, renumber everything after it in that part and update every cross-reference and link (search both manual files, the appendix pages, and this file for `Section N`, `§N`, and `§BN`).
- **Parts group sections; they are not numbered.** Each file's title names its part as a task: `Part A: Run the four experiments`, `Part B: Draw and read the figures`.
- **Section titles name the task in plain words:** a verb and what it acts on ("Locate the NetCDF inputs", "Create the No Bifurcation experiment"), following [Titles name the topic](#manual-wide-conventions). Use experiment short names, not `PROJ` names or other code, in titles; the `PROJ` name comes at its first mention in the text. Do not name the figure in the title (researcher request, 2026-12-01; replaces the rule of ending the title with "(Figure 2)"): "Compare the spin-up year", not "Compare the spin-up year (Figure 2)". The section's text introduces the figure. The setup and summary sections may use a plain noun title ("Introduction and Terminal Set-up", "Figure Scripts and Setup", "Summary and open questions"; the first two capitalized as the researcher wrote them, 2026-11-24).
- **Subsections** take the section number: `### 1.1`, `### 1.2`. Learning Checks, exercise labels, and Troubleshooting are not numbered.
- **Cross-references** in learner text say "Section 7" for a section in the same file. A reference to the other part names the part and is a link: "[Part A Section 9](…)". Appendix pages always name the part.
- **Outline at the top of Part A.** After the two parts are named in the Part A opening, list every section under its part as a linked, numbered outline, taken from the headings. Keep it in step with the headings whenever they change; do not copy the outline into this file.

The current outline, for orientation only (the manual headings are authoritative): Part A has §1, the introduction (which introduces both parts), then §2–§9; Part B has §B1 figure scripts and setup, §B2–§B7 one per figure step (§B5 extracts one site's discharge as the hands-on step before §B6's Figure 3), and §B8 summary. In this file, `§N` means Part A Section N and `§BN` means Part B Section N.

**Conciseness (researcher request, 2026-11-16):** shorten wording without removing content. Merge sections that repeat one skill (the old B4, which was split again into §B5 and §B6 on 2026-11-19; §7 was also merged, then split again into §7 and §8 on 2026-11-17); show each new script's full comparison with `mek_default.sh` (researcher request, 2026-11-17; replaces describing changes already shown in §6 by reference); replace long listings with short excerpts where a table already names every file; and move the Figure 1 map-data tables to an appendix of Part B (on 2026-11-24 moved to an appendix page, back into §B2 and §B3 as dropdowns, and finally to the figure-scripts appendix page). Every concept, command, Learning Check, and open question stays.

### Part A: Run the four experiments — `Tutorial_02_Manual_Part_A.md`

### 1. Introduction and Terminal Set-up

Researcher decisions, 2026-11-24: formerly "0. The four experiments"; the title names both its contents (setting `cmf_root`, then the four experiments). It was briefly unnumbered to avoid a Section 0, then numbered 1, with every later Part A section moved up by one.

**Question:** What does Tutorial02 build on, and what will it compare?

Before the introduction section, after the opening paragraph of Part A, list in five plain bullets what learners will be able to do by the end, drawn from the 13 learning outcomes (researcher decision, 2026-11-17; README principle 5). Write them by the wording rules (bracketed gloss at first use, the mechanism stated directly, what changes for the water); current wording (researcher-approved, 2026-11-18, after review). Keep the list to what the learner can do, in the order they do it; do not repeat the opening paragraph; say "a few settings", not "switches", because `CVARSOUT` must change too; do not describe Kinematic Wave as only an equation change here (it also changes the time step); gloss only terms learners will not know (runoff); keep "what the figures cannot show" as its own bullet. The opening paragraph says the model state passes from one year to the next.

Format (researcher request, 2026-12-02, from her Tutorial03 wording): one short sentence per bullet, starting with a verb, one thing per bullet, ending with a full stop, no semicolons; bullets in the order learners do them (the river-network maps, Part B §2, come before the discharge comparisons). Current wording:

  - Create the three experiments (No Bifurcation, Kinematic Wave, No Floodplain) from the Default script by changing a few settings.
  - Find where each run reads its river map and runoff, and where it writes its results.
  - Run all four experiments for 2000–2003.
  - Read the river-network maps to see how the model links grid cells into rivers.
  - Compare the experiments: daily discharge at six sites, and the largest daily discharge in 2001 across the basin.
  - Explain what the results show about the model, and what they can't tell you about the real rivers.

Link to Tutorial01 and state that Tutorial02 uses the same checkout. Restate setting `cmf_root` at the repository root. Before the table, summarize each experiment in one plain bullet: what it is, and what comparing it with its neighbor shows (researcher request, 2026-11-17). Then give one short table of the four experiments: name, `PROJ`, and what changes from Default. State that the learner creates three of the four scripts, that the tutorial has two parts (running, then interpreting), that results are simulated model sensitivity rather than validation, and roughly how long the runs take.

**Expected output:** none.

**Learning Check:** none (introduction).

### 2. Check the NetCDF-enabled executable and set up Python

**Question:** What does Tutorial02 need that Tutorial01 did not?

**Concept:** Tutorial02 runs the same executable as Tutorial01, `src_main/MAIN_cmf`; the run scripts copy it into each experiment directory. Tutorial02 reads NetCDF maps and runoff and writes NetCDF output and Restarts, so that executable must have been built with NetCDF support: `config/Mkinclude` must contain `DCDF = -DUseCDF_CMF`, which the `Mkinclude` written by `s01-setup_fortran.sh` includes. There is no separate NetCDF build and no second executable (maintainer change `c6263d37`, 2026-11-19, merged 2026-11-24; it replaces the researcher's 2026-11-16 choice of `gosh_test/compile_netcdf.sh`, which no longer exists). The figures need the Python packages and the bundled `cmf_colormap` package, which `s02-python_setup.sh` installs into `.venv/`.

**Run or inspect:**

- Subsection 2.1 checks the executable; it does not build anything. From the repository root, show the NetCDF line with `grep "^DCDF" config/Mkinclude` (the `^` keeps only the active setting, not the comment lines that mention it; expected `DCDF = -DUseCDF_CMF`, and no output means NetCDF is off) and explain in plain words that this line turns on NetCDF reading and writing when the model is compiled, and that the file name alone does not show whether it was on (`src_main/README.md`). Then list the executable with `ls -F src_main/MAIN_cmf` under a bold **Check the result** label, with the expected line inside the collapsed block; say that `ls -F` marks an executable with `*`. Link to [Tutorial01 Section 3](../../tutorial01-get_started/manual_tutorial01-get_started.md#3-build-the-model) for the build itself instead of re-teaching it.
- At the end of subsection 2.1, add a **Troubleshooting:** line linking to two problems on `Tutorial02_Appendices/troubleshooting.md` (researcher request, 2026-11-24): "Executable not found", where a run script stops with `[ERROR] Tutorial01 model executable not found: .../src_main/MAIN_cmf` (text from `mek_default.sh` line 38), fixed by building as in Tutorial01 Section 3; and "No NetCDF line in `config/Mkinclude`", fixed by activating the `Mkinclude` from `s01-setup_fortran.sh` as in Tutorial01 Section 2 and rebuilding. Capture the real rebuild commands and output in the evidence run before writing the second problem (Gap 1).
- From the repository root, run `bash s02-python_setup.sh`. Tell learners who answered `n` in Tutorial01 to answer `y` this time, and show the real prompt and response. Then `source .venv/bin/activate`.
- Explain that `.venv` must be activated again in each new terminal, like `cmf_root`.
- Mention the existing-environment alternative in one sentence with a link to the Tutorial02 README.

**Expected output:** yes — the `DCDF` line, executable listing, setup prompt and response, and evidence that `.venv` is active (a prompt excerpt starting with `(.venv)`, captured in the evidence run; researcher decision, 2026-11-17).

**Learning Check:**
- [ ] I can get a new terminal ready for Tutorial02 (set `cmf_root`, activate `.venv`).
- [ ] I can say which executable Tutorial02 runs, and which line in `config/Mkinclude` lets it read the NetCDF inputs.

### 3. Locate the NetCDF inputs

**Question:** Which map, runoff, and input-matrix files does this experiment read?

**Concept:** The map is the same `map/mekong_15min/` as Tutorial01, now read as individual NetCDF files (`LMAPCDF=.FALSE.`). Runoff is one NetCDF file per calendar year. The runoff-to-map descriptor and input matrix are still the text/Binary pair from Tutorial01.

**Runoff-to-map files (researcher requests, 2026-11-16):** open with one sentence saying the runoff grid (1°, 20 × 30) and the river map (0.25°, 80 × 120) do not line up, then summarize each file in a bullet point instead of a question-led paragraph: `diminfo_repo-mek_1deg.txt` describes the pairing (both grid sizes, shared edges, `input num = 4`, matrix filename); `inpmat_repo-mek_1deg.bin` stores, for each catchment, up to four overlapping runoff cells and their overlap areas, and the model uses it every day to turn runoff into water entering the rivers (`LINTERP=.TRUE.`, `CINPMAT`; `FORCING_UTIL_ROFF_INTERP`), so without it no runoff reaches the rivers; and a third bullet saying the pair belongs to one map/runoff-grid combination, recorded in its name, and that Tutorial02 reuses Tutorial01's pair because only the runoff file format changed. Then show the descriptor with `cat`. Link to Tutorial01's mapping section rather than re-teaching its details.

**Run or inspect:** One exercise, **Find the input folders** (researcher requests, 2026-11-16 and 2026-11-18): give the three folders as paths taken from the script (`MAPDIR`/`MAP_NETCDF_DIR`, `RUNOFF_DIR`, and the `DIMINFO`/`INPMAT` location), ask learners to go to each and list it, and show only a few example files that should appear in each. Hide the exact commands in one collapsed answer. Then one paragraph, no subsection (researcher request, 2026-11-24: the table is look-up material): the run reads nine map files from `map/mekong_15min/netcdf/`, listed with their namelist settings and roles (Tutorial Design Section 3.1) on the appendix page `Tutorial02_Appendices/map_files.md`; and `bifprm.nc` lists the bifurcation paths and is read only when bifurcation is switched on (do not say which experiment uses it here; the switch and the experiments come in §4). This sentence stays in the manual because a §3 Learning Check needs it. The subsections are then 2.1 Runoff and 2.2 Runoff-to-map files, and `cat` the descriptor. With `.venv` active, run one short Python loop over `runoff2000.nc`–`runoff2003.nc` that prints each file's variable dimensions, shape, units, and first and last time, so learners see one file per calendar year (researcher decision, 2026-11-16; replaces a single-file summary).

**Expected output:** yes — real listings and the summary excerpt.

**Interpret:** 2000 has 366 daily records because it is a leap year; the model calendar includes February 29 (`LLEAPYR=.TRUE.`).

**Learning Check:**
- [ ] I can say which runoff files in `inp/repo-mek_1deg/` the four-year run uses, and which ones in that folder it does not use.
- [ ] I can name the map file that lists the bifurcation paths, and say when the model reads it.
- [ ] Using the grid sizes in `diminfo_repo-mek_1deg.txt`, I can explain why runoff needs `inpmat_repo-mek_1deg.bin` to reach the river map.

### 4. Read the Default experiment

**Question:** Where are the settings that define an experiment, and what does each switch control?

**Concept:** `mek_default.sh` keeps its experiment switches in the user-settings block. Below "User settings end here", it sets input paths and runs one model call per year, writing a full namelist each time.

**Run or inspect:** Brief (researcher request, 2026-11-24). Tell learners to open `mek_default.sh`; the settings they change are in the user-settings block at the top (no appendix page: removed 2026-11-30). Concise (researcher request, 2026-11-30, mirrored from Tutorial03 §4): one opening sentence into the switch list, one line each for `RUNDIR` and `CVARSOUT`; the `CVARSOUT` code comment already names its two outputs. In the section keep: the four switches as one bullet each, concept first with switch and Default value in brackets, saying that `LADPSTP` is the numerical one (Learning Check 2) and that Local Inertial can simulate reverse flow (linked from §B6); the `RUNDIR` line and that only `PROJ` changes it (Learning Check 3; §5 refers back to it); and the `CVARSOUT` line, because §6 changes it. Keep the `DT=600` open question as a question with a collapsed explanation (see Manual-wide conventions).

**Expected output:** yes — short actual excerpts.

**Learning Check:**
- [ ] I can find `LKINE`, `LFPLAIN`, `LPTHOUT`, `LADPSTP`, and `CVARSOUT` in `mek_default.sh` and give the value of each.
- [ ] I can say which of those four switches is a numerical setting (how the time step is chosen) rather than a physical one.
- [ ] I can explain how `PROJ` decides where an experiment's results go, using the `RUNDIR` line.

### 5. Run Default for 2000–2003

**Question:** How does a four-year run carry model state from one year to the next?

**Concept:** The script makes one model call per calendar year. 2000 is a cold start without a Restart (`LRESTART=.FALSE.`; describe it as a cold start, not an all-zero state). 2001–2003 each read the previous year's final NetCDF Restart. Each year's results are kept separately: the namelist sets `COUTTAG="$YEAR"`, so the model writes `o_outflw2000.nc`, `o_outflw2001.nc`, and so on, and the script saves a year-specific namelist and log (`log_CaMa_2000.txt`, …) instead of overwriting them.

**Run or inspect:** From the Tutorial02 folder, run `bash mek_default.sh`. Show the per-year and final success messages.

Then give a **Find the output folder** exercise: learners work out Default's output folder themselves from `RUNDIR="${SCRIPT_DIR}/out/${PROJ}"`, where `SCRIPT_DIR` is the folder containing the script and `PROJ="mek_default"`; go there with `cd`; confirm with `pwd`; and list it. The clue names `RUNDIR`, `SCRIPT_DIR`, and `PROJ` but not the path. The hidden answer is `cd "${cmf_root}"`, `cd tutorial/tutorial02-mekong_netcdf_4exp/out/mek_default`, `pwd`, `ls -lhF`. After the exercise, point out the four annual output files, the dated Restarts, and the year-specific logs, and show the `COUTTAG` line of the namelist. After the exercise, add one sentence saying the folder also holds `MAIN_cmf`, the script's own copy of Tutorial01's `src_main/MAIN_cmf`, so each experiment records the program it ran with (replaces the 2026-11-17 sentence about a root `out/bin/` folder, which no longer exists after `c6263d37`). Show where the 2001 log in that folder reports reading `restart2001010100.nc`. Show the real `COUTTAG = "$YEAR"` line from the namelist in `mek_default.sh` where the intro explains year-specific files (researcher decision, 2026-11-17). With `.venv` active, print the first and last timestamps of `o_outflw2000.nc` and explain interval-ending timestamps.

**Expected output:** yes — run excerpt, the `pwd` result and output listing (shown after the hidden answer), Restart-read log line, and timestamp excerpt.

**Learning Check:**
- [ ] I can explain why the 2003 run does not start from scratch, and name the file that carries its starting state.
- [ ] Starting from the repository root, I can go to `tutorial/tutorial02-mekong_netcdf_4exp/out/mek_default/` and point to the 2001 discharge file and the 2001 log.
- [ ] I can say which day the first record of `o_outflw2000.nc` represents, and why it is stamped 2000-01-02.

### 6. Create the No Bifurcation experiment

**Question:** What defines a new experiment? (Reworded 2026-11-30: the old question, about not changing the original, was a file-handling point; same change as Tutorial03 §3.)

**Concept:** A new experiment is an independent copy of a working script with a new `PROJ` and the changed settings; the original stays unchanged so the other experiments can be compared with it. Turning bifurcation off also removes the bifurcation-path output, so `CVARSOUT` must change too.

**Run or inspect:** In the Tutorial02 directory, copy `mek_default.sh` to `mek_nobif.sh` and edit it in a plain-text editor using [Edits required beyond the experiment switches](#edits-required-beyond-the-experiment-switches). Run `diff mek_default.sh mek_nobif.sh`.

**Steps (researcher request, 2026-11-30, all tutorials).** §6–§8 each run in three labelled steps, one action per step: **Step 1 — copy the Default script** (`cp`), **Step 2 — edit the copy** (Required/Recommended lists, ending "Save the file."), **Step 3 — compare the copy with Default** (`diff`, then how to read it), followed by the **Check the result** question.

**Save reminder (researcher request, 2026-11-24).** Directly before the `diff` command, tell learners to save the file ("Save the file, then compare it with `mek_default.sh`:"), with no reason sentence (researcher request, 2026-11-30, all tutorials). No editor commands or save keys: learners open and edit scripts in their own text editor (researcher request, 2026-11-30). Use the same line in §7 and §8. In the §9 Troubleshooting fixes, say to save the corrected script before running it again. The researcher's own walkthrough on 2026-11-24 had an unsaved `CVARSOUT` edit, which `diff` did not show.

**Expected output:** yes — the actual differences from a correctly edited copy. Say that `diff` is short for difference and explain how to read `<`, `>`, and `12c12` before the result, then give a **Check the result** question (which lines changed, and which changes are required) with the full differences and the required/recommended answer in a collapsed **Check your answer** block (see [Checking your own work](#manual-wide-conventions)).

**Learning Check:**
- [ ] I can tell from my comparison whether I made an accidental edit.
- [ ] I can say what happens if `pthflw` stays in `CVARSOUT` with `LPTHOUT=".FALSE."`, and which file explains why.
- [ ] I can explain why I make `mek_nobif.sh` as a copy instead of editing `mek_default.sh`.

### 7. Create the Kinematic Wave experiment

**Question:** How do you change the routing equation, and what else must change with it?

**Concept:** Kinematic Wave changes `LKINE` and, as an approved numerical choice, `LADPSTP`. The model stops if Kinematic Wave is combined with bifurcation, so `LPTHOUT` must also be `.FALSE.`, which again requires the `CVARSOUT` edit. Like every new experiment, it is copied from `mek_default.sh` (researcher decision, 2026-11-17: each new script is copied from Default and has its own section).

**Run or inspect:** Copy `mek_default.sh` to `mek_kine.sh`, make the edits, and run `diff mek_default.sh mek_kine.sh`. Use the same numbered **Required** / **Recommended** list as §6: Required step 1 gives the user-setting lines, Required step 2 shows the `CVARSOUT` line itself (line 144), and the two Recommended steps match §6's: step 3 shows the new header line, and step 4 shows the two new `printf` lines with `YEAR=$NEXT_YEAR` under them and one sentence to change only the `printf` lines and keep `YEAR=$NEXT_YEAR`. Do not repeat §6's reason for either change (researcher decisions, 2026-11-17; changed 2026-11-24: a single Recommended item that only pointed back to §6 left learners without the new lines, the same way a `CVARSOUT` change mentioned only in a sentence was missed in the walkthrough).

**Expected output:** yes — the actual differences as a **Check the result** question, with the result and answer in a collapsed **Check your answer** block. Show the result in full, including the `CVARSOUT` and success-message changes (researcher request, 2026-11-17). Leave out the `rm -f` line change that `design/reference_mek_kine.sh` contains, because learners do not edit that line. After the box, say in one sentence that the Kinematic Wave experiment differs from No Bifurcation in both `LKINE` and `LADPSTP`, so that comparison does not isolate the routing equation.

**Learning Check:**
- [ ] I can explain why `LPTHOUT` must be `.FALSE.` when `LKINE` is `.TRUE.`.
- [ ] I can explain why `mek_kine.sh` takes fixed 10-minute steps, using the `LADPSTP` line.

(Split 2026-12-01 under rule 18; the old check also asked learners to list the four changed settings, which is recall.)

### 8. Create the No Floodplain experiment

**Question:** How do you turn off floodplain storage, and what does that change for high water?

**Concept:** No Floodplain has the same settings as Kinematic Wave, with floodplain storage turned off (`LFPLAIN=.FALSE.`), so comparing the two isolates floodplain storage. It is copied from `mek_default.sh`, like the other new scripts. Say what this changes for high water: in `mek_kine`, water that rises above the channel spreads onto floodplain storage; in `mek_nofld`, all water stays in the river channel (source: `cmf_ctrl_nmlist_mod.F90`, "false: only river channel"). `LFLDOUT` stays `.TRUE.`; it controls water flowing across the floodplain (source: "floodplain flow (high-water channel flow)"), which is separate from floodplain storage (`LFPLAIN`) (researcher decision, 2026-11-17).

**Run or inspect:** Copy `mek_default.sh` to `mek_nofld.sh`, make the edits, and run `diff mek_default.sh mek_nofld.sh`. Use the same numbered **Required** / **Recommended** list as §6 and §7, with the `CVARSOUT` line shown in its own Required step and the header and success-message lines shown in their own Recommended steps, as in §7.

**Expected output:** yes — as in §7, the full differences in a **Check your answer** block, without the `rm -f` line change in `design/reference_mek_nofld.sh`.

**Learning Check:**
- [ ] I can explain what happens to high water in `mek_kine.sh` that does not happen in `mek_nofld.sh`.
- [ ] I can say what `LFLDOUT` controls and why it stays `.TRUE.` in `mek_nofld`.

### 9. Run the three new experiments

**Question:** How do separate experiments keep their results apart?

**Concept:** Each experiment writes only to its own `out/<PROJ>/` directory, so running one does not overwrite another. Say this after the run output, not before the commands (researcher request, 2026-11-30, mirrored from Tutorial03 §6).

**Run or inspect:** From the Tutorial02 folder, run `bash mek_nobif.sh`, `bash mek_kine.sh`, and `bash mek_nofld.sh`. List `tutorial/tutorial02-mekong_netcdf_4exp/out/` to show four experiment directories, then list one variant directory. Show the expected result in the **Check your answer** block as a file tree of `out/` with a few example files inside `mek_nobif/`, followed by one sentence on why there are no `o_pthflw` files (researcher request, 2026-11-17). Include the **Troubleshooting** section (**Run stops in 2000**).

**Expected output:** yes — success messages and listings.

**Learning Check:**
- [ ] I can list the four experiment folders under `out/` and say which `PROJ` created each.
- [ ] I can explain how the files in `out/mek_nobif/` show that my `CVARSOUT` change worked.

End Part A, after §9, with a link to Part B.

### Part B: Draw and read the figures — `Tutorial_02_Manual_Part_B.md`

**Part B opening (researcher request, 2026-11-19):** mirror Part A. After the title, one sentence links to Part A and says learners make each figure themselves, then "In Part B you will:" lists the contents in five plain bullets, in section order (§B2–§B3, §B4, §B5–§B6, §B7, §B8) without section numbers, written by the wording rules (hydrology first, bracketed gloss at first use in Part B). The bullets replace the earlier list of contents in the opening sentence. Current wording:

  - Read the river-network maps to see how the model links grid cells into rivers: where each cell's water flows next, where it splits into side channels (bifurcations), and which land drains into each cell;
  - Compare the spin-up year (2000, when the model's rivers are still filling up) with the three years that follow;
  - Take the daily discharge at one site out of the model output, then compare the four experiments' hydrographs (discharge through time) at six sites;
  - Compare each experiment's largest daily discharge in 2001 across the basin, with the differences between neighboring experiments;
  - Sum up what each comparison shows about the model, and which questions stay open.

Then the "simulated" statement and the draft-status notes, as now.

### B1. Figure Scripts and Setup

Merged on 2026-11-19 (researcher decision) from the old A9 ("The figure scripts", end of Part A) and B0 ("Your setup for Part B"); each figure is still made in the section that reads it.

**Question:** What do you need before you make the figures?

**Concept:** Four scripts turn map data and all four experiments' outputs into figures. Figures go to `figure/` and the plotted numbers to `out/analysis/`; the approved references in `sample_figure/` are not touched.

**Run or inspect:** Make all the figures (researcher decision, 2026-11-25; replaces "setup only", 2026-11-18 and 2026-11-24). Link to Part A: learners need all four experiments run (Part A Section 9), `cmf_root` set, `.venv` active, and the Tutorial02 folder as the working directory; restate the commands (`pwd`, `cmf_root="$(pwd)"`, activate, `cd`), naming `cmf_root` in the sentence before them, and add §1's line that `cmf_root` exists only in this terminal (2026-12-01: remind learners to set `cmf_root` at the start of each tutorial file). Then run `bash v00-visualize_all.sh` once and show its expected output: the four `[STEP n/4]` headings, the key lines under each, and the `[SUCCESS]` line. Say that the printed lines are used later, so learners should keep the terminal open (each section names the `[STEP n/4]` heading to look under). One sentence: the figures are saved in `figure/` and appear in the sections below from there, so they stay blank until `v00` has run. Then link to `Tutorial02_Appendices/figure_scripts.md` and to `Tutorial02_Appendices/reference_figures.md` (compare your figures with the references).

The appendix page `Tutorial02_Appendices/figure_scripts.md` holds what this section used to explain: that four scripts make the figures, run together by `v00` in §B1, and each can be rerun on its own with `python v0N-….py` (for example after fixing a problem); that each saves its figure to `figure/` and `v02`–`v04` save the plotted numbers to `out/analysis/`; the shared number in file names, with `v03` as the one example (`v03-discharge_comparison.py` makes Figure 3, the six-site hydrographs, as `figure/f03-discharge_comparison.png`, and saves `out/analysis/v03_station_discharge.nc`); the table of the four figure steps (figure file, script, what it shows, the Part B section that reads it, linked); that Figures 2–4 need all four experiments (do not teach `v00`'s size and resolution settings; see Figures: read, not made to order).

**Expected output:** yes — `v00`'s printed lines: the four `[STEP n/4]` headings, the key lines under each, and `[SUCCESS]`.

**Learning Check:** none (setup only; researcher request, 2026-11-24, removing the three checks on figure names, file-name numbers, and `v00`, whose answers are now on the appendix page).

### B2. Read the drainage area and river network

**Question:** How does a regular grid store where rivers are and where water goes next?

**Concept:** `uparea` is the area of all the land upstream of each cell; it adds up as rivers join, so major channels appear as lines of large values (researcher wording, 2026-11-18). `nextxy` stores, for each cell, the one-based indices of its downstream cell; it is not a geographic offset, so a link can join cells that are not neighbors (a nonlocal link). Because the network is a set of cell-to-cell links rather than drawn river lines, a river traced through the raster can look broken where flow jumps to a non-adjacent cell or where the real channel runs between cell centers. Explain the special values `-9`, `-10` (terminal/boundary), and `-9999` (missing).

**Run or inspect:** No run here; `v00` made Figures 1a–1d in §B1, and its `[STEP 1/4]` lines (grid, links, bifurcations, the `Wrote` and `Panel (b)`/`Panel (d)` lines) are shown there. `v01` no longer prints a map-edge `WARNING` (removed with the headwater guides, 2026-11-24). Show Figures 1a and 1b, and link once to "Map files behind Figure 1" on `Tutorial02_Appendices/map_files.md`. **Check the result** (researcher decision, 2026-11-19; replaces "are Vientiane's station cross and grid-cell centre in the same place", which was misleading because the two are about 6 km apart and look identical at basin scale, and because the text had not yet explained the symbols): on Figure 1a above (their own), which has more land draining to it, Ubon Ratchathani on the Mun River or Stung Treng on the Mekong downstream, and how does the map show it (Stung Treng: a darker cell, because it lies on the mainstream below where the Mun and other tributaries join, so all the land above Ubon Ratchathani also drains past it; `station_map_locations.csv` gives about 638,000 km² vs 107,000 km², about six times more). Do not ask learners to trace the whole mainstream here; that is Learning Check 1. The gauge-versus-cell distinction is taught in §B5. **Check the numbers:** from the lines printed under `[STEP 1/4]`, how many downstream links and how many nonlocal (3,150; 128, about 4%).

**Expected output:** no terminal output; figures and table.

**Learning Check** (from Tutorial Design Section 4.3):
- [ ] I can explain why the main rivers stand out in Figure 1a, and trace the Mekong mainstream on it.
- [ ] On Figure 1b, I can point to one nonlocal link and say why `nextxy` allows it.
- [ ] Apart from nonlocal links, I can give one reason the river network in Figure 1b can look broken.

### B3. Read the outlets, bifurcations and catchments

**Question:** Where on the map is a unit catchment's outlet, and how do high-resolution pixels build a coarse catchment?

**Concept:** A grid-cell center and a unit catchment's outlet (`lonlat.nc`) are different locations; network arrows join outlets, not centers. Besides the main channel from `nextxy`, `bifprm.nc` lists extra bifurcation paths. A path whose first-layer width `width_1` is greater than zero is a channel bifurcation; zero or less is an overland bifurcation. The 1-minute `catmxy` map assigns each high-resolution pixel to one coarse cell, so a unit catchment is an irregular group of pixels rather than a square. Station coordinates, grid centers, outlets, and bifurcation endpoints are not interchangeable.

**Run or inspect:** No run; `v00` made Figures 1c and 1d in §B1. **Check the result** (researcher decision, 2026-11-25: My Thuan in Figure 1d, because its label sits clear of its outlet, unlike Can Tho's in both 1c and 1d): on Figure 1d above, how many channel bifurcations meet at My Thuan's outlet and which way their arrows point (two, paths 327 and 331, both pointing into My Thuan's outlet, from the outlets of cells (66, 99) and (65, 100); none starts there; so a path's two ends are both outlets, and the arrow shows its stored direction, from the outlet where it starts to the one where it ends; overland path 326 also ends there but Figure 1d draws only channel bifurcations). **Check the numbers:** from the lines printed under `[STEP 1/4]`, the channel and overland bifurcation counts (77; 305) and the number of catchments in Figure 1d (102). Show Figures 1c and 1d (their map files are on the appendix page linked from §B2). Say that the pale background colors in 1c mark river basins, which large river each cell drains to (`bsncol.nc`), and that the legend shows all five (figure edits 6 and 7, 2026-11-24: headwater guides removed, basin colors shown in full). Add the outlet/catchment-mismatch **Open question** box.

**Expected output:** no terminal output; figures and table.

**Learning Check** (from Tutorial Design Section 4.3):
- [ ] On Figure 1c, I can point to a grid-cell center, its outlet, a main-channel arrow, a channel bifurcation, and an overland bifurcation.
- [ ] I can state the `width_1` rule that separates channel from overland bifurcations.
- [ ] On Figure 1d, I can explain why one coarse catchment has an irregular shape, using `catmxy`, and say where its outlet comes from.

### B4. Compare the spin-up year

**Discussion after Figure 2 (2026-12-01; replaces the six site bullets and the Prek Kdam check).** Same seasonal pattern every year. The spin-up year differs most at the start: on 1 January 2000 every site is at 0, while in 2001–2003 the rivers still carry the end of the previous flood (Can Tho about 6,300–7,700 m³/s, Prek Kdam 2,700–4,000 m³/s as the lake drains); by May the 2000 flows are close to the later years'. Prek Kdam below zero June–September every year: water flows up into the lake when the Mekong's water level rises, and the lake drains back from October. In the wet season 2000 differs mainly at Ubon, where the flood starts about two months earlier (above 1,000 m³/s from mid-June, against mid-August to mid-September; give dates, not day counts, 2026-12-01) and is larger (7,103 m³/s); a start from empty rivers can only make the first flows smaller, so this comes from 2000's runoff. Kept: Stung Treng Check the numbers, spin-up open question.

**Question:** How does the cold-start year differ from the following years?

**Concept:** The 2000 curve is the cold-start year. Differences from 2001–2003 mix initial-condition effects with different annual runoff.

**Run or inspect:** No run; `v00` made Figure 2 in §B1. Show Figure 2. Its caption names Default, the omitted 29 February, and that negative discharge means water flowing against the direction stored in the model (researcher request, 2026-11-25: the figure title stays short and the description goes in the caption; pending figure edit 13 shortens the title). Explain the common seasonal axis and the omitted February 29. **Explain the six panels** (2026-12-01, multi-panel rule): one lead sentence (one panel per site, from upstream to the delta, one line per year, the thick line is 2000), one short bullet per site naming its river and where to look, and a closing line that each panel has its own vertical scale. Do not give the Prek Kdam months or the Stung Treng peaks. **Check the result:** on Figure 2 above, in which months Prek Kdam's discharge is below zero (about June to September or early October). **Check the numbers** (researcher request, 2026-11-25: one site and one question, replacing the six-site peak table): at Stung Treng the 2000 and 2002 peaks look the same height on Figure 2, so a short `.venv` command reads Stung Treng's largest daily discharge for each year from `out/analysis/v02_spinup_station_discharge.nc`, with one sentence that a NetCDF file is binary and is read with Python, not a text editor; question: which of the two is higher (2002: 65,402 vs 65,101 m³/s, under 1% apart, so at Stung Treng the spin-up year does not stand out). This also removes the earlier overlap with Learning Check 1. Add the spin-up **Open question** box.

**Expected output:** no terminal output; figure.

**Learning Check:**
- [ ] At one site in Figure 2, I can describe one way the 2000 curve differs from 2001–2003.
- [ ] I can explain why Figure 2 cannot show whether spin-up is complete.

### B5. Extract discharge at one site

Split from the old B4 on 2026-11-19 (researcher decision; both §B5 and §B6 are required, so outcome 6 stays covered).

**Question:** How do you get one site's hydrograph out of the model output?

**Concept:** Each `o_outflwYYYY.nc` stores `outflw(time, lat, lon)` for the whole grid. A site's hydrograph is the discharge in its model cell over time. `station_map_locations.csv` gives each site's model cell twice: one-based map indices (`map_x_1based`, `map_y_1based`, as used by CaMa-Flood) and zero-based Python indices (`python_array_column_0based`, `python_array_row_0based`). `v03-discharge_comparison.py` does exactly this extraction (`outflw[day, iy-1, ix-1]`) for Figure 3 in §B6. A site's cell is a 0.25-degree model cell, not the gauge point; the CSV lists the station coordinate and the cell center separately. Negative `outflw` can mean reverse flow in Local Inertial runs; the Kinematic Wave equation does not represent reversal the same way.

**Run or inspect:** No exercise for the CSV (researcher request, 2026-11-25: do not tell learners how to open it; replaces the **Find the site's cell** exercise). Say that `station_map_locations.csv`, in the Tutorial02 folder, lists the cell for each site, then explain only the two ways the CSV gives each cell's position (count from 1 as CaMa-Flood does, count from 0 as Python does; Prek Kdam's cell (60, 93) is column 59, row 92 in Python); no table of CSV columns (researcher requests, 2026-11-25). The gauge-versus-cell point moved to §B6, where the sites are introduced. Then one subheading, `### 5.1 Prek Kdam's 2001 hydrograph`: with `.venv` active, extract its 2001 daily `outflw` from `out/mek_default/o_outflw2001.nc` and from one other experiment with a short Python command (Gap 4), and print the first few values and the number of negative days. Optionally open `out/analysis/v03_station_discharge.nc` to show that the figure script saved the same kind of series. After the extraction, **Check the numbers** gives a ready command comparing the largest 2001 daily discharge in Default and No Bifurcation, in which learners change only the `row, col` line to Stung Treng's values from the CSV (researcher requests, 2026-11-25: the task must not need any other code change, and it names Stung Treng so the question always matches the answer; row 85, col 63; 2001 largest daily discharge 61,770 m³/s in Default and 61,374 m³/s in No Bifurcation; not Can Tho or My Thuan, which the §B6 Learning Check asks about); its answer points ahead to that site's panel in Figure 3 (§B6). Add the **Open question** box on site representativeness.

**Expected output:** yes — CSV excerpt and the actual extraction output.

**Learning Check:**
- [ ] I can explain why the CSV gives each site two sets of cell numbers, and use the right ones to print Prek Kdam's 2001 discharge.
- [ ] I can say which of my two extracted experiments shows negative discharge, using my own printed counts.

### B6. Compare discharge at six sites

**Discussion after Figure 3 (2026-12-01; replaces the reverse-flow paragraph, the Vientiane spikes check, and the delta-branches open question).** Upstream the first three experiments match; No Floodplain has sharp, higher peaks (Vientiane 32,157 against 22,027 m³/s; Stung Treng 88,084 against 61,769) and falls sooner, because high water cannot be stored beside the river. Prek Kdam: Local Inertial lets the Mekong flood flow up into the lake (to −11,848 m³/s in Default) and drain back from October; Kinematic Wave and No Floodplain route water one way only, so that water goes on to the delta and Kinematic Wave's Can Tho peak is larger (57,890 m³/s). My Thuan's own catchment is about 1,900 km², so it gets its water through bifurcation paths and only Default carries much there (2,568 m³/s); without bifurcation that water stays on the main path, so No Bifurcation's Can Tho peak is about twice Default's (40,474 against 19,470). New **Think about it — more water into the lake:** No Bifurcation's Prek Kdam goes further below zero (−15,154) than Default's; why? → With the side channels closed, the delta cannot spread the flood over its branches, so the water level near Phnom Penh rises higher and more water is pushed up the Tonle Sap river into the lake.

Split from the old B4 on 2026-11-19 (researcher decision).

**Question:** How do the four experiments differ at a tributary, the Tonle Sap, and the two delta branches?

**Concept:** Figure 3 shows the same kind of series as §B5 for the four experiments from 2001-05-01 to 2002-03-31 at Vientiane, Ubon Ratchathani (Mun), Stung Treng, Prek Kdam (Tonle Sap), My Thuan (Tien), and Can Tho (Hau/Bassac). Ubon Ratchathani is on the Mun River, a tributary, in a cell separate from the Mekong mainstream. Negative discharge can mean reverse flow in Local Inertial runs; the Kinematic Wave equation does not represent reversal the same way.

**Run or inspect:** No run; `v00` made Figure 3 in §B1. Show Figure 3 and a compact version of the Tutorial Design Section 4.2 site table (name, river, what to look at). After the table, say that each site is one 0.25° model cell, not the gauge point, with Prek Kdam's gauge (104.804°E, 11.821°N) and cell center (104.875°E, 11.875°N) as the example, and that a site's discharge is the flow of that cell (researcher request, 2026-11-25; moved from §B5). **Check the result:** on Figure 3 above, which experiment has the sharpest spikes at Vientiane (No Floodplain). Add the **Open question** box for the Prek Kdam and delta results.

**Expected output:** no terminal output (the `v03` lines are in §B1); figure and table.

**Learning Check:**
- [ ] On Figure 3, I can describe how Ubon Ratchathani (Mun) compares with Stung Treng.
- [ ] On Figure 3, I can explain how bifurcation moves water between My Thuan and Can Tho, using Default and No Bifurcation.

(Split 2026-12-01 under rule 18.)

### B7. Compare annual maximum discharge

**Discussion after Figure 4 (2026-12-01; replaces the row bullets and the row 3 sign check).** Rows 1–2 look alike: the largest flows are set mostly by how much water each river collects, the same in all four, so they follow the main stem and grow downstream. Row 3: bifurcation lowers the largest flows on the delta's main path and the Tonle Sap river and raises them on side branches; Local Inertial raises them on the Tonle Sap river and lowers them on the Mekong below Phnom Penh and in the delta (Kinematic Wave sends the lake's share on downstream), with the `LADPSTP` caveat; without floodplains the largest flows are bigger almost everywhere. Keep: maxima not on the same day; white is sea; Check the numbers.

**Question:** Where across the basin does each configuration change alter the largest flows?

**Concept:** Figure 4 shows 2001 maximum absolute daily-mean discharge on the grid and network, and differences between adjacent configurations. Absolute values hide flow direction, and maxima need not occur on the same day.

**Run or inspect:** No run; `v00` made Figure 4 in §B1. Show Figure 4. **Check the result:** on Figure 4 above, the colour of most links in the right-hand row 3 map (blue: Kinematic Wave − No Floodplain is negative, so No Floodplain's largest flows are bigger). **Check the numbers:** a short `.venv` command finding, within the row 3 map area (102–108°E, 8–15°N), the main link with the largest Default − No Bifurcation change in `out/analysis/v04_annual_max_discharge.nc` (−23,500 m³/s at 105.50°E, 10.32°N, a delta channel), and asking learners to find it on row 3. Note that No Bifurcation versus Kinematic Wave changes two settings.

**Explain the three rows** (after the figure, in the multi-panel format of the explanation rule above; Tutorial03 Figure 1 is the model): one lead sentence, then one bullet per row with a bold label, then the line that white is sea and maxima need not occur on the same day.
- **Row 1 (model grid):** every land cell is coloured because every cell has a river channel; the colour is that channel's largest flow; the red-to-pink line is the Mekong main stem; dark gray cells peaked below 1 m³/s.
- **Row 2 (river network):** the same largest flows along the main channels, zoomed in on the lower Mekong and the delta; only Default shows bifurcation lines, because only Default has bifurcation on.
- **Row 3 (differences):** each map sits between the two experiments it compares, on main channels only; the middle map's label says "local inertial equation", but `LADPSTP` also differs. Do not say what red and blue mean here: the Check the result question asks it.

**Caption fix (2026-12-01):** the old caption said "gray is exactly zero", but the script draws exactly zero in light gray and flows between 0 and 1 m³/s in dark gray (`ZERO_COLOR`, `UNDER_COLOR` in `v04`), and the large dark block in row 1 is the second kind.

**Expected output:** no terminal output; figure.

**Learning Check:**
- [ ] For each row 3 map in Figure 4, I can name the two experiments it compares and the settings that differ.
- [ ] I can explain why only Default's row 2 panel shows bifurcation lines.
- [ ] I can explain why Figures 2–4 compare model configurations rather than validate the model against real rivers.

### B8. Summary and open questions

**Question:** What did each comparison isolate, and what remains unresolved?

Give a recap table of the four experiments and the three adjacent comparisons. Collect all open questions in one list. End with a link back to Part A.

**Expected output:** none.

**Learning Check:** none (summary). The general checks below are distributed across §4, §6–§9, and §B7 and need not be repeated here.

### Map files behind each panel of Figure 1

A reduced Tutorial Design Section 4.3 "Required Map Data" table (panel, product, what it controls in the figure), on the appendix page `Tutorial02_Appendices/map_files.md`, section "Map files behind Figure 1", linked once from §B2 (researcher requests, 2026-11-24: formerly the Part B appendix, then its own appendix page, then two dropdowns in §B2 and §B3).

### General Learning Checks from the maintainer outline

These must be covered by the section checks above:

- Can the learner identify which settings distinguish the four configurations? (Sections 4, 6–8)
- Does each copied script use a unique `PROJ` so outputs remain isolated? (Sections 6–9)
- Can the learner locate the generated comparison figures and identify which configurations they compare? (§B7; the appendix page `figure_scripts.md` lists the figure files)

### Learning-outcome coverage

| Outcome | Sections |
| --- | --- |
| 1 Directories | §3, §4, §5 |
| 2 Settings and switches | §4, §6–8 |
| 3 Annual NetCDF and Restart workflow | §5, §9 |
| 4 State carried across years; each year's results kept | §5 |
| 5 Create variants | §6–9 |
| 6 Extract and compare site discharge | §B5–§B6 |
| 7 Annual maximum patterns | §B7 |
| 8 Spin-up comparison | §B4 |
| 9 Mun, Tonle Sap, delta sites | §B6 |
| 10 `uparea` | §B2 |
| 11 Nonlocal `nextxy` links and discontinuous lines | §B2 |
| 12 Centers vs outlets; connection types | §B3 |
| 13 `catmxy` catchments and outlets | §B3 |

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
6. **Only what the learner has seen.** Use only names, switches, and experiments introduced in that section or earlier. For example, §3 cannot ask "which experiment reads `bifprm.nc`" because the experiments and `LPTHOUT` come in §4; ask "when does the model read it" instead.
7. **Answerable from its own section.** The answer is in that section, or in an earlier one it explicitly refers back to, never a later one. If it is not, add the missing sentence to the section or change the check.
8. **Do not give the answer away.** The check should not be answerable by reading the line directly above it.
9. **One clear answer, or a stated kind of answer.** For figure-reading checks with no single right answer, state what a good answer contains.
10. **No prediction or judgment.** Do not ask learners to predict a result, rank accuracy, or settle an open question.
11. **Answers from the learner's own run are marked.** Where the answer depends on output, mark it *from the run* and fill the expected value from the evidence run (Gap 5) before finalizing.
12. **One to three per section.**
13. **At least one conceptual check per section** (researcher request, 2026-11-17). Every section that teaches a concept has at least one check that asks the learner to explain why something happens or what a setting does to the water, not only to find or name something. §3, §5, and §B2–§B7 already met this; §2, §4, §6, §7, §8, and §B1 have one since 2026-11-17 (§7 and §8 were one section until it was split). §9 keeps only its locating checks because its idea (separate `PROJ` folders) is tested in §4.
14. **Say the mechanism directly** (researcher feedback, 2026-11-17). Describe how a setting causes the result, in positive terms: "how `PROJ` decides where an experiment's results go", not a side effect such as "why a new `PROJ` keeps results apart".
15. **Write procedural checks as tasks.** Name the task first and put the concrete steps in brackets: "I can get a new terminal ready for Tutorial02 (set `cmf_root`, activate `.venv`)."
16. **Compare experiments by what the water does.** When a check contrasts two experiments, ask what happens in the river ("what happens to high water in `mek_kine.sh` that does not happen in `mek_nofld.sh`"), not which switch differs; the switch becomes part of the answer.
17. **One idea per check.** Avoid lists of tasks in one check ("point to…, name…, and name…"), and do not repeat an idea already tested in another section.
18. **At least two checks in a long section** (researcher request, 2026-12-01). A section with a figure or with two or more exercises has at least two Learning Checks; split a two-part check rather than keep it as one. Applied 2026-12-01 to §7 and §B6 (and Tutorial03 §6 and §8).

**Examples from revisions:**

| § | Before | After | Rule |
| --- | --- | --- | --- |
| §5 | I can name the Restart file the 2003 run reads and the moment it was written. | I can explain why the 2003 run does not start from scratch, and name the file that carries its starting state. | 1, 2, 5 |
| §3 | I can name the runoff file the 2002 run reads and the folder it is in. | I can say which runoff files in `inp/repo-mek_1deg/` the four-year run uses, and which ones in that folder it does not use. | 1, 2 |
| §3 | I can name the map file that only Default reads and the switch that makes the model read it. | I can name the map file that lists the bifurcation paths, and say when the model reads it. | 6, 7 |
| §4 | I can say which of those four switches changes how the model calculates, rather than what the model includes. | I can say which of those four switches is a numerical setting (how the time step is chosen) rather than a physical one. | 4 |
| §4 | I can name Default's output folder and the two variables listed in `CVARSOUT`. | I can point to the line that sets the output folder, name the setting that changes it, and name the two variables listed in `CVARSOUT`. | 7, 8 (the path is worked out in §5) |
| §6 | I can say what happens if `pthflw` stays in `CVARSOUT` with `LPTHOUT=".FALSE."`, and which file records the reason. | I can say what happens if `pthflw` stays in `CVARSOUT` with `LPTHOUT=".FALSE."`, and which file explains why. | 4 ("records the reason" is indirect) |
| §8 | I can name the one switch that differs between `mek_kine.sh` and `mek_nofld.sh`. | I can explain what happens to high water in `mek_kine.sh` that does not happen in `mek_nofld.sh`. | 1, 13, 16 |
| §4 | I can explain why giving an experiment a new `PROJ` keeps its results apart, and point to the line that makes this happen. | I can explain how `PROJ` decides where an experiment's results go, using the `RUNDIR` line. | 3, 14 |
| §2 | I can say where `MAIN_cmf_netcdf` is and how it differs from Tutorial01's `src_main/MAIN_cmf`. | I can say which executable Tutorial02 runs, where it is, and why it differs from Tutorial01's. (Replaced 2026-11-24, when Tutorial02 began reusing Tutorial01's executable, by: I can say which executable Tutorial02 runs, and which line in `config/Mkinclude` lets it read the NetCDF inputs.) | 1, 4 |
| §B2 | I can give one reason the river network in Figure 1b can look broken. | Apart from nonlocal links, I can give one reason the river network in Figure 1b can look broken. | 17 (the nonlocal-link reason repeated check 2) |
| §B2 | I can follow a major channel by larger `uparea`. | On Figure 1a, I can trace the Mekong mainstream by following the largest `uparea` values. | 3 |

| § | Learning Check | Expected answer | Where answered |
| --- | --- | --- | --- |
| §2 | Which executable Tutorial02 runs, and which line in `config/Mkinclude` lets it read the NetCDF inputs | Tutorial01's `src_main/MAIN_cmf`, which each run script copies into `out/<PROJ>/`; `DCDF = -DUseCDF_CMF` turned NetCDF reading and writing on when it was compiled | §2 intro and subsection 2.1 |
| §2 | Get a new terminal ready for Tutorial02 (set `cmf_root`, activate `.venv`) | At the repository root: `cmf_root="$(pwd)"` and `source .venv/bin/activate`; the prompt shows `(.venv)` | Introduction; §2 "Set up Python" |
| §3 | Which runoff files the run uses and which it does not | Uses `runoff2000.nc`–`runoff2003.nc`; does not use `runoff1979.nc`–`runoff1999.nc` or `runoff2004.nc`–`runoff2010.nc` | §3 "Find the input folders" listing and §3 "Runoff" |
| §3 | The map file that lists bifurcation paths, and when the model reads it | `bifprm.nc`; only when bifurcation is switched on (the switch, `LPTHOUT`, is introduced in §4) | §3 paragraph after **Find the input folders** |
| §3 | Why runoff needs the input matrix, using `diminfo` grid sizes | Runoff is 20 × 30 at 1°, the map is 80 × 120 at 0.25°; the matrix gives each catchment up to 4 overlapping runoff cells and their areas; without it no runoff reaches the rivers | §3 "Runoff-to-map files" |
| §4 | The value of `LKINE`, `LFPLAIN`, `LPTHOUT`, `LADPSTP`, `CVARSOUT` in `mek_default.sh` | `.FALSE.`, `.TRUE.`, `.TRUE.`, `.TRUE.`, `"outflw,pthflw"` | §4 settings block, switch table, and `CVARSOUT` line |
| §4 | Which switch is a numerical setting (how the time step is chosen) rather than a physical one | `LADPSTP` | §4 switch table |
| §4 | How `PROJ` decides where an experiment's results go, using the `RUNDIR` line | `RUNDIR="${SCRIPT_DIR}/out/${PROJ}"`: results go to `out/<PROJ>/` next to the script, so each `PROJ` gets its own folder. The actual path is worked out in §5, so §4 does not give it | §4 `RUNDIR` line and the sentence after it |
| §5 | Why the 2003 run does not start from scratch, and the file that carries its starting state | It reads a Restart (`LRESTART=".TRUE."` for 2001–2003): the river state saved at the end of the 2002 run, so it continues from there. The file is `restart2003010100.nc` | §5 intro; the Restart `grep` and its "try the same command" sentence |
| §5 | Go to `tutorial/tutorial02-mekong_netcdf_4exp/out/mek_default/` and point to the 2001 discharge file and log | `cd tutorial/tutorial02-mekong_netcdf_4exp/out/mek_default`; `o_outflw2001.nc`, `log_CaMa_2001.txt` (confirmed in the 2026-11-17 run) | §5 "Find the output folder" |
| §5 | Which day the first record of `o_outflw2000.nc` represents | 1 January 2000; daily means are stamped at the end of their interval, so it is stamped 2000-01-02 00:00 | §5 "Timestamps" |
| §6 | Telling from the comparison whether an accidental edit was made | The comparison should show only lines 2, 12, 19, 144, and 171–172; any other changed line is an accidental edit, and a missing one is a missed edit | §6 edit list and "Check your answer" box |
| §6 | What happens if `pthflw` stays in `CVARSOUT` with `LPTHOUT=".FALSE."`, and which file explains why | The model stops at the start of 2000 before simulating; the reason, `pthflw requires LPTHOUT=.TRUE.`, is in `out/<PROJ>/log_CaMa.txt` (confirmed in the 2026-11-17 run) | §6 "Why this line too?" (§9 Troubleshooting shows the messages) |
| §6 | Why `mek_nobif.sh` is a copy instead of an edit of `mek_default.sh` | Default must stay unchanged because the other experiments are compared with it; the copy's own `PROJ` sends its results to a separate folder | §6 intro |
| §7 | Why `LPTHOUT` must be `.FALSE.` when `LKINE` is `.TRUE.` | The model refuses Kinematic Wave combined with bifurcation | §7 intro |
| §7 | Why `mek_kine.sh` takes fixed 10-minute steps, using `LADPSTP` | `LADPSTP=".FALSE."` turns off the shorter adaptive steps, which are recommended only for the default Local Inertial equation | §7 intro |
| §8 | What happens to high water in `mek_kine.sh` that does not happen in `mek_nofld.sh` | In `mek_kine`, water that rises above the channel spreads onto floodplain storage; in `mek_nofld` (`LFPLAIN=".FALSE."`, the only switch that differs), all water stays in the river channel | §4 switch table; §8 intro |
| §8 | What `LFLDOUT` controls and why it stays `.TRUE.` | Water flowing across the floodplain (high-water flow); it is separate from floodplain storage (`LFPLAIN`), and No Floodplain changes only `LFPLAIN` | §4; §8 intro |
| §9 | The four folders under `out/` and the `PROJ` that made each | `mek_default/`, `mek_nobif/`, `mek_kine/`, `mek_nofld/`, each named by the `PROJ` of the same name | §9 "Check the result" |
| §9 | How the files in `out/mek_nobif/` show that the `CVARSOUT` change worked | The model writes only the variables listed in `CVARSOUT`: there are `o_outflw` files but no `o_pthflw` files, because `CVARSOUT = "outflw"` | §9 "Check the result" (builds on §6) |
| §B2 | Why the main rivers stand out in Figure 1a, and tracing the Mekong mainstream | `uparea` is the area of all the land upstream of each cell; it adds up as rivers join, so it is largest along the main rivers, which show up as lines of large values; the trace follows the continuous line of the largest values from the north of the domain to the delta | §B2 Figure 1a text |
| §B2 | Point to a nonlocal link on Figure 1b and say why `nextxy` allows it | A link that skips neighboring cells; `nextxy` names the downstream cell itself, not a compass direction, so that cell need not be a neighbor | §B2 Figure 1b text |
| §B2 | Apart from nonlocal links, one reason the river network in Figure 1b can look broken | The real channel can run between cell centers, while the links join the centers, so the drawn river does not follow the real one | §B2 Figure 1b text ("the real channel may run between cell centers") |
| §B3 | Point to a center, an outlet, a main-channel arrow, and both bifurcation types on Figure 1c | Figure reading: arrows start and end at outlets, not centers; channel and overland bifurcations are drawn differently, as the legend shows | §B3 Figure 1c text |
| §B3 | The `width_1` rule | `width_1 > 0` is a channel bifurcation; `width_1 <= 0` is overland | §B3 Figure 1c text |
| §B3 | Why a coarse catchment on Figure 1d is irregular, and where its outlet comes from | `catmxy` assigns each 1-minute pixel to one coarse cell, so a catchment is the group of pixels assigned to it, shaped by the terrain; its outlet position is stored separately in `lonlat.nc` (design check (d), outcome 13; researcher decision, 2026-11-17) | §B3 intro and Figure 1d text |
| §B4 | One way the 2000 curve differs from 2001–2003 at one site | Figure reading: any observed difference in timing, size, or shape, described without saying why it happens | §B4 |
| §B4 | Why Figure 2 cannot show whether spin-up is complete | 2000 started cold, and each year had different runoff; the figure cannot separate the two | §B4 text and open-question box |
| §B5 | Why the CSV gives two sets of cell numbers, and using the right ones to print Prek Kdam's 2001 discharge | One set counts from 1, as CaMa-Flood does (60, 93); the other counts from 0, as Python does (column 59, row 92). Python uses the 0-based ones: `outflw[:, 92, 59]` from `out/<PROJ>/o_outflw2001.nc` | §B5–§B6 "Extract one site" |
| §B5 | Which of the two extracted experiments shows negative discharge, from the printed counts | *From the run* (2026-11-18): `mek_default`, with 105 days of negative discharge in 2001; `mek_kine` has 0 | §B5–§B6 extraction output |
| §B6 | Ubon Ratchathani vs Stung Treng on Figure 3 | Figure reading: a description of the visible differences, with no claim about which is correct (record typical features after the evidence run) | §B5–§B6 "Compare six sites" |
| §B6 | How bifurcation moves water between My Thuan and Can Tho | Side channels bring water into My Thuan's cell and carry it away from Can Tho's; with bifurcation off, My Thuan loses that water and Can Tho keeps it, so Default − No Bifurcation is positive at My Thuan and negative at Can Tho | §B6 open question "the two delta branches" |
| §B7 | The two experiments and changed settings for each row 3 map | Default − No Bifurcation: `LPTHOUT`; No Bifurcation − Kinematic Wave: `LKINE` and `LADPSTP`; Kinematic Wave − No Floodplain: `LFPLAIN` | §B7 "Row 3" |
| §B7 | Why only Default's row 2 panel shows bifurcation lines | Only Default has `LPTHOUT=".TRUE."`; the others have no bifurcation paths, so this is a configuration difference, not missing data | §B7 "Row 2" |
| §B7 | Why Figures 2–4 compare configurations rather than validate the model | No observed discharge is used; they compare four settings of the same model | §B7; Part B introduction |

## Figure plan

| Figure | Section | Question answered | Produced by | Inputs | Notes |
| --- | --- | --- | --- | --- | --- |
| 1a Upstream area | §B2 | Where are the major channels? | `v01-network_maps.py` | `uparea.nc`, `params.txt` | Map data only |
| 1b Grid network | §B2 | How is downstream connectivity stored? | `v01-network_maps.py` | `uparea.nc`, `nextxy_noedge.nc` | Shows nonlocal links |
| 1c Outlets and bifurcations | §B3 | How do grid cells, outlets, and bifurcations relate? | `v01-network_maps.py` | `nextxy`, `lonlat`, `bsncol`, `bifprm`, 1-minute `catmxy` | Reference may be out of date (Gap 3) |
| 1d Delta catchments | §B3 | How do high-resolution pixels form unit catchments? | `v01-network_maps.py` | 1-minute `catmxy`, `uparea`, `lonlat`, `nextxy`, `bifprm` | Reference may be out of date (Gap 3) |
| 2 Spin-up comparison | §B4 | How does 2000 differ from 2001–2003? | `v02-spinup_comparison.py` | Default `o_outflw2000`–`2003` | Open question: spin-up adequacy |
| 3 Discharge comparison | §B6 | How do the four configurations differ at six sites? | `v03-discharge_comparison.py` | All four experiments, 2001–2002; `station_map_locations.csv` | Open questions: sites, Prek Kdam, delta |
| 4 Annual maximum discharge | §B7 | Where do configuration changes alter peak flows? | `v04-annual_max_discharge.py` | All four 2001 `outflw`, Default 2001 `pthflw`, 1-minute `elevtn` | Row 3 compares main channels only |

Every caption should state the period, place or sites (in words, not the map's coordinate extent), variable and units, the comparison shown, and that the image is a reference from the maintainer's run.

## Experiment facts that the manual may summarize

With a link back to the Tutorial Design for detail:

- Experiments: `mek_default`, `mek_nobif`, `mek_kine`, `mek_nofld`, with the switch values in Tutorial Design Section 2.
- Period: 2000-01-01 00:00 to 2004-01-01 00:00 exclusive, one model call per calendar year; 2000 is a cold start, 2001–2003 read the previous year's NetCDF Restart.
- `DT=600` seconds for all; `LLEAPYR=.TRUE.`; `LFLDOUT=.TRUE.`, `LSLPMIX=.FALSE.`, and reservoir operation off for all.
- Map: individual NetCDF files in `map/mekong_15min/netcdf/` with `LMAPCDF=.FALSE.`; text/Binary `diminfo_repo-mek_1deg.txt` and `inpmat_repo-mek_1deg.bin`.
- Runoff: `inp/repo-mek_1deg/runoffYYYY.nc`, daily `mm day-1`, `DROFUNIT=86400000`, `CROFFREQ="YEAR"`.
- Output: daily-mean `outflw` in NetCDF for all four; Default also writes `pthflw`. Files are `out/<PROJ>/o_outflwYYYY.nc`.
- Executable: Tutorial01's `src_main/MAIN_cmf`, built with `DCDF = -DUseCDF_CMF`; copied to `out/<PROJ>/MAIN_cmf` by each run.

Do not reproduce the whole Tutorial Design, the full shell script, or the Appendix A.3 run statistics, and do not present simulated values as validated.

## Open questions shown to learners

The manual presents these Tutorial Design Appendix A.2 items as unresolved, in an **Open question** box where each first matters. Each asks a "why" question (2026-11-30); the box explains the reasoning but must not settle the item.

| Item | Section | Question asked | Why it matters to the learner | What learners should not conclude |
| --- | --- | --- | --- | --- |
| Timestep and scientific suitability of `DT=600` | §4 | Why can a time step that runs without errors still give misleading results? | All four runs use it, and all finish | That a run finishing without errors proves stability or accuracy. |
| Outlet and high-resolution catchment mismatches (143 of 6,507 outlets) | §B3 | Is every outlet inside its own catchment across the whole map? | Figure 1 shows outlets and catchments together | That the mismatches are errors to correct, or that a nearby cell is the "right" one. |
| Spin-up adequacy | §B4 | Why can't Figure 2 tell you whether one year of spin-up was enough? | Figure 2 invites a judgment about the cold start | That the 2000 cold start is, or is not, long enough. |
| Interpretation of the six selected sites | §B5 | Why might a neighbouring cell give Prek Kdam a different hydrograph? (researcher request, 2026-11-25: no comparison with a real gauge or measurements, because the tutorial uses none) | Every hydrograph comparison depends on these cells | That the chosen cell is the right one, or that its hydrograph describes the river at the site itself. |
| Large, opposite delta differences | §B6 | Why do you think turning off bifurcation changes My Thuan and Can Tho in opposite directions? (2026-11-30: replaces a question about the real Mekong, because the tutorial uses no observations) | These are the most striking results in Figure 3 | That either run's split of water between the delta branches is the right one. |

## Package and developer requirements

- Include `mek_default.sh`, visualization scripts (`v00`–`v04`, `figure_settings.py`, `station_csv.py`), the learner README, approved figures under `sample_figure/`, the teaching diagrams under `explanation_figure/`, the appendix pages under `Tutorial02_Appendices/`, and the shared glossary `tutorial/glossary.md`, which both parts link to.
- Exclude the three completed alternative GOSH scripts, `design/`, `out/`, `nohup.out`, and generated images under `figure/`.
- Keep `figure/` present without generated PNGs at package start.
- Provide a developer reset under `design/`; it must confirm before deleting only named experiment outputs, learner-created variant scripts, and generated figures.
- A draft learner manual (Parts A and B) exists, but some expected outputs are placeholders. Package reproducibility stays partial until the evidence run fills them and a learner follows the manual in a clean staging copy.

## Gaps to resolve before generating the manual

1. **NetCDF executable.** *Superseded 2026-11-24:* the maintainer's commit `c6263d37` (2026-11-19) makes Tutorial02 reuse Tutorial01's NetCDF-enabled `src_main/MAIN_cmf`; `compile_netcdf.sh` and `out/bin/MAIN_cmf_netcdf` are no longer used, and §2 now checks the executable instead of building one. Still needed: capture the §2 `grep`/`ls` output and the rebuild steps for the "No NetCDF line" troubleshooting block in the evidence run. Original note: The researcher chose `./gosh_test/compile_netcdf.sh` as the learner build route. The script was removed in commit `fc97d485` but is still cited by Tutorial Design Appendix A.3 and `src_main/README.md`. It has been restored unchanged from the preceding version (last changed in `f3e3c3ab`) in the working checkout only, and is not yet committed. Learners will not have it until it is committed and accepted by the maintainer.
2. **Reproduce the `CVARSOUT` failure.** *Resolved 2026-11-17:* `bash mek_kine.sh` with `pthflw` still in `CVARSOUT` printed `Exit status: 9` and `[ERROR] mek_kine failed in year 2000; see .../console_2000.log` after 1 second; `console_2000.log` contains only `STOP 9`, and `log_CaMa.txt` contains `CMF::OUTPUT_INIT: ERROR: pthflw requires LPTHOUT=.TRUE.`. Original note: the stop when `pthflw` is requested with `LPTHOUT=.FALSE.` is established from source (`src_main/cmf_ctrl_output_mod.F90`, `CMF_OUTPUT_INIT` and `OUTPUT_UTIL_CHECK_OPTION`; `variable_table/output_variables.csv`, `required_option=LPTHOUT`) but has not been run. Capture the real console and `log_CaMa.txt` output before writing the Section 9 troubleshooting text, and confirm whether `console_2000.log` contains anything useful.
3. **Reference figures out of date after the 2026-11-18 title and label edits.** At the researcher's request, and pending the script owner's permission, one set of text-only edits was made to `v01`–`v04` (see the generation log); every image in `sample_figure/` now differs from what the scripts produce in titles, axis labels, and the hydrograph zero line. A second set of edits the same day (not yet approved by the script owner; undo record in `design/figure_script_edits.md`) added `FIG_WIDTH`/`FIG_HEIGHT`/`DPI` settings to `v00`, full-canvas saving, map-height colorbars, and fixed tick intervals, which also change image size and margins. Regenerate, check the new PNGs, and replace the references, reporting this to the maintainer. Earlier note: **Figure 1 reference may be out of date.** Tutorial Design Appendix A.1 records that updated Figure 1 rendering was pending. Regenerate and compare with `sample_figure/f01*.png` before using them; report any mismatch to the maintainer rather than replacing the references.
4. **NetCDF inspection command.** The short `.venv` Python commands for §3, §5, and §B5 (runoff summary, output timestamps, site extraction) must be written, checked against the packages installed from `requirements.txt` (`netCDF4`, `xarray`), and their output captured.
5. **Evidence must be captured on a real run.** *Still needed (2026-11-18):* the lines `v00` prints under `[STEP 3/4]` (`v03`) and `[STEP 4/4]` (`v04`), shown in §B1 (moved from §B6 and §B7 on 2026-11-25). Original note: Expected outputs for §2–§9, §B1, and §B5–§B6 require building the executable, setting up Python, running Default and the three learner-created scripts, and running `v00-visualize_all.sh` on a current checkout. Record the revision, environment, and results in `design/manual_generation_log.md`, including the approximate total run time.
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
