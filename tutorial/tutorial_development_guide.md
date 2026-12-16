# Tutorial Development Guide — Building CaMa-Flood Tutorials with AI Assistance

This guide walks you through building a new CaMa-Flood tutorial, from a rough idea to a learner manual that is ready to share. A researcher works with a Chat AI and a coding agent (Agent AI); the guide says what each one does at every phase, which files each phase produces, and how to check them before you move on.

By the end of this guide you will be able to:

- Turn a tutorial idea into a Tutorial Design that a coding agent can check against the repository.
- Plan what learners will read, do, and check in a Manual Design.
- Have an agent implement and run the workflow, and keep the evidence it produces.
- Write the learner manual from the two designs and that evidence.
- Review and improve the tutorial one change at a time, and record what changed and why.
- Register the tutorial and check what goes into the learner package.

This guide is permanent and tutorial-agnostic. It uses placeholders such as `tutorialNN_<name_of_activity>` instead of a particular experiment, and nothing about a specific tutorial is ever written into it. Each tutorial is built in its own folder from the [tutorial layout](#2-tutorial-layout) and the [templates](#templates) in [`templates/`](templates/). Improving a template changes only tutorials made afterwards; existing tutorials are updated only by a deliberate change to each.

The agent's rules are in this guide: [Section 4](#4-working-with-the-agent) (how it works), [Section 5](#5-writing-style) (how a manual is written), and [Section 6](#6-scripts-runs-and-evidence) (scripts, runs, and evidence). Repository-wide rules (approval, branches, data, commits) are in the root `AGENTS.md`. See [How this guide relates to the shared guides](#how-this-guide-relates-to-the-shared-guides).

## Contents

1. [Overview](#1-overview)
2. [Tutorial layout](#2-tutorial-layout)
3. [Naming rules](#3-naming-rules)
4. [Working with the agent](#4-working-with-the-agent)
5. [Writing style](#5-writing-style)
6. [Scripts, runs, and evidence](#6-scripts-runs-and-evidence)
7. [Phase 0 — Set-up](#phase-0--set-up)
8. [Phase 1 — Tutorial Design](#phase-1--tutorial-design)
9. [Phase 2 — Manual Design](#phase-2--manual-design)
10. [Phase 3 — Implementation](#phase-3--implementation)
11. [Phase 4 — Write the manual](#phase-4--write-the-manual)
12. [Phase 5 — Review and refine](#phase-5--review-and-refine)
13. [Phase 6 — Register and package](#phase-6--register-and-package)
14. [Templates](#templates)
15. [How this guide relates to the shared guides](#how-this-guide-relates-to-the-shared-guides)

## 1. Overview

### Who does what

| Participant | Responsibility |
| --- | --- |
| **Researcher** | Sets the scientific and educational aims, makes scientific decisions, judges results and interpretations, and approves the tutorial. |
| **Chat AI** | Discusses aims and alternatives, finds gaps and contradictions, reviews designs and results, and drafts focused prompts for the agent. |
| **Agent AI** (a coding agent with access to your checkout) | Inspects the real repository, compares proposals with code and data, implements approved work, runs checks, and records evidence. |

The Chat AI cannot see your repository unless you give it files: give it this guide at the start of every phase. The agent can see the repository but does not decide scientific meaning. Every fact that reaches a learner must come from the repository or a recorded run, not from either AI's memory.

### Two guidelines in one guide

- **Tutorial guideline** — [Phase 1](#phase-1--tutorial-design), [Section 6](#6-scripts-runs-and-evidence), and [Phase 3](#phase-3--implementation): what the tutorial design must specify so the AI can write and run the scripts, and how the AI helps the researcher make it detailed enough.
- **Manual guideline** — [Section 5](#5-writing-style), [Phase 2](#phase-2--manual-design), and [Phase 4](#phase-4--write-the-manual): the general rules of a good manual, so each manual design holds only what is specific to its tutorial.

### Phases at a glance

| Phase | Researcher | Chat AI | Agent AI | Output | Gate |
| --- | --- | --- | --- | --- | --- |
| 0 | Gets a checkout and branch; builds the model; sets `cmf_root`; writes the tutorial's row in `tutorial_requirements.csv`; sends the starting prompt | Receives this guide | Reads the rules in Section 4 and the repository rules; reports the branch; reads the tutorial's row | a working checkout | The model builds, the sample runs, and the agent has read the rules |
| 1 | Writes the idea brief; decides scientific choices | Asks questions; drafts the design | Creates the tutorial folder; checks the draft against the repository | `design/tutorialNN_tutorial_design.md` | Every learner task produces something missing at the start, and every open decision is listed |
| 2 | Writes how learners think; decides audience and depth | Proposes teaching order and checks | Checks the plan against the scripts | `design/tutorialNN_manual_design.md` | Every learner task is taught, with its starting file, edit, and completion check |
| 3 | Approves figures; writes findings | Turns the design into one implementation prompt | Implements; runs the workflow from a clean start; reports the run | scripts, `design/solutions/`, report and evidence records, reference figures, findings | The workflow runs from a clean start, and every figure has approved findings backed by evidence |
| 4 | Approves each diagram; follows the manual from a clean start; approves it | Reviews it as a learner | Drafts diagrams for your approval; then writes it from the designs, findings, and evidence | manual, `appendices/`, folder READMEs | Every command and output in the manual was run |
| 5 | Lists problems; approves each change | Finds each problem's source; drafts one focused prompt | Makes one change at a time; reruns what changed | revised files, decision records for content changes | Each content change has a decision record with before and after |
| 6 | Completes the registry row; follows the manual in a learner copy; approves sharing | — | Checks the registry row; gives commands for the learner copy | `tutorial_requirements.csv` row, package check record | The learner copy omits solutions and keeps what learners need |

Each phase ends with a checklist. Do not start the next phase until it is complete or you have recorded why an item is left open. Expect to loop back: a repository check or a run can show that a design needs to change. When it does, change the design first, then the files that depend on it.

## 2. Tutorial layout

Every tutorial is its own folder under `tutorial/`, created in Phase 1 with this layout:

```text
tutorial/tutorialNN_<name_of_activity>/
├── README.md                              # what is in this folder
├── .gitignore                             # what Git must not track
├── tutorialNN_manual.md                   # learner manual: one per tutorial, never split into parts
├── s01_…, a01_…, v01_…                    # learner-facing scripts, in run order (see "Where scripts go")
├── appendices/                            # look-up pages the manual links to
│   ├── README.md
│   ├── tutorialNN_troubleshooting.md
│   ├── tutorialNN_scripts.md              # what each script reads and writes
│   ├── tutorialNN_reference_figures.md    # shows each approved figure with its caption
│   └── reference_figures/                 # approved answer figures (not shown in the manual) and diagrams
│       ├── README.md                      # lists which files are answers and which are diagrams
│       ├── tutorialNN_fig01_<topic>.png   # answers: approved results, not shown in the manual
│       └── tutorialNN_diagram01_<topic>.svg   # diagrams that explain an idea
├── input/                                 # inputs that are not shared repository data
│   ├── README.md
│   └── <type>/                            # added as needed: map/, runoff/, sites/ …
│       └── README.md
├── out/                                   # everything scripts write; only README.md is in Git
│   ├── README.md                          # what each subfolder holds
│   ├── <runname>/                         # one per experiment (PROJ)
│   ├── analysis/
│   └── figures/
└── design/                                # developer-only; excluded from the learner package
    ├── README.md
    ├── tutorialNN_tutorial_design.md      # experiment contract (Phase 1, Template A)
    ├── tutorialNN_manual_design.md        # teaching plan (Phase 2, Template B)
    ├── records/                           # step-by-step development records (Template D)
    │   ├── README.md                      # index: Read first list; Part 1 first draft; Part 2 edits by topic
    │   ├── tutorialNN_<number>_chat_idea_brief.md
    │   ├── …
    │   └── tutorialNN_<number>_evidence_<YYYYMMDD>/   # raw outputs saved from a recorded run
    ├── provided/                          # unchanged copies of scripts and figures the tutorial adapts
    │   └── README.md                      # where each one came from
    └── solutions/                         # complete solutions to the learner's tasks
        ├── README.md
        ├── <solution files>
        └── tutorialNN_reset.sh            # returns the folder to the learner starting state
```

### Where scripts go

- **Scripts learners run** go at the top of the tutorial folder, with a step prefix, numbered in run order: `s01_` (set-up or simulation), `a01_` (analysis), `v01_` (visualization).
- **A script that runs several others** uses `00`, for example `v00_make_all_figures.sh`.
- **Scripts learners create**, such as a copy of a run script for a new experiment, also go at the top, next to the original. List each one in `.gitignore`, as the [learner's files](#the-learners-files) say: it is the learner's answer.
- **Helper files learners do not run directly**, such as shared plot settings or a small Python module, go at the top without a step prefix. The tutorial README marks them "helper, not run directly".
- **Developer-only scripts** — complete solutions and `tutorialNN_reset.sh` — go in `design/solutions/`, never at the top.
- **Originals the tutorial adapts**, such as a script from another tutorial, are kept unchanged in `design/provided/`. See [Reuse, adapt, or create](#reuse-adapt-or-create).

Every learner-facing script:

- finds its files from its own location, not from the folder the learner runs it in, so the same command works from anywhere;
- reads shared data from its shared location (`map/`, `inp/`), reads tutorial inputs from `input/`, and writes only where [Where scripts write](#where-scripts-write) allows;
- if the learner must edit it, is provided in a safe starting state and stops with a clear message until the edit is made;
- does not overwrite earlier results silently: it stops, or needs an explicit option such as `--force`.

### Where scripts write

A script writes to `out/`. This is a recommended default, not an absolute rule ([Principle 3](README.md#3-design-principle-minimize-modifications-outside-the-tutorial-directory) of the tutorial README). The usual exceptions are:

- **A file that is the learner's task,** such as a map the learner's edit produces, is written to `input/<type>/` and listed in `.gitignore`.
- **A maintained map tool that the tutorial teaches,** such as the tool that makes an input matrix for a new runoff dataset, may add new files to `map/`.

Any other change outside the tutorial folder, such as adding parameters to a shared map dataset, needs a technical, scientific, or educational reason. The tutorial design then says which files change and why, how the tutorial's files are told apart, how shared data and other tutorials are protected, and how to reproduce and, where needed, undo the change. The researcher approves it in Phase 1.

Section 5 of the tutorial design names every file written outside `out/`. Nothing it does not name is written there.

### What goes in `input/`

`input/` holds anything the model or scripts read that is not shared repository data.

- **Tutorial inputs** go in a subfolder by type, for example a modified map file in `input/map/` or a modified or cut-down runoff file in `input/runoff/`. A script writes here only a file that is the learner's task.
- **Small provided inputs**, such as a list of sites or a region outline, also go here, for example in `input/sites/`.
- **Never copy shared data** (`map/`, `inp/`) into `input/`. Scripts point to the shared path. Shared data is read-only for a tutorial, unless Section 5 of the tutorial design names a change as [Where scripts write](#where-scripts-write) allows.
- Provided files are in Git and in the learner package. Files the learner creates are not; see [the learner's files](#the-learners-files).

### The learner's files

A file the learner creates, or that a script makes from the learner's edit, is the learner's answer: it is not in Git or in the learner package. Its complete solution in `design/solutions/` is an answer too, and is not in Git either: it stays on the developer's computer. List each in `.gitignore` by its path from the tutorial folder, starting with `/`:

```text
/input/map/<file_the_learner_creates>
/<script_the_learner_creates>.sh
/design/solutions/<solution_file>
```

The reset script and the README in `design/solutions/` stay in Git. Keep a backup of the solution files outside the repository, because Git does not hold them.

### What goes in `out/`

`out/` holds everything a script writes.

- `out/<runname>/` — everything one model run writes: model output, namelists, logs, and restart files. The run script creates it, named after `PROJ`.
- `out/analysis/` — data the `a01_…` scripts calculate, especially comparisons between runs, saved so figures can be redrawn without recalculating.
- `out/figures/` — figures the `v01_…` scripts make; the only result figures the manual shows. `appendices/reference_figures/` holds the approved versions, mentioned once at the start of the manual.
- Other steps get their own folder, for example `out/downscaling/<runname>/`, listed in `out/README.md`.
- Nothing in `out/` is edited by hand. Deleting `out/` and rerunning the scripts must recreate it.
- Only `out/README.md` is in Git and in the learner package.

Section 5 of the tutorial design and `appendices/tutorialNN_scripts.md` list what each script reads and writes, using these folders.

### A README in every folder

Every folder has a short `README.md` so that an AI agent, or a person, can tell what is in it without opening every file. The [tutorial folder template](templates/tutorialNN_name_of_activity/) has one for every folder in the layout. For a folder added later, copy the README of a similar folder in the same tutorial and edit it. Folders created during a run, such as `out/<runname>/`, have no README of their own; `out/README.md` describes them. Update a README in the same change that adds, removes, or renames a file in its folder.

### One tutorial, one manual

A tutorial has one manual, `tutorialNN_manual.md`, and one row in [`tutorial_requirements.csv`](tutorial_requirements.csv). A manual is never split into parts. If the plan is too long for one manual, it becomes two tutorials, each with its own folder, row, and manual; `tutorial_requirements.csv` is where that split is recorded.

### The learner package

| Included | Excluded |
| --- | --- |
| All `README.md` files, `.gitignore`, the manual, the provided scripts and helpers, `appendices/` with `reference_figures/`, provided files in `input/`, `out/README.md`, and the shared [`tutorial/glossary.md`](glossary.md) that every manual links to | `design/` (designs, records, provided originals, reference solutions), files and scripts the learner creates, everything else in `out/` |

## 3. Naming rules

- Folders and files are lowercase, with words joined by `_`. Use only letters, digits, `_`, and `.`: no spaces, hyphens, or parentheses.
- The tutorial folder is `tutorialNN_<name_of_activity>`, named for what learners do, never for a version (`v1`, `new`, `modified`). Versions belong in Git.
- Every Markdown document except `README.md` starts with `tutorialNN_`, so it is recognisable when opened or shared on its own.
- Figures in `appendices/reference_figures/` are `tutorialNN_fig<number>_<topic>` for results learners compare against, and `tutorialNN_diagram<number>_<topic>` for diagrams. In the manual, diagrams are figures too: all figures are numbered in one sequence in the order the manual shows them, and a result file's `<number>` is its figure number in the manual.
- Scripts start with a step prefix instead: `s01_` (set-up or simulation), `a01_` (analysis), `v01_` (visualization), numbered in the order they run.
- Records are `tutorialNN_<number>_<kind>_<topic>.md`. `<number>` is the next free two-digit number in `design/records/README.md`, in the order records are saved, so the first record is `01`. This guide names records by kind and topic, never by number. `<kind>` is `chat`, `prompt`, `report`, `decision`, or `evidence`. A record is a snapshot: never rewrite one; add a new one. The index is the one place that changes: when a new record changes or reverses an earlier one, write the new number in the earlier line's "Replaced by" column, and keep a short "Read first" list at the top of the index of the records that explain the tutorial as it is now. A decision made in conversation is saved as a record when it is applied, not later. The index has two parts: Part 1, the first draft (every record up to the one that approves the manual), and Part 2, the edits after it, grouped by topic (for example content and accuracy, writing style, figures and names, process and folders). Record numbers stay in the order records are saved; only the index groups them. A run log is a `report` record, and a change to the teaching plan is a `decision` record.

## 4. Working with the agent

These rules apply in every phase. The agent reads them at the start of every
session (Step 0.4).

**One step at a time.** The agent works through the guide one step at a time
and re-reads the step before doing it. It ends every reply with
"Next: Step <n> — <who acts>", so work can resume in a new session.

**Where the tutorial stands.** The agent shows the researcher which phase the
tutorial is in: at Step 0.4, when work starts, it shows the seven phases (0 to
6) with one line each on what happens; at the end of every phase, it updates
the "Progress" table in `design/README.md` (done, current, or not started, with
the date and the record that closes the phase) and shows it.

**The researcher's parts.** When a step has a part for the researcher, the
agent does its own part, then stops. It names the step, what it needs, and the
template to fill in, and waits. It never drafts the researcher's parts, not
even as a placeholder.

**Running.** The agent executes and verifies the workflow: the tutorial's
scripts and commands, run in order from a clean start. It saves each
command's output as evidence and reports what it ran, what happened, and every
check that failed or could not be done. It uses a temporary clone when a step
deletes files or could overwrite results worth keeping. The researcher still
approves the figures and follows the finished manual as a learner.

**The registry row.** The tutorial's row in `tutorial_requirements.csv` is the
researcher's outline of the tutorial: what learners do, what they start with,
what they make, and what they should learn. The agent reads it before Phase 1
and uses it as the starting point for the designs. It does not add or change
rows. At the end of every phase, it checks the row against the designs and the
records, and lists any difference. The researcher decides whether to change
the row or the design.

**What the agent reads.**
- This guide, `tutorial/templates/`, `tutorial/AGENTS.md`, the root `AGENTS.md`,
  and `glossary.md`.
- Its own tutorial's row in `tutorial_requirements.csv`, and the column guide
  in `tutorial/README.md` to understand it.
- Repository code and data (`src_main/`, `map/`, `inp/`, `etc/`) when a step
  needs them: the checks in Steps 1.3 and 2.3, and the scripts in Phase 3.
- The `visualization/` folder before making a figure, starting with its
  `README.md` summaries.
- Not other tutorials' manuals, designs, records, or registry rows, unless the
  researcher names one to reuse.

**What the agent may change.** Only files in its tutorial's folder, and new
terms in `glossary.md`. It never edits `tutorial_requirements.csv`,
`src_main/`, `map/`, `inp/`, or another tutorial itself. When it runs the
workflow, the tutorial's scripts write only where Section 5 of the tutorial
design names. It does not commit, push, or create branches.

**Records.** The agent saves each record the guide names and adds one line for
it to `design/records/README.md`: in Part 1 until the manual is approved (4.4),
then in Part 2 under its topic. When the record changes or reverses an earlier
one, it writes the new number in that line's "Replaced by" cell and updates the
"Read first" list. A prompt record holds the exact prompt text, not a summary.

**When the guide is unclear.** If a step is unclear, contradicts another part
of the guide, or does not cover the situation, the agent stops and asks. It
lists the problem under "Guide gaps" in its reply, with the step number. The
researcher keeps these and proposes changes to the guide in Step 5.5.

**One AI in both roles.** If one AI acts as both the Chat AI and the agent, it
starts every reply with [Chat AI] or [Agent AI]. As the Chat AI it uses only
what the researcher gives it, never the repository.

## 5. Writing style

This is how every learner manual is written, and how the parts of a manual design that become manual text are written: section titles, questions, Learning Checks, and names. [Template C](templates/tutorialNN_manual.md) shows the shape of each element; this section says how to write it. Apply it in Phase 2 (planning), Phase 4 (writing), and Phase 5 (review).

### Who reads the manual

- Learners know basic hydrology: discharge, hydrographs, floodplains, how a flood wave travels. What is new to them is how CaMa-Flood represents rivers. Section 1 of the manual design says exactly what they know.
- So there are no definitions of basic hydrology terms, and questions may ask learners to reason hydrologically. Do not ask novice questions or statistics-heavy ones.

### Keep only what is needed

- Keep a sentence only if the learner needs it to act or to read the result, or if it tells them something new about CaMa-Flood.
- Cut: basic hydrology definitions; how ordinary tools work; code that only shows what the output already shows; reassurance and caveats ("yours should be the same"); restatements; explanations given before the learner acts.
- Say each thing once, where the learner uses it. Later sections link back. Two exceptions: the commands and file excerpts a learner types for each copy of a repeated task (the task itself is explained once), and statements the tutorial design says to repeat, such as the note that results are simulated.
- No lead-in that repeats a table, caption, or the answer just above.
- **No step or exercise that only shows again what the learner has just seen.** Examples to cut: comparing the settings files two scripts write after the scripts themselves were compared; opening a script to find a path it prints when it runs; listing a file that the script's own `[SUCCESS]` line names; a Check the numbers exercise that re-prints numbers the discussion just gave. A step or exercise stays only when it adds something: a calculation, a value or file the text does not give, or the answer to the opening question.
- **One idea, one place.** Explain each idea once, in the section whose figure shows it. Other sections refer to that section, or give the idea in one clause. They do not explain it again in a caption, a check answer, a Learning Check, or the summary.
- **Main and secondary ideas.** The main ideas are the core concept and the answer to the opening question. Every other idea is secondary. A secondary idea gets one or two sentences and, if needed, one small table. It gets no chain of numbered causes, no exercise of its own, and no Learning Check.
- Length: sentences of about 20 words or fewer, one idea each. A note after an output: one sentence, two at most. An idea paragraph or an answer: two sentences, three at most. A figure discussion: one paragraph of three to four sentences; two paragraphs only for the figure the tutorial is about.
- Write it, then cut it again: drop words that add nothing ("in order to", "also", "now", "just"), merge sentences that share a subject, and prefer a short word to a long one. Captions keep every element they must name, in as few words as possible.

### Words

- **Hydrology first.** Say what the water or the river does, then name the variable or file. Programming words (array, index, print, values) only in steps and commands.
- **Plain words in explanations, exact names in steps.** In explanations, say what a tool does ("the differences", "the Python environment, switched on"). In editing steps and commands, name every variable, line, and file fully.
- **Where Simplified Technical English (ASD-STE100) applies.**
  - **Use STE in:** steps and commands, editing instructions, troubleshooting pages, captions, and lists of facts (files, settings, outputs). Short sentences (20 words or fewer), one action each, with the condition first.
  - **Use plain English in:** section introductions, discussions after figures, exercise questions and answers, Learning Checks, and the summary. Prefer short everyday words ("about", "twice", "spills") over formal ones ("approximately", "two times", "goes over the bank").
  - **Everywhere:** one term for one thing. One fact or one step of reasoning per sentence, 25 words or fewer.
    - Parallel items (files, outputs, places) become a list.
    - A chain of causes becomes short sentences in order, each linked to the one before with a plain word ("so", "because", "then").
    - A claim and its evidence stay in one sentence ("…, using the diagram").
- **New model or software terms** get a two-to-five-word explanation in brackets the first time ("namelist (the model's list of settings)"). Basic hydrology terms get none. Say what a command name stands for the first time ("`diff`, short for difference").
- **Precise verbs.** A script *writes* a file; a run *reads* a setting; the Python environment is *switched on*; `cmf_root` is *set*.
- **Water level.** "The water level rises/drops", "the water rises above the banks"; not "the river rises/falls".
- **Units after every number,** in text, tables, arithmetic, and printed output: "<value> km² in one experiment, <value> km² in the other", "<value> m³/s to <value> m³/s", "<value> m − <value> m = <value> m". A unit in a label or header is not enough.
- **Dates, not day counts.** Where a figure has calendar dates, give dates ("21 September", "4–6 June"), not "355 of 366 days". Every count says what it counts ("170 flooded catchments").
- **One name per thing,** from the manual design's "Names used throughout". Name each experiment by what makes it different, so the pair reads naturally ("Original Channel" and "Deep Channel"), not by its role ("Control"), and not with a word the tutorial already uses for something else ("Reference" when there are reference figures). In sentences, use the name with "the" ("in the Original Channel"); labels, legends, table cells, and printed output use the name alone. An experiment: its short name first, with the `PROJ` name in brackets at the first mention in each section ("<Short name> (`<proj>`)"), then the short name. An analysis area gets one descriptive name, defined once with its corners and used the same way in text, captions, questions, checks, summary, and appendices. Never "the region".
- **Source first.** Name the file an excerpt comes from in the sentence before it. When the manual explains how the model or a map tool sets a value, show the few lines of the maintained file that set it (for example, a map tool's settings), not only a sentence about it.
- **No real-world comparisons** unless the tutorial design uses observations. Questions are about the model's choices, never "the real gauge". The manual says near the start that all results are simulated, and what Section 6 of the tutorial design says they cannot show.
- **Research** is optional. Cite a paper only when the researcher has checked that it says what the manual credits to it; then cite it in plain words ("research on CaMa-Flood shows…"), with the reference as "Further reading" in the summary. Otherwise the conclusions rest on the run's own numbers, and the manual cites nothing.

### Explaining two things that are easy to mix up

One short paragraph, no table:

1. Name the two things first ("Two depths are easy to mix up: the one you changed and the one the model calculates.").
2. Say which one the learner changed and which one the model calculates.
3. Give one chain of reasons, each sentence following from the last, and end with the rule.
4. Give reasons in physical words ("to make up for the lower bed"), not arithmetic comparisons. Write both names in full every time.

### Steps and commands

- **The manual starts by setting `cmf_root`** (`pwd`, `cmf_root="$(pwd)"`) and a second variable for the tutorial folder, `tNN="${cmf_root}/tutorial/tutorialNN_<name_of_activity>"`, and switching on the Python environment where needed, followed by one line: both exist only in this terminal, so set them again in a new one.
- **Working folder in every command block.** A command block that works in the tutorial folder starts with `cd "${tNN}"`. One that works elsewhere starts with `cd "${cmf_root}"`, then a relative `cd` to the folder it needs.
- **One action per step,** labelled **Step N — verb phrase**. Say what a script did after it runs, read from its output, not before.
- **Editing.** "Open `<file>` in your text editor." No editor names, editor commands, or save keys. After the edits: "Save the file." with no reason. Then "Run the script from the TutorialNN folder:".
- **One edit** is one sentence (line number, old value → new value), then the new line. **Two or more edits** are a numbered **Required:** list in script order, each showing the new line in a code block.
- **Running.** Shell scripts with `bash <script>`, Python scripts with `python <script>`, from their folder.
- **Command blocks** can be copied as they are: no `$` prompt. A command and the output it prints are in separate blocks.
- **Building the model:** `cd "${cmf_root}"`, `cd src_main`, `make all`, then check that `MAIN_cmf` exists or was updated. Learners never start `MAIN_cmf` themselves; the run script starts it with its settings and working folder.
- **Learner tasks:** teach the task; never replace it with a finished file. Show the starting file, the setting or code to change, how the result is used later, and how to check it is done. The complete solution stays in `design/solutions/`.
- **Data before settings:** show the real data first and say what it is for, then the setting that selects it. Use short real excerpts, not long metadata listings. Explain file names, settings, units, and time conventions where the learner meets them, without copying whole specifications.
- **Simple commands** that teach the task: `cat` shows that a script is plain text. No regular expressions just to read a setting.
- **Experiment names:** say once how `PROJ` decides the output folder, and that separate names keep experiments apart.
- **Before and after:** show a change of state when it helps, such as `MAIN_cmf` appearing after the build.
- **Map tools:** check the current v5 map-tool layout before describing one; never point to old paths such as `src_param/`. Do not ask learners to make a map when the tutorial uses one that comes with the repository.
- **Listing a folder:** `pwd`, then `ls -lhF`. Show a few example files as a file tree, with `...` for the rest. Show `diff` results and short program outputs in full.
- **Expected output** comes from a recorded run of the exact command. `...` marks lines left out or parts that differ on each computer; this is explained once, at the start of the manual.
- **Printed numbers** in commands learners run carry their units, and print dates rather than counts of days.
- **Data in a CSV file:** name the file and show the values needed as a small table; do not print it with `cat` or explain how to open it.

### Figures, tables, and diagrams

- **One sentence before** every figure, table, or diagram says what it shows and why it is needed. A heading, caption, or box does not count. Never two figures or diagrams in a row.
- **The learner's own figures** are shown, from `out/figures/`, as `<img src="out/figures/<file>.png" width="…" alt="…">` (width: see "Legible at the size shown" below). They exist only after the learner runs the plotting command, so a figure appears in the manual only once the learner has made it. After the plotting step, one line tells learners to refresh their Markdown preview so the figures appear.
- **Reference figures stay out of sight.** The approved answer figures (`tutorialNN_fig…`) in `appendices/reference_figures/` are never shown or linked in a section, an exercise, or a Learning Check. The manual mentions them once, at the start, in the Appendices table, which links to the appendix page `appendices/tutorialNN_reference_figures.md`. That page shows each approved figure with its caption, as the place to look if a figure is missing or looks different. Explanation diagrams (`tutorialNN_diagram…`) are not answers and are shown where they are used.
- **Every figure and diagram has a caption,** right below it, including an example figure borrowed from another tutorial and an explanation diagram. Diagrams are called figures: "Figure N" in the text, and a caption starting "*Figure N.*", numbered in one sequence with the other figures.
- **Captions** (italic, starting "*Figure N.*") open with a short phrase naming the figure, then say only what the figure itself does not show: how the colour scale is set (shared, own, capped, percentiles), what blank or grey cells are, and what an order of rows or panels means (for example, upstream to downstream). Do not repeat what the figure's titles, labels, units, and legend already show. No map extents in numbers. Check every caption against the image.
- **Discussion after every figure.** Right after the caption, discuss the figure as a research paper discusses its figures: what it shows, with the run's numbers, and the hydrological reason in plain words. Build it only from that figure's findings in the manual design. Do not describe the figure again (the caption does). Remove any exercise or Learning Check the discussion answers.
- **Legible at the size shown, in every figure.** Every figure and diagram must be readable where the manual shows it: all text (titles, axis labels, tick numbers, colour-bar labels, legends, place names) at least about 12 px tall on screen. GitHub shows a manual about 850–900 px wide, narrower than a VS Code preview; judge every figure at the GitHub width.
  - **Figures:** draw them with at least 12 pt text (set once for the whole plotting script) and a 16 pt main title. Choose the width the manual shows from the text, not from how much data the figure holds: a figure drawn W inches wide shows its 12 pt text at about 12 px when it is W × 72 px wide. Show it at `width="<W × 72, rounded>"`, or at `width="100%"` when that is 850 px or more. At that width the whole figure must fit on one screen (about 900 px tall) and be wider than it is tall where the content allows; if it does not, change the layout (for example, maps in one row) instead of shrinking the text. Example: a figure drawn 10 inches wide is shown at `width="700"`; one drawn 13 inches wide at `width="100%"`.
  - **Diagrams** are shown at the width of their SVG `viewBox`, with text of at least 13 px in the SVG.
  - **Check** every figure by viewing it scaled to 870 px wide (as on GitHub) before it is approved: no text too small, no tick labels running into each other, no legend covering data.
- **Maps in their true shape.** CaMa-Flood maps are in geographic coordinates (WGS84 longitude and latitude). Draw each map with the aspect 1 / cos(middle latitude of the map), so a kilometre east–west is as long as a kilometre north–south; never let the layout stretch a map. Maps of the same area in one figure use the same extent and size. Keep the whole figure wide, as it reads at the width of a GitHub page: put tall maps side by side in one row (colour bars below them), not in a grid that makes the figure tall or leaves white space between the maps.
- **Legends that explain themselves.** Put one legend per figure where it covers no data and is clearly tied to what it explains: for lines shared by several graphs, one legend below the graphs with a title that says what it explains ("Lines in the graphs"), long thick sample lines, and a frame. Panel titles must not run into each other; wrap them or move what they share (the date, the name of a difference) into the main title.
- **Colours that mean something.** Use a colour map that shows the thing itself, not plain grey: for example, upstream drainage area on a log scale in a blue–green map, so the rivers stand out. Draw the same quantity in the same colours as earlier tutorials, so learners recognise it. Fixed colours for fixed meanings: one colour per experiment in every graph, and a diverging map centred on zero for every difference.
- **Nothing that adds nothing.** Leave out marks the figure does not need: no numbers on points that already have names, no lines from a map to graphs, no second colour bar when two maps share one scale (give the pair one colour bar).
- **Space where it helps, none where it does not.** Give the figure a white border, a main title clearly larger than the panel titles, and visible space between separate parts (map and graphs, rows of graphs, colour bars and the graph below them). Leave no empty space inside a part: a colour bar sits right under or beside its maps, and maps sit next to each other without gaps. Fit the layout to the content (for example, the map row only as tall as the maps), and look for gaps in the drawn image before approval.
- **Show where each point is.** A figure of values at named points (for example time series at river points) includes its own map of those points, so learners see where each one is. Label each point on the map with the same name as its row or panel of graphs, in a semi-transparent white box so it stays readable over the map. Put the map beside the graphs, on the side away from their y-axis labels, aligned with the top of the graphs. Do not draw lines from the map to the graphs: lines cross when points are close together. Do not borrow a location map from another tutorial; it may not show every point.
- **Point to the figure in the discussion.** Tie each number to what learners see: the colour, line, map, or column that shows it, for example "The water-surface-elevation map is blue almost everywhere: the water surface elevation is lower in 3,394 of the 3,453 cells." Name the colours the script fixes (difference scales, experiment lines). For a colour map that can change between computers, use its place on the colour bar ("the top colour of the colour bar", "the bottom colour"). Say where on the map to look ("around the Tonle Sap lake", "inside the dashed box"). No sentence that only announces what the next sentences show ("X and Y change in the two directions.").
- **Explain the hydrology, from what supports it.** State what the figure shows with the run's numbers, then why the water behaves that way in plain words ("discharge grows downstream because each cell carries the water from everything upstream"). Give a "because" only when the model's own relations (for example, water surface elevation = bed elevation + water depth), other outputs of the same run, or basic hydrology the learners know support it; a cause none of these supports becomes an open question. No rough rules of thumb and no sentence that contradicts itself. Check every number and every "because" against the run before writing it.
- **Let a model relation carry the reason.** When a result follows from a model relation (for example, water surface elevation = bed elevation + water depth), state the relation once and show a small table where the numbers add up. Do not explain the same arithmetic again in words.
- **Numbers that carry meaning.** Where it helps the hydrological reading, turn a change into a ratio or a share ("a 1 m channel made 4 m deep holds four times the water; a 10.85 m channel only about 28 % more").
- **Panel-by-panel reading** only where the figure itself is hard to read (for example, a map of a model parameter, not of a result): one lead sentence, then one bullet per panel in figure order with a bold label ("**Left map (<experiment>).**"), then one line that applies to all. Explain what confuses someone who expects rivers drawn as lines: every land cell has a river channel, colours stop at the end of the scale, what blank cells are.
- **Explanation diagrams.** A simple, plain SVG — straight lines, flat colours, a plain sans-serif font, and no sketch effects or decoration — `appendices/reference_figures/tutorialNN_diagram<number>_<topic>.svg`, shows one idea in the same symbols as the figure it explains, with a sentence before it. It shows no model results.
- **Recalling an earlier figure** is better than drawing a new one when learners already know it and it shows everything the section needs. A location map is the exception: draw the tutorial's own (see "Show where each point is").
- **Show where the places are.** When the manual uses named points or analysis areas, show where they are on the tutorial's own figures (points on the map of the point figure; an analysis area as a dashed box on the maps that use it), and give each point's model cell and its distance from the named place in a small table.
- Learners analyse figures; they are not taught to change them.

### Titles and layout

- **The opening sentence,** right under the manual's title, says in one concise, specific sentence what learners make or change, what is run, and how the results are compared: "In this tutorial you <make or change something specific>, run <what, for which period>, and compare <what> in <how many figures or which outputs>." Name the real thing (the map, the region, the year), not a general topic.
- **The opening question.** Section 1 ends with one or two questions about the tutorial's central result, to keep in mind while working ("Which output changes the most…?"), and says which section answers them; the summary answers them from the figures. It is a question to carry, not a prediction to make.
- **Section titles** tell the learner what the section is for. Decide each section's kind first (Template B, Section 4), then title it by its kind:
  - **Do** — learners act. Title it with the action, as a verb phrase with the specific detail: "Copy and edit the run script", "Run both experiments".
  - **Explain** — the section teaches an idea. Title it with the idea, not the task: "Turn daily values into a yearly mean", not "Calculate the yearly mean".
  - **Read a figure** — title it with what the figure shows about the water, without naming the figure: "Follow the water surface elevation along the river", not "Analyse Figure 3". Do not start every figure title with the same verb.
- A title uses only words the learner already knows. A new term, such as a method name, appears first in the text, where it is explained.
- One section does one job. Running several scripts that teach nothing new is one section, not one per script.
- Keep headings few and short: two to five words. Figures that share a topic (the same day, the same variables, or the same learning outcome) share one read-a-figure section; each figure keeps its own sentence before it and its discussion after it. A do section covers one task from its preparation to its result: preparing an experiment's script and running it are one section, not two. Two sections never answer near-identical questions.
- A file, map, or setting that needs more than a short paragraph is explained in an earlier section than the one where learners change it, ideally the one just before ([Data before settings](#steps-and-commands) covers a short explanation inside a step).
- No "If…", "When…", "Before you start", "Getting started", or "Next steps". Titles do not name the figure.
- Sections `## N. Title`; subsections `### N.M Title`; `### Learning Check` is not numbered. Under the heading of an explain section, a figure section, and the summary, the section's question in bold on its own line; a do section has none, because its title already says what learners do.
- Bullets start with a capital letter.
- **"By the end" bullets:** one short sentence each, starting with a verb, one thing per bullet, ending with a full stop, no semicolons, in the order learners do them.

### Exercises

- **Kinds**, each a bold label on its own line:
  - **Check the result — topic**: checking something just done, or a figure the learner made;
  - **Find …**: going to look for something;
  - **Check the numbers — topic**: testing a figure against printed values;
  - **Think about it — topic**: a reasoning question that has an answer;
  - **Open question — topic**: a question the tutorial cannot settle.
- **Each exercise adds something** the text and captions do not already say; an exercise whose answer a caption gives is cut.
- **How many:** every section that runs commands or explains an idea, and every figure section, has at least one exercise, except the introduction. Add a second only when it adds something different, such as reasoning after a numbers check; never add an exercise to reach a count.
- **Model-choice questions:** where a section explains a map or a setting, ask about the choice behind it, such as a minimum value or another way to make the same change, and what it means for the results. These teach the model better than recall does.
- **Exercise commands are evidence too.** Every command in an exercise (Find, Check the numbers) is planned in the manual design and run in Step 3.3, so its output in the answer comes from a recorded run.
- **Multi-part questions:** a short lead-in ending in a colon, then one bullet per part, each a complete question ending in "?". No bare "Why?" bullets.
- **Answers:** in the collapsed box, any output first, then one paragraph that starts with the direct answer ("Two:", "No:") and gives the reason in one or two sentences.
- **Open questions** ask why: why a model choice was made, why a result depends on it, or why a figure cannot settle it. No yes/no questions with an obvious "not necessarily" answer. The answer gives the reasoning and ends with one plain sentence on what the run cannot settle ("This run does not show which branch carries less."), not "…is still open".
- Questions never ask learners to predict a result, judge accuracy, or compare with real rivers.
- No question or check frames an expected result as a surprise, or suggests the opposite of it. Learners know hydrology: ask about the part that needs the model, which is the real puzzle in Section 2 of the manual design.

### Learning Checks

- One to three per section; at least two in a section with a figure or with two or more exercises. None in the introduction, the figure-making section, or the summary.
- Each tests an idea and names one piece of evidence: "I can explain why …, using …". At least one per section explains why, or what happens to the water.
- Specific (name the file, line, or figure), plain, and direct; no word with two meanings; one idea per check.
- Only what the learner has seen, answerable from that section, and not answered by the line just above it. No recall trivia.
- No predictions, accuracy judgements, or open questions.
- Say the mechanism directly ("how `PROJ` decides where results go"). Write task checks with the steps in brackets. Compare experiments by what the water does. Checks on figures may use the technical terms the section taught.
- Match the depth to the tutorial's learning outcomes. A check does not repeat a command or bring in an idea the section did not teach. If no good check comes from the outcomes and the manual design, improve the manual design instead of inventing a question.

### Where things go

- Look-up material (the scripts table, troubleshooting) goes on appendix pages in `appendices/`, one page per topic. Each page has a title naming its content and a first line linking back to the manual.
- The manual lists the pages under `## Appendices` as a table (**Appendix** | **Read it when you want to know…**), then links to the shared glossary, `tutorial/glossary.md`. There is no glossary per tutorial. A new term goes into the shared glossary in alphabetical order, as one plain sentence with no values that belong to one tutorial; check that an existing definition still fits before reusing it.
- No collapsed "More detail" blocks: remove detail learners do not need, and move look-up detail to an appendix page. The collapsed box is only for exercise answers. Anything a Learning Check needs stays in the manual.
- Troubleshooting in the manual is one line at the end of its subsection. Each problem on the troubleshooting page has **Symptom:**, **Likely cause:**, and **Fix:**, with the real messages.
- The manual never links into `design/`.

## 6. Scripts, runs, and evidence

These rules are for the agent when it checks designs (Steps 1.3 and 2.3), writes scripts (Phase 3), and writes from run output (Phases 3 to 5). They replace `agent_tutorial_development.md` and `agent_manual_authoring.md`, which now only point here.

### The designs decide

- The tutorial design is the contract: the inputs, settings, working folders, outputs, and the check that shows each one is done. Values that belong to one tutorial, such as paths, experiment names, and dates, stay in its tutorial design.
- Before changing anything, read both designs and look at the scripts, model code, data, and existing tools they use.
- The repository shows how the model behaves now; it does not permit a scientific change. Settings, model behaviour, file formats, and interfaces stay as they are unless an approved design changes them.
- Report a conflict, a missing input, or an open scientific decision. Never guess.

### Reuse before writing

- Reuse a maintained tool or workflow where it fits. Do not write a second configuration, a copy of a scientific algorithm, or a general-purpose framework without a clear need.
- Runs use the maintained GOSH script. **Exception:** when reading and editing a GOSH script is what the tutorial teaches, the tutorial may have its own GOSH script with its settings in view. It must give the same results as the maintained sample, the tutorial design says why it is a copy, and it adds no algorithm or framework.
- The model is built with `make all` from `src_main/`. Do not assume the program is missing, and do not change the Makefile's default target.
- **Figures:** before making one, read the `README.md` summaries in [`visualization/`](../visualization/README.md) to find a method that suits the science, and follow the rules that folder gives. Reuse or adapt a method; write a new one only when none fits. A tutorial figure is never published to `visualization/gallery/`.

### Reuse, adapt, or create

Every script and figure in a tutorial is reused, adapted, or new. Follow these steps for each one:

1. **Look** for an existing one in the maintained tools (`etc/`, `visualization/`) and in the scripts of other tutorials (Step 1.3).
2. **Choose** one of the three. The agent proposes; the researcher approves (Step 1.4).

   | Choice | When | What to do with the original |
   | --- | --- | --- |
   | Reuse | it already does the job | run it where it is; do not copy it |
   | Adapt | it does most of the job | copy it unchanged into `design/provided/`, then change a second copy |
   | Create | nothing suitable exists | none; say what was searched |

3. **Copy** the original of everything that is adapted into `design/provided/`, and write its path, Git revision, and date in that folder's README (Step 1.4).
4. **Agree on each figure before any plotting code is written:** its question, panels, map area, dates, colours, and labels (Section 4.3 of the tutorial design). The agent may propose them; the researcher approves them.
5. **Record the origin** of each script and figure in Section 4.4 of the tutorial design: reused, adapted, or new; its source; what changed; and who approved it.

A figure copied from another tutorial is only an example of how a figure can look. The tutorial's own figures are always made from its own run.

### Scripts

These add to [Where scripts go](#where-scripts-go) and [Where scripts write](#where-scripts-write).

- Scripts are simple enough for the learners to read. A tutorial is not a validation framework: do not repeat checks the model already makes.
- Each experiment writes to its own `out/<runname>/`. A rerun may replace that experiment's files, never another experiment's.
- Data a figure plots is saved in `out/analysis/` first, preferably as NetCDF with coordinates, units, period, source files, and how it was processed. The figure is drawn from that file. A layer used only as background, such as elevation, is not saved again. The `R9_visualization_data_saved` column records this.
- Model output and build products stay in places `.gitignore` lists. Git tracks only what the design asks for, such as approved reference figures.
- `tutorialNN_reset.sh` deletes only the generated paths it names, and keeps the learner's settings and inputs.

### Checking a run

The agent runs the workflow ([Section 4](#4-working-with-the-agent)) and checks what it produced.

- Check that each command finished, and check the tutorial's outputs (files, dimensions, records, metadata, and paths) as closely as the risk needs.
- Check that experiments are kept apart: put an unrelated file beside the experiment's output folder, run and reset the experiment, and check that the file and the shared inputs are still there. Do this in a temporary clone when the reset deletes files.
- A run that finishes does not show that the science is right. Do not invent tolerances, and do not call results correct because the run worked.
- Record commands, environment, evidence, limits, and every check that failed or could not be done, in report and evidence records. Never report a check as passed that was not run.
- Keep the model's log files while the manual is written, and say which log is the authoritative one.

### Facts in the manual

- Check every command, path, file name, setting, data format, unit, and output description in the manual against the repository and the evidence records.
- Commands and their output come from a recorded run of the exact command ([Steps and commands](#steps-and-commands)). Never invent terminal output, file listings, file names, sizes, dates, figures, or results.
- Keep terminal output and the model's log files apart, and say which is authoritative.
- An interactive set-up step shows the real prompt, the answer to give, what then happens, and what to do when a check fails, all from a recorded run, never from reading the code.
- Keep apart what was checked, what the design intends, what is interpretation, and what is still open. Add no scientific conclusion or aim that the approved design does not have.
- Where and how the tutorial was tested (Git revision, environment, commands) goes in a report record, not in the manual. A check on the development branch is not a check of the learner package.
- When teaching content changes, change the manual design first, then the manual.
- Check links and Markdown structure, and look at the rendered page when a renderer is available.

### Status values

Registry check columns use only `PASS`, `PARTIAL`, `FAIL`, or `NOT_REVIEWED`. A planned package or a learner run that has not happened is never `PASS`. There is no tutorial package assembler, and the v4 `doc/make_package.sh` is not one: the package check uses a temporary learner copy ([Phase 6](#phase-6--register-and-package)) and stays `PARTIAL`.

### Tutorials made before this guide

They keep their own layout until each is converted: `tutorial_design.md` and `design/manual_design.md` for the designs, `sample_figure/` and `figure/` for the figure folders, and a reset script only where a run needs one.

## Phase 0 — Set-up

In this phase you prepare the repository, the model, and the two AIs, once, before any tutorial work. The set-up itself is documented elsewhere in the repository; this phase links to it and adds only what tutorial work needs.

By the end of Phase 0 you will have:

- A checkout of the repository on a branch for your tutorial.
- A model that builds and a short sample that runs.
- `cmf_root` set in your terminal.
- The tutorial's name and its row in `tutorial_requirements.csv`, written by you.
- A Chat AI that has this guide, and an agent that has read the rules in [Section 4](#4-working-with-the-agent) and your row.

| Step | Who leads | Produces |
| --- | --- | --- |
| [0.1 Get a checkout and a branch](#01-get-a-checkout-and-a-branch) | Researcher | a checkout on your tutorial branch |
| [0.2 Build the model and run the sample](#02-build-the-model-and-run-the-sample) | Researcher | a built model and a sample run |
| [0.3 Set `cmf_root`](#03-set-cmf_root) | Researcher | `cmf_root` in your terminal |
| [0.4 Prepare the two AIs](#04-prepare-the-two-ais) | Researcher | the tutorial's row; the agent's report of the branch and rules |

Phase 0 makes no records: the tutorial folder, and its `design/records/`, are created in Phase 1.

### 0.1 Get a checkout and a branch

Clone the repository, or a fork of it, as [`CONTRIBUTING.md`](../CONTRIBUTING.md) describes, and use one branch for the whole tutorial. Create and switch branches yourself: the [root `AGENTS.md`](../AGENTS.md) does not let an agent create or switch branches without approval.

```bash
git branch --show-current
git status --short
```

The first command prints your tutorial branch. The second prints nothing if the checkout has no uncommitted changes.

### 0.2 Build the model and run the sample

Follow "Getting Started for Developers" in the [root `README.md`](../README.md): it checks the compiler, prepares the Python environment, builds the model, and runs a short Mekong sample. The [build guide](../config/README.md) and the [Python guide](../docs/python_environment.md) cover problems with either.

The set-up is complete when the build ends without an error, `src_main/MAIN_cmf` exists, and the sample run writes its output under `gosh_test/out/`:

```bash
ls -l src_main/MAIN_cmf
ls gosh_test/out/
```

Switch on the Python environment in every new terminal before running tutorial scripts:

```bash
source .venv/bin/activate
```

### 0.3 Set `cmf_root`

Every command in this guide starts from the repository root, stored in `cmf_root`. At the repository root, run:

```bash
pwd
cmf_root="$(pwd)"
```

`cmf_root` is the repository root. It exists only in the terminal where you set it: set it again in every new terminal.

### 0.4 Prepare the two AIs

**Step 1 — name the tutorial and write its row**

Choose `NN`, the next free tutorial number in [`tutorial_requirements.csv`](tutorial_requirements.csv), and `<name_of_activity>`: a few lowercase words joined by `_` that say what learners do, not a version (no `v1`, `new`, or `modified`); see the [naming rules](#3-naming-rules). Both stay fixed for the rest of the work.

Add the tutorial's row to `tutorial_requirements.csv` yourself, following the column guide in the [tutorial README](README.md). Fill the educational-design columns in your own words: what learners do, what they start with, what is missing at the start, what they make, the skill they can reuse, and the result you expect. Set every R-column and check column to `NOT_REVIEWED`. The agent reads this row before Phase 1 and never changes it ([Section 4](#4-working-with-the-agent)).

**Step 2 — the Chat AI**

The Chat AI cannot see your repository. Give it this guide at the start of every phase, with the files that phase names. If one AI does both jobs, see "One AI in both roles" in [Section 4](#4-working-with-the-agent).

**Step 3 — the agent**

Open the agent in your checkout. Fill in this starting prompt and send it as the first message of the session:

```text
I am building tutorial/tutorialNN_<name_of_activity>/ with
tutorial/tutorial_development_guide.md. You are the Agent AI. Follow the rules
in Section 4 "Working with the agent".

Chat AI: <choose one line and delete the other>
- I talk to a Chat AI in a separate window. I will paste its answers here.
- You also do the Chat AI's job.

What I have already done:
- Step 0.1: I have a copy of the repository, and I am on my tutorial branch.
- Step 0.2: the model builds, and the sample run works.
- Step 0.3: cmf_root is set in my terminal.
- I have written this tutorial's row in tutorial_requirements.csv.

Existing tools to reuse: <tool and folder, or "none">.

Start with Step 0.4: tell me the branch, whether there are unsaved changes,
and the rules that limit you; list the files in tutorial/templates/; show me
the seven phases and where we are. Then read the tutorial's row and go to
Step 1.1.
```

**Check the result — the agent's reply**

- Does the agent report the branch you created in 0.1?
- Does it say it will not commit, push, create branches, or change `tutorial_requirements.csv`?
- Does its reply end with "Next: Step 1.1 — …"?

<details>
<summary>Check your answer</summary>

A different branch means the agent is working in another checkout or folder: open it in the right one before Phase 1. If the agent does not mention the commit, branch, and registry rules, it has not read Section 4 and `AGENTS.md`; ask it to, before it touches any file. A reply without a "Next:" line means it is not following Section 4.

</details>

### Phase 0 checklist

- [ ] You are on your tutorial branch, and the checkout has no unrelated uncommitted changes.
- [ ] The model builds, `src_main/MAIN_cmf` exists, and the sample run wrote its output.
- [ ] The Python environment is switched on, and `cmf_root` is set in your terminal.
- [ ] The tutorial's row is in `tutorial_requirements.csv`, written by you.
- [ ] The Chat AI has this guide, and the agent has read Section 4 and the repository's rules, and reported the branch.

### Phase 0 common problems

| Problem | What to do |
| --- | --- |
| The build stops at the compiler or NetCDF | Follow the [build guide](../config/README.md); the setup helper only diagnoses and never changes `config/Mkinclude` for you |
| A Python script cannot find a package | Switch on the environment with `source .venv/bin/activate`, or see the [Python guide](../docs/python_environment.md) |
| A command fails with a path under `/` instead of the repository | `cmf_root` is not set in this terminal; set it again (0.3) |
| The agent wants to create a branch | Create it yourself (0.1); agents do not create branches without approval |
| The agent offers to fill in the registry row | Write it yourself (0.4); the agent only checks it |

## Phase 1 — Tutorial Design

In this phase you turn a tutorial idea into `tutorialNN_tutorial_design.md`: the contract that says what experiment is run, what learners must do themselves, what they should learn, and which decisions are still open. Nothing is implemented yet.

By the end of Phase 1 you will have:

- An idea brief that records what the researcher wants, in their own words.
- A Tutorial Design drafted with a Chat AI and checked against the repository by an agent.
- A list of decisions that only the researcher can make, each marked as blocking or not.
- The tutorial's folder and file names, fixed for the rest of the work.

| Step | Who leads | Produces |
| --- | --- | --- |
| [1.1 Write the idea brief](#11-write-the-idea-brief) | Researcher | `design/records/tutorialNN_<number>_chat_idea_brief.md` |
| [1.2 Draft the design with Chat AI](#12-draft-the-design-with-chat-ai) | Chat AI | `design/records/tutorialNN_<number>_chat_design_discussion.md`, first draft of `tutorialNN_tutorial_design.md` |
| [1.3 Check the draft against the repository](#13-check-the-draft-against-the-repository) | Agent AI | `tutorialNN_<number>_prompt_design_check.md`, `tutorialNN_<number>_report_design_check.md`, revised `tutorialNN_tutorial_design.md` |
| [1.4 Review and settle decisions](#14-review-and-settle-decisions) | Researcher | `tutorialNN_<number>_decision_design_review.md`, approved `tutorialNN_tutorial_design.md` |
| [1.5 Check the registry row](#15-check-the-registry-row) | Agent AI checks; researcher decides | a list of differences; your updated row |

Prompts below use `<angle brackets>` for what you fill in. Copy a prompt, replace every placeholder, and delete lines that do not apply. Before you start, complete [Phase 0 — Set-up](#phase-0--set-up).

### 1.1 Write the idea brief

**What do you want learners to be able to do that they cannot do now?**

Write the idea before you talk to any AI. A brief in your own words keeps the scientific intent fixed when the AI suggests alternatives later. It does not need to be complete; say what is undecided.

**Step 1 — create the tutorial folder**

Use the `NN` and `<name_of_activity>` you chose in [0.4](#04-prepare-the-two-ais). Ask the agent:

```text
Copy tutorial/templates/tutorialNN_name_of_activity/ to
tutorial/tutorialNN_<name_of_activity>/, including .gitignore. In the copy,
replace NN and <name_of_activity> everywhere, and leave the other placeholders
for later phases. Do not create any other file. Show me the folder tree when done.
```

The records README is the index: each record takes the next free number in it, and you add one line to it each time you save a record. Until the manual is approved (4.4), every line goes in Part 1, the first draft.

**Step 2 — fill in the brief**

Save this as `design/records/tutorialNN_<number>_chat_idea_brief.md`:

```text
# Idea brief: <working title>

Learners: <who they are, and which tutorials or skills they already have>
Theme: <one sentence: what learners will try for themselves>

What learners do themselves (at least one):
- <an edit, a new script, a new input file, a choice they must make>

Experiment(s):
- <what is run, which region/map, which period, what differs between runs>

Results and figures I want them to see:
- <variable or figure> — <the question it answers>

Questions the tutorial should examine (expectations, not guaranteed results):
- <e.g. "Does X increase when Y changes?">

Research to cite (optional): <a paper you have checked, and what in it the summary may credit to it>
Constraints: <run time, data that must stay unchanged, data size>
Scripts or figures to reuse or adapt: <file and folder, or "none known">
How the figures should look (optional): <panels, map area, colours, labels>
Undecided: <anything you have not decided yet>

If anything is ambiguous, ask me rather than deciding for me.
```

**Check the result — your brief**

Read your brief and answer:

- Does it name at least one thing learners make or change, not only run?
- Are your expectations written as questions, not as results the tutorial must show?

<details>
<summary>Check your answer</summary>

If learners only run prepared scripts, the tutorial fails the learner-task principle in the [tutorial README](README.md); add a task before continuing. If an expectation is written as a result ("deeper X gives higher Y"), rewrite it as a question: the runs may not agree, and the tutorial must not be designed to force an answer.

</details>

### 1.2 Draft the design with Chat AI

**What is still ambiguous, and what has the researcher already decided?**

The Chat AI's first job is to ask questions, not to write. Keep the discussion going until the decided and undecided items are clear, then ask for a draft that follows Template A.

**Step 1 — start the discussion**

Give the Chat AI your brief, this guide, [Template A](templates/tutorialNN_tutorial_design.md), and the [tutorial README](README.md), then send:

```text
I am designing a CaMa-Flood v5 tutorial. My idea brief is attached, with the
tutorial principles and the Tutorial Development Guide.

Before drafting anything:
1. List what I have decided and what is still undecided or ambiguous.
2. Ask me the questions you need answered, most important first.
3. Point out any part of the brief that conflicts with the tutorial principles,
   especially the rule that learners must create or change something themselves.

Do not choose scientific settings (regions, sites, dates, thresholds,
parameter values) for me. Offer options with trade-offs instead.
```

Answer the questions. Repeat until the Chat AI's list of undecided items contains only things you are content to leave open for the repository check.

**Step 2 — ask for the draft**

```text
Draft design/tutorialNN_tutorial_design.md for tutorial/tutorialNN_<name_of_activity>/ using
the attached Template A (tutorialNN_tutorial_design.md). Keep every section heading. For every statement about files,
paths, variables, settings, or model behaviour, mark it "Not verified" — the
repository check comes next. Put every open question in Appendix A.2 and mark
whether it blocks implementation.
```

**Step 3 — record the discussion**

Save a short summary (not the full transcript) as `design/records/tutorialNN_<number>_chat_design_discussion.md`: the questions asked, your answers, and the options you rejected and why. Save the draft as `design/tutorialNN_tutorial_design.md`.

**Check the result — the draft**

- Does every learning outcome have a learner activity and a completion check in Section 1?
- Is every scientific choice you made recorded as a researcher decision?

<details>
<summary>Check your answer</summary>

An outcome with no activity or check cannot be taught or assessed: remove it, or add the activity. A scientific choice that appears only in the chat will be lost; add it to Section 2 or Appendix A.2 now.

</details>

### 1.3 Check the draft against the repository

**Which parts of the draft are true of the actual repository?**

The Chat AI drafted from what you told it. The agent now inspects the real code, data, and scripts and corrects the technical details, without changing your scientific decisions or implementing anything.

**Step 1 — send the agent the review prompt**

Save the filled-in prompt as `design/records/tutorialNN_<number>_prompt_design_check.md`, then send it:

```text
Task: check and revise the Tutorial Design for tutorial/tutorialNN_<name_of_activity>/
against the current repository. Do not implement the tutorial.

Read first:
- tutorial/tutorialNN_<name_of_activity>/design/tutorialNN_tutorial_design.md (the draft)
- tutorial/tutorialNN_<name_of_activity>/design/records/tutorialNN_<number>_chat_idea_brief.md and
  tutorialNN_<number>_chat_design_discussion.md (the reasons for the decisions)
- tutorial/tutorial_development_guide.md (layout, naming rules, Section 6
  "Scripts, runs, and evidence") and
  tutorial/templates/tutorialNN_tutorial_design.md (Template A)
- tutorial/README.md (the registry column guide) and the root AGENTS.md

Researcher decisions — keep these unchanged; report a contradiction instead
of working around it:
- <decision 1>
- <decision 2>

Investigate, at least:
- Inputs: <map, runoff, other data> — paths, format, variables, units, missing
  values, and which files are shared (read-only, unless the design names a
  change to them).
- Configuration: how a run selects <the setting or file the experiment changes>,
  and which existing script or workflow the tutorial should reuse.
- Outputs: <variables> — units, whether each is an interval mean or a snapshot,
  time-coordinate convention, and missing values.
- Tools: existing scripts for <analysis/plotting/post-processing steps>; do not
  propose writing a new tool where one exists.
- Scripts and figures: for each one, propose reuse, adapt, or create, as "Reuse,
  adapt, or create" in Section 6 of the guide says, and fill in Section 4.4 of
  the design. Do not copy any file yet.
- Figure look: in Section 4.3, list what is still missing for each figure
  (panels, map area, dates, colours, labels). Mark your suggestions Proposed.
- Learner tasks: whether each can start from a file present in the repository
  and produce a file absent at the start.

Read the README.md in each tutorial folder first; it lists what the folder holds.
Revise tutorialNN_tutorial_design.md in place. Keep the template's headings. Mark every
technical statement as one of:
- Verified — give the file, function, variable, or setting that shows it
- Proposed — an implementable choice not yet approved
- Researcher decision needed — the repository cannot settle it
- Blocked — a file, tool, or behaviour you could not inspect or run

Do not choose <sites / regions / dates / thresholds> yourself: list options with
trade-offs in Appendix A.2. Do not run simulations, create data or figures,
change model source code, commit, or push.

Reply with: the files you inspected; the main corrections to the draft; the
researcher decisions still needed, blocking ones first; and a proposed list of
small implementation tasks for Phase 3.
```

**Step 2 — save the agent's reply**

Save the reply as `design/records/tutorialNN_<number>_report_design_check.md`. Look at the change the agent made to the design:

```bash
cd "${cmf_root}"
git diff -- tutorial/tutorialNN_<name_of_activity>/design/tutorialNN_tutorial_design.md
```

**Check the result — the revised design**

- Did any researcher decision change?
- Does every "Verified" statement name the file or setting that shows it?

<details>
<summary>Check your answer</summary>

A changed decision is a problem even if the new choice looks better: restore it, and if the agent found a real conflict, decide it yourself in 1.4. A "Verified" statement without a source is a claim, not evidence; ask the agent for the source or change the mark to "Proposed".

</details>

### 1.4 Review and settle decisions

**Which open decisions must be made now, and which can wait for the first run?**

Read the revised design with the Chat AI, then decide.

**Step 1 — review with the Chat AI**

Give the Chat AI the revised `tutorialNN_tutorial_design.md` and the agent's report:

```text
Review this revised Tutorial Design and the agent's report as a teacher and as
a scientist. For each item in Appendix A.2, say whether it must be decided
before implementation and what evidence would help decide it. Also list:
- learning outcomes that no learner activity supports;
- learner activities whose completion a learner cannot check for themselves;
- any statement that interprets results the tutorial has not produced yet;
- figures in Section 4.3 whose panels, map area, dates, colours, or labels are
  missing, so that the agent would have to choose them;
- scripts or figures in Section 4.4 with no choice or no source.
```

**Step 2 — decide and record**

Decide every blocking item. For each, record the choice and the reason in `design/records/tutorialNN_<number>_decision_design_review.md`, then update Appendix A.2 so the item reads as decided. A non-blocking item may stay open if Phase 3 can produce the evidence to decide it; say which run or figure will.

**Step 3 — approve the scripts and figures**

Approve or change each choice in Section 4.4 (reuse, adapt, or create) and the look of each figure in Section 4.3, and record both in the same decision record. Then ask the agent:

```text
Copy the original of every script and figure marked "adapted" in Section 4.4 of
the tutorial design, unchanged, into design/provided/. Check that each copy is
identical to its original. In design/provided/README.md, write each file's
source path, Git revision, and date. Do not change the originals or adapt
anything yet.
```

**Step 4 — mark the design approved**

Set the status line at the top of `tutorialNN_tutorial_design.md`, for example `Status: approved for implementation, <YYYY-MM-DD>, <researcher>`. Keep the design's history in the records, not in the status line.

**Check the result — the approved design**

- Could someone who has not read the chat implement the tutorial from this file alone?
- Does Section 6 say what the results cannot show?

<details>
<summary>Check your answer</summary>

If the answer to the first question depends on the chat, a decision is missing from the file. If Section 6 is empty, learners may read a model sensitivity as a real-world finding; add the limits now, because the manual's interpretation sections are written from them.

</details>

### 1.5 Check the registry row

**Does your row still describe the tutorial the approved design sets out?**

Ask the agent:

```text
Check this tutorial's row in tutorial/tutorial_requirements.csv against the
designs and records so far, as Section 4 of the guide says. Do not change the
row. List every difference, column by column. For each R-column and check
column, say what the current files show (PASS, PARTIAL, FAIL, or NOT_REVIEWED)
and the evidence.
```

Decide each difference: change the row yourself, or change the design and record the decision. Do not mark a package check `PASS` because a package is planned.

Check that the row's `required_learner_action` and `intentionally_missing_artifact` match Section 1.1 of the design.

### Phase 1 checklist

- [ ] `tutorialNN_tutorial_design.md` follows Template A and has an approval status line.
- [ ] Every learning outcome is linked to a learner activity and a completion check.
- [ ] At least one learner activity creates or changes an essential file that is absent at the start.
- [ ] Every technical statement is marked Verified (with a source), Proposed, Researcher decision needed, or Blocked.
- [ ] No blocking decision is open, and every open decision names the evidence that will settle it.
- [ ] Section 6 states what the results cannot show.
- [ ] Every script and figure is marked reused, adapted, or new in Section 4.4, with its source and the researcher's approval.
- [ ] Every figure in Section 4.3 has its question, panels, map area, dates, colours, and labels approved.
- [ ] The original of everything adapted is in `design/provided/`, unchanged, with its source in the README.
- [ ] Folder, file, and experiment names are fixed and follow the [naming rules](#3-naming-rules).
- [ ] The Phase 1 records are in `design/records/` and listed in its `README.md`: the idea brief, the design discussion, the design-check prompt and report, and the design-review decision. The registry row matches the design, or each difference is decided.
- [ ] The tutorial folder, `design/`, `design/provided/`, and `design/records/` each have a `README.md` that matches their contents.

### Phase 1 common problems

| Problem | What to do |
| --- | --- |
| The AI keeps choosing sites, dates, or regions for you | Repeat that these are researcher decisions; ask for options with trade-offs |
| The agent "improves" a scientific choice | Restore the decision; if the agent found a real conflict, decide it in 1.4 |
| Too many learning outcomes to check | Keep the ones a learner activity supports; move the rest to a later tutorial |
| A figure's look is left to the agent | Agree on its panels, map area, dates, colours, and labels in Section 4.3 before Phase 3 |
| The design copies settings from another tutorial in full | Name the reused script or workflow and list only what differs |
| The design depends on "having done" an earlier tutorial | State the files and environment that must exist instead, and link the earlier tutorial as one way to get them |
| Section 4 says what the figures will show | Rewrite as the question each figure answers; results come from Phase 3 |

## Phase 2 — Manual Design

In this phase you plan the manual before anyone writes it: who the learners are, what they already think, which sections they meet in which order, and how each section checks what they learned. The result is `tutorialNN_manual_design.md`. It describes the manual; it does not contain manual prose, and it never states results the runs have not produced.

By the end of Phase 2 you will have:

- A "How learners think" block in your own words: what learners already know, the real puzzle of this tutorial, and what is likely to confuse them.
- A section plan, in the order learners do the work, with each section's question, actions, ideas, and Learning Checks.
- Every learning outcome linked to the section that teaches it and the check that assesses it.
- A list of the explanation diagrams the manual needs.

| Step | Who leads | Produces |
| --- | --- | --- |
| [2.1 Write how learners think](#21-write-how-learners-think) | Researcher | `design/records/tutorialNN_<number>_chat_how_learners_think.md` |
| [2.2 Draft the manual design with Chat AI](#22-draft-the-manual-design-with-chat-ai) | Chat AI | `design/records/tutorialNN_<number>_chat_manual_design_discussion.md`, first draft of `tutorialNN_manual_design.md` |
| [2.3 Check the plan against the repository](#23-check-the-plan-against-the-repository) | Agent AI | `tutorialNN_<number>_prompt_manual_design_check.md`, `tutorialNN_<number>_report_manual_design_check.md`, revised `tutorialNN_manual_design.md` |
| [2.4 Review and settle the plan](#24-review-and-settle-the-plan) | Researcher | `tutorialNN_<number>_decision_manual_design_review.md`, approved `tutorialNN_manual_design.md` |
| [2.5 Check the registry row](#25-check-the-registry-row) | Agent AI checks; researcher decides | a list of differences; your updated row |

Each record takes the next free number. Start Phase 2 only when `tutorialNN_tutorial_design.md` is approved.

### 2.1 Write how learners think

**What do learners already believe about this topic, and what is the one thing that will puzzle them?**

Write this before you talk to any AI, as you did the idea brief. An AI that does not know your learners invents beliefs for them, and then frames a result everyone expects as a surprise. Your own words stop that.

**Step 1 — fill in the block**

Save this as `design/records/tutorialNN_<number>_chat_how_learners_think.md`:

```text
# How learners think: <working title>

Learners already know:
- <hydrology and CaMa-Flood knowledge you can assume, e.g. "how a flood wave travels">

What they will expect, correctly:
- <the result almost everyone expects; the manual must not present it as a surprise>

The real puzzle of this tutorial:
- <the one thing that is not obvious, in one or two sentences>

Likely confusions:
- <two terms or quantities learners will mix up, and why>

The core concept, in my words:
- <one or two plain sentences the manual must not contradict or complicate>
```

**Check the result — your block**

- Is the real puzzle something learners would not already expect?
- Is the core concept short enough to quote word for word in the manual?

<details>
<summary>Check your answer</summary>

If the puzzle is the expected result, the tutorial has nothing to explain: look for what is less obvious, such as why a change is smaller or larger than expected. If the core concept needs more than two sentences, it holds more than one idea; keep the main one and move the rest to a section.

</details>

### 2.2 Draft the manual design with Chat AI

**In what order do learners meet each idea, and how will each section check it?**

The Chat AI asks questions first and drafts second, as in Phase 1. It works from the approved tutorial design and your block; it does not invent results.

**Step 1 — start the discussion**

Give the Chat AI the approved `tutorialNN_tutorial_design.md`, your how-learners-think record, this guide, and [Template B](templates/tutorialNN_manual_design.md), then send:

```text
I am planning the learner manual for a CaMa-Flood v5 tutorial. Attached are the
approved Tutorial Design, my "How learners think" block, the Tutorial
Development Guide, and the shared manual-authoring rules.

Before drafting anything:
1. Propose a section list in the order learners do the work (prepare, run,
   analyse; figures that share a topic share a section), with the question each
   section answers.
   Give each section its kind (do, explain, or read a figure) before its
   title, and title it by Section 5 "Titles and layout" of the guide. A file,
   map, or setting is explained in an earlier section than the one where
   learners change it.
2. For each learner activity in Section 1.1 of the design, say which section
   teaches its starting file, the edit, and the completion check.
3. List the ideas learners need and where each is first used. Mark any idea
   that needs an explanation diagram.
4. Point out anything in the design that cannot be taught or checked as written.

Use my "How learners think" block as given: do not add beliefs, expectations,
or surprises that it does not contain. Do not state results; Phase 3 has not
run yet. Do not plan more than one manual: if the plan is too long, tell me.
```

Answer the questions. Repeat until the section list and the activity mapping are settled.

**Step 2 — ask for the draft**

```text
Draft design/tutorialNN_manual_design.md for tutorial/tutorialNN_<name_of_activity>/
using the attached Template B (tutorialNN_manual_design.md). Keep every heading.
Write section titles, questions, and Learning Checks by Section 5 "Writing
style" of the guide. Copy my "How
learners think" block into Section 2 word for word. In each figure section,
leave "Findings" empty: I write them after the runs. Mark every file, command,
variable, or output you name "Not verified" — the repository check comes next.
```

**Step 3 — record the discussion**

Save a short summary as `design/records/tutorialNN_<number>_chat_manual_design_discussion.md`: the section orders considered, the one chosen and why, and anything you cut. Save the draft as `design/tutorialNN_manual_design.md`.

**Check the result — the draft**

- Does any section question, Learning Check, or explanation assume a belief that is not in your Section 2 block?
- Does every learning outcome appear in the Section 3 table with a section and a Learning Check?

<details>
<summary>Check your answer</summary>

A belief that is not in your block is the AI's guess about learners: remove it, or add it to your block if it is true. An outcome without a section or check will not be taught: add it to a section, or remove the outcome from the tutorial design (a Phase 1 change, recorded as a decision).

</details>

### 2.3 Check the plan against the repository

**Can every action in the plan be done with the files and scripts that exist?**

The agent checks the plan against the tutorial folder, the scripts named in the tutorial design, and the shared data. It corrects names and paths without changing the teaching order or your Section 2 block.

**Step 1 — send the agent the review prompt**

Save the filled-in prompt as `design/records/tutorialNN_<number>_prompt_manual_design_check.md`, then send it:

```text
Task: check and revise the Manual Design for tutorial/tutorialNN_<name_of_activity>/
against the current repository. Do not write the manual or change scripts.

Read first:
- tutorial/tutorialNN_<name_of_activity>/design/tutorialNN_manual_design.md (the draft)
- tutorial/tutorialNN_<name_of_activity>/design/tutorialNN_tutorial_design.md (approved)
- tutorial/tutorialNN_<name_of_activity>/design/records/README.md and the records it lists
- tutorial/tutorial_development_guide.md (layout, naming rules, Section 5
  "Writing style", Section 6 "Scripts, runs, and evidence") and
  tutorial/templates/tutorialNN_manual_design.md (Template B)
- the root AGENTS.md

Keep unchanged; report a conflict instead of working around it:
- Section 2 "How learners think" (the researcher's words)
- the section order and each section's question

Check, for every section:
- each command, path, file, variable, and setting it names exists, or is listed
  in Section 5 of the tutorial design as something a script or the learner creates;
- each learner activity has its starting file, the exact edit, and an observable
  completion check;
- each figure's data source and script match Section 4.3 of the tutorial design;
- each Learning Check can be answered from that section and names the file,
  figure, or printed value it uses.

Revise tutorialNN_manual_design.md in place. Mark every technical statement
Verified (with its source), Proposed, Researcher decision needed, or Blocked.
Do not add results, findings, or interpretations. Do not commit or push.

Reply with: the files you inspected; the corrections you made; any section
that cannot be done as planned; and the decisions still needed, blocking ones first.
```

**Step 2 — save the agent's reply**

Save the reply as `design/records/tutorialNN_<number>_report_manual_design_check.md`, then look at what changed:

```bash
cd "${cmf_root}"
git diff -- tutorial/tutorialNN_<name_of_activity>/design/tutorialNN_manual_design.md
```

**Check the result — the revised plan**

- Did Section 2, the section order, or any section question change?
- Does every learner activity now name a real starting file and a completion check the learner can see?

<details>
<summary>Check your answer</summary>

Those parts are yours: restore any change, and decide real conflicts in 2.4. An activity whose completion the learner cannot see (for example, "the run worked") needs a concrete check, such as a file that now exists, a value in a printed line, or a feature in a figure.

</details>

### 2.4 Review and settle the plan

**Would a learner who has never used CaMa-Flood for this task be able to follow this order and pass each check?**

**Step 1 — review with the Chat AI**

Give the Chat AI the revised `tutorialNN_manual_design.md` and the agent's report:

```text
Review this Manual Design as a learner who knows basic hydrology but has not
done this task in CaMa-Flood. List:
- any section where I must act before I am told why, or am told why long before I act;
- any idea used before the section that introduces it;
- any Learning Check I could answer by recall alone, without using the named
  file, figure, or value;
- any question that presents a result I would already expect as a surprise;
- any section that does not serve a learning outcome;
- the section titles read alone, as a list: whether they tell the tutorial in
  order, whether each is an action, an idea, or what a figure shows, and any
  title that uses a word not yet explained.
```

**Step 2 — decide and record**

Decide each item. Record the choices and reasons in `design/records/tutorialNN_<number>_decision_manual_design_review.md`, then update the plan. If the plan has grown too long for one manual, split the tutorial into two tutorials, each with its own row in `tutorial_requirements.csv` ([One tutorial, one manual](#one-tutorial-one-manual)); this is a Phase 1 change.

**Step 3 — mark the plan approved**

Set the status line at the top of `tutorialNN_manual_design.md`, for example `Status: approved for implementation, <YYYY-MM-DD>, <researcher>`.

**Check the result — the approved plan**

- Could someone write the manual from this file and the tutorial design alone, without the chat?
- Is every figure section's "Findings" still empty?

<details>
<summary>Check your answer</summary>

If writing the manual would need the chat, a decision is missing from the file. Findings stay empty until you write them from the runs in Phase 3; a finding written now is a prediction, and the manual would be built to confirm it.

</details>

### 2.5 Check the registry row

Ask the agent to check the row as in [1.5](#15-check-the-registry-row), now against the approved `tutorialNN_manual_design.md` too. Fill `manual_design_check` and `remaining_issues` yourself from its list.

### Phase 2 checklist

- [ ] `tutorialNN_manual_design.md` follows Template B and has an approval status line.
- [ ] Section 2 is the researcher's "How learners think" block, unchanged.
- [ ] Sections follow the order learners do the work, and each has one question.
- [ ] Read the section titles alone, as a list. They tell the tutorial in order; each is an action, an idea, or what a figure shows; none uses a word not yet explained.
- [ ] Every learning outcome is linked to a section and a Learning Check.
- [ ] Every learner activity is taught with its starting file, its edit, and an observable completion check.
- [ ] Every Learning Check asks learners to explain or decide something using a named file, figure, or printed value.
- [ ] Every explanation diagram is listed with the idea it explains and the section that uses it.
- [ ] No section states a result; every figure's "Findings" is empty.
- [ ] The plan fits one manual.
- [ ] The Phase 2 records are in `design/records/` and listed in its `README.md`: how learners think, the manual design discussion, the manual-design-check prompt and report, and the manual-design-review decision. The registry row is checked, and each difference is decided.

### Phase 2 common problems

| Problem | What to do |
| --- | --- |
| A question presents the expected result as a surprise | Rewrite it around the real puzzle in Section 2 |
| A Learning Check asks learners to recall a fact or value | Ask why, or what a named figure or file shows, instead |
| A section explains an idea long before learners use it | Move the explanation to the section where they act on it |
| The plan describes what the figures will show | Replace with the question each figure answers; findings come from Phase 3 |
| Section titles describe reading order ("Before you start", "If …") | Name what the section holds |
| Titles name only the task ("Compare the flooded area") and lose the idea | Title an explain section with its idea ("Turn fraction into area") |
| Every figure section starts with the same verb | Title each with what its figure shows about the water |
| The plan needs two manuals | Split the tutorial into two tutorials in Phase 1, each with its own row in `tutorial_requirements.csv` |

## Phase 3 — Implementation

In this phase the agent writes the scripts, runs them from a clean start, and saves their output as evidence. You check its run report. The phase ends when you have approved each reference figure and written what it shows, before any manual text exists.

By the end of Phase 3 you will have:

- Learner scripts, solutions in `design/solutions/`, and a reset script, in the places Section 2 sets.
- A run from a clean learner start, with its commands, logs, and printed results saved as records.
- Approved reference figures in `appendices/reference_figures/`.
- Two to four findings for each figure, written by you, each backed by a number or a feature you can point to.

| Step | Who leads | Produces |
| --- | --- | --- |
| [3.1 Plan the tasks](#31-plan-the-tasks) | Chat AI | `design/records/tutorialNN_<number>_prompt_implementation.md` |
| [3.2 Implement the scripts](#32-implement-the-scripts) | Agent AI | scripts, `design/solutions/`, `tutorialNN_<number>_report_implementation.md` |
| [3.3 Run from a clean start](#33-run-from-a-clean-start) | Agent AI runs; researcher checks | `tutorialNN_<number>_evidence_<YYYYMMDD>/`, `tutorialNN_<number>_report_run_<YYYYMMDD>.md` |
| [3.4 Approve figures and write findings](#34-approve-figures-and-write-findings) | Researcher | `appendices/reference_figures/`, Findings in `tutorialNN_manual_design.md`, `tutorialNN_<number>_decision_figures_and_findings.md` |
| [3.5 Check the registry row](#35-check-the-registry-row) | Agent AI checks; researcher decides | a list of differences; your updated row |

Each record takes the next free number. Start Phase 3 only when both designs are approved.

### 3.1 Plan the tasks

**What is the smallest set of changes that makes the approved designs runnable?**

The agent's design-check report from Phase 1 proposed implementation tasks. Turn them into one bounded prompt with the Chat AI.

**Step 1 — ask for the prompt**

Give the Chat AI both approved designs, the design-check report, and this guide, then send:

```text
Turn the implementation tasks in the attached report into one prompt for a
coding agent. The prompt must:
- list each script to write or adapt, with what it reads and writes (Section 5
  of the tutorial design) and its name under the guide's naming rules;
- say which scripts and figures are reused, adapted from design/provided/, or
  new, as Section 4.4 of the tutorial design says;
- give the approved look of each figure from Section 4.3 of the tutorial design;
- for each learner activity, say what the provided starting state is, how the
  script stops with a clear message until the learner's edit is made, and where
  the complete solution goes (design/solutions/);
- ask for tutorialNN_reset.sh, the .gitignore entries for learner-created files,
  and updated folder READMEs;
- ask for the exact commands, in order, from a clean start; the agent runs
  them in Step 3.3, not before.
Do not add scientific settings that are not in the tutorial design.
```

**Step 2 — save the prompt**

Read the prompt, correct anything that changes a design decision, and save it as `design/records/tutorialNN_<number>_prompt_implementation.md`.

### 3.2 Implement the scripts

**Do the scripts do exactly what Section 5 of the tutorial design says, and nothing more?**

**Step 1 — send the prompt to the agent**

Send the implementation prompt, preceded by:

```text
Read first: the root AGENTS.md, tutorial/AGENTS.md,
tutorial/tutorial_development_guide.md (Sections 2 and 6, and Phase 3), and
both approved designs in tutorial/tutorialNN_<name_of_activity>/design/.
Before making a figure, read the README.md summaries in visualization/, as
Section 6 of the guide says.

Do not run the workflow yet: that is Step 3.3. You may check syntax without
running (for example sh -n, python -m py_compile). Do not commit or push.

Adapt copies of the files in design/provided/; never edit the originals. If you
must choose something about a figure that Section 4.3 of the tutorial design
does not give, list it in your reply.

When done, reply with: each file created or changed and why; for each adapted
script, what changed from the original; the exact
commands to run, in order, from a clean start, each with the folder to run
it from and roughly how long it takes; what each command should print or
create; and anything in the designs you could not implement as written.
```

**Step 2 — save the reply**

Save the reply as `design/records/tutorialNN_<number>_report_implementation.md`, then look at what changed:

```bash
cd "${cmf_root}"
git status -- tutorial/tutorialNN_<name_of_activity>/
git diff -- tutorial/tutorialNN_<name_of_activity>/
```

**Check the result — the scripts**

- Does any learner script write outside `out/`, other than a file Section 5 of the tutorial design names under [Where scripts write](#where-scripts-write)?
- Is any complete solution at the top of the tutorial folder instead of in `design/solutions/`?

<details>
<summary>Check your answer</summary>

A script that writes outside its listed places can change shared data or another tutorial's files: ask the agent to fix it before anything is run. A solution at the top level would ship in the learner package and give learners the answer; it belongs in `design/solutions/`, and the learner's own copy is listed in `.gitignore`.

</details>

### 3.3 Run from a clean start

**Does the workflow run from the learner's starting state, and what did it print?**

The agent runs the commands and keeps their output; you check its report.

**Step 1 — ask the agent to run the workflow**

```text
Run the workflow of tutorial/tutorialNN_<name_of_activity>/ from a clean start,
with the commands in the implementation report, in order:
1. run design/solutions/tutorialNN_reset.sh, then make the evidence folder
   design/records/tutorialNN_<number>_evidence_<YYYYMMDD>/ with a short README
   saying which run produced its files;
2. run each command from its folder and save its terminal output in the
   evidence folder, for example:
   bash s01_<name>.sh 2>&1 | tee <evidence folder>/s01_<name>.log
3. before each learner edit, run the script once and save the message it stops
   with; then make the edit as the tutorial design says, and go on;
   after each step, also run every exercise command the manual design plans
   for it (Find, Check the numbers) and save its output;
4. keep only logs and small printed summaries in the evidence folder; model
   output stays in out/.
Use a temporary clone if a step deletes files or could overwrite results worth
keeping. Stop at the first command that fails and report it.

Then write design/records/tutorialNN_<number>_report_run_<YYYYMMDD>.md using
Template D (tutorial/templates/tutorialNN_number_kind_topic.md): the Git
revision, environment, each command and its result, and any warning or error.
Check:
- every output listed in Section 5 of the tutorial design exists, with the
  variables, units, and time coordinates in Section 4.1;
- the data each figure plots is saved under out/analysis/;
- nothing was written outside the places Section 5 lists;
- experiments are kept apart, as Section 6 of the guide says.
Report numbers only as the logs and files show them. Do not interpret results.
Do not commit or push.
```

**Check the result — the run**

- Did every command finish, and did each edit-required script stop before its edit?
- Does the report claim anything the logs in the evidence folder do not show?

<details>
<summary>Check your answer</summary>

A failed or skipped command means the workflow does not yet run from a clean start: ask the agent to fix it and run again from Step 1, keeping the failed logs in their own evidence folder. A claim with no log line or file behind it is the agent's guess; remove it from the report.

</details>

### 3.4 Approve figures and write findings

**What does each figure show, in numbers you can point to?**

The manual's discussion of each figure is built only from your findings. Write them now, from the run, before anyone writes manual text.

**Step 1 — review each figure**

Open each figure in `out/figures/` and compare it with the question it answers and the look agreed in Section 4.3 of the tutorial design. Check anything the agent's implementation report says it chose itself. If a figure does not answer its question, change the figure or the question now (a design change, recorded as a decision), then ask the agent to rerun the steps it depends on.

**Step 2 — ask for the numbers behind each figure**

```text
For each figure in out/figures/, print the values from out/analysis/ that I
need to describe it: <e.g. the largest difference and where, the values at each
named site, the change over the period>. Show each with its unit and date or
place. Do not describe or interpret them.
```

**Step 3 — write the findings**

In `tutorialNN_manual_design.md`, fill in "Findings" for each figure: two to four short statements, each naming the number or the figure feature that shows it, and, where the model's relations, other outputs of the run, or basic hydrology support it, the reason in plain words. A reason none of these supports goes to an open question. Write only what this run shows; a statement that needs a run you did not do is not a finding.

**Step 4 — approve the reference figures**

Copy each approved figure to `appendices/reference_figures/` as `tutorialNN_fig<number>_<topic>.png`, and list it in that folder's README as an answer. Record which figures you approved, any you changed and why, and the date, in `design/records/tutorialNN_<number>_decision_figures_and_findings.md`. Then update Section 4.4 of the tutorial design if the origin or changes of a script or figure differ from the plan.

**Check the result — your findings**

- Can each finding be checked against a printed number or a feature of the figure?
- Does any finding explain *why* something happens with a mechanism the run did not test?

<details>
<summary>Check your answer</summary>

A finding without a number or feature behind it cannot be checked by the learner, so the manual cannot ask them to check it. A mechanism the run did not test (for example, a threshold or a cause you expect but did not measure) belongs in an open question for the learner, or in Section 6 of the tutorial design as a limit, not in the findings.

</details>

### 3.5 Check the registry row

Ask the agent to check the row as in [1.5](#15-check-the-registry-row), now against the run report and evidence records too. Set the R-columns yourself from its list; a package check stays `NOT_REVIEWED` or `PARTIAL` until Phase 6.

### Phase 3 checklist

- [ ] Learner scripts are at the top level with step prefixes; solutions and `tutorialNN_reset.sh` are in `design/solutions/`.
- [ ] Each edit-required script stops with a clear message until the edit is made.
- [ ] Every learner-created file and every solution file in `design/solutions/` is listed in `.gitignore` by its path, starting with `/`; only the reset script and the README of `design/solutions/` are tracked.
- [ ] The agent ran the whole workflow from a clean start, and its logs are in an evidence folder with a README.
- [ ] Every output in Section 5 of the tutorial design exists, and every figure's data is saved in `out/analysis/`.
- [ ] Nothing was written outside the places Section 5 lists.
- [ ] Every reference figure is approved and in `appendices/reference_figures/`, listed in its README.
- [ ] Section 4.4 of the tutorial design gives the origin of every script and figure as built.
- [ ] Every figure has two to four findings, each backed by a number or feature.
- [ ] The Phase 3 records are in `design/records/` and listed in its `README.md`: the implementation prompt and report, the run evidence and run report, and the figures-and-findings decision. The registry row is checked, and each difference is decided.
- [ ] Every folder README matches its contents.

### Phase 3 common problems

| Problem | What to do |
| --- | --- |
| The run report claims a result, or a passed check, with no log line or file behind it | Ask the agent for the evidence; remove any claim it cannot show |
| A script needs a setting that is not in the tutorial design | Stop; decide it, record it, and add it to the design before continuing |
| The agent writes a new tool where one exists | Ask it to reuse the existing script or Gallery method named in the design |
| A rerun silently replaces earlier results | Ask for the script to stop, or to need an explicit option, before overwriting |
| A figure answers a different question than planned | Change the figure or the question in the design, then rerun |
| A finding states a cause the run did not test | Turn it into an open question for learners, or a limit in Section 6 |

## Phase 4 — Write the manual

In this phase the agent writes the manual from the two approved designs, your findings, and the run records, and the Chat AI reads it as a learner would. Then you follow it yourself from a clean start. The manual adds no results, causes, or comparisons that are not in your findings.

By the end of Phase 4 you will have:

- `tutorialNN_manual.md`, written from [Template C](templates/tutorialNN_manual.md) in the [writing style](#5-writing-style).
- The explanation diagrams planned in Phase 2, drawn and approved.
- The appendix pages: what each script reads and writes, and troubleshooting for problems actually met.
- A record of you following the manual from a clean start, and every problem you met fixed.

| Step | Who leads | Produces |
| --- | --- | --- |
| [4.1 Write the manual](#41-write-the-manual) | Agent AI; researcher approves each diagram first | approved diagrams, `tutorialNN_manual.md`, `appendices/` pages, `tutorialNN_<number>_prompt_diagrams.md`, `tutorialNN_<number>_decision_diagrams.md`, `tutorialNN_<number>_prompt_write_manual.md`, `tutorialNN_<number>_report_write_manual.md` |
| [4.2 Review as a learner](#42-review-as-a-learner) | Chat AI | `tutorialNN_<number>_chat_manual_review.md`, revised manual |
| [4.3 Follow the manual from a clean start](#43-follow-the-manual-from-a-clean-start) | Researcher | `tutorialNN_<number>_evidence_<YYYYMMDD>/`, troubleshooting page |
| [4.4 Approve the manual](#44-approve-the-manual) | Researcher | `tutorialNN_<number>_decision_manual_review.md`, updated READMEs, your updated row |

Each record takes the next free number. Start Phase 4 only when every reference figure is approved and every figure has findings.

### Writing style

The manual is written in the [writing style](#5-writing-style) in Section 5, and follows [Facts in the manual](#facts-in-the-manual) in Section 6 for evidence and links. [Template C](templates/tutorialNN_manual.md) shows the shape of each element.

### 4.1 Write the manual

**Can the manual be written from the designs and records alone?**

The agent drafts the diagrams first, and you approve each one before any manual text that uses it is written. Then the agent writes the manual around the approved diagrams.

**Step 1 — ask the agent to draft the diagrams**

Save the filled-in prompt as `design/records/tutorialNN_<number>_prompt_diagrams.md`, then send it:

```text
Task: draft the explanation diagrams for tutorial/tutorialNN_<name_of_activity>/.

Read first: Section 5 of design/tutorialNN_manual_design.md, the sections that
use each diagram, and Section 2 ("How learners think").

For each diagram in Section 5, draw a simple, plain SVG (straight lines, flat
colours, a plain sans-serif font, no sketch effects) that shows only the idea
it explains, labelled in plain words with units. Save it as
appendices/reference_figures/tutorialNN_diagram<number>_<topic>.svg and list it
in that folder's README as a diagram. Do not write any manual text.
Reply with each file and, for each, the idea it shows.
```

**Step 2 — approve each diagram**

Open each diagram and check that it shows its idea and nothing more, and that it does not contradict the core concept in Section 2. Ask for changes until you approve it. Record each diagram, the changes you asked for, and the date you approved it in `design/records/tutorialNN_<number>_decision_diagrams.md`. Do not go on to Step 3 until every diagram is approved.

**Step 3 — send the agent the writing prompt**

Save the filled-in prompt as `design/records/tutorialNN_<number>_prompt_write_manual.md`, then send it:

```text
Task: write the learner manual for tutorial/tutorialNN_<name_of_activity>/.

Read first:
- design/tutorialNN_tutorial_design.md and design/tutorialNN_manual_design.md (approved)
- design/records/README.md, the Phase 3 run report, and its evidence folder
- tutorial/tutorial_development_guide.md: Section 5 "Writing style", Section 6
  "Scripts, runs, and evidence", and Phase 4
- tutorial/templates/tutorialNN_manual.md (Template C) and the appendix
  templates tutorialNN_scripts.md and tutorialNN_troubleshooting.md
- tutorial/glossary.md and the root AGENTS.md

Write:
- tutorialNN_manual.md from Template C, one section per block in Section 4 of
  the manual design, in that order;
- appendices/tutorialNN_scripts.md: what each script reads and writes;
- appendices/tutorialNN_reference_figures.md: each approved figure with its
  caption;
- appendices/tutorialNN_troubleshooting.md: only problems in the Phase 3 logs;
- updated README.md files for every folder you change.

Rules:
- Use the approved diagrams in appendices/reference_figures/ as they are; do
  not draw or change a diagram.
- Copy every command from the run report, and every expected output and number
  from the evidence folder; never write one from memory.
- Each figure's discussion uses only that figure's Findings in the manual design.
- Add no result, cause, or comparison that is not in the Findings.
- Use Section 2's core concept word for word.
- New glossary terms go in tutorial/glossary.md.
- Do not run the workflow again: use the Phase 3 evidence. Do not commit or push.

Reply with: for every command and expected output in the manual, the evidence
file it came from; any section you could not write from the designs alone; and
any finding you needed but did not have.
```

**Step 4 — save the reply**

Save it as `design/records/tutorialNN_<number>_report_write_manual.md`.

**Check the result — the first draft**

- Does every expected output in the manual have an evidence file listed in the agent's reply?
- Does any figure discussion say something that is not in that figure's findings?

<details>
<summary>Check your answer</summary>

An output with no evidence file was written from memory: replace it from the evidence, or run the command and add its log. A statement that is not in the findings is the agent's own interpretation: remove it, or, if it is true and shown by the run, add it to the findings first (a decision you record in 4.4).

</details>

### 4.2 Review as a learner

**Where would a learner get stuck, confused, or misled?**

**Step 1 — ask the Chat AI to read it as a learner**

Give the Chat AI the manual, the manual design, and this guide (Section 5 is the writing style), then send:

```text
Read this manual as a learner who knows the hydrology in Section 1 of the
manual design but has not done this task in CaMa-Flood. Do not rewrite it.
List, with the section and sentence:
- any step that does two things, or any command whose working folder is unclear;
- any idea used before it is explained, or explained long before it is used;
- any sentence I do not need to act or to read a result;
- any number without a unit, and any day count instead of a date;
- any question that presents a result I would already expect as a surprise;
- any Learning Check I could answer by recall, or that the text just answered;
- any place where two names are used for the same thing.
```

**Step 2 — fix and record**

Decide which points to accept, and ask the agent to make those changes only, updating the manual design block in the same change. Save the review and your choices as `design/records/tutorialNN_<number>_chat_manual_review.md`.

### 4.3 Follow the manual from a clean start

**Can you finish the tutorial using only the manual?**

**Step 1 — reset and follow**

```bash
cd "${cmf_root}/tutorial/tutorialNN_<name_of_activity>"
bash design/solutions/tutorialNN_reset.sh
mkdir -p design/records/tutorialNN_<number>_evidence_<YYYYMMDD>
```

Open a new terminal and follow the manual from Section 1, typing or copying exactly what it says. Do not use anything you know from building the tutorial. Save each command's output in the evidence folder, as in Phase 3.

**Step 2 — note every problem**

Write down every place you stopped, guessed, or got a different result, with the section and the step. Compare your figures in `out/figures/` with the reference figures.

**Step 3 — fix and fill the troubleshooting page**

Ask the agent to fix each problem in the manual, updating the manual design block in the same change. For a problem a learner could also meet (an error message, a missed edit, a file that already exists), ask it to add an entry to `appendices/tutorialNN_troubleshooting.md`: the message or symptom, its cause, and the fix. Add only problems someone actually met.

**Check the result — your test run**

- Did any command's output differ from the manual's expected output?
- Did you need anything that only you, as the developer, knew?

<details>
<summary>Check your answer</summary>

A different output means the manual or the scripts changed since Phase 3: find out which, fix it, and keep the new log as evidence. Anything only you knew is a missing step or explanation; add it where learners need it.

</details>

### 4.4 Approve the manual

**Step 1 — record and approve**

Record the problems you met, what was changed, any finding you added, and the date you approved the manual, in `design/records/tutorialNN_<number>_decision_manual_review.md`. This record is the last line of Part 1 of the records index; every later record goes in Part 2. Ask the agent to fill in the "Read first" list at the top of the index with the records that explain the approved tutorial.

**Step 2 — update the READMEs and check the registry row**

```text
Update every folder README in tutorial/tutorialNN_<name_of_activity>/ to match
its contents, including the "Used in" lines. Then check the tutorial's row in
tutorial/tutorial_requirements.csv as in Step 1.5, without changing it.
```

Update the row yourself from the agent's list.

### Phase 4 checklist

- [ ] Every section of the manual matches a block in Section 4 of the manual design, in the same order.
- [ ] Every command and expected output in the manual came from an evidence file.
- [ ] Every figure and diagram, including example figures and explanation diagrams, has a caption right below it.
- [ ] Every figure discussion points to the colours, lines, or panels that show its numbers.
- [ ] Every figure of values at named points has its own map of the points, named to match its rows or panels.
- [ ] Every figure and diagram was checked at 870 px wide (as on GitHub): all text at least about 12 px, no labels running into each other, no legend covering data, no white gaps inside a part, no marks that add nothing.
- [ ] Every figure discussion uses only that figure's findings, and every caption says only what its figure does not show itself.
- [ ] The core concept appears word for word as in Section 2 of the manual design.
- [ ] Every number has a unit, and every time is a date.
- [ ] Every diagram in Section 5 of the manual design was approved before the manual text that uses it was written.
- [ ] You followed the manual from a clean start, and every problem you met is fixed.
- [ ] The troubleshooting page has only problems someone actually met.
- [ ] The Phase 4 records are in `design/records/` and listed in its `README.md`: the diagram prompt and decision, the writing prompt and report, the manual review, the test-run evidence, and the manual-review decision. Every folder README is up to date, and the registry row is checked.

### Phase 4 common problems

| Problem | What to do |
| --- | --- |
| The manual explains a result with a cause the findings do not give | Remove it, or add it to the findings if the run shows it |
| Expected output was written, not copied | Replace it from the evidence folder |
| A section repeats what an earlier one explained | Link back to the earlier section instead |
| A step opens an editor or names keys | Rewrite as "Open … in your text editor. On line …, change … to …" |
| A Learning Check is answered by the paragraph above it | Drop it, or ask about something the learner must work out |
| The troubleshooting page lists problems nobody met | Remove them |

## Phase 5 — Review and refine

In this phase you find what is wrong, unclear, or misleading, and fix it one change at a time. Every fix starts at its source: a wrong result is fixed in the design or the script before the manual, and the files that depend on it are updated after. Changes to content get a decision record; changes to wording live only in Git.

By the end of Phase 5 you will have:

- A list of problems, from your own reading, a domain expert, and learners where available.
- Each problem fixed at its source, with the files that depend on it updated.
- A decision record for every content change, with its before and after.
- Any lesson that applies to every tutorial proposed as a change to the shared guides.

| Step | Who leads | Produces |
| --- | --- | --- |
| [5.1 List the problems](#51-list-the-problems) | Researcher | `design/records/tutorialNN_<number>_chat_review_<topic>.md` |
| [5.2 Find the source of one problem](#52-find-the-source-of-one-problem) | Chat AI | one focused prompt, saved as a `prompt` record |
| [5.3 Make the change](#53-make-the-change) | Agent AI | revised files; for content changes, a `decision` record |
| [5.4 Check the tutorial still works](#54-check-the-tutorial-still-works) | Researcher | an `evidence` record when outputs changed; your updated row |
| [5.5 Feed lessons back](#55-feed-lessons-back) | Researcher | a proposed change to a shared guide, if any |

Repeat 5.2–5.4 for each problem. Each record takes the next free number; a review round may add many.

**Content or wording?** A change is a *content* change if it touches the science, a learning outcome, a section, a figure or its findings, a Learning Check, a command or expected output, or anything in the two designs. Everything else, such as cutting a sentence, a clearer word, or a typo, is a *wording* change: make it, and let the Git commit message say what changed.

### 5.1 List the problems

**What would make a learner stop, guess, or believe something the run does not show?**

**Step 1 — read the manual and collect problems**

Read the manual yourself, and give it to a domain expert and, where possible, a learner. Ask the Chat AI for a second reading:

```text
Review the attached learner manual against its manual design and Section 5
"Writing style" of the attached Tutorial Development Guide. Do not rewrite it. List, with the section and the exact sentence:
- any claim, cause, or comparison that is not in the figure findings;
- any sentence a learner does not need to act or to read a result;
- any explanation that is harder than the idea it explains;
- any Learning Check that tests recall, or that the text above answers;
- any place where the manual and the designs disagree.
For each, say whether it is a content or a wording problem, using the
definition in Phase 5 of the Tutorial Development Guide.
```

**Step 2 — save the list**

Save the problems, who raised each, and whether it is content or wording, as `design/records/tutorialNN_<number>_chat_review_<topic>.md`. Put content problems first.

**Check the result — your list**

- Is each problem tied to a section and a sentence, not to the manual in general?
- Is any wording problem really a content problem?

<details>
<summary>Check your answer</summary>

A problem without a place cannot be fixed or checked; find the sentence. A change that looks like wording but alters what a sentence claims, for example softening "lowers" to "may lower", changes the content: treat it as content.

</details>

### 5.2 Find the source of one problem

**Which file is the problem really in?**

Take the first problem on the list. Give the Chat AI the problem, the manual, both designs, and the records README, then send:

```text
For this one problem, find its source:
- the tutorial design (experiment, outputs, limits);
- the manual design (order, questions, findings, Learning Checks);
- a script or its output;
- or the manual text only.
Then draft one prompt for the coding agent that fixes it at the source and
updates the files that depend on it, in that order: tutorial design, manual
design, scripts, manual. Say which run steps must be repeated, if any.
Do not fix any other problem in the same prompt.
```

Read the prompt, correct anything that changes a decision you have not made, and save it as `design/records/tutorialNN_<number>_prompt_<topic>.md`. A wording problem in the manual alone needs no saved prompt.

### 5.3 Make the change

**Step 1 — send the prompt to the agent**

Add to the prompt:

```text
Make only this change. Do not rerun anything yet: if outputs must change, list
the commands to rerun, in order. Reply with each file you changed and, for
each, the text before and after. Do not commit or push.
```

**Step 2 — record a content change**

For a content change, save the agent's before-and-after, your reason, and the date as `design/records/tutorialNN_<number>_decision_<topic>.md`, on the day you make the change. In the records index, add its line to Part 2 under the topic it is mostly about; if it changes or reverses an earlier record, write its number in that record's "Replaced by" cell, and update the "Read first" list. For a wording change, commit it with a message that says what changed.

**Check the result — the change**

- Did the agent change anything the prompt did not ask for?
- If the source was a design, were the files that depend on it updated too?

<details>
<summary>Check your answer</summary>

An extra change has no reason on record: undo it, or list it as its own problem. A design fixed without its manual, or a manual fixed without its design, will disagree the next time the manual is written; update both in the same change.

</details>

### 5.4 Check the tutorial still works

If the change altered a script, a command, or an output, ask the agent to rerun the workflow from a clean start, as in [3.3](#33-run-from-a-clean-start), with a new evidence folder, and to compare the expected outputs and numbers in the manual with that evidence. If a figure changed, approve it again and check its findings, as in [3.4](#34-approve-figures-and-write-findings).

At the end of a review round, ask the agent to check the tutorial's row as in [1.5](#15-check-the-registry-row). Update the row yourself, including what is still open in `remaining_issues`.

### 5.5 Feed lessons back

**Does this problem belong to this tutorial, or to every tutorial?**

If the same problem would appear in any tutorial built with this guide, the fix belongs in a shared guide, not only here: a writing rule in [Section 5](#5-writing-style) of this guide, a rule for scripts, runs, or evidence in [Section 6](#6-scripts-runs-and-evidence), a step or check in this guide, or a template in [`templates/`](templates/). Write the proposed change, with the problem that showed it, and agree it before editing the shared file. Improving a template changes only tutorials made afterwards.

### Phase 5 checklist

- [ ] Every problem on the list is fixed, or recorded as open in `remaining_issues` with the reason.
- [ ] Every fix was made at its source, and the files that depend on it agree with it.
- [ ] Every content change has a decision record with its before, after, and reason.
- [ ] The records index is up to date: new records in Part 2 under their topic, "Replaced by" filled in for every record they change, and the "Read first" list matches the tutorial as it is now.
- [ ] Every changed command, output, or figure has new evidence, and changed figures and findings are approved again.
- [ ] The registry row reflects the current evidence.
- [ ] Every lesson that applies to all tutorials is proposed as a change to a shared guide.

### Phase 5 common problems

| Problem | What to do |
| --- | --- |
| A fix to the manual makes it disagree with the designs | Fix the design first, then the manual, in the same change |
| One prompt fixes several problems | Split it; one problem per prompt, so each change can be checked |
| A wording edit changes what a sentence claims | Treat it as a content change and record it |
| The same problem keeps coming back | Find the rule or template that causes it, and propose a change in 5.5 |
| A changed script is not rerun | Rerun from a clean start; the manual's outputs must come from evidence |

## Phase 6 — Register and package

In this phase you check that the tutorial is recorded and that a learner who gets only the learner package can finish it. There is no tutorial package assembler yet, so the check uses a temporary copy and stays `PARTIAL` until one exists.

Phase 6 is optional. The researcher may skip it, for example when the tutorial is shared straight from the repository. Then the agent records the decision and ends with one message: "Tutorial NN is ready for learners to use.", followed by what is still uncommitted and anything left open in the records.

By the end of Phase 6 you will have:

- A complete, evidence-based row for the tutorial in `tutorial_requirements.csv`.
- A temporary learner copy that holds exactly the files in [the learner package table](#the-learner-package).
- A record of you following the manual once in that copy.

| Step | Who leads | Produces |
| --- | --- | --- |
| [6.1 Complete the registry row](#61-complete-the-registry-row) | Agent AI checks; researcher completes | final row in `tutorial_requirements.csv` |
| [6.2 Make a learner copy](#62-make-a-learner-copy) | Agent AI gives commands; researcher runs them | a temporary copy, and its file list as an `evidence` record |
| [6.3 Follow the manual in the copy](#63-follow-the-manual-in-the-copy) | Researcher | `tutorialNN_<number>_report_package_check.md` |
| [6.4 Approve for sharing](#64-approve-for-sharing) | Researcher | `tutorialNN_<number>_decision_ready_to_share.md` |

Start Phase 6 only when Phase 5 has no open content problem, or every open one is recorded in `remaining_issues`.

### 6.1 Complete the registry row

Ask the agent to check the row as in [1.5](#15-check-the-registry-row), against every design, record, and evidence folder. Then complete the row yourself: every R-column from the evidence it lists, `development_status`, and `remaining_issues`. `package_check` stays `PARTIAL`: there is no tutorial package assembler.

Check that `required_learner_action` and `intentionally_missing_artifact` still match Section 1.1 of the tutorial design.

### 6.2 Make a learner copy

**Does the learner package hold everything learners need, and nothing that gives away an answer?**

**Step 1 — ask for the commands**

```text
Give me the exact commands to make a learner copy of
tutorial/tutorialNN_<name_of_activity>/, without running them:
1. a fresh clone of this branch into a temporary folder outside the repository;
2. in that clone, remove from the tutorial folder every file the learner package
   table in the Tutorial Development Guide excludes, and any learner-created file
   the .gitignore lists;
3. list every file left in the tutorial folder, and the shared inputs the
   tutorial design (Section 3) says it reads, with whether each exists.
Do not change anything in my working repository.
```

**Step 2 — run them and save the list**

Run the commands, and save the file list as `design/records/tutorialNN_<number>_evidence_package_<YYYYMMDD>/file_list.txt`, with a short README.

**Check the result — the file list**

- Is any file from `design/`, any learner-created file, or anything in `out/` other than `out/README.md` in the list?
- Is every file the manual asks learners to open, edit, or run in the list?

<details>
<summary>Check your answer</summary>

A design file or learner-created file in the package gives learners the answer or a finished result: fix the `.gitignore` or the files tracked in Git, then make the copy again. A file the manual needs but the package lacks means a learner cannot finish: add it as a provided file, or change the manual.

</details>

### 6.3 Follow the manual in the copy

In the learner copy, build the model and set up the Python environment as Section 0 of the tutorial design says, then follow the manual from Section 1, as in [4.3](#43-follow-the-manual-from-a-clean-start). Note every place you stop or get a different result. Ask the agent to write the run as `design/records/tutorialNN_<number>_report_package_check.md` from your notes and logs. Fix any problem as in Phase 5, then delete the temporary copy.

### 6.4 Approve for sharing

Record that the tutorial is ready to share, the date, the package check result, and anything still open, in `design/records/tutorialNN_<number>_decision_ready_to_share.md`. Update `development_status` in the registry row to match, and add the tutorial to the "Available Tutorials" table in [`tutorial/README.md`](README.md). Both files are outside the tutorial folder, so you change them, not the agent.

### Phase 6 checklist

- [ ] Every column of the registry row is filled from evidence, and `package_check` is `PARTIAL`.
- [ ] The learner copy holds exactly the files in the learner package table, and every file the manual uses.
- [ ] You followed the manual in the learner copy, and every problem you met is fixed.
- [ ] The tutorial is listed in `tutorial/README.md`.
- [ ] The Phase 6 records are in `design/records/` and listed in its `README.md`.

### Phase 6 common problems

| Problem | What to do |
| --- | --- |
| A learner-created file is tracked in Git | Add it to `.gitignore` by its path, starting with `/`, and remove it from Git, keeping your local copy |
| A solution file in `design/solutions/` is tracked in Git | List it in `.gitignore` by its path, starting with `/`, and remove it from Git with `git rm --cached`, keeping your local copy |
| The manual uses a file that only exists in `design/` | Provide a starting version outside `design/`, or change the manual |
| The copy works only because of something on your computer | Add it to Section 0 of the tutorial design and the manual's set-up section |
| A package check is marked `PASS` | Set it to `PARTIAL` until a tutorial package assembler exists |

## Templates

The templates are files in [`templates/`](templates/), and only there; this guide links to them and does not copy them. Copy a template, rename it as shown, and replace every `NN` and `<placeholder>`. [`templates/README.md`](templates/README.md) says when each one is copied.

| Template | File | Copy to |
| --- | --- | --- |
| Tutorial folder | [`tutorialNN_name_of_activity/`](templates/tutorialNN_name_of_activity/): every folder of the [tutorial layout](#2-tutorial-layout), each with its `README.md`, and `.gitignore` | `tutorial/tutorialNN_<name_of_activity>/` (Phase 1) |
| A — Tutorial design | [`tutorialNN_tutorial_design.md`](templates/tutorialNN_tutorial_design.md) | `design/tutorialNN_tutorial_design.md` (Phase 1) |
| B — Manual design | [`tutorialNN_manual_design.md`](templates/tutorialNN_manual_design.md) | `design/tutorialNN_manual_design.md` (Phase 2) |
| C — Manual | [`tutorialNN_manual.md`](templates/tutorialNN_manual.md) | `tutorialNN_manual.md` (Phase 4) |
| C — Appendix pages | [`tutorialNN_scripts.md`](templates/tutorialNN_scripts.md), [`tutorialNN_troubleshooting.md`](templates/tutorialNN_troubleshooting.md) | `appendices/` (Phase 4) |
| D — Record | [`tutorialNN_number_kind_topic.md`](templates/tutorialNN_number_kind_topic.md) | `design/records/tutorialNN_<number>_<kind>_<topic>.md` (every record) |

A template contains only placeholders: never fill one in inside `templates/`. Improving a template changes only tutorials made afterwards.

## How this guide relates to the shared guides

| Document | What it gives you |
| --- | --- |
| [`README.md`](README.md) | Tutorial principles: learner tasks, files kept inside the tutorial folder, learner packages |
| [`how_to_develop_tutorials.md`](how_to_develop_tutorials.md) | An older draft of the development workflow; not used for new tutorials |
| [`agent_tutorial_development.md`](agent_tutorial_development.md), [`agent_manual_authoring.md`](agent_manual_authoring.md) | Merged into Sections 4 to 6 of this guide; each now only points here, so that older links still work |
| [`templates/`](templates/) | The templates, with the empty tutorial folder |
| [`glossary.md`](glossary.md) | Shared definitions; add new terms there, not in a tutorial |
| [`tutorial_requirements.csv`](tutorial_requirements.csv) | One row per tutorial: learner tasks and compliance checks |
| This guide | The step-by-step route, with the tutorial layout, the agent's rules, the writing style, and prompts |

If a lesson from your tutorial applies to every tutorial, propose a change to the shared guide, not to this guide or your tutorial alone.
