# Manual Design — Tutorial02: Mekong Four-Experiment Comparison

This file holds everything needed to write `../Tutorial_02_Manual_Part_A.md`,
`../Tutorial_02_Manual_Part_B.md`, and their appendix pages. The experiment
itself (scripts, settings, sites, outputs) is defined in
[`../tutorial_design.md`](../tutorial_design.md). The reasons and dates behind
each rule are in [manual_design_history.md](manual_design_history.md).

| Part | What it holds | Changes when the experiment changes? |
| --- | --- | --- |
| [1. Writing rules](#part-1--writing-rules) | How every sentence, step, figure, and check is written | No. The same text is in every tutorial's design; change them together |
| [2. Building blocks](#part-2--building-blocks) | The Markdown pattern of each element | No. The same text is in every tutorial's design |
| [3. Tutorial02](#part-3--tutorial02) | Audience, names, requirements, and each section: role, content, exercises, Learning Checks | Yes |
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
5. The numbers in Part 3 come from the evidence run. Check each against the
   new run; if one differs, use the new value and say so in the generation log.
6. Finish with the [final check](#final-check).

With the same experiments and the same run, this gives the same manual. For
changed experiments, follow Part 4 first.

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
- **Every figure and diagram has a caption,** right below it, including an
  example figure and an explanation diagram. Diagrams are called figures
  ("*Figure N.*"), numbered in one sequence with the other figures.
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
- **Point to the figure in the discussion:** tie each number to the colour,
  line, map, or row that shows it ("No Floodplain (pink line) has sharp
  spikes"). No sentence that only announces what the next sentences show.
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
- **Teaching diagrams.** A hand-made SVG in `sample_figure/`, named by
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

## Part 3 — Tutorial02

### Audience

**Length.** Both parts follow the shared style's length rules (2026-12-02, Clara: "everything needs to be a bit more concise"): one-sentence notes, two-sentence answers, one-paragraph figure discussions (two for Figure 3, the six-site comparison). Every run value and every element a caption must name stay.

Learners who have finished Tutorial01. They can obtain the repository, find
its root, set `cmf_root`, run `s01-setup_fortran.sh` and build with
`make all`, read the user settings of a GOSH script, run a sample experiment
and find its output folder and `log_CaMa.txt`, and edit a script in a text
editor. New to them: the NetCDF-enabled executable, NetCDF map, runoff, and
output files, multi-year runs with Restart handoffs, creating an experiment by
copying and editing a script, Python figures, and comparing model
configurations. Tutorial01 lets learners decline the Python environment;
Tutorial02 needs it, so the manual does not assume `.venv/` exists.

Reuse Tutorial01, do not repeat it: link to it for obtaining the repository,
`ls -lF` markers, the Fortran set-up, and the build. Use only Tutorial01's
tools (`cd`, `pwd`, `ls`, `cat`, `cp`, a text editor), the repository's
Python environment, `diff` (explained at first use), and `grep` (explained in
one sentence at first use, §5). Not `git` or `ncdump`.

### Names used everywhere

| Experiment (`PROJ`) | Script | Output folder | Short name (figure label) | What changes from Default |
| --- | --- | --- | --- | --- |
| `mek_default` | `mek_default.sh` (provided) | `out/mek_default/` | Default | — |
| `mek_nobif` | `mek_nobif.sh` (learner) | `out/mek_nobif/` | No Bifurcation | bifurcation flow off |
| `mek_kine` | `mek_kine.sh` (learner) | `out/mek_kine/` | Kinematic Wave | simpler routing equation, bifurcation off, fixed time step |
| `mek_nofld` | `mek_nofld.sh` (learner) | `out/mek_nofld/` | No Floodplain | as Kinematic Wave, plus floodplain storage off |

- Short name first, `PROJ` in brackets at the first mention in each section;
  headings the same way. A heading or table that gives both counts as the first
  mention. The `PROJ` name alone only for a script, folder, `PROJ` value, or
  header text.
- "The Kinematic Wave experiment" for `mek_kine`; "the Kinematic Wave equation"
  for the equation; never "the Kinematic Wave model".
- Physical switches (`LKINE`, `LPTHOUT`, `LFPLAIN`) change "what the model
  includes"; `LADPSTP` changes "how the time step is chosen" and "does not add
  or remove anything in the river". "Input" means only the map, runoff, and
  input-matrix files, never what a switch changes.
- A run *starts from* a Restart file, which the previous run *wrote*.
- Sites: Vientiane, Ubon Ratchathani (Mun), Stung Treng, Prek Kdam (Tonle
  Sap), My Thuan (Tien), Can Tho (Hau/Bassac); each is one 0.25° model cell,
  not the gauge point (`station_map_locations.csv`).

### Requirements this tutorial must meet

These come from [`../../tutorial_requirements.csv`](../../tutorial_requirements.csv)
(R1–R9) and `../tutorial_design.md` §1. They outrank every other part of this
design: a wording or layout choice that breaks one is wrong. After any change
to this design or the manual, review this tutorial's row in the registry
(`manual_design_check`, `package_check`, `remaining_issues`).

**R1 — Learning outcomes** (`tutorial_design.md` §1; all 13 required), each
taught and checked:

| Outcome | Sections |
| --- | --- |
| 1. Find the map, runoff, input-matrix, experiment, and output folders | A §3, §4, §5 |
| 2. Read the settings in a GOSH script; explain `LKINE`, `LFPLAIN`, `LPTHOUT`, and `LADPSTP` | A §4, §6–§8 |
| 3. Run annual NetCDF runoff, output, and Restart workflows | A §5, §9 |
| 4. Carry model state across annual runs and keep each year's results | A §5 |
| 5. Create independent experiments by copying and editing a script | A §6–§9 |
| 6. Extract discharge at chosen sites and compare experiments | B §5, §6 |
| 7. Compare 2001 patterns of annual maximum daily discharge | B §7 |
| 8. Compare the 2000 spin-up year with 2001–2003, and why the figure cannot show spin-up is complete | B §4 |
| 9. The Mun tributary, Tonle Sap reverse flow, and the delta branches | B §6 |
| 10. Major channels from `uparea` | B §2 |
| 11. Nonlocal `nextxy` links, and why drawn networks look broken | B §2 |
| 12. Cell centres vs outlets; main-channel, channel-bifurcation, overland-bifurcation links | B §3 |
| 13. How `catmxy` pixels build a unit catchment and its outlet | B §3 |

The "By the end" bullets summarise these outcomes; they do not replace them.
The maintainer's three general checks must stay covered: which settings
distinguish the four configurations (A §4, §6–§8); a unique `PROJ` per copy
(A §6–§9); where the figures are and what they compare (B §7 and the
`figure_scripts.md` page).

**R2 — Required learner actions:** copy `mek_default.sh` three times and edit
each copy ([edits](#edits-each-copy-needs)); run all four experiments; run
`v00-visualize_all.sh`; extract one site's discharge (B §5).

**R3 — Missing at the start:** `mek_nobif.sh`, `mek_kine.sh`, `mek_nofld.sh`,
`out/`, and `figure/*.png` (ignored by `.gitignore`).

**R4 — Transferable skill:** create reproducible, isolated CaMa-Flood
experiments by editing model options and project paths.

**R5 — Observable completion,** each with real output in the manual: the
`diff` of each copy (A §6–§8); the per-year and final success messages and the
four `out/` folders (A §5, §9); `v00`'s `[STEP n/4]` and `[SUCCESS]` lines
(B §1).

**R6 — Reference solution** in `design/`: `reference_mek_nobif.sh`,
`reference_mek_kine.sh`, `reference_mek_nofld.sh`; never in the package.

**R7 — Clean package and figures:** Part B shows the learner's own figures from
`figure/`; references stay in `sample_figure/` and on the appendix page.

**R8 — Learner reproduction:** not yet followed by a student from a learner
snapshot.

**R9 — Plotted data saved:** `v02`–`v04` save the plotted data to
`out/analysis/`.

### Edits each copy needs

The scripts are not changed for the tutorial, so the manual teaches every edit
a working copy needs. Line numbers are those of `mek_default.sh`; recheck them
with `diff` whenever it changes.

| Where in the copy | Edit | Status | Reason given to learners |
| --- | --- | --- | --- |
| Header comment (line 2) | Name the new experiment | Recommended | Keeps the file self-describing |
| `PROJ` (line 12) | `mek_nobif`, `mek_kine`, or `mek_nofld` | Required | Sets the output folder; the figure scripts find experiments by these names |
| Switches (lines 17–23) | Values from `tutorial_design.md` §2 | Required | Defines the experiment |
| `CVARSOUT` (line 144, below "User settings end here") | `"outflw,pthflw"` → `"outflw"` | Required when `LPTHOUT=".FALSE."` | `pthflw` exists only with bifurcation on; the model stops if it is requested without it |
| Success message (lines 171–172) | Remove `o_pthflw` from the `printf` lines; keep `YEAR=$NEXT_YEAR` (line 173) | Recommended | Otherwise each year reports a file never written; deleting `YEAR=$NEXT_YEAR` makes the run repeat 2000 forever |

The cleanup `rm -f` line (line 44) is not mentioned. Each section shows the
edits as a numbered **Required:** list (user settings; then the `CVARSOUT`
line in its own step) and a **Recommended:** list (header; success message
with `YEAR=$NEXT_YEAR` shown under it), each in script order, every step
showing its new lines.

### Terms explained at first use

Bracketed gloss at the first use in Part A, and again at the first use in
Part B: routing equation (how water moves downstream); Kinematic Wave (water
always flows downhill); Local Inertial (also uses water-surface slope); time
step (how often it calculates); NetCDF-enabled executable (model program);
NetCDF (a common gridded-data file format); namelist (the model's list of
settings); bifurcation (side channels); reverse flow (water flowing upstream);
Restart (starting state for the next year). Explained in the sentence: `.venv`
(§2.2 only; elsewhere "the Python environment, switched on"), input matrix,
adaptive time step, spin-up, interval-ending timestamp, downstream link,
nonlocal link (Figure 1b's legend and `v01` call it *flexible*; say both names
mean the same), outlet and unit catchment. Every term is also in the shared
glossary.

### Diagrams and figures

- `sample_figure/downstream_links.svg`: cells, centres, downstream and
  nonlocal links, in Figure 1b's symbols (B §2).
- `sample_figure/outlets_bifurcations.svg`: catchments, outlets, main
  channel, channel and overland bifurcations, in Figure 1c's symbols (B §3).

| Figure | File in `figure/` | Script | Section | `width` |
| --- | --- | --- | --- | --- |
| 1a Upstream area | `f01a-upstream_area.png` | `v01` | B §2 | 450 |
| 1b Grid network | `f01b-grid_network.png` | `v01` | B §2 | 450 |
| 1c Outlets and bifurcations | `f01c-outlet_bifurcation.png` | `v01` | B §3 | 450 |
| 1d Delta catchments | `f01d-delta_catchments.png` | `v01` | B §3 | 450 |
| 2 Spin-up comparison | `f02-spinup_comparison.png` | `v02` | B §4 | 750 |
| 3 Discharge comparison | `f03-discharge_comparison.png` | `v03` | B §6 | 750 |
| 4 Annual maximum discharge | `f04-annual_max_discharge.png` | `v04` | B §7 | 100% |

Figures 1a–1d show how the map is stored, so their text explains how to read
them; Figures 2–4 show results, so each is followed by a discussion of its
findings. Figure 1a's caption adds "Made from the river map; no model run is
used."

### Two files, two openings

- **Part A**, `../Tutorial_02_Manual_Part_A.md`, "# Tutorial02 Part A: Run the
  four experiments", sections 1–9. **Part B**,
  `../Tutorial_02_Manual_Part_B.md`, "# Tutorial02 Part B: Draw and read the
  figures", sections 1–8. Each part numbers its own sections; in this file
  "A §N" and "B §N". In learner text, "Section 7" within a part; "[Part A
  Section 9](…)" across parts.
- **Part A opening:** two sentences (run CaMa-Flood v5 over the Mekong for four
  years, 2000–2003, passing the model state from one year to the next; create
  three experiments by copying and editing Default, run all four, compare the
  results in figures). "By the end of Tutorial02 you will be able to:"
  - "Create the three experiments (No Bifurcation, Kinematic Wave, No Floodplain) from the Default script by changing a few settings."
  - "Find where each run reads its river map and runoff, and where it writes its results."
  - "Run all four experiments for 2000–2003."
  - "Read the river-network maps to see how the model links grid cells into rivers."
  - "Compare the experiments: daily discharge at six sites, and the largest daily discharge in 2001 across the basin."
  - "Explain what the results show about the model, and what they can't tell you about the real rivers."

  Then "Tutorial02 has two parts, each with its own section numbers:" and both
  parts as a linked outline of every section; the `## Appendices` block; the
  glossary line; the "simulated" line ("No observed discharge is used; the
  comparisons show how the model responds to its settings, not how accurate it
  is."); the `...` line.
- **Part B opening:** one sentence linking to Part A ("here you make the figures
  yourself and read what they show"), then "In Part B you will:"
  - "Read the river-network maps to see where each cell's water flows next, where it splits into side channels (bifurcations), and which land drains into each cell."
  - "Compare the spin-up year (2000, when the model's rivers are still filling up) with the three years that follow."
  - "Take one site's daily discharge out of the model output, then compare the four experiments' hydrographs (discharge through time) at six sites."
  - "Compare each experiment's largest daily discharge in 2001 across the basin."
  - "Sum up what each comparison shows about the model, and which questions stay open."

  Then the `## Appendices` block, the glossary line, the "simulated" line. The
  `...` line is not repeated. Part A ends with a link to Part B; Part B with a
  link back to Part A.

### Part A

#### A §1. Introduction and Terminal Set-up

**Role:** prerequisites, `cmf_root`, the four experiments.

**Question:** "What does Tutorial02 build on, and what will it compare?"

- Builds on Tutorial01 (link); same checkout. The `pwd` / `cmf_root` block and
  the `cmf_root` line.
- "You will run four experiments of the same Mekong rivers, each with a
  different combination of model settings:" then one bullet per experiment:
  what it is, in plain words, and what comparing it with its neighbour shows
  (Default: Local Inertial (how water moves downstream), side channels,
  floodplains, a shorter time step (how often it calculates) when the water
  moves fast; No Bifurcation; Kinematic Wave (water always flows downhill),
  not expected to represent water flowing backwards in the same way,
  bifurcation off, fixed 10 minutes, so compared with No Bifurcation it shows
  the routing equation and time step together; No Floodplain).
- "You create the last three yourself." Then the table: Experiment (`PROJ`) |
  What changes from Default | Script | Short name (also the Part B figure label).
- Run time from the evidence run, as machine-dependent (about 5 minutes for all
  four); link to `tutorial_design.md`.

No Learning Check.

#### A §2. Check the NetCDF-enabled executable and set up Python

**Role:** what Tutorial02 needs beyond Tutorial01.

**Question:** "What does Tutorial02 need that Tutorial01 did not?"

- Idea: the same executable as Tutorial01, `src_main/MAIN_cmf`, which each run
  script copies into its own folder; it must have been built with NetCDF
  support, which the `Mkinclude` from `s01-setup_fortran.sh` turns on. The
  figures need the Python environment.
- **2.1 Check the executable:** `grep "^DCDF" config/Mkinclude` (the `^`
  keeps only the active line; no output means NetCDF is off); this line turns
  on NetCDF reading and writing when the model is compiled. **Check the result
  — the executable:** `ls -F src_main/MAIN_cmf` (the `*` marks an executable).
  Link to Tutorial01 Section 3 for the build. **Troubleshooting:** Executable
  not found · No NetCDF line in `config/Mkinclude`.
- **2.2 Set up Python:** from the repository root, `bash s02-python_setup.sh`
  (answer `y`, even if you answered `n` in Tutorial01; show the real prompt),
  then `source .venv/bin/activate`; the prompt starts with `(.venv)`. The
  environment must be switched on again in each new terminal. One sentence and
  a link for using an existing environment.

**Learning Check**
- [ ] "I can get a new terminal ready for Tutorial02 (set `cmf_root`, switch on
  the Python environment)." → `cmf_root="$(pwd)"` at the root;
  `source .venv/bin/activate`.
- [ ] "I can say which executable Tutorial02 runs, and which line in
  `config/Mkinclude` lets it read the NetCDF inputs." → `src_main/MAIN_cmf`;
  `DCDF = -DUseCDF_CMF`.

#### A §3. Locate the NetCDF inputs

**Role:** the files the experiment reads.

**Question:** "Which map, runoff, and input-matrix files does this experiment read?"

- Idea: the same `map/mekong_15min/` as Tutorial01, now read as separate NetCDF
  files; runoff is one NetCDF file per calendar year; the runoff-to-map pair is
  still Tutorial01's text/Binary pair.
- **Find the input folders:** the three folders as paths from the script
  (`MAP_NETCDF_DIR`, `RUNOFF_DIR`, the `DIMINFO`/`INPMAT` folder); a few example
  files each; the commands in the answer box. Then one paragraph: the run reads
  nine map files, listed on `Tutorial02_Appendices/map_files.md`; `bifprm.nc`
  lists the bifurcation paths and is read only when bifurcation is switched on.
- **3.1 Runoff:** a short Python loop over `runoff2000.nc`–`runoff2003.nc`
  prints each file's dimensions, shape, units, and first and last time. 2000
  has 366 daily records: a leap year, and the model calendar includes
  29 February.
- **3.2 Runoff-to-map files:** one sentence that the runoff grid (1°, 20 × 30)
  and the river map (0.25°, 80 × 120) do not line up; then one bullet each:
  `diminfo_repo-mek_1deg.txt` describes the pairing; `inpmat_repo-mek_1deg.bin`
  gives each catchment up to four overlapping runoff cells and their areas, used
  every day to turn runoff into water entering the rivers, so without it no
  runoff reaches the rivers; the pair belongs to one map–runoff-grid
  combination, and Tutorial02 reuses Tutorial01's because only the runoff file
  format changed. Then `cat` the descriptor.

**Learning Check**
- [ ] "I can say which runoff files in `inp/repo-mek_1deg/` the four-year run
  uses, and which ones in that folder it does not use." → 2000–2003; not
  1979–1999 or 2004–2010.
- [ ] "I can name the map file that lists the bifurcation paths, and say when
  the model reads it." → `bifprm.nc`; only when bifurcation is switched on.
- [ ] "Using the grid sizes in `diminfo_repo-mek_1deg.txt`, I can explain why
  runoff needs `inpmat_repo-mek_1deg.bin` to reach the river map."

#### A §4. Read the Default experiment

**Role:** where an experiment's settings are, and what each switch controls.

**Question:** "Where are the settings that define an experiment, and what does each switch control?"

- "Open `mek_default.sh`"; the settings learners change are in the user-settings
  block. One sentence into the switch list; the four switches as one bullet
  each, the idea first, then switch and Default value in brackets; `LADPSTP` is
  the numerical one (how the time step is chosen); Local Inertial can simulate
  reverse flow.
- The `RUNDIR` line, and that only `PROJ` changes it; the `CVARSOUT` line (its
  code comment names its two outputs), because A §6 changes it.
- **Open question — timestep:** "Why can a time step that runs without errors
  still give misleading results?" (`DT` explained in plain words first.) → A
  run finishing does not prove the step is stable or accurate; still open.

**Learning Check**
- [ ] "I can find `LKINE`, `LFPLAIN`, `LPTHOUT`, `LADPSTP`, and `CVARSOUT` in
  `mek_default.sh` and give the value of each." → `.FALSE.`, `.TRUE.`,
  `.TRUE.`, `.TRUE.`, `"outflw,pthflw"`.
- [ ] "I can say which of those four switches is a numerical setting (how the
  time step is chosen) rather than a physical one." → `LADPSTP`.
- [ ] "I can explain how `PROJ` decides where an experiment's results go, using
  the `RUNDIR` line." → `RUNDIR="${SCRIPT_DIR}/out/${PROJ}"`.

#### A §5. Run Default for 2000–2003

**Role:** run the provided experiment; how state passes from year to year.

**Question:** "How does a four-year run carry model state from one year to the next?"

- Idea: one model call per calendar year; 2000 is a cold start (no Restart);
  2001–2003 each start from the Restart file the previous year wrote; each
  year's results are kept (`COUTTAG="$YEAR"` shown from the script).
- Run `bash mek_default.sh` from the Tutorial02 folder; collapsed output with
  the per-year and final success messages.
- **Find the output folder:** from `RUNDIR="${SCRIPT_DIR}/out/${PROJ}"` and
  `PROJ="mek_default"`, go there and list it (the clue names `RUNDIR`,
  `SCRIPT_DIR`, and `PROJ`, not the path). → The commands and a tree. Then: the
  four annual output files, the dated Restarts, the year-specific logs; the
  folder also holds `MAIN_cmf`, the script's own copy of Tutorial01's
  executable. A `grep` (explained in one sentence) shows where the 2001 log
  reports reading `restart2001010100.nc`.
- **5.1 Timestamps in the output:** a short Python command prints the first
  and last timestamps of `o_outflw2000.nc`; a daily mean is stamped at the end
  of its day, so 1 January 2000 is stamped 2000-01-02 00:00.

**Learning Check**
- [ ] "I can explain why the 2003 run does not start from scratch, and name the
  file that carries its starting state." → `restart2003010100.nc`, written at
  the end of 2002.
- [ ] "Starting from the repository root, I can go to
  `tutorial/tutorial02-mekong_netcdf_4exp/out/mek_default/` and point to the
  2001 discharge file and the 2001 log." → `o_outflw2001.nc`, `log_CaMa_2001.txt`.
- [ ] "I can say which day the first record of `o_outflw2000.nc` represents, and
  why it is stamped 2000-01-02."

#### A §6. Create the No Bifurcation experiment

**Role:** the first learner-made experiment, with every edit it needs.

**Question:** "What defines a new experiment?"

- Idea: an independent copy of a working script with a new `PROJ` and the
  changed settings; the original stays unchanged so the others can be
  compared with it. Turning bifurcation off also removes its output, so
  `CVARSOUT` must change too.
- **Step 1 — copy the Default script** (`cp`); **Step 2 — edit the copy**
  (Required and Recommended lists; a short **Why this line too?** note under
  the `CVARSOUT` step; "Save the file."); **Step 3 — compare the copy with
  Default** (`diff`, then how to read `<`, `>`, and `12c12`).
- **Check the result — your No Bifurcation edits:** which lines changed, and
  which changes are required. → The full `diff`; lines 2, 12, 19, 144,
  171–172; any other is an accidental edit, a missing one a missed edit.

**Learning Check**
- [ ] "I can tell from my comparison whether I made an accidental edit."
- [ ] "I can say what happens if `pthflw` stays in `CVARSOUT` with
  `LPTHOUT=".FALSE."`, and which file explains why." → The model stops at the
  start of 2000; `out/<PROJ>/log_CaMa.txt`.
- [ ] "I can explain why I make `mek_nobif.sh` as a copy instead of editing
  `mek_default.sh`." → Default must stay unchanged for the comparisons.

#### A §7. Create the Kinematic Wave experiment

**Role:** a second experiment where one change forces others.

**Question:** "How do you change the routing equation, and what else must change with it?"

- Idea: Kinematic Wave changes `LKINE` and, as an approved numerical choice,
  `LADPSTP`; the model stops if Kinematic Wave is combined with bifurcation, so
  `LPTHOUT` must be `.FALSE.`, which again needs the `CVARSOUT` edit. Copied
  from `mek_default.sh`.
- The same three steps and lists as A §6, with every new line shown; do not
  repeat A §6's reasons.
- **Check the result — your Kinematic Wave edits:** the full `diff` (not the
  `rm -f` line). After the box, one sentence: it differs from No Bifurcation
  in both `LKINE` and `LADPSTP`, so that comparison does not isolate the
  routing equation.

**Learning Check**
- [ ] "I can explain why `LPTHOUT` must be `.FALSE.` when `LKINE` is `.TRUE.`."
- [ ] "I can explain why `mek_kine.sh` takes fixed 10-minute steps, using the
  `LADPSTP` line." → Adaptive steps are recommended only for Local Inertial.

#### A §8. Create the No Floodplain experiment

**Role:** a third experiment that isolates one process.

**Question:** "How do you turn off floodplain storage, and what does that change for high water?"

- Idea: the same settings as Kinematic Wave with floodplain storage off
  (`LFPLAIN=.FALSE.`), so comparing the two isolates floodplain storage. In
  `mek_kine`, water that rises above the channel spreads onto floodplain
  storage; in `mek_nofld`, all water stays in the river channel. `LFLDOUT`
  stays `.TRUE.`: it controls water flowing across the floodplain, separate
  from storage.
- The same three steps and lists as A §7. **Check the result — your No
  Floodplain edits:** the full `diff`.

**Learning Check**
- [ ] "I can explain what happens to high water in `mek_kine.sh` that does not
  happen in `mek_nofld.sh`."
- [ ] "I can say what `LFLDOUT` controls and why it stays `.TRUE.` in `mek_nofld`."

#### A §9. Run the three new experiments

**Role:** run the learner's experiments; outputs kept apart.

**Question:** "How do separate experiments keep their results apart?"

- Run `bash mek_nobif.sh`, `bash mek_kine.sh`, `bash mek_nofld.sh`; collapsed
  output. After it: each experiment writes only to its own `out/<PROJ>/`.
- **Check the result — the new output folders:** list `out/`, then one new
  folder. → A tree of `out/` with a few files in `mek_nobif/`, and one
  sentence on why there are no `o_pthflw` files.
- **Troubleshooting:** Run stops in 2000 (forgotten `CVARSOUT` edit; the reason
  is in `log_CaMa.txt`) · Run keeps repeating 2000 (`YEAR=$NEXT_YEAR` deleted;
  stop with Ctrl+C). Each fix says to save the corrected script before running
  it again.
- End: link to Part B.

**Learning Check**
- [ ] "I can list the four experiment folders under `out/` and say which `PROJ`
  created each."
- [ ] "I can explain how the files in `out/mek_nobif/` show that my `CVARSOUT`
  change worked." → `o_outflw` files but no `o_pthflw`.

### Part B

#### B §1. Figure Scripts and Setup

**Role:** make every figure once; later sections only read them.

**Question:** "How do you make the figures that Part B reads?"

- Needs all four experiments (link to Part A Section 9). One block: `pwd`,
  `cmf_root="$(pwd)"`, `source .venv/bin/activate`,
  `cd tutorial/tutorial02-mekong_netcdf_4exp`; then the `cmf_root` line.
- "Then make all seven figures with one command. It runs the four figure
  scripts in turn, each under its own `[STEP n/4]` heading:"
  `bash v00-visualize_all.sh`; collapsed output with the four headings, the key
  lines under each, and `[SUCCESS]`.
- After it: keep the terminal open, because later sections use the printed
  lines (each names its `[STEP n/4]` heading); the figures are saved in
  `figure/` and appear in the sections below, so they stay blank until `v00`
  has run; links to `figure_scripts.md` and `reference_figures.md`.

No Learning Check.

#### B §2. Read the drainage area and river network

**Role:** how the grid stores where rivers are and where water goes.

**Question:** "How does a regular grid store where rivers are and where water goes next?"

- `uparea` is the area of all the land upstream of each cell; it adds up as
  rivers join, so major channels show as lines of large values. Figure 1a.
- `nextxy` records which cell each cell's water flows into next; it names the
  cell, not a direction, so a link can join cells that are not neighbours (a
  nonlocal link). A river traced through the grid can look broken where flow
  jumps to a non-neighbour or the real channel runs between cell centres.
  Figure 1b, then the `downstream_links.svg` diagram (with text between them).
  Link once to "Map files behind Figure 1" on `map_files.md`.
- **Check the result — drainage area at two sites:** on Figure 1a, which has
  more land draining to it, Ubon Ratchathani on the Mun or Stung Treng on the
  Mekong downstream, and how does the map show it? → Stung Treng: a darker
  cell, below where the Mun and other tributaries join (about 638,000 km²
  against 107,000 km²).
- **Check the numbers — nonlocal links:** from the `[STEP 1/4]` lines, how many
  downstream links and how many nonlocal? → 3,150; 128, about 4%.

**Learning Check**
- [ ] "I can explain why the main rivers stand out in Figure 1a, and trace the
  Mekong mainstream on it."
- [ ] "On Figure 1b, I can point to one nonlocal link and say why `nextxy`
  allows it."
- [ ] "Apart from nonlocal links, I can give one reason the river network in
  Figure 1b can look broken." → The real channel can run between cell centres.

#### B §3. Read the outlets, bifurcations and catchments

**Role:** outlets, bifurcation types, and how fine pixels build a catchment.

**Question:** "Where on the map is a unit catchment's outlet, and how do high-resolution pixels build a coarse catchment?"

- A cell centre and its catchment's outlet (`lonlat.nc`) are different places;
  links join outlets. `bifprm.nc` lists the extra bifurcation paths; the rule,
  as a lead-in and two bullets: `width_1` is the width at the river-channel
  level; greater than zero is a channel bifurcation, zero is an overland
  bifurcation (all 305 overland paths in this map are exactly zero). The
  `outlets_bifurcations.svg` diagram, then Figure 1c (the pale background
  colours are river basins, `bsncol.nc`; the legend shows all five). Then
  `catmxy` assigns each one-minute pixel to one coarse cell, so a catchment is
  an irregular group of pixels: Figure 1d.
- **Check the result — bifurcations at My Thuan:** on Figure 1d, how many
  channel bifurcations meet at My Thuan's outlet, and which way do their arrows
  point? → Two (paths 327 and 331), both pointing into it, from the outlets of
  cells (66, 99) and (65, 100); an arrow shows a path's stored direction, from
  one outlet to another.
- **Check the numbers — bifurcation paths and catchments:** from the
  `[STEP 1/4]` lines → 77 channel, 305 overland; 102 catchments in Figure 1d.
- **Open question — outlets and pixels:** whether every outlet lies inside its
  own catchment across the map (143 of 6,507 do not); not to be read as errors
  to correct; still open.

**Learning Check**
- [ ] "On Figure 1c, I can point to a grid-cell center, its outlet, a
  main-channel arrow, a channel bifurcation, and an overland bifurcation."
- [ ] "I can state the `width_1` rule that separates channel from overland
  bifurcations."
- [ ] "On Figure 1d, I can explain why one coarse catchment has an irregular
  shape, using `catmxy`, and say where its outlet comes from."

#### B §4. Compare the spin-up year

**Role:** the cold-start year against the following years.

**Question:** "How does the cold-start year differ from the following years?"

- Idea: 2000 is the cold-start year; its differences from 2001–2003 mix the
  start-up with different runoff. Figure 2.
- **Caption:** Default's daily discharge at the six sites in panel order, on a
  common seasonal axis (29 February left out); the thick dark blue line is
  2000, teal 2001, yellow 2002, red 2003; negative discharge is water flowing
  against the direction stored in the model; each panel has its own vertical
  scale.
- **Discussion** (one paragraph): every year follows the same seasonal
  pattern (low flow January–May, a rise from June, the largest flows
  August–October, a fall in November and December). The spin-up year differs
  most at the start: on 1 January 2000 discharge is zero at every site, because
  the model started with no water in its rivers, while in 2001–2003 the rivers
  still carry the end of the previous flood (about 6,300 m³/s to 7,700 m³/s at
  Can Tho, 2,700 m³/s to 4,000 m³/s at Prek Kdam, where the lake is still
  draining); by May the 2000 flows are close to the later years' at most
  sites, so the start mainly affects the first dry season. At Prek Kdam,
  discharge goes below zero from about June to September every year: when the
  Mekong's water level rises in the wet season, water flows up the Tonle Sap
  river into the lake; from October, as the Mekong's level drops, the lake
  drains back. In the wet season 2000 differs mainly at Ubon Ratchathani, where
  the flood starts about two months earlier and is larger; a start from empty
  rivers can only make the first flows smaller, so this comes from 2000's
  runoff, not from the start.
- **Check the numbers — flood peaks at Stung Treng:** the 2000 and 2002 peaks
  look the same height; a short command reads Stung Treng's largest daily
  discharge per year from `out/analysis/v02_spinup_station_discharge.nc` (one
  sentence: a NetCDF file is read with Python, not a text editor). Which is
  higher? → 2002: 65,402 m³/s against 65,101 m³/s, under 1% apart, so at Stung
  Treng the spin-up year does not stand out.
- **Open question — spin-up:** "Why can't Figure 2 tell you whether one year of
  spin-up was enough?" → It cannot separate the cold start from each year's
  runoff; still open.

**Learning Check**
- [ ] "At one site in Figure 2, I can describe one way the 2000 curve differs
  from 2001–2003." → Any visible difference, without saying why.
- [ ] "I can explain why Figure 2 cannot show whether spin-up is complete."

#### B §5. Extract discharge at one site

**Role:** the hands-on step: take one site's hydrograph out of the output.

**Question:** "How do you get one site's hydrograph out of the model output?"

- Idea: each `o_outflwYYYY.nc` holds discharge for the whole grid; a site's
  hydrograph is the discharge in its cell over time. `station_map_locations.csv`
  (in the Tutorial02 folder) gives each cell two ways: counting from 1, as
  CaMa-Flood does, and from 0, as Python does (Prek Kdam's cell (60, 93) is
  column 59, row 92 in Python). No table of CSV columns.
- **5.1 Prek Kdam's 2001 hydrograph:** a short command extracts 2001 daily
  discharge from Default and one other experiment and prints the first few
  values (with units) and the number of days below zero.
- **Check the numbers — Stung Treng without bifurcation:** a ready command
  comparing the largest 2001 daily discharge in Default and No Bifurcation;
  learners change only the `row, col` line to Stung Treng's values from the CSV
  (row 85, col 63). → 61,770 m³/s and 61,374 m³/s; see that panel in Figure 3.
- **Open question — sites:** "Why might a neighbouring cell give Prek Kdam a
  different hydrograph?" → Each site is one 0.25° cell; still open.

**Learning Check**
- [ ] "I can explain why the CSV gives each site two sets of cell numbers, and
  use the right ones to print Prek Kdam's 2001 discharge."
- [ ] "I can say which of my two extracted experiments shows negative
  discharge, using my own printed counts." → Default, 105 days in 2001;
  Kinematic Wave, 0 days.

#### B §6. Compare discharge at six sites

**Role:** the four experiments at a tributary, the Tonle Sap, and the delta.

**Question:** "How do the four experiments differ at a tributary, the Tonle Sap, and the two delta branches?"

- A compact site table (site, river, what to look at); then: each site is one
  0.25° cell, not the gauge point (Prek Kdam's gauge 104.804°E, 11.821°N
  against its cell centre 104.875°E, 11.875°N). Figure 3, 2001-05-01 to
  2002-03-31.
- **Caption:** the six panels by rows; thick dark blue Default, orange No
  Bifurcation, green Kinematic Wave, pink No Floodplain; each panel has its own
  vertical scale.
- **Discussion** (two paragraphs: upstream; then Prek Kdam and the delta): upstream (Vientiane, Ubon Ratchathani,
  Stung Treng), Default, No Bifurcation, and Kinematic Wave are almost the same,
  so bifurcation and routing matter little there; No Floodplain stands out with
  sharp spikes, because high water cannot spread out and be stored beside the
  river, so each peak passes higher and faster (about 32,000 m³/s at Vientiane,
  against 22,000 m³/s in Default) and discharge drops sooner after the wet
  season. At Prek Kdam, Default and No Bifurcation go below zero from June to
  September: Local Inertial routing (link to Part A Section 4) lets water flow
  up into the lake when the Mekong's level rises, and the lake drains back from
  October; Kinematic Wave and No Floodplain send water one way only, so that
  water goes on to the delta, which is why Kinematic Wave carries much more
  water past Can Tho in the flood season. In the delta, My Thuan's cell drains
  only about 1,900 km² of its own, so it gets most of its water through
  bifurcation paths and only Default carries much there; without bifurcation
  that water stays on the main path through Can Tho, so No Bifurcation's Can
  Tho peak is about twice Default's.
- **Think about it — more water into the lake:** "In Figure 3 above, at Prek
  Kdam, No Bifurcation goes further below zero than Default. Why would closing
  the delta's side channels send more water into Tonle Sap lake?" → With the
  side channels closed, the delta cannot spread the flood over its branches,
  so the water backs up and its level near Phnom Penh rises higher; more of the
  flood is pushed up the Tonle Sap river (in 2001 the flow into the lake reaches
  about 15,000 m³/s in No Bifurcation, against 12,000 m³/s in Default).

**Learning Check**
- [ ] "On Figure 3, I can describe how Ubon Ratchathani (Mun) compares with
  Stung Treng." → A description of visible differences.
- [ ] "On Figure 3, I can explain how bifurcation moves water between My Thuan
  and Can Tho, using Default and No Bifurcation." → Side channels carry water
  into My Thuan and away from Can Tho's path (the discussion).

#### B §7. Compare annual maximum discharge

**Role:** where across the basin each change alters the largest flows.

**Question:** "Where across the basin does each configuration change alter the largest flows?"

- Idea: Figure 4 shows 2001 maximum absolute daily-mean discharge on the grid
  and network, and differences between neighbouring experiments; absolute values
  hide direction, and maxima need not fall on the same day.
- **Caption:** largest daily discharge in 2001, ignoring direction (m³/s,
  logarithmic colour scale; light grey exactly zero, dark grey below 1 m³/s),
  one column per experiment; row 1 on the model grid, row 2 on the river
  network (dashed lines are Default's bifurcations), row 3 the difference
  between neighbouring experiments, left minus right, on main channels only.
- **Discussion** (one paragraph, ending with the line on maxima): rows 1 and 2 look much
  alike: the largest flows are set mostly by how much water each river
  collects, the same in all four, so they follow the main stem and grow
  downstream; the settings change them mainly in the lower Mekong and the delta.
  Row 3: turning bifurcation on lowers the largest flows on the delta's main
  path and the Tonle Sap river and raises them on side branches, because the
  side channels take part of the flood; between No Bifurcation and Kinematic
  Wave, the Tonle Sap river's largest flows are larger with Local Inertial,
  which lets the flood flow up into the lake, while Kinematic Wave sends that
  water downstream (the map's label says "local inertial equation", but
  `LADPSTP` also differs, so it is not a pure comparison); without floodplains
  the largest flows are bigger almost everywhere, because there is nowhere to
  store the flood. Then: each cell's maximum is found separately, so maxima
  need not fall on the same day; white is sea.
- **Check the numbers — largest bifurcation change:** a short command finds,
  within row 3's map area, the main link with the largest Default − No
  Bifurcation change in `out/analysis/v04_annual_max_discharge.nc`; find it on
  row 3. → −23,500 m³/s at 105.50°E, 10.32°N, a delta channel.

**Learning Check**
- [ ] "For each row 3 map in Figure 4, I can name the two experiments it
  compares and the settings that differ." → `LPTHOUT`; `LKINE` and `LADPSTP`;
  `LFPLAIN`.
- [ ] "I can explain why only Default's row 2 panel shows bifurcation lines."
- [ ] "I can explain why Figures 2–4 compare model configurations rather than
  validate the model against real rivers." → No observed discharge is used;
  they compare four settings of the same model.

#### B §8. Summary and open questions

**Role:** what each comparison isolates, and what stays open.

**Question:** "What did each comparison isolate, and what remains unresolved?"

- "The table sums up what each comparison between neighboring experiments
  changed, and what that comparison can isolate:" Comparison | Settings that
  differ | What it isolates (three rows: Default vs No Bifurcation, `LPTHOUT`,
  bifurcation flow; No Bifurcation vs Kinematic Wave, `LKINE` and `LADPSTP`,
  routing equation and time step together, not one alone; Kinematic Wave vs No
  Floodplain, `LFPLAIN`, floodplain storage within Kinematic Wave). Then:
  Default vs Kinematic Wave and Default vs No Floodplain change several settings
  at once.
- "Open questions:" one bullet each, as a question with its section: whether `DT=600` is stable and accurate for
  every configuration; why 143 outlets fall in pixels of another catchment;
  whether one cold-start year is enough spin-up; which cell best represents
  each site; which split of water between the delta branches is right.
- Link back to Part A.

No Learning Check.

### Appendix pages

In `Tutorial02_Appendices/`, listed at the start of both parts:

| Page | Contents |
| --- | --- |
| `map_files.md` | The nine map files the run reads (from A §3); the map files behind each panel of Figure 1 (from B §2) |
| `figure_scripts.md` | The four figure scripts, run by `v00`; which makes each figure; where files are saved; the Part B section that reads each |
| `reference_figures.md` | The seven reference figures from `sample_figure/` |
| `troubleshooting.md` | Executable not found; No NetCDF line in `config/Mkinclude` (A §2.1); Run stops in 2000; Run keeps repeating 2000 (A §9) |

### Package

- **Learners get:** `mek_default.sh`, `v00`–`v04`, `figure_settings.py`,
  `station_csv.py`, `station_map_locations.csv`, the README, both manual files,
  the appendix pages, the diagrams, `sample_figure/`, and an empty `figure/`.
- **Learners do not get:** the three completed scripts, `design/`, `out/`,
  `nohup.out`, or figures in `figure/`.

### Open items (not for the manual)

- Three placeholder outputs: Part B Section 1 (the lines `v00` prints under
  `[STEP 3/4]` and `[STEP 4/4]`) and the troubleshooting page (rebuild output
  for "No NetCDF line"). Capture them from a real run, then remove the
  "Draft status" notes.
- `tutorial_design.md` §1.1 says learners change only the §2 switches; the
  required `CVARSOUT` edit contradicts it. For the maintainer.

---

## Part 4 — Changing the experiment

Use this part when the tutorial is rebuilt with different experiments: other
switches, another period, other sites, or another set of comparisons.

### Keep

- **The requirements (R1–R9) first.** The changed tutorial must still have:
  outcomes the sections teach and check (R1); learner actions that edit a
  starting script and create files absent at the start (R2, R3); a transferable
  skill (R4); an observable completion check with real output for each action
  (R5); complete reference scripts in `design/` (R6); the learner's own figures
  (R7); and the plotted data saved (R9). Rewrite the
  [requirements](#requirements-this-tutorial-must-meet) block before any
  section, and update the registry row.
- Parts 1 and 2 unchanged.
- The arc: Part A (set up → find the inputs → read the provided experiment →
  run it → create each new experiment in its own section, in three steps with
  a `diff` check → run the new ones); Part B (make all figures once → read the
  map figures → compare results, one figure per section, each with a
  discussion → summary of what each comparison isolates).
- Exercise kinds, Learning Check rules, and the explanation, discussion, and
  caption rules.

### Redo

1. **Update `../tutorial_design.md` first** (experiments, outcomes, required
   activities, learner start), **then this Part 3**: requirements, names,
   [edits each copy needs](#edits-each-copy-needs) (recheck every line number
   and every setting that depends on a switch, as `CVARSOUT` does), terms,
   figures.
2. **Run every experiment** from a clean start; replace every number and output.
3. **Rewrite every figure discussion** from the new figures, by the discussion
   rule; give a physical reason only where the results show it.
4. **Rewrite each caption** against the new image.
5. **Recheck the summary table:** which comparisons isolate one setting, and
   which change several.
6. **Recheck every exercise, Learning Check, and open question** against the
   new run.

### Ask Clara before writing

- The experiments' short names and `PROJ` names, and which comparisons matter.
- The sites and the period.
- Any section that no longer fits the arc.

---

## Final check

- [ ] Every learning outcome in the requirements table is taught and has a
  Learning Check in its sections; every required action has its completion
  check with real output.
- [ ] The learner start matches R3 (in Git and in the package), and the
  reference scripts are only in `design/`.
- [ ] The registry row in `tutorial_requirements.csv` is reviewed and up to date.
- [ ] Every section has its question, and every figure its sentence before,
  full caption, and discussion (Figures 2–4) or reading text (Figures 1a–1d).
- [ ] Every number has a unit; dates, not day counts; one name per thing.
- [ ] Every command was run and its expected output is real; no placeholders.
- [ ] Every exercise answer and Learning Check is answerable from its section.
- [ ] Links resolve (both parts, appendices, glossary, Tutorial01), none into
  `design/`; Parts A and B link to each other.
- [ ] Both outlines, the appendices tables, and B §8's open-question list match
  the sections.
