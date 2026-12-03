# Manual Design — Tutorial03 v1: Modify the River-Depth Map

This file holds everything needed to write `../Tutorial_03_Manual (modified).md`
and its appendix pages. The experiment itself (scripts, settings, outputs) is
defined in [`../tutorial_design.md`](../tutorial_design.md). The reasons and
dates behind each rule are in [manual_design_history.md](manual_design_history.md).

| Part | What it holds | Changes when the experiment changes? |
| --- | --- | --- |
| [1. Writing rules](#part-1--writing-rules) | How every sentence, step, figure, and check is written | No. The same text is in every tutorial's design; change them together |
| [2. Building blocks](#part-2--building-blocks) | The Markdown pattern of each element | No. The same text is in every tutorial's design |
| [3. Tutorial03](#part-3--tutorial03) | Audience, names, and each section: role, content, exercises, run values, Learning Checks | Yes |
| [4. Changing the experiment](#part-4--changing-the-experiment) | What to keep, what to redo, and what to ask | — |

## How to write the manual from this design

1. Read `../tutorial_design.md` and this file.
2. Run the workflow from a clean learner start, and record the run in
   `manual_generation_log.md`. Every expected output, number, and date in the
   manual comes from that run, never from this file alone.
3. Write the sections in Part 3 order. Each section spec says what to write;
   Part 2 gives its shape and Part 1 its wording.
4. Text in quotation marks in Part 3 is approved wording: use it as written.
   Everything else is a spec: write it by Part 1.
5. Check the run values in each **From the run** line against the new run.
   If one differs, use the new value and say so in the generation log.
6. Finish with the [final check](#final-check).

With the same experiment and the same run, this gives the same manual. For a
changed experiment, follow Part 4 first.

---

## Part 1 — Writing rules

### Who reads the manual

- Learners know basic hydrology: discharge, hydrographs, floodplains, how a
  flood wave travels. What is new to them is how CaMa-Flood represents rivers.
- So: no definitions of basic hydrology terms, and questions may ask them to
  reason hydrologically. Do not ask novice questions or statistics-heavy ones.

### Keep only what is needed

- Keep a sentence only if the learner needs it to act or to read the result,
  or if it tells them something new about CaMa-Flood.
- Cut: basic hydrology definitions; how ordinary tools work; code that only
  shows what the output already shows; reassurance and caveats ("yours should
  be the same"); restatements; explanations given before the learner acts.
- Say each thing once, where the learner uses it. Later sections link back.
- No lead-in that repeats a table, caption, or the answer just above.
- Length: sentences about 20 words or fewer, one idea each. Notes after an
  output: one sentence, two at most. Idea paragraphs, answers, and
  open-question answers: two sentences, three at most. A figure discussion:
  one paragraph of three to four sentences, two paragraphs only for the
  figure a tutorial is about.
- Write it, then cut it again: drop words that add nothing ("in order to",
  "also", "now", "just", "on the computer used…"), merge sentences that share a
  subject, and prefer a short word to a long one. Captions keep every element
  they must name, in as few words as possible.

### Words

- **Hydrology first.** Say what the water or the river does, then name the
  variable or file. Programming words (array, index, print, values) only in
  steps and commands.
- **Plain words in explanations, exact names in steps.** In explanations, say
  what a tool does ("the differences", "the Python environment, switched on").
  In editing steps and commands, name every variable, line, and file fully.
- **New model or software terms** get a two-to-five-word explanation in
  brackets the first time ("namelist (the model's list of settings)"). Basic
  hydrology terms get none. Say what a command name stands for the first time
  ("`diff`, short for difference").
- **Precise verbs.** A script *writes* a file; a run *reads* a setting; the
  Python environment is *switched on*; `cmf_root` is *set*.
- **Water level.** "The water level rises/drops", "the water rises above the
  banks"; not "the river rises/falls".
- **Units after every number,** in text, tables, arithmetic, and printed
  output: "Control 38149 km2, Deep Channel 34383 km2", "6,300 m³/s to
  7,700 m³/s", "2.38 m − 3 m = −0.62 m". A unit in a label or header is not
  enough.
- **Dates, not day counts.** Where a figure has calendar dates, give dates
  ("21 September", "4–6 June"), not "355 of 366 days". Every count says what
  it counts ("170 flooded catchments").
- **One name per thing.** Experiments: short name first, the `PROJ` name in
  brackets at the first mention in each section ("Deep Channel
  (`deep_channel`)"), then the short name. An analysis area gets one
  descriptive name, defined once with its corners and used the same way in
  text, captions, questions, checks, summary, and appendices. Never "the region".
- **Fact, then cause.** Name the file an excerpt comes from in the sentence
  before it.
- **No real-world comparisons.** The tutorials use no observations. Questions
  are about the model's choices, never "the real gauge". The manual says near
  the start that all results are simulated.
- **Research** is cited in plain words ("research on CaMa-Flood shows…"), with
  the reference in the summary.

### Explanations of things that are easy to mix up

One short paragraph, no table:

1. Name the two things first ("Two depths are easy to mix up: the channel
   depth, which you changed, and the water depth, which the model calculates.").
2. Say which one the learner changed and which one the model calculates.
3. Give one chain of reasons, each sentence following from the last, and end
   with the rule.
4. Give reasons in physical words ("to make up for the lower bed"), not
   arithmetic comparisons. Write both names in full every time.

### Steps and commands

- **Each manual file starts by setting `cmf_root`** (`pwd`,
  `cmf_root="$(pwd)"`, and switching on the Python environment where needed),
  followed by one line: `cmf_root` exists only in this terminal, so set it
  again in a new one.
- **Working folder in every section.** The first command block of every
  section that runs commands starts with `cd "${cmf_root}"`, then a relative
  `cd` to the folder it needs. Repeat the pair when a command follows one that
  moved into another folder.
- **One action per step,** labelled **Step N — verb phrase**. Say what a
  script did after it runs, not before.
- **Editing.** "Open `<file>` in your text editor." No editor commands or save
  keys. After the edits: "Save the file." with no reason. Then run it with
  "Run the script from the TutorialNN folder:".
- **One edit** is one sentence (line number, old value → new value), then the
  new line. **Two or more edits** are a numbered **Required:** list in script
  order, each showing the new line in a code block.
- **Running.** Shell scripts with `bash <script>` from their folder; Python
  scripts with `python <script>`.
- **Listing a folder:** `pwd`, then `ls -lhF`. Show a few example files as a
  file tree, with `...` for the rest. Show `diff` results and short program
  outputs in full.
- **Expected output** from a real run of the exact command. `...` marks lines
  left out or parts that differ on each computer; this is explained once, at
  the start of the manual.
- **Printed numbers** in commands learners run carry their units, and print
  dates rather than counts of days.
- **Data in a CSV file:** name the file and show the values needed as a small
  table; do not print it with `cat` or explain how to open it.

### Figures, tables, and diagrams

- **One sentence before** every figure, table, or diagram says what it shows
  and why it is needed. A heading, caption, or box does not count. Never two
  figures or diagrams in a row.
- **The learner's own figures** from `figure/`, as
  `<img src="figure/…png" width="750" alt="…">`. The reference figures are on
  an appendix page.
- **Captions** (italic, starting "*Figure N.*") describe the whole figure:
  each panel, row, or column and where it is; variable and units; how the
  colour scale is set (shared, own, capped, percentiles); every line colour and
  symbol; the date or period; the place in words; which experiment is which;
  what blank or grey cells are. No map extents in numbers. Check every caption
  against the image.
- **Discussion after every figure.** Right after it, one to three short
  paragraphs, as a research paper discusses its figures (Yamazaki 2025): what
  the figure shows, with the run's numbers, and the hydrological reason in
  plain words. Do not describe the figure again (the caption does). Remove any
  exercise the discussion answers.
- **Only what the run shows.** State a finding the figure or a printed value
  shows; give a cause only when the results show it, and otherwise give the
  finding alone. No rough rules ("where the floodplain water is deeper than
  3 m, the river still overtops") and no claims that cannot be checked from the
  run ("storage cannot make up this much"). No sentence that contradicts
  itself ("the surface cannot drop… so it is a little lower"). Check every
  number and every "because" against the run before writing it.
- **Panel-by-panel reading** only where the figure itself is hard to read
  (for example, a map of a parameter, not of a result): one lead sentence, then
  one bullet per panel in figure order with a bold label ("**Left map
  (Control).**"), then one line that applies to all. Explain what confuses
  someone who expects rivers drawn as lines: every land cell has a river
  channel, colours stop at the end of the scale, what blank cells are.
- **Teaching diagrams.** A hand-made SVG in `explanation_figure/`, named by
  its topic, shows one idea in the same symbols as the figure it explains, with
  a sentence before it. It shows no model results.
- **Recalling an earlier figure** is better than drawing a new one when
  learners already know it (for example, a location map from an earlier
  tutorial).
- Learners analyse figures; they are not taught to change them.

### Titles and layout

- Titles say what the section contains, as a verb and its object ("Create the
  Deep Channel map"). No "If…", "When…", "Before you start", "Getting
  started", or "Next steps". Titles do not name the figure.
- Figure sections are *analysing*: "Analyse the four model outputs", not
  "Read Figure 2". Wherever "analyse" is used, say what is analysed.
- Sections `## N. Title`; subsections `### N.M Title`; `### Learning Check`
  is not numbered. Under each section heading, the section's question in bold
  on its own line.
- Bullets start with a capital letter.
- **"By the end" bullets:** one short sentence each, starting with a verb, one
  thing per bullet, ending with a full stop, no semicolons, in the order
  learners do them.

### Exercises

- **Kinds**, each a bold label on its own line:
  - **Check the result — topic**: checking something just done or a figure
    the learner made;
  - **Find …**: going to look for something;
  - **Check the numbers — topic**: testing a figure against printed values;
  - **Think about it — topic**: a reasoning question that has an answer;
  - **Open question — topic**: a question the tutorial cannot settle.
- **Multi-part questions:** a short lead-in ending in a colon, then one bullet
  per part, each a complete question ending in "?". No bare "Why?" bullets.
- **Answers:** in the collapsed box, any output first, then one paragraph that
  starts with the direct answer ("Two:", "No:") and gives the reason in one or
  two sentences.
- **Open questions** ask why: why a model choice was made, why a result
  depends on it, or why a figure cannot settle it. No yes/no questions with an
  obvious "not necessarily" answer. The answer gives the reasoning and ends by
  saying what is still open.
- Questions never ask learners to predict a result, judge accuracy, or compare
  with real rivers.
- No question or check frames an expected result as a surprise, or suggests
  the opposite of it ("Does a deeper channel always mean a higher water
  surface?"). Learners know hydrology: ask about the part that needs the
  model ("Why does the water not get 3 m deeper when the channel does?").

### Learning Checks

- One to three per section; at least two in a section with a figure or with
  two or more exercises. None in the introduction, the figure-making section,
  or the summary.
- Each tests an idea and names one piece of evidence: "I can explain why …,
  using …". At least one per section explains why or what happens to the water.
- Specific (name the file, line, figure), plain, direct; no word with two
  meanings; one idea per check.
- Only what the learner has seen, answerable from that section, and not
  answered by the line just above it. No recall trivia.
- No predictions, accuracy judgements, or open questions.
- Say the mechanism directly ("how `PROJ` decides where results go"). Write
  task checks with the steps in brackets. Compare experiments by what the water
  does. Checks on figures may use the technical terms the section taught.

### Where things go

- Look-up material (script tables, reference figures, troubleshooting) goes in
  the tutorial's `TutorialNN_Appendices/` folder, one page per topic. Each page
  has a title naming its content and a first line linking back to the manual.
- The manual lists the pages under `## Appendices` as a table (**Appendix** |
  **Read it when you want to know…**), then links to the shared glossary,
  `tutorial/glossary.md` (one plain sentence per term, no tutorial-only values).
- Troubleshooting in the manual is one line at the end of its subsection;
  each problem on the troubleshooting page has **Symptom:**, **Likely cause:**,
  and **Fix:**, with the real messages.
- The manual never links into `design/`.

---

## Part 2 — Building blocks

Angle brackets mark what to fill in.

**Opening of a manual file**

```markdown
# <TutorialNN: Title>

<One or two sentences: what learners do and compare.>

By the end of <TutorialNN> you will be able to:

- <Verb …>.

Contents:

1. [<Section title>](#<anchor>)

## Appendices

These are in `<TutorialNN>_Appendices/`.

| Appendix | Read it when you want to know… |
|---|---|
| [<Page title>](<TutorialNN>_Appendices/<page>.md) | <short phrase> |

Technical terms are explained in the [shared glossary](../glossary.md).

All results are **simulated**. <One sentence: no observations; shows how the model responds, not how accurate it is.>

In expected output, `...` marks lines left out, or parts that differ on your computer, such as your repository path, user name, and dates and times.
```

**Section start**

```markdown
## <N>. <Title>

**<The section's question?>**

<Idea: one short paragraph, hydrology first.>
```

**Step with an edit and a run**

````markdown
**Step 1 — edit the script**

Open `<script>`, in the <TutorialNN> folder, in your text editor. On line <n>, change `<old>` to `<new>`.

**Step 2 — run the script**

Save the file, then run the script from the <TutorialNN> folder:

```bash
cd "${cmf_root}"
cd tutorial/<folder>
python <script>
```

<details>
<summary>Expected output</summary>

```text
<real output, with ... for omitted lines>
```

</details>

<br>

<One or two sentences: what the script did and what to notice.>
````

**Two or more edits**

````markdown
**Required:**

1. Line <n>, <what it is>:

   ```sh
   <new line>
   ```
````

**Exercise** (the same shape for every kind; an open question uses
`Think about it, then open` as the summary line)

````markdown
**<Check the result — topic>**

<Lead-in>:

- <Complete question?>
- <Complete question?>

<details>
<summary>Check your answer</summary>

<any output block first>

<Direct answer first. Reason in one or two sentences.>

</details>

<br>
````

The `<br>` line is left out when a heading follows. A blank line always follows
the `<summary>` line.

**Figure**

```markdown
<One sentence: what the figure shows and why.>

<img src="figure/<file>.png" width="750" alt="Figure N: <short description>">

*Figure N. <Full caption by Part 1.>*

<Discussion: one to three short paragraphs of findings and their hydrological reasons.>
```

**Troubleshooting line**

```markdown
**Troubleshooting:** [<Problem>](<TutorialNN>_Appendices/troubleshooting.md#<anchor>) · [<Problem>](…)
```

**Learning Check**

```markdown
### Learning Check

- [ ] I can explain why <idea>, using <evidence>.
```

**Summary section**

```markdown
## <N>. Summary and open questions

**<The summary question?>**

| Output | What <the change> did | Figure |
| --- | --- | --- |

<One sentence answering the opening question.>

Open questions:

- <Question?> (Section <n>)

<One sentence of limits.>

Further reading: <reference>: <what it explains>.

Back to the [top](#<title-anchor>).
```

---

## Part 3 — Tutorial03

### Audience

**Length.** The whole manual follows the shared style's length rules (2026-12-02, Clara: "everything needs to be a bit more concise"): one-paragraph figure discussions, one-sentence notes, two-sentence answers. Run values and every element a caption must name stay; extra words go.

Learners who have finished Tutorial01 and Tutorial02. They can set `cmf_root`,
switch on the Python environment, read a GOSH script, copy it with a new
`PROJ`, compare files with `diff`, and read a NetCDF file with a short Python
command. New to them: changing a map parameter, the channel shape the model
assumes (bed, bank top, water depth, water surface), flooded fraction versus
flooded area, difference maps, and downscaling.

### Names used everywhere

- **Experiments:** Control (`control`) and Deep Channel (`deep_channel`).
- **The change:** every river channel 3 m deeper, added to a copy of the
  river-depth map (`rivhgt`).
- **The three sites:** the river cells nearest Vientiane, Phnom Penh, and
  Can Tho, chosen by `a01`.
- **The flood day:** 21 September 2000, the day of Control's highest water
  level at Phnom Penh.
- **The delta study area:** "the rectangle from 104°E to 108°E and from 8°N to
  13°N, over the lower Mekong and the delta, where the flooded area is added
  up". A catchment counts if its cell centre is inside; 210 catchments do.
  Defined in §7; named "the delta study area" everywhere after.
- **Provisional:** "chosen by a simple rule that has not been reviewed yet"
  (sites, flood day, delta study area).

### What learners change

| File | Line | Change | Section |
| --- | --- | --- | --- |
| `s01-prepare_map.py` | 19 | `RIVHGT_INCREMENT_M = 0.0` → `RIVHGT_INCREMENT_M = 3.0` | §3 |
| `run-deep-channel.sh`, a copy of `run-experiment.sh` | 19 | `PROJ="control"` → `PROJ="deep_channel"` | §5 |
| `run-deep-channel.sh` | 20 | `RIVHGT="$MAP_NC/rivhgt.nc"` → `RIVHGT="$SCRIPT_DIR/map_modify/rivhgt_deep.nc"` | §5 |

Nothing else changes.

### Requirements this tutorial must meet

These come from [`../../tutorial_requirements.csv`](../../tutorial_requirements.csv)
(R1–R9) and `../tutorial_design.md` §1. They outrank every other part of this
design: a wording or layout choice that breaks one is wrong. After any change
to this design or the manual, review this tutorial's row in the registry
(`manual_design_check`, `package_check`, `remaining_issues`).

**R1 — Learning outcomes** (`tutorial_design.md` §1), each taught and checked
in the manual:

| Outcome | Sections |
| --- | --- |
| 1. What `rivhgt` means for the river, and how the map tools calculate it | §2 |
| 2. Why adding 3 m to the map differs from changing `HO`, because of `HMIN` | §3.1 |
| 3. Make a tutorial-owned copy of the map, shared map unchanged, and check it | §3.2, §8 |
| 4. Point a copied experiment at it through `RIVHGT`/`CRIVHGT`; confirm from the namelists | §4, §5, §6 |
| 5. Discharge (daily mean) vs the three end-of-day outputs | §9 |
| 6. Why the water does not get 3 m deeper when the channel does (`sfcelv = elevtn − rivhgt + rivdph`) | §10 |
| 7. Fraction → area with `ctmare`; why a total depends on the area and its edge rule | §11 |
| 8. Difference maps whose sign varies across the basin | §12 |
| 9. What downscaling adds, and what it does not establish | §13 |
| 10. Model sensitivity, not a real channel project | §1 "simulated" line, §14 |

The "By the end" bullets summarise these outcomes; they do not replace them.

**R2 — Required learner actions:** the three edits in the table above, then
running both experiments and the analysis, downscaling, and figure scripts.
The manual teaches each edit; it never hands over a finished file.

**R3 — Missing at the start** (what the learner creates): `map_modify/rivhgt_deep.nc`,
`run-deep-channel.sh`, `out/`, the `analysis/` products, and `figure/*.png`. The
learner start has `RIVHGT_INCREMENT_M = 0.0` in `s01-prepare_map.py`.

**R4 — Transferable skill:** making a map-parameter variant without touching
shared data, and building an isolated experiment that reads it.

**R5 — Observable completion,** each shown in the manual with its real output:
the map script's `[CHECK]` lines (§3); the `diff` showing only lines 19–20
(§5); the namelist `diff` showing only `CRIVHGT`, `CRESTDIR`, `COUTDIR` (§6);
the six `[SUCCESS] Wrote …/figure/f0N` lines (§7).

**R6 — Reference solution** in `design/`, never in the learner package:
`s01-prepare_map_reference.py`, `s03-run_deep_channel_reference.sh`,
`rivhgt_deep.nc`, `reference_analysis/`.

**R7 — Clean package and figures:** the manual shows the learner's own figures
from `figure/`; references stay in `sample_figure/` and on the appendix page.

**R8 — Learner reproduction:** not yet tested from a learner snapshot.

**R9 — Plotted data saved:** `a01` saves the plotted data in `analysis/`, not
the shared guides' `out/analysis/` (a script change; `tutorial_design.md` A.2
item 6).

### New terms

Explained the first time; ✱ = also in the shared glossary: river-channel
depth ✱, bank top and channel bed, map parameter ✱, sensitivity experiment ✱,
long-term mean discharge, channel water depth, water-surface elevation ✱,
flooded fraction ✱, catchment area, difference map, downscaling ✱, floodplain
depth.

### Diagrams and recalled figures

- `explanation_figure/channel_cross_section.svg`: one channel in Control and
  one in Deep Channel, labelling the bank top (`elevtn`), the bed
  (`elevtn − rivhgt`), the water depth (`rivdph`), and the water surface
  (`sfcelv`); the bed is 3 m lower in Deep Channel. Shown in §2; §9 links back.
- Tutorial02 Figure 1a (the learner's own,
  `../tutorial02-mekong_netcdf_4exp/figure/f01a-upstream_area.png`,
  `width="450"`), recalled in §7 to show where the sites are.

### Figures

| Figure | File in `figure/` | Section |
| --- | --- | --- |
| 1 | `f01-rivhgt_map_change.png` | §8 |
| 2 | `f02-model_fields.png` | §9 |
| 3 | `f03-river_timeseries.png` | §10 |
| 4 | `f04-flood_fraction_and_cell_area.png` | §11 |
| 5 | `f05-event_sensitivity.png` | §12 |
| 6 | `f06-one_minute_inundation.png` | §13 |

Figure 1 shows all 6,566 map cells. Figures 2–5 show the 3,453 cells the run
computes: their captions say "Blank cells have no output in this run", not
"no river" (why the run leaves the other cells out is still to be asked of
the maintainer).

### Opening

- Title: "# Tutorial03: Modify the River-Depth Map".
- "In this tutorial you make every river channel in the Mekong map 3 m deeper,
  run the model for 2000 with the original and the deeper channels, and
  compare the two runs in six figures."
- "By the end of Tutorial03 you will be able to:"
  - "Explain how the map tools set each channel's depth."
  - "Make every channel 3 m deeper in a new map, leaving Control's map unchanged."
  - "Create the Deep Channel experiment from the Control script, and show the two runs differ only in channel depth."
  - "Compare the two runs: water depth, water-surface elevation, discharge and flooding."
  - "Explain what the one-minute flood maps add, and what the results can't tell you about the real rivers."
- Contents: one numbered list of all 14 sections, no part headings.
- Appendices table (see [Appendix pages](#appendix-pages)), glossary line,
  "simulated" line ("No observations are used; the comparison shows how the
  model responds to deeper channels, not how accurate it is."), `...` line.

### 1. Introduction and Terminal Set-up

**Role:** prerequisites, set-up, the two experiments, the opening question.

**Question:** "What does Tutorial03 change, and what will it compare?"

- Builds on Tutorial01 and Tutorial02 (links); same checkout, model program,
  and Python environment. One block: `pwd`, `cmf_root="$(pwd)"`,
  `source .venv/bin/activate`; then the `cmf_root` line.
- Table, straight after: Experiment (`PROJ`) | Script | What changes from
  Control. Control: `run-experiment.sh` (provided), —. Deep Channel:
  `run-deep-channel.sh` (you create it), every river channel 3 m deeper.
- One sentence: both runs cover 2000 from a cold start (no Restart file); each
  takes about a minute.
- Opening question: "Channel depth is hard to measure, so modellers often check
  it against other outputs. After making every channel 3 m deeper:" then two
  bullets: "Which output changes the most: discharge, water-surface elevation,
  or flooded area?", "Which one changes the least?". Then "Section 14 comes
  back to this."

No Learning Check.

### 2. Read the river-depth map

**Role:** what the changed parameter means for the water, how the map tools
make it, and its values.

**Question:** "What does the river-depth map tell the model about each channel?"

**Idea**, use as written, then the cross-section sketch. Define the channel
depth as bank top − bed first, then derive the bed from it (Clara,
2026-12-02: the definition reads more clearly than the rearranged formula):
"The channel depth (`rivhgt`, "river height") is the height from the bed to
the bank top: bank top − bed = `rivhgt`. So the model puts the bed at
`elevtn − rivhgt`, where `elevtn` is the bank-top height. The channel depth is
stored in the map and never changes during a run. The sketch shows one channel
in each experiment:"

**2.1 How the map tools set the depth:** one sentence naming
`map/tools/script_params/s01-channel_params.sh`, then the excerpt (the
`H=max(HMIN,HC*Q**HP+HO)` comment and `HC`, `HP`, `HO`, `HMIN` with their
comments). Then: `H` is the channel depth and `Q` the long-term mean
discharge; "the more water a river carries on average, the deeper its channel
(0.1 × √Q), but no channel is shallower than 1 m."

**Find the river-depth map:** list `map/mekong_15min/netcdf/`; bullets "Which
file holds the channel depths?", "Which file holds the long-term mean
discharge?". → Commands in the box (`cd`, `pwd`, `ls -lhF`), a file tree with
`outclm.nc`, `rivhgt.nc`, `rivhgt_inf.nc`, then "`rivhgt.nc` holds the channel
depths, and `outclm.nc` the long-term mean discharge the map tools used to make
them."

**Check the numbers — channels at the minimum:** "How many river cells have
the smallest possible depth?" Command from the repository root prints the
grid, river cells, cells with no river, smallest/middle/largest depth, and
cells at 1.0 m. → 5,031 of the 6,566 river cells (77%) are at the 1.0 m
minimum, because their long-term mean discharge is below 100 m³/s; only the
larger rivers are deeper, up to 10.85 m near the Mekong mouth.

**Open question — the 1 m minimum:** "Why do you think the map tools set a
minimum channel depth of 1 m?" → Without a minimum, the smallest streams would
get very shallow channels (0.1 m at 1 m³/s). The 1 m is a default of the map tools, not a measured depth,
so how early small rivers flood in the model partly reflects this choice.
Which minimum suits the Mekong's small rivers is still an open question.

**From the run:** grid 120 rows × 80 columns; 6,566 river cells, 3,034 cells
with no river; depth 1.00 m / 1.00 m / 10.85 m; 5,031 cells at 1.0 m (from
`map/mekong_15min/netcdf/rivhgt.nc`).

**Learning Check**
- [ ] "I can explain how a 3 m deeper channel changes where the water can go
  before it spills onto the floodplain, using `elevtn − rivhgt`."
  → The bed is 3 m lower while the bank top stays where it is, so the channel
  holds more water before it spills.
- [ ] "I can explain why a big river gets a deeper channel than a small one in
  the map tools' formula."
  → Depth grows with long-term mean discharge.

### 3. Create the Deep Channel map

**Role:** make the changed parameter map as a copy, with one script edit.

**Question:** "What is the one change between Control and Deep Channel?"

**Idea**, use as written. The first sentence is the fundamental concept of the
tutorial, in Clara's words (2026-12-02); keep it this simple everywhere:
"Deepening a channel increases how much water it can carry and lowers the
water surface. In Deep Channel every river channel is 3 m deeper and nothing
else changes, so every difference between the runs comes from the deeper
channels."

**3.1 Add 3 m, or change the formula?** One paragraph: the 3 m can be added to
the finished map or in the formula (`HO=3.0`), and the 1 m minimum makes them
differ. A small river carrying 25 m³/s gets 0.5 m from the formula, raised to
1 m by the minimum: `HO=3.0` adds the 3 m before the minimum (3.5 m), adding it
to the finished map adds it after (4 m). Large rivers are above the minimum, so
both ways agree, but most Mekong channels are at the minimum. Changing the
formula would also mean rerunning the map tools, which rewrite the shared map
files.

**3.2 Make the map**
- **Step 1 — edit the script:** `s01-prepare_map.py`, line 19,
  `RIVHGT_INCREMENT_M = 0.0` → `RIVHGT_INCREMENT_M = 3.0`. Nothing more.
- **Step 2 — run the script:** "Save the file, then run the script from the
  Tutorial03 folder:" `python s01-prepare_map.py`; collapsed expected output
  (`[SUCCESS] Wrote …/map_modify/rivhgt_deep.nc`, shape, the two SHA-256
  `[CHECK]` lines, the +3.0 m check).
- **Step 3 — read the output:** the script read the shared map (`SOURCE`) and
  wrote the deeper copy (`OUTPUT`), so the shared map that Control and the
  other tutorials read stays unchanged; show the two lines. Then: like the
  shared map, the new map has 6,566 river cells (`valid`) and 3,034 cells with
  no river (`missing`), and every river cell is 3.0 m deeper.

**Troubleshooting:** Map script asks you to edit the change · Map already exists.

**From the run:** `valid=6566; missing=3034`; the two checksums (from the
script's output).

**Learning Check**
- [ ] "I can describe how I made the Deep Channel map (the line I changed, the
  script I ran, the file it wrote), and how its checks show that only river
  channels changed." → Line 19 to 3.0; `s01-prepare_map.py`;
  `map_modify/rivhgt_deep.nc`; the same 6,566 river cells, each +3.0 m.
- [ ] "I can explain why adding 3 m to the map does not give the same channel
  depths as setting `HO=3.0`." → Where the formula gives less than 1 m, the map
  edit gives 4 m but `HO=3.0` gives less.

### 4. Read the Control experiment

**Role:** show how the changed parameter's file reaches the model.

**Question:** "How does an experiment tell the model which river-depth map to use?"

- "Open `run-experiment.sh` in the Tutorial03 folder. Its experiment settings
  are near the top:" then the excerpt: the Control comment line, `PROJ`,
  `RIVHGT`, `RUNDIR`.
- Two sentences: `PROJ` names the experiment and its output folder,
  `out/control/`; `RIVHGT` names the river-depth file, which the script writes
  into the namelist (the model's list of settings), and the model reads exactly
  that path. All other settings are Tutorial02's Default, run for one year
  (link to Tutorial02 Section 4).
- Do not show the `CRIVHGT` line (the exercise asks for it).

**Find the river-depth line:** "In `run-experiment.sh`, which namelist line
passes `RIVHGT` to the model?" → `CRIVHGT = "$RIVHGT"`, in the `&NMAP` block;
`$MAP_NC` is the shared folder `map/mekong_15min/netcdf/`.

**Learning Check**
- [ ] "I can explain how `run-experiment.sh` tells the model which river-depth
  map to read, using the `RIVHGT` and `CRIVHGT` lines." → `RIVHGT` holds the
  path; the script writes it into `CRIVHGT`, which the model reads.
- [ ] "I can explain why Control and Deep Channel must share the same runoff,
  start, and settings for their difference to show the effect of deeper
  channels." → Then the map is the only difference.

### 5. Create the Deep Channel experiment

**Role:** the learner makes the second experiment by copying and editing.

**Question:** "How do you point a copied experiment at the new map?"

**Idea:** Deep Channel (`deep_channel`) is a copy of the Control script with
two lines changed: its new name sends its results to their own folder, and its
new river-depth file makes the model read the deeper map.

- **Step 1 — copy the Control script:** `cp run-experiment.sh run-deep-channel.sh`.
- **Step 2 — edit the copy:** "Open `run-deep-channel.sh` in your text editor
  and make these changes:" **Required:** 1. Line 19, the experiment's name;
  2. Line 20, the river-depth file. Under item 2: `$SCRIPT_DIR` is the folder
  that holds the script; the model runs inside its own output folder and reads
  the path exactly as written, so the path must start from a fixed folder.
  Then "Save the file."
- **Step 3 — compare the copy with the original:** `diff run-experiment.sh run-deep-channel.sh`.

**Check the result — two changed lines:** "In your comparison:" bullets
"Which lines are shown?", "Is any other line different?". → The `19,20c19,20`
block in full; "Only lines 19 and 20: any other line in your comparison is an
accidental edit, and a missing one is an edit you have not saved."

**Learning Check**
- [ ] "I can tell from my comparison with `run-experiment.sh` whether I made an
  accidental edit." → Only lines 19 and 20 should appear.
- [ ] "I can explain why `RIVHGT` needs `$SCRIPT_DIR` in front of the new map's
  name." → The model runs in its own folder and uses the path as written.

### 6. Run Control and Deep Channel

**Role:** run both, and show from what the model was given that only the
parameter differs.

**Question:** "How can you confirm that the two runs differ only in the
river-depth map?"

- "Run both experiments from the Tutorial03 folder:" `bash s02-run_control.sh`,
  `bash run-deep-channel.sh`; collapsed expected output (the two `[STEP]` and
  two `[SUCCESS]` lines). Then: `s02-run_control.sh` runs `run-experiment.sh`,
  the Control script from Section 4; the `[STEP]` line shows which
  river-depth file each run reads.
- **Find the output folders:** "List `out/`, then list Deep Channel's folder."
  → Commands, then a tree of `out/` with `control/` and `deep_channel/` (the
  namelist, log, four `o_*2000.nc` files, `restart2001010100.nc`, `...`). Two
  folders, one for each `PROJ`, each holding the four outputs for 2000, the
  namelist, the log, and the Restart file written at the end of the year.
- One sentence: as in Tutorial02, each daily value is stamped at the end of its
  day, so 1 January is stamped 2000-01-02 (link to Tutorial02 Section 5).
- **Check the result — what the model was given:** "Each run saved the
  namelist it was given. Compare the two:" `diff` of the two
  `input_cmf_2000.nam`; bullets "Which lines differ?", "Why does each one
  differ?". → The full `diff`; three lines: `CRIVHGT` is the river-depth map,
  `CRESTDIR` and `COUTDIR` the folders for each run's Restart and results; the
  runoff, dates, routing, and outputs are identical.
- **Open question — one-year cold start:** "Both runs start from the same
  artificial river state on 1 January 2000. Why might the first months of 2000
  mix the start-up with the effect of deeper channels?" → From the same start,
  Deep Channel's rivers have more room to fill, so early-year differences
  combine this filling with the change itself; how long the start matters is
  still open.

**Troubleshooting:** Outputs already exist · Required input is missing · A run fails.

**From the run:** run times (43 s, 50 s); `diff` line numbers 42, 48, 68.

**Learning Check**
- [ ] "I can show, from the two runs' namelists, that the river-depth map is
  the only setting the model was given differently." → Only `CRIVHGT`, apart
  from the two folder lines.
- [ ] "I can explain how the two runs keep their results apart, using the
  `COUTDIR` lines in their namelists." → Each `PROJ` becomes its own output
  folder.

### 7. Make the six figures

**Role:** run every analysis script once, in order, and name the analysis
choices. §8–§13 only show and discuss figures.

**Question:** "How do you make the figures that Sections 8–13 read?"

One line: each of the next six sections reads one figure; three scripts make
them all now; you need both runs from Section 6 and the Python environment
switched on.

- **Step 1 — check the runs and choose the sites and flood day:**
  `python a01-analyze_outputs.py --validate-only`, then
  `python a01-analyze_outputs.py`; collapsed expected output. Then: the first
  command checked that the two runs line up (366 days, same grid), so they can
  be compared day by day and cell by cell; the second picked, and saved in
  `analysis/`, three bullets:
  - "**Three sites**: the river cells nearest Vientiane (upstream, where the
    river has one channel), Phnom Penh (where the Mekong starts to split into
    the delta), and Can Tho (in the delta), so the river can be followed from
    upstream to the sea."
  - "**The flood day**: 21 September 2000, the day Control's water level at
    Phnom Penh is highest."
  - "**The delta study area**: the rectangle from 104°E to 108°E and from 8°N
    to 13°N, over the lower Mekong and the delta, where the flooded area is
    added up."

  Then one sentence introducing Tutorial02 Figure 1a (made in Tutorial02 Part
  B; same grid and longitude/latitude axes as the maps in Sections 8–13), the
  image, the caption "*Tutorial02 Figure 1a. Upstream drainage area (km²) of
  each cell, with the Tutorial02 stations marked.*", and: "Vientiane and Can
  Tho are the same model cells as in Tutorial02. Phnom Penh is not marked: its
  cell is the one just south of Prek Kdam's, where the Tonle Sap river joins
  the Mekong." Then the "Provisional" line.
- **Step 2 — downscale the flood day:** `bash s04-downscale_event.sh`;
  collapsed expected output. Then: it spread the flood day's water over a fine
  terrain map for both runs (Section 13 explains it); the first time it also
  builds the downscaling program, and the four `Warning` lines from that build
  do not stop it. **Troubleshooting:** Downscaling asks for the flood day
  first · Downscaler cannot be built.
- **Step 3 — draw the figures:** `python v01-plot_results.py`; collapsed six
  `[SUCCESS] Wrote …/figure/f0N-….png` lines. Then: saved in `figure/`, shown
  in Sections 8–13; compare with the reference figures (link); keep this
  terminal open, because Section 13 asks about the `[CHECK]` lines from Step 2.
  **Troubleshooting:** Maps in different colours from the references.

**From the run:** cells Vientiane (51, 69) 6.1 km, Phnom Penh (60, 94) 9.4 km,
Can Tho (64, 100) 11.3 km; event 2000-09-21; downscaling `valid=3453`,
`assigned=95543`, max 17.5362 m and 16.0039 m.

No Learning Check.

### 8. Analyse the river-depth change

**Role:** show the parameter change on the map: before, after, difference.

**Question:** "Did the map change only the river channels, and by the same amount?"

- "Figure 1 shows the change you made in Section 3:" then Figure 1.
- **Caption:** Channel depth (`rivhgt`, m) of every river cell in the map.
  Left: Control, the original map. Centre: Deep Channel, the map made in
  Section 3. One shared colour scale stopping at about 8.8 m, so deeper
  channels are in its top colour. Right: Deep Channel minus Control (m), from
  −3 m to +3 m. Blank cells are sea or outside the map, so they have no river.
- **Panel-by-panel reading,** kept short, because this figure only confirms the
  change from Section 3 and is not the focus of the tutorial (Clara,
  2026-12-02). Use as written:
  - "In CaMa-Flood, every land cell has one river channel, so the left and
    centre maps colour each whole cell by its channel's depth."
  - "**Left map (Control).** Most channels are at the 1 m minimum (Section 2),
    so most of the land is the lowest colour."
  - "**Centre map (Deep Channel).** Those channels are now 4 m deep, so the land
    turns blue-green. The large rivers look unchanged because the colour scale
    stops at 8.8 m."
  - "**Right map (Deep Channel − Control).** One solid red, at +3 m: every
    channel is 3 m deeper."

  Nothing else: blank cells are in the caption, and where the deepest channels
  are is already in §2.
- **Check the result — small and large rivers:** bullets "A 1 m channel becomes
  4 m deep. How much more water can it hold before it spills onto the
  floodplain?", "The deepest channel goes from 10.85 m to 13.85 m. Why does the
  extra 3 m matter less there?" → Width and length stay the same, so the water
  it holds before it spills grows with depth: the 4 m channel holds four times
  as much; the 13.85 m channel about 28% more, because 3 m is small next to
  10.85 m. 77% of river cells are at 1 m, so the change matters most for them.

**From the run:** colour-scale top about 8.8 m; deepest channel 10.85 m and
13.85 m.

**Learning Check**
- [ ] "On Figure 1, I can explain why every land cell is coloured, not only the
  large rivers." → Every land cell has a river channel, coloured by its depth.
- [ ] "I can explain why the same 3 m deepening matters more for a small river
  than for the Mekong main stem, using the water each channel holds before it
  spills." → Four times as much for 1 m → 4 m; about 28% more for 10.85 m.

### 9. Analyse the four model outputs

**Role:** what each output measures, on the event day, in Control alone.

**Question:** "What does each of the four outputs measure in the river?"

- "Each run wrote four outputs. Discharge is the day's average; the other three
  are the state at the end of the day:" four bold bullets with units:
  discharge (`outflw`, m³/s); channel water depth (`rivdph`, how deep the water
  is above the channel bed, m); water-surface elevation (`sfcelv`, height above
  sea level, m, see the sketch in Section 2); flooded fraction (`fldfrc`, the
  share of each catchment under water, 0 to 1).
- "Figure 2 shows how differently the four outputs describe the same day:"
- **Caption:** Control on the flood day, 21 September 2000, whole model map.
  Top left discharge (m³/s, day average); top right channel water depth (m,
  end of day); bottom left water-surface elevation above sea level (m, end of
  day); bottom right flooded fraction (0 to 1). Each map has its own colour
  scale from its 1st to 99th percentile; flooded fraction 0 to 1. Blank cells
  have no output in this run.
- **Discussion** (one paragraph): the four outputs pick out different parts of
  the river system. Discharge grows downstream because each cell carries the
  water from everything upstream (about 11,000 m³/s at Vientiane, 55,000 m³/s
  at Phnom Penh); the water is deepest along these large rivers. The water-surface elevation mostly shows
  the land's height, because it is measured from sea level (about 5,000 m on
  the high plateau in the north-west to near 0 m at the coast). Flooding is
  concentrated around Tonle Sap lake and in the delta, where the land is low
  and flat, so water that rises above the banks spreads over wide floodplains.
- **Think about it — two kinds of discharge:** lead-in: in Section 2 the map
  tools sized each channel from its long-term mean discharge (`outclm.nc`), but
  discharge (`outflw`) is what the model calculates, and it needs the channel
  sizes to do that. Bullets "How can the channel sizes come from discharge, if
  the model needs the channels before it can calculate discharge?", "How do the
  two discharges differ?" → One paragraph in the order they are made: before
  any run, the map tools add up average runoff along the network from upstream
  (`outclm.nc`) and size the channels from it; then the model uses those
  channels to calculate the daily discharge with water levels, flow speed, and
  floodplains (`outflw`). So deeper channels do not change `outclm.nc`.

**From the run:** discharge at Vientiane and Phnom Penh on the flood day
(`analysis/provisional_timeseries.csv`); water-surface range on the map.

**Learning Check**
- [ ] "I can say which of the four outputs is a daily average and which are
  end-of-day values, and why that matters when they are compared on one day."
- [ ] "I can explain the difference between channel water depth and
  water-surface elevation, using the channel sketch in Section 2." → Depth from
  the bed; surface from sea level.

### 10. Compare the river through time

**Role:** the key relation of the experiment, then the three sites through the
year.

**Question:** "Why does the water not get 3 m deeper when the channel does?" (Clara, 2026-12-02: this is the puzzle of the tutorial. Everyone expects the surface to drop; what needs explaining is that the water depth rises by less than the 3 m added, barely at all upstream. The old question, "Does a deeper channel always mean a higher water surface?", planted the wrong idea.)

- **Explanation**, use as written; it starts from the §3 concept and adds
  nothing harder (Clara, 2026-12-02: "do not add confusing wording"): "A deeper channel lowers the water surface, but not as much as it lowers the bed. The surface is the channel bed plus the water depth (`sfcelv = elevtn − rivhgt + rivdph`): the bed drops 3 m, but the water gets a little deeper, so the surface drops by less than 3 m."
- The three sites' cells, from `analysis/provisional_sites.csv`, as a table:
  Site | Model cell (column, row) | Distance from the city to the cell centre.
- "Figure 3 follows the two runs through the year at the three sites:"
- **Caption:** daily values through 2000 at the cells nearest the three sites,
  upstream to near the sea: Vientiane (top row), Phnom Penh (middle), Can Tho
  (bottom). Left column discharge (m³/s); centre channel water depth (m); right
  water-surface elevation above sea level (m). Blue lines Control, orange Deep
  Channel. Each panel has its own vertical scale.
- **Discussion** (one paragraph): at Vientiane, discharge and water depth are
  almost the same in both runs and the water surface is about 3 m lower all
  year: the river has the same slope and carries the same water, so it flows at
  the same depth and the whole surface drops with the bed. Nearer the sea,
  the water downstream holds the surface up, so the deeper channel fills
  instead: averaged over 2000, the water is 2.4 m deeper at Phnom Penh and
  2.7 m deeper at Can Tho, and the surface drops by only 0.3 m to 0.6 m
  (−0.57 m and −0.26 m). Discharge changes most
  at Can Tho, where more water flows in Deep Channel; Section 12 looks at where
  it comes from.
- **Check the numbers — the three sites on the flood day:** command printing
  water depth, water surface, and discharge for both runs at the three sites,
  each with units, from `analysis/provisional_timeseries.csv` (flood-day row
  `time_coordinate_interval_end == "2000-09-22T00:00:00"`). Question: "On the
  flood day at Phnom Penh:" bullets "How much deeper is the water, and how much
  lower is its surface?", "Does that fit the explanation above?" →
  Output, then: "2.38 m deeper and 0.62 m lower, which fits: the water depth
  went up by less than 3 m, and 2.38 m − 3 m = −0.62 m." At Vientiane,
  discharge and water depth both go down on this day, so the three sites do
  not change in the same way.
- **Open question — site choice:** "Why might choosing a different cell for
  Phnom Penh also change the flood day?" → The flood day is Control's highest
  water level at this cell; a neighbouring cell, possibly on another branch,
  could peak on another day, changing every flood-day result in Sections 9–13;
  which cell is best is still open.

**From the run:** 2000 mean water-depth change +0.09 m (Vientiane), +2.43 m
(Phnom Penh), +2.74 m (Can Tho); flood-day values Vientiane 9.85/8.65 m,
161.71/157.51 m, 11410/9079 m³/s; Phnom Penh 19.95/22.33 m, 12.50/11.88 m,
54900/57347 m³/s; Can Tho 13.12/15.72 m, 2.98/2.58 m, 20106/26653 m³/s.

**Learning Check**
- [ ] "I can explain why the water does not get 3 m deeper when the channel
  does, using `sfcelv = elevtn − rivhgt + rivdph` and Figure 3." → Upstream
  the river carries the same water down the same slope, so it flows at the same
  depth and the surface drops with the bed; near the sea the surface is held up,
  so the channel fills, but by less than 3 m (2.4 m to 2.7 m).
- [ ] "I can explain why the three sites are labelled provisional, and what
  that means for analysing Figure 3." → Picked by a simple rule; the flood day
  depends on the choice.

### 11. Turn flooded fraction into flooded area

**Role:** turn the flood output into an amount that can be added up over the
analysis area, and compare it through the year.

**Question:** "How do you add up flooding over the delta study area?"

Kept short: this section is a step towards comparing the flooding, not the
focus of the tutorial (Clara, 2026-12-02).

- **Explanation**, use as written: "Two flood numbers are easy to mix up:
  flooded fraction, the share of one catchment under water, and flooded area,
  in km². Catchments differ in size, so only areas can be added up: the
  fraction times the catchment area (`ctmare`) gives the flooded area, summed
  over the 210 catchments whose cell centres lie in the delta study area
  (Section 7)."
- "Figure 4 goes from fraction, to area, to the total over the delta study area:"
- **Caption**, use as written: "*Figure 4. Flooding in Control (left) and Deep
  Channel (right). Top row: flooded fraction on the flood day, 21 September
  2000 (0 to 1). Middle row: flooded area of each catchment on that day (km²),
  with slightly different colour scales. The dashed box is the delta study
  area. Bottom: total flooded area in the delta study area for each day of 2000
  (km²); blue is Control and orange is Deep Channel. Blank cells have no output
  in this run.*"
- **Discussion**, one paragraph, use as written: "Deeper channels reduce flooding in the delta study area on almost every day, but only partly: smaller floods now stay in the channel, while larger ones still overflow (on the flood day, 129 catchments are flooded instead of 170). The difference is largest in November and December, after the peak, when Deep Channel's floodplains empty sooner." (Clara, 2026-12-02: the earlier "where Control's floodplain water is deeper than about 3 m, the river still overtops" was a rough rule the run does not support: 129 catchments stay flooded, not the 71 it predicts.)
- **Check the numbers — the delta on the flood day:** "This command prints the
  flooded area in the delta study area on the flood day:" command printing both
  runs' flooded area with units, from `analysis/provisional_flooded_area.csv`.
  → Output; "3,766 km² less flooding in Deep Channel on the flood day."
- **Open question — the edges of the delta study area:** "Why does the
  difference in flooded area depend on where the edges of the delta study area
  are drawn?" → Point first: "The 3,766 km² is the difference for the delta
  study area only, not for the delta as a whole." The edges cut through some
  catchments, each counted in full if its centre is inside and left out if not;
  a different rectangle, or counting only the part inside, adds up a different
  set and gives a different total. "Which rectangle best describes the delta is
  still an open question."

**From the run:** 210 catchments; 170 and 129 flooded catchments on the flood
day (`fldfrc` > 0 at timestamp 2000-09-22 00:00; a catchment is flooded when
its water depth is greater than its channel depth); 38149 km² and 34383 km².

**Learning Check**
- [ ] "I can explain why flooded fraction must be multiplied by `ctmare` before
  it can be added up over the delta study area." → Each fraction is a share of
  a different-sized catchment.
- [ ] "I can explain why a flooded area added up over the delta study area
  should always be given with its rectangle and the cell-centre rule." →
  Another rectangle or rule adds up other catchments.

### 12. Analyse the differences between the two runs

**Role:** where across the basin the change acts, on the event day.

**Question:** "Do deeper channels change the river the same way everywhere?"

- "Figure 5 shows where across the basin the deeper channels change the river:"
- **Caption:** Deep Channel minus Control on 21 September 2000, whole map. Top
  left discharge (m³/s); top right channel water depth (m); bottom left
  water-surface elevation (m); bottom right flooded fraction. Red larger in
  Deep Channel, blue smaller, grey barely changes. Each scale centred on zero
  and stopping at the value on its colour bar, the 98th percentile of the size
  of the differences, so larger differences are in the end colour. Blank cells
  have no output in this run.
- **Discussion** (one paragraph): the same 3 m change affects the river
  differently across the basin. The water surface is lower almost everywhere,
  in 3,394 of the 3,453 cells, because the water depth almost never goes up by
  enough to make up for the lower bed. The water depth goes up most in the flat
  lowlands, where the water level is held up by the water further downstream
  and, in the end, by the sea (as at Can Tho), and hardly changes in the steep
  mountains of the north, where the surface drops with the bed (as at
  Vientiane). Discharge changes in both directions: lower along the Mekong main
  stem below Vientiane, higher on some reaches in the delta (no cause given).
  Flooded fraction falls in patches, mostly in the lowlands and the delta,
  where the deeper channels keep more water in the river.
- **Check the numbers — discharge goes both ways:** command counting cells
  where Deep Channel's discharge is higher and lower, printing the range and
  the colour cap with units, from `analysis/difference_at_event.nc`. →
  "Discharge is lower in about twice as many cells as it is higher"; the
  largest differences, up to 6,547 m³/s, are well beyond the 1,804 m³/s cap,
  so the map shows them in the same end colour.
- **Think about it — where Can Tho's extra water comes from:** "Both runs get
  exactly the same runoff." Command printing each site's yearly mean discharge
  in both runs, with units and percentage change. Question: "Over the year,
  about a quarter more water passes Can Tho in Deep Channel. Where can that
  extra water come from, if no extra runoff was added?" → Not from new water:
  both runs get the same runoff, so in Control this water must reach the sea
  another way, by another branch of the delta; deeper channels change how the
  delta shares its water. Which branch carries less is
  not shown by these three sites and is still open.
- **Open question — the cause of the pattern:** "Why can Figure 5 show where
  discharge changes, but not why it changes there?" → The experiment changes
  the channel depth everywhere at once, not one process at a time, so the maps
  show where the river responds but not which process causes it; still open.

**From the run:** 3,394 of 3,453 cells lower; discharge higher in 1130 cells,
lower in 2140; range −5011 m³/s to 6547 m³/s; cap 1804 m³/s; yearly means
Vientiane 5055/5055 m³/s (+0%), Phnom Penh 17544/17889 m³/s (+2%), Can Tho
9265/11534 m³/s (+24%).

**Learning Check**
- [ ] "On Figure 5, I can describe how the sign of the discharge difference
  changes across the basin, without saying what causes it."
- [ ] "I can explain what the colour cap in Figure 5 hides." → Values beyond
  the cap all show the end colour.
- [ ] "I can explain why Figure 5 shows how the model responds to deeper
  channels, not what deepening the real Mekong's channels would do." → The two
  runs differ only in one map parameter, changed by the same 3 m everywhere
  (§3, §6), and no observations are used (§1). Covers outcome 10.

### 13. Analyse the one-minute flood depth

**Role:** what downscaling adds to the coarse flood result.

**Question:** "What does downscaling add to the coarse flood result?"

- **Explanation** (one paragraph): the model's cells are about 25 km wide, so it
  gives one flood depth per catchment. Downscaling (finer detail from terrain)
  spreads that water over a one-minute (about 2 km) terrain map, so it lies in
  low ground and not on high ground. Its input is the floodplain depth, easy to
  mix up with the water depth: water depth is measured from the channel bed,
  floodplain depth from the bank top. Water only floods once it rises above the
  bank, so floodplain depth = water depth − channel depth
  (`max(rivdph − rivhgt, 0)`), zero while the river stays in its channel.
- "Figure 6 zooms in on the lower Mekong and the delta:"
- **Caption:** floodplain depth (m) on 21 September 2000, spread over the
  one-minute (about 2 km) terrain map of the lower Mekong, Tonle Sap lake, and
  the delta: Control (left), Deep Channel (right), one colour scale. 0 m means
  dry. Light grey pixels are not assigned to any catchment; most are sea.
- **Discussion** (one paragraph): spread over the terrain, the flood follows
  the low ground in both runs: deepest in and around Tonle Sap lake and along
  the Mekong above Phnom Penh, shallower over much of the delta. The two maps
  look alike: mostly the same land floods in both runs. The difference is
  mostly in depth, with shallower flooding above Phnom Penh in Deep Channel.
- **Check the numbers — the deepest pixel:** for each run, the first `[CHECK]`
  line printed in Section 7, Step 2 describes the floodplain depth on the model
  grid, and the second the one-minute result. "From the second `[CHECK]` line
  of each run, how deep is the deepest pixel in each run?" → 17.54 m in Control
  and 16.00 m in Deep Channel, with the same 95,543 of 129,600 pixels assigned.

**From the run:** 17.5362 m, 16.0039 m; 95543 of 129600 pixels.

**Learning Check**
- [ ] "I can explain how `a02-prepare_downscale_input.py` turns channel water
  depth into floodplain depth, and why it never goes below zero."
- [ ] "I can explain what Figure 6 adds to Figure 4, and what it cannot show
  about the model's result." → Where the water lies on fine terrain; not a new
  run.

### 14. Summary and open questions

**Role:** answer the opening question, list open questions, state limits.

**Question:** "What did deeper channels change in the model, and what stays
unresolved?"

- One table, no sentence before it is needed beyond the question: Output | What
  deeper channels did | Figure. Rows: Channel depth (3 m deeper on every river
  channel; 1); Water surface (2.45 m lower on average over 2000; lower in 3,394
  of 3,453 river cells on the flood day; 3, 5); Water depth (deeper at Phnom
  Penh and Can Tho, shallower at Vientiane on the flood day; 3, 5); Discharge
  (2% higher on average over 2000, 494 m³/s to 502 m³/s; lower in 2,140 river
  cells and higher in 1,130 on the flood day; 3, 5); Flooding (flooded fraction
  32% smaller on average over 2000; 3,766 km² less flooded area in the delta
  study area on the flood day; 4); One-minute flood depth (much the same
  pattern, shallower above Phnom Penh; deepest pixel 16.00 m instead of
  17.54 m; 6).
- "Discharge changes the least, and the water surface and flooding the most, so
  a model's channel depths are better checked against water levels or flood
  extent than against discharge alone (Yamazaki 2025)."
- "Open questions:" one bullet per open question, each with its section.
- "These results come from one year, a cold start, and provisional sites, flood
  day, and delta study area, with no observations."
- Further reading: Yamazaki (2025), with DOI: how CaMa-Flood represents channels
  and floodplains, and why channel depth is one of its most uncertain
  parameters. Then "Back to the [top]".

**From the run:** yearly means over all river cells (`analysis/output_summary.csv`):
discharge 494.4/502.2 m³/s; water-surface change −2.45 m; flooded fraction
0.0152/0.0104. Water-surface elevation is given as a change in metres, never
as a percentage: it is measured from sea level, so a percentage would depend on
the land's height.

No Learning Check.

### Appendix pages

In `Tutorial03_Appendices/`:

| Page | Contents | "Read it when you want to know…" |
| --- | --- | --- |
| `figure_scripts.md` | Each analysis or figure script, what it reads and writes, its section | which script makes each figure, what it reads and writes, and which section uses it |
| `reference_figures.md` | The six reference figures, one `##` heading each | what each figure should look like, to check your own |
| `troubleshooting.md` | One `##` heading per problem: Symptom, Likely cause, Fix | what to do if a script stops with a message, or your figures look different |

**Troubleshooting problems,** with the real messages:

| Problem | Message |
| --- | --- |
| Map script asks you to edit the change | `Edit RIVHGT_INCREMENT_M to 3.0 before creating the approved +3 m map.` |
| Map already exists | `Output already exists (use --force to replace)` |
| Outputs already exist | `[ERROR] Outputs already exist in … (use --force …)` |
| Required input is missing | `[ERROR] Required input is missing: <path>` |
| A run fails | `[ERROR] <PROJ> failed; inspect …/console_2000.log` |
| Downscaling asks for the flood day first | `[ERROR] Run a01-analyze_outputs.py first to select the event.` |
| Downscaler cannot be built | `gfortran` missing |
| Maps in different colours from the references | No message; `cmf_colormap` is missing, so the maps use `viridis` |

### Package

- **Learners get:** the scripts (with the increment at `0.0`), the manual, the
  appendix pages, the diagram, the reference figures, and empty `map_modify/`,
  `analysis/`, and `figure/` folders.
- **Learners do not get:** `design/`, the deeper map, the Deep Channel script,
  or any outputs.
- **Git must match the learner start** (R3): `s01-prepare_map.py` committed
  with `RIVHGT_INCREMENT_M = 0.0`; `run-deep-channel.sh`,
  `map_modify/rivhgt_deep.nc`, `analysis/` products, `out/`, and
  `figure/*.png` ignored by `.gitignore`, never committed. *Broken as of
  2026-12-02:* commit `ff99cf72` committed the increment at `3.0` and
  `run-deep-channel.sh`.

### Open items (not for the manual)

- Why the run computes only 3,453 of the 6,566 map cells: most excluded cells
  drain off the map's edge, but not all. Ask the maintainer before explaining it.
- `cmf_colormap` in Clara's Python environment, so the figures match the
  references.
- Proposed questions not in the manual (Clara's choice): *same water, different
  timing* (Vientiane's yearly mean is unchanged but its flood-day discharge
  falls 20%: deeper channels change when water passes); *the flood wave* (less
  floodplain storage, so the Phnom Penh peak is 5% larger and two days
  earlier); *can the water surface ever rise* (in 16 of 3,453 cells on the
  flood day, mostly early in the flood season).

### Background reading

Yamazaki, D. (2025). Advancing global river hydrodynamics simulations by
catchment-based macro-scale floodplain modeling approach. *Geoscience Letters*,
12:72. https://doi.org/10.1186/s40562-025-00452-z

Points used: channel depth cannot be seen in elevation data and is estimated
from empirical relationships (p. 5; §2.1); the water surface is measured from
the outlet's elevation, and surface slope drives the flow (p. 5–6; §2, §10);
discharge has low sensitivity to channel parameters, water levels and flood
extent high (p. 11, Modi et al. 2022; §1, §14); downscaling reprojects depth
onto high-resolution pixels (p. 7; §13); Tonle Sap and delta flooding (p. 10–11).
The figure discussions follow the article's style of discussing each figure's
findings after it.

---

## Part 4 — Changing the experiment

Use this part when the tutorial is rebuilt for a different change: another
amount, another map parameter (for example, channel width or roughness), or
another sensitivity analysis.

### Keep

- **The requirements (R1–R9) first.** The changed experiment must still have:
  learning outcomes that the sections teach and check (R1); a learner action
  that edits a starting file and creates an artifact absent at the start
  (R2, R3); a transferable skill (R4); an observable completion check with real
  output for each action (R5); a complete reference solution in `design/`
  (R6); the learner's own figures, with references kept apart (R7); and the
  plotted data saved (R9). Rewrite the [requirements](#requirements-this-tutorial-must-meet)
  block for the new experiment before any section, and update the registry row.
- Parts 1 and 2 unchanged.
- The section arc and each section's **Role**. The arc teaches one complete
  sensitivity experiment and fits most single-parameter changes:

  | § | Role |
  | --- | --- |
  | 1 | Set-up, the two experiments, the opening question (which output changes most) |
  | 2 | What the parameter means for the water, how the map tools make it, its values, one open question on a default |
  | 3 | Make the changed map as a copy, with one script edit; why this way and not another |
  | 4 | How the parameter's file reaches the model (script setting → namelist) |
  | 5 | Copy the Control script, edit it, check the edit with `diff` |
  | 6 | Run both; show from the namelists that only the parameter differs |
  | 7 | Run the analysis scripts once; name the analysis choices |
  | 8 | The parameter change on the map |
  | 9 | The four outputs on the event day, Control alone |
  | 10 | The key relation of the experiment, then the sites through time |
  | 11 | Flooded fraction → flooded area over the analysis area |
  | 12 | Difference maps on the event day |
  | 13 | Downscaled flood depth |
  | 14 | Summary table, the answer to the opening question, open questions, limits |

- Exercise kinds, Learning Check rules, the explanation rule, the discussion
  rule, and the caption rule.

### Redo

1. **Update `../tutorial_design.md` first** (outcomes, required activities,
   learner start), **then this Part 3**: the requirements block, names, the
   change, what learners change, new terms, figures.
2. **Run the new experiment** from a clean start and record it. Replace every
   **From the run** value; never carry a number over.
3. **Rewrite every figure discussion** from the new figures, by the discussion
   rule. Keep a physical reason only if the new results show it; otherwise give
   the finding without a cause, as §12 does for discharge.
4. **Rewrite the explanations tied to the old parameter** (§2.1 depth formula,
   §3.1 map vs formula, §10 the `sfcelv` relation, §13 floodplain depth) as the
   equivalent for the new parameter, by the explanation rule.
5. **Rewrite each caption** against the new image (colour caps, scales, panels).
6. **Recheck every exercise and Learning Check:** answers from the new run;
   drop any that no longer fits, and any the new discussion answers.
7. **Rename** the experiment and any analysis area everywhere, by the one-name
   rule.
8. **Recheck open questions:** keep only those the new experiment still raises.

### Ask Clara before writing

- The new experiment's short name and `PROJ`.
- The analysis choices: sites, the event-day rule, the analysis area and its name.
- Any section that no longer fits the arc, or a new one it needs.
- Which open questions and Think-about-it questions to keep.

---

## Final check

- [ ] Every learning outcome in the requirements table is taught and has a
  Learning Check in its sections; every required action has its completion
  check with real output.
- [ ] The learner start matches R3 (in Git and in the package), and the
  reference solution is only in `design/`.
- [ ] The registry row in `tutorial_requirements.csv` is reviewed and up to date.
- [ ] Every section has its question, and every figure its sentence before,
  full caption, and discussion.
- [ ] Every number has a unit; dates, not day counts; one name per thing.
- [ ] Every command was run and its expected output is real.
- [ ] Every exercise answer and Learning Check is answerable from its section.
- [ ] Links resolve (manual, appendices, glossary, Tutorial01/02), none into `design/`.
- [ ] The outline, the appendices table, and §14's open-question list match the sections.
