# Tutorial Development Guide — Building CaMa-Flood Tutorials with AI Assistance

This guide walks you through building a new CaMa-Flood tutorial, from a rough idea to a learner manual that is ready to share. A researcher works with a Chat AI and a coding agent (Agent AI); the guide says what each one does at every phase, which files each phase produces, and how to check them before you move on.

By the end of this guide you will be able to:

- Turn a tutorial idea into a Tutorial Design that a coding agent can check against the repository.
- Plan what learners will read, do, and check in a Manual Design.
- Have an agent implement and run the workflow, and keep the evidence it produces.
- Write the learner manual from the two designs and that evidence.
- Review and improve the tutorial one change at a time, and record what changed and why.
- Register the tutorial and check what goes into the learner package.

This guide is permanent and tutorial-agnostic. It uses placeholders such as `tutorialNN_<name_of_activity>` instead of a particular experiment, and nothing about a specific tutorial is ever written into it. Each tutorial is built in its own folder from the [tutorial layout](#2-tutorial-layout) and the [templates](#templates). Improving a template changes only tutorials made afterwards; existing tutorials are updated only by a deliberate change to each.

The rules this guide relies on are in the shared guides (see [How this guide relates to the shared guides](#how-this-guide-relates-to-the-shared-guides)); the guide does not repeat them.

## Contents

1. [Overview](#1-overview)
2. [Tutorial layout](#2-tutorial-layout)
3. [Naming rules](#3-naming-rules)
4. [Phase 0 — Set-up](#phase-0--set-up)
5. [Phase 1 — Tutorial Design](#phase-1--tutorial-design)
6. [Phase 2 — Manual Design](#phase-2--manual-design)
7. [Phase 3 — Implementation](#phase-3--implementation)
8. [Phase 4 — Write the manual](#phase-4--write-the-manual)
9. [Phase 5 — Review and refine](#phase-5--review-and-refine)
10. [Phase 6 — Register and package](#phase-6--register-and-package)
11. [Templates](#templates)
12. [How this guide relates to the shared guides](#how-this-guide-relates-to-the-shared-guides)

## 1. Overview

### Who does what

| Participant | Responsibility |
| --- | --- |
| **Researcher** | Sets the scientific and educational aims, makes scientific decisions, judges results and interpretations, and approves the tutorial. |
| **Chat AI** | Discusses aims and alternatives, finds gaps and contradictions, reviews designs and results, and drafts focused prompts for the agent. |
| **Agent AI** (a coding agent with access to your checkout) | Inspects the real repository, compares proposals with code and data, implements approved work, runs checks, and records evidence. |

The Chat AI cannot see your repository unless you give it files: give it this guide at the start of every phase. The agent can see the repository but does not decide scientific meaning. Every fact that reaches a learner must come from the repository or a recorded run, not from either AI's memory.

### Phases at a glance

| Phase | Researcher | Chat AI | Agent AI | Output | Gate |
| --- | --- | --- | --- | --- | --- |
| 0 | Gets a checkout and branch; builds the model; sets `cmf_root` | Receives this guide | Reads the repository rules; reports the branch | a working checkout | The model builds, the sample runs, and the agent has read the rules |
| 1 | Writes the idea brief; decides scientific choices | Asks questions; drafts the design | Creates the tutorial folder; checks the draft against the repository | `design/tutorialNN_tutorial_design.md` | Every learner task produces something missing at the start, and every open decision is listed |
| 2 | Writes how learners think; decides audience and depth | Proposes teaching order and checks | Checks the plan against the scripts | `design/tutorialNN_manual_design.md` | Every learner task is taught, with its starting file, edit, and completion check |
| 3 | Runs the commands; approves figures; writes findings | Turns the design into one implementation prompt | Implements; gives exact commands; reports from your output | scripts, `design/reference/`, report and evidence records, reference figures, findings | The workflow runs from a clean start, and every figure has approved findings backed by evidence |
| 4 | Approves each diagram; follows the manual from a clean start; approves it | Reviews it as a learner | Drafts diagrams for your approval; then writes it from the designs, findings, and evidence | manual, `appendices/`, folder READMEs | Every command and output in the manual was run |
| 5 | Lists problems; approves each change; reruns what changed | Finds each problem's source; drafts one focused prompt | Makes one change at a time; gives commands to rerun | revised files, decision records for content changes | Each content change has a decision record with before and after |
| 6 | Follows the manual in a learner copy; approves sharing | — | Completes the registry row; gives commands for the learner copy | `tutorial_requirements.csv` row, package check record | The learner copy omits solutions and keeps what learners need |

Each phase ends with a checklist. Do not start the next phase until it is complete or you have recorded why an item is left open. Expect to loop back: a repository check or a run can show that a design needs to change. When it does, change the design first, then the files that depend on it.

## 2. Tutorial layout

Every tutorial is its own folder under `tutorial/`, created in Phase 1 with this layout:

```text
tutorial/tutorialNN_<name_of_activity>/
├── README.md                              # what is in this folder (Template E)
├── .gitignore                             # what Git must not track (Template F)
├── tutorialNN_manual.md                   # learner manual; tutorialNN_manual_part_a.md, _part_b.md if split
├── s01_…, a01_…, v01_…                    # learner-facing scripts, in run order (see "Where scripts go")
├── appendices/                            # look-up pages the manual links to
│   ├── README.md
│   ├── tutorialNN_troubleshooting.md
│   ├── tutorialNN_scripts.md              # what each script reads and writes
│   └── reference_figures/                 # every figure the manual shows
│       ├── README.md                      # lists which files are answers and which are diagrams
│       ├── tutorialNN_fig01_<topic>.png   # answers: approved results learners compare with their own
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
    │   ├── README.md                      # index: one line per record
    │   ├── tutorialNN_01_chat_idea_brief.md
    │   ├── …
    │   └── tutorialNN_<number>_evidence_<YYYYMMDD>/   # raw outputs saved from a recorded run
    └── reference/                         # complete solutions to the learner's tasks
        ├── README.md
        ├── <solution files>
        └── tutorialNN_reset.sh            # returns the folder to the learner starting state
```

### Where scripts go

- **Scripts learners run** go at the top of the tutorial folder, with a step prefix, numbered in run order: `s01_` (set-up or simulation), `a01_` (analysis), `v01_` (visualization).
- **A script that runs several others** uses `00`, for example `v00_make_all_figures.sh`.
- **Scripts learners create**, such as a copy of a run script for a new experiment, also go at the top, next to the original. List each one by name in `.gitignore`: it is the learner's answer.
- **Helper files learners do not run directly**, such as shared plot settings or a small Python module, go at the top without a step prefix. The tutorial README marks them "helper, not run directly".
- **Developer-only scripts** — complete solutions and `tutorialNN_reset.sh` — go in `design/reference/`, never at the top.

Every learner-facing script:

- finds its files from its own location, not from the folder the learner runs it in, so the same command works from anywhere;
- reads shared data from its shared location (`map/`, `inp/`), reads tutorial inputs from `input/`, and writes only to `out/`;
- if the learner must edit it, is provided in a safe starting state and stops with a clear message until the edit is made;
- does not overwrite earlier results silently: it stops, or needs an explicit option such as `--force`.

### What goes in `input/`

`input/` holds anything the model or scripts read that is not shared repository data.

- **Tutorial-made inputs** go in a subfolder by type, for example a modified map file in `input/map/` or a modified or cut-down runoff file in `input/runoff/`.
- **Small provided inputs**, such as a list of sites or a region outline, also go here, for example in `input/sites/`.
- **Never copy shared data** (`map/`, `inp/`) into `input/`. Scripts point to the shared path; shared data is read-only for a tutorial.
- Provided files are in Git and in the learner package. Files the learner creates are not: list each one by name in `.gitignore`.

### What goes in `out/`

`out/` holds everything a script writes.

- `out/<runname>/` — everything one model run writes: model output, namelists, logs, and restart files. The run script creates it, named after `PROJ`.
- `out/analysis/` — data the `a01_…` scripts calculate, especially comparisons between runs, saved so figures can be redrawn without recalculating.
- `out/figures/` — figures the `v01_…` scripts make. Learners compare them with `appendices/reference_figures/`.
- Other steps get their own folder, for example `out/downscaling/<runname>/`, listed in `out/README.md`.
- Nothing in `out/` is edited by hand. Deleting `out/` and rerunning the scripts must recreate it.
- Only `out/README.md` is in Git and in the learner package.

Section 5 of the tutorial design and `appendices/tutorialNN_scripts.md` list what each script reads and writes, using these folders. No script writes outside the tutorial folder.

### A README in every folder

Every folder has a short `README.md` so that an AI agent, or a person, can tell what is in it without opening every file. Use [Template E](#template-e--folder-readme). For a folder added later, copy the README of a similar folder in the same tutorial and edit it. Folders created during a run, such as `out/<runname>/`, have no README of their own; `out/README.md` describes them. Update a README in the same change that adds, removes, or renames a file in its folder.

### The learner package

| Included | Excluded |
| --- | --- |
| All `README.md` files, `.gitignore`, the manual, the provided scripts and helpers, `appendices/` with `reference_figures/`, provided files in `input/`, `out/README.md`, and the shared [`tutorial/glossary.md`](glossary.md) that every manual links to | `design/` (designs, records, reference solutions), files and scripts the learner creates, everything else in `out/` |

## 3. Naming rules

- Folders and files are lowercase, with words joined by `_`. Use only letters, digits, `_`, and `.`: no spaces, hyphens, or parentheses.
- The tutorial folder is `tutorialNN_<name_of_activity>`, named for what learners do, never for a version (`v1`, `new`, `modified`). Versions belong in Git.
- Every Markdown document except `README.md` starts with `tutorialNN_`, so it is recognisable when opened or shared on its own.
- Figures in `appendices/reference_figures/` are `tutorialNN_fig<number>_<topic>` for results learners compare against, and `tutorialNN_diagram<number>_<topic>` for diagrams.
- Scripts start with a step prefix instead: `s01_` (set-up or simulation), `a01_` (analysis), `v01_` (visualization), numbered in the order they run.
- Records are `tutorialNN_<number>_<kind>_<topic>.md`, where `<kind>` is `chat`, `prompt`, `report`, `decision`, or `evidence`. A record is a snapshot: never rewrite one; add a new one. A run log is a `report` record, and a change to the teaching plan is a `decision` record.

## Phase 0 — Set-up

In this phase you prepare the repository, the model, and the two AIs, once, before any tutorial work. The set-up itself is documented elsewhere in the repository; this phase links to it and adds only what tutorial work needs.

By the end of Phase 0 you will have:

- A checkout of the repository on a branch for your tutorial.
- A model that builds and a short sample that runs.
- `cmf_root` set in your terminal.
- A Chat AI that has this guide, and an agent that has read the repository's rules.

| Step | Who leads | Produces |
| --- | --- | --- |
| [0.1 Get a checkout and a branch](#01-get-a-checkout-and-a-branch) | Researcher | a checkout on your tutorial branch |
| [0.2 Build the model and run the sample](#02-build-the-model-and-run-the-sample) | Researcher | a built model and a sample run |
| [0.3 Set `cmf_root`](#03-set-cmf_root) | Researcher | `cmf_root` in your terminal |
| [0.4 Prepare the two AIs](#04-prepare-the-two-ais) | Researcher | the agent's report of the branch and rules |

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

**Step 1 — the Chat AI**

The Chat AI cannot see your repository. Give it this guide at the start of every phase, with the files that phase names.

**Step 2 — the agent**

Open the agent in your checkout, then send:

```text
Read the root AGENTS.md, tutorial/AGENTS.md, and
tutorial/tutorial_development_guide.md. Do not change any file.
Reply with: the current branch and whether the checkout has uncommitted
changes; the rules in these files that limit what you may do (branches,
commits, pushes, shared data); and anything in them you cannot follow in
this environment.
```

**Check the result — the agent's reply**

- Does the agent report the branch you created in 0.1?
- Does it say it will not commit, push, or create branches unless you ask?

<details>
<summary>Check your answer</summary>

A different branch means the agent is working in another checkout or folder: open it in the right one before Phase 1. If the agent does not mention the commit and branch rules, it has not read `AGENTS.md`; ask it to, before it touches any file.

</details>

### Phase 0 checklist

- [ ] You are on your tutorial branch, and the checkout has no unrelated uncommitted changes.
- [ ] The model builds, `src_main/MAIN_cmf` exists, and the sample run wrote its output.
- [ ] The Python environment is switched on, and `cmf_root` is set in your terminal.
- [ ] The Chat AI has this guide, and the agent has read the repository's rules and reported the branch.

### Phase 0 common problems

| Problem | What to do |
| --- | --- |
| The build stops at the compiler or NetCDF | Follow the [build guide](../config/README.md); the setup helper only diagnoses and never changes `config/Mkinclude` for you |
| A Python script cannot find a package | Switch on the environment with `source .venv/bin/activate`, or see the [Python guide](../docs/python_environment.md) |
| A command fails with a path under `/` instead of the repository | `cmf_root` is not set in this terminal; set it again (0.3) |
| The agent wants to create a branch | Create it yourself (0.1); agents do not create branches without approval |

## Phase 1 — Tutorial Design

In this phase you turn a tutorial idea into `tutorialNN_tutorial_design.md`: the contract that says what experiment is run, what learners must do themselves, what they should learn, and which decisions are still open. Nothing is implemented yet.

By the end of Phase 1 you will have:

- An idea brief that records what the researcher wants, in their own words.
- A Tutorial Design drafted with a Chat AI and checked against the repository by an agent.
- A list of decisions that only the researcher can make, each marked as blocking or not.
- The tutorial's folder and file names, fixed for the rest of the work.

| Step | Who leads | Produces |
| --- | --- | --- |
| [1.1 Write the idea brief](#11-write-the-idea-brief) | Researcher | `design/records/tutorialNN_01_chat_idea_brief.md` |
| [1.2 Draft the design with Chat AI](#12-draft-the-design-with-chat-ai) | Chat AI | `design/records/tutorialNN_02_chat_design_discussion.md`, first draft of `tutorialNN_tutorial_design.md` |
| [1.3 Check the draft against the repository](#13-check-the-draft-against-the-repository) | Agent AI | `tutorialNN_03_prompt_design_check.md`, `tutorialNN_04_report_design_check.md`, revised `tutorialNN_tutorial_design.md` |
| [1.4 Review and settle decisions](#14-review-and-settle-decisions) | Researcher | `tutorialNN_05_decision_design_review.md`, approved `tutorialNN_tutorial_design.md` |
| [1.5 Start the registry row](#15-start-the-registry-row) | Agent AI | a row in `tutorial_requirements.csv` |

Prompts below use `<angle brackets>` for what you fill in. Copy a prompt, replace every placeholder, and delete lines that do not apply. Before you start, complete [Phase 0 — Set-up](#phase-0--set-up).

### 1.1 Write the idea brief

**What do you want learners to be able to do that they cannot do now?**

Write the idea before you talk to any AI. A brief in your own words keeps the scientific intent fixed when the AI suggests alternatives later. It does not need to be complete; say what is undecided.

**Step 1 — create the tutorial folder**

Choose `<name_of_activity>`: a few lowercase words joined by `_` that say what learners do, not a version (no `v1`, `new`, or `modified`); see the [naming rules](#3-naming-rules). Then ask the agent:

```text
Create tutorial/tutorialNN_<name_of_activity>/ following Section 2 "Tutorial
layout" of tutorial/tutorial_development_guide.md: the folders appendices/,
appendices/reference_figures/, input/, out/, design/, design/records/ and
design/reference/, a README.md in each folder and in the tutorial folder written
from Template E, and .gitignore from Template F. Do not create any other file.
Show me the folder tree when done.
```

The records README is the index: add one line to it each time you save a record.

**Step 2 — fill in the brief**

Save this as `design/records/tutorialNN_01_chat_idea_brief.md`:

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

Constraints: <run time, data that must stay unchanged, data size, tools to reuse>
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

The Chat AI's first job is to ask questions, not to write. Keep the discussion going until the decided and undecided items are clear, then ask for a draft that follows the template.

**Step 1 — start the discussion**

Give the Chat AI your brief, this guide, the [tutorial README](README.md), and [`how_to_develop_tutorials.md`](how_to_develop_tutorials.md), then send:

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
Template A in the attached guide. Keep every section heading. For every statement about files,
paths, variables, settings, or model behaviour, mark it "Not verified" — the
repository check comes next. Put every open question in Appendix A.2 and mark
whether it blocks implementation.
```

**Step 3 — record the discussion**

Save a short summary (not the full transcript) as `design/records/tutorialNN_02_chat_design_discussion.md`: the questions asked, your answers, and the options you rejected and why. Save the draft as `design/tutorialNN_tutorial_design.md`.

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

Save the filled-in prompt as `design/records/tutorialNN_03_prompt_design_check.md`, then send it:

```text
Task: check and revise the Tutorial Design for tutorial/tutorialNN_<name_of_activity>/
against the current repository. Do not implement the tutorial.

Read first:
- tutorial/tutorialNN_<name_of_activity>/design/tutorialNN_tutorial_design.md (the draft)
- tutorial/tutorialNN_<name_of_activity>/design/records/tutorialNN_01_chat_idea_brief.md and
  tutorialNN_02_chat_design_discussion.md (the reasons for the decisions)
- tutorial/tutorial_development_guide.md (layout, naming rules, Template A)
- tutorial/README.md, tutorial/how_to_develop_tutorials.md,
  tutorial/agent_tutorial_development.md, and the root AGENTS.md

Researcher decisions — keep these unchanged; report a contradiction instead
of working around it:
- <decision 1>
- <decision 2>

Investigate, at least:
- Inputs: <map, runoff, other data> — paths, format, variables, units, missing
  values, and which files are shared (read-only for this tutorial).
- Configuration: how a run selects <the setting or file the experiment changes>,
  and which existing script or workflow the tutorial should reuse.
- Outputs: <variables> — units, whether each is an interval mean or a snapshot,
  time-coordinate convention, and missing values.
- Tools: existing scripts for <analysis/plotting/post-processing steps>; do not
  propose writing a new tool where one exists.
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

Save the reply as `design/records/tutorialNN_04_report_design_check.md`. Look at the change the agent made to the design:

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
- any statement that interprets results the tutorial has not produced yet.
```

**Step 2 — decide and record**

Decide every blocking item. For each, record the choice and the reason in `design/records/tutorialNN_05_decision_design_review.md`, then update Appendix A.2 so the item reads as decided. A non-blocking item may stay open if Phase 3 can produce the evidence to decide it; say which run or figure will.

**Step 3 — mark the design approved**

Set the status line at the top of `tutorialNN_tutorial_design.md`, for example `Status: approved for implementation, <YYYY-MM-DD>, <researcher>`. Keep the design's history in the records, not in the status line.

**Check the result — the approved design**

- Could someone who has not read the chat implement the tutorial from this file alone?
- Does Section 6 say what the results cannot show?

<details>
<summary>Check your answer</summary>

If the answer to the first question depends on the chat, a decision is missing from the file. If Section 6 is empty, learners may read a model sensitivity as a real-world finding; add the limits now, because the manual's interpretation sections are written from them.

</details>

### 1.5 Start the registry row

**Is the tutorial recorded so that reviewers can follow it from the start?**

Ask the agent:

```text
Add a row for tutorial/tutorialNN_<name_of_activity>/ to tutorial/tutorial_requirements.csv,
following the column guide in tutorial/README.md. Fill the educational-design
columns from the approved tutorialNN_tutorial_design.md. Set each R-column from evidence in
the current files: use NOT_REVIEWED where no evidence exists yet, and do not mark
a package check PASS because a package is planned. Fill tutorial_design_check and
remaining_issues. Show me the row before saving.
```

Check that the row's `required_learner_action` and `intentionally_missing_artifact` match Section 1.1 of the design.

### Phase 1 checklist

- [ ] `tutorialNN_tutorial_design.md` follows the template and has an approval status line.
- [ ] Every learning outcome is linked to a learner activity and a completion check.
- [ ] At least one learner activity creates or changes an essential file that is absent at the start.
- [ ] Every technical statement is marked Verified (with a source), Proposed, Researcher decision needed, or Blocked.
- [ ] No blocking decision is open, and every open decision names the evidence that will settle it.
- [ ] Section 6 states what the results cannot show.
- [ ] Folder, file, and experiment names are fixed and follow the [naming rules](#3-naming-rules).
- [ ] Records 01–05 are in `design/records/` and listed in its `README.md`, and the registry row exists.
- [ ] The tutorial folder, `design/`, and `design/records/` each have a `README.md` that matches their contents.

### Phase 1 common problems

| Problem | What to do |
| --- | --- |
| The AI keeps choosing sites, dates, or regions for you | Repeat that these are researcher decisions; ask for options with trade-offs |
| The agent "improves" a scientific choice | Restore the decision; if the agent found a real conflict, decide it in 1.4 |
| Too many learning outcomes to check | Keep the ones a learner activity supports; move the rest to a later tutorial |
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
| [2.1 Write how learners think](#21-write-how-learners-think) | Researcher | `design/records/tutorialNN_06_chat_how_learners_think.md` |
| [2.2 Draft the manual design with Chat AI](#22-draft-the-manual-design-with-chat-ai) | Chat AI | `design/records/tutorialNN_07_chat_manual_design_discussion.md`, first draft of `tutorialNN_manual_design.md` |
| [2.3 Check the plan against the repository](#23-check-the-plan-against-the-repository) | Agent AI | `tutorialNN_08_prompt_manual_design_check.md`, `tutorialNN_09_report_manual_design_check.md`, revised `tutorialNN_manual_design.md` |
| [2.4 Review and settle the plan](#24-review-and-settle-the-plan) | Researcher | `tutorialNN_10_decision_manual_design_review.md`, approved `tutorialNN_manual_design.md` |
| [2.5 Update the registry row](#25-update-the-registry-row) | Agent AI | updated row in `tutorial_requirements.csv` |

Record numbers continue from Phase 1. If Phase 1 needed more than five records, continue from the next free number instead of 06. Start Phase 2 only when `tutorialNN_tutorial_design.md` is approved.

### 2.1 Write how learners think

**What do learners already believe about this topic, and what is the one thing that will puzzle them?**

Write this before you talk to any AI, as you did the idea brief. An AI that does not know your learners invents beliefs for them, and then frames a result everyone expects as a surprise. Your own words stop that.

**Step 1 — fill in the block**

Save this as `design/records/tutorialNN_06_chat_how_learners_think.md`:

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

Give the Chat AI the approved `tutorialNN_tutorial_design.md`, your how-learners-think record, this guide, and [`agent_manual_authoring.md`](agent_manual_authoring.md), then send:

```text
I am planning the learner manual for a CaMa-Flood v5 tutorial. Attached are the
approved Tutorial Design, my "How learners think" block, the Tutorial
Development Guide, and the shared manual-authoring rules.

Before drafting anything:
1. Propose a section list in the order learners do the work (prepare, run,
   analyse, one section per figure), with the question each section answers.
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
using Template B in the attached guide. Keep every heading. Copy my "How
learners think" block into Section 2 word for word. In each figure section,
leave "Findings" empty: I write them after the runs. Mark every file, command,
variable, or output you name "Not verified" — the repository check comes next.
```

**Step 3 — record the discussion**

Save a short summary as `design/records/tutorialNN_07_chat_manual_design_discussion.md`: the section orders considered, the one chosen and why, and anything you cut. Save the draft as `design/tutorialNN_manual_design.md`.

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

Save the filled-in prompt as `design/records/tutorialNN_08_prompt_manual_design_check.md`, then send it:

```text
Task: check and revise the Manual Design for tutorial/tutorialNN_<name_of_activity>/
against the current repository. Do not write the manual or change scripts.

Read first:
- tutorial/tutorialNN_<name_of_activity>/design/tutorialNN_manual_design.md (the draft)
- tutorial/tutorialNN_<name_of_activity>/design/tutorialNN_tutorial_design.md (approved)
- tutorial/tutorialNN_<name_of_activity>/design/records/README.md and the records it lists
- tutorial/tutorial_development_guide.md (layout, naming rules, Template B)
- tutorial/agent_manual_authoring.md and the root AGENTS.md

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

Save the reply as `design/records/tutorialNN_09_report_manual_design_check.md`, then look at what changed:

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
- any section that does not serve a learning outcome.
```

**Step 2 — decide and record**

Decide each item. Record the choices and reasons in `design/records/tutorialNN_10_decision_manual_design_review.md`, then update the plan. If the plan has grown too long for one manual, do not split it into parts: split the tutorial into two tutorials, which is a Phase 1 change.

**Step 3 — mark the plan approved**

Set the status line at the top of `tutorialNN_manual_design.md`, for example `Status: approved for implementation, <YYYY-MM-DD>, <researcher>`.

**Check the result — the approved plan**

- Could someone write the manual from this file and the tutorial design alone, without the chat?
- Is every figure section's "Findings" still empty?

<details>
<summary>Check your answer</summary>

If writing the manual would need the chat, a decision is missing from the file. Findings stay empty until you write them from the runs in Phase 3; a finding written now is a prediction, and the manual would be built to confirm it.

</details>

### 2.5 Update the registry row

Ask the agent:

```text
Update the row for tutorial/tutorialNN_<name_of_activity>/ in
tutorial/tutorial_requirements.csv from the approved tutorialNN_manual_design.md.
Fill manual_design_check and update remaining_issues. Set R-columns from
evidence in the current files only; leave NOT_REVIEWED where there is none.
Show me the row before saving.
```

### Phase 2 checklist

- [ ] `tutorialNN_manual_design.md` follows Template B and has an approval status line.
- [ ] Section 2 is the researcher's "How learners think" block, unchanged.
- [ ] Sections follow the order learners do the work, and each has one question.
- [ ] Every learning outcome is linked to a section and a Learning Check.
- [ ] Every learner activity is taught with its starting file, its edit, and an observable completion check.
- [ ] Every Learning Check asks learners to explain or decide something using a named file, figure, or printed value.
- [ ] Every explanation diagram is listed with the idea it explains and the section that uses it.
- [ ] No section states a result; every figure's "Findings" is empty.
- [ ] The plan fits one manual.
- [ ] Records 06–10 are in `design/records/` and listed in its `README.md`, and the registry row is updated.

### Phase 2 common problems

| Problem | What to do |
| --- | --- |
| A question presents the expected result as a surprise | Rewrite it around the real puzzle in Section 2 |
| A Learning Check asks learners to recall a fact or value | Ask why, or what a named figure or file shows, instead |
| A section explains an idea long before learners use it | Move the explanation to the section where they act on it |
| The plan describes what the figures will show | Replace with the question each figure answers; findings come from Phase 3 |
| Section titles describe reading order ("Before you start", "If …") | Name what the section holds |
| The plan needs two manuals | Split the tutorial into two tutorials in Phase 1 |

## Phase 3 — Implementation

In this phase the agent writes the scripts and you run them. The agent never runs the workflow itself: it gives you exact commands, you run them from a clean start, and the output you return becomes the evidence. The phase ends when you have approved each reference figure and written what it shows, before any manual text exists.

By the end of Phase 3 you will have:

- Learner scripts, reference solutions, and a reset script, in the places Section 2 sets.
- A run from a clean learner start, with its commands, logs, and printed results saved as records.
- Approved reference figures in `appendices/reference_figures/`.
- Two to four findings for each figure, written by you, each backed by a number or a feature you can point to.

| Step | Who leads | Produces |
| --- | --- | --- |
| [3.1 Plan the tasks](#31-plan-the-tasks) | Chat AI | `design/records/tutorialNN_11_prompt_implementation.md` |
| [3.2 Implement the scripts](#32-implement-the-scripts) | Agent AI | scripts, `design/reference/`, `tutorialNN_12_report_implementation.md` |
| [3.3 Run from a clean start](#33-run-from-a-clean-start) | Researcher | `tutorialNN_13_evidence_<YYYYMMDD>/`, `tutorialNN_14_report_run_<YYYYMMDD>.md` |
| [3.4 Approve figures and write findings](#34-approve-figures-and-write-findings) | Researcher | `appendices/reference_figures/`, Findings in `tutorialNN_manual_design.md`, `tutorialNN_15_decision_figures_and_findings.md` |
| [3.5 Update the registry row](#35-update-the-registry-row) | Agent AI | updated row in `tutorial_requirements.csv` |

Record numbers continue from Phase 2. Start Phase 3 only when both designs are approved.

### 3.1 Plan the tasks

**What is the smallest set of changes that makes the approved designs runnable?**

The agent's Phase 1 report (record 04) proposed implementation tasks. Turn them into one bounded prompt with the Chat AI.

**Step 1 — ask for the prompt**

Give the Chat AI both approved designs, record 04, and this guide, then send:

```text
Turn the implementation tasks in the attached report into one prompt for a
coding agent. The prompt must:
- list each script to write or adapt, with what it reads and writes (Section 5
  of the tutorial design) and its name under the guide's naming rules;
- say which existing scripts or tools to reuse instead of writing new ones;
- for each learner activity, say what the provided starting state is, how the
  script stops with a clear message until the learner's edit is made, and where
  the complete solution goes (design/reference/);
- ask for tutorialNN_reset.sh, the .gitignore entries for learner-created files,
  and updated folder READMEs;
- tell the agent not to run the workflow, but to give me the exact commands,
  in order, from a clean start.
Do not add scientific settings that are not in the tutorial design.
```

**Step 2 — save the prompt**

Read the prompt, correct anything that changes a design decision, and save it as `design/records/tutorialNN_11_prompt_implementation.md`.

### 3.2 Implement the scripts

**Do the scripts do exactly what Section 5 of the tutorial design says, and nothing more?**

**Step 1 — send the prompt to the agent**

Send record 11, preceded by:

```text
Read first: the root AGENTS.md, tutorial/AGENTS.md,
tutorial/tutorial_development_guide.md (Section 2 and Phase 3),
tutorial/agent_tutorial_development.md, and both approved designs in
tutorial/tutorialNN_<name_of_activity>/design/. Before making a figure, check
the Visualization Gallery and catalog as agent_tutorial_development.md says.

Do not run the workflow or the model. You may check syntax without running
(for example sh -n, python -m py_compile). Do not commit or push.

When done, reply with: each file created or changed and why; the exact
commands I must run, in order, from a clean start, each with the folder to run
it from and roughly how long it takes; what each command should print or
create; and anything in the designs you could not implement as written.
```

**Step 2 — save the reply**

Save the reply as `design/records/tutorialNN_12_report_implementation.md`, then look at what changed:

```bash
cd "${cmf_root}"
git status -- tutorial/tutorialNN_<name_of_activity>/
git diff -- tutorial/tutorialNN_<name_of_activity>/
```

**Check the result — the scripts**

- Does any learner script write somewhere that Section 5 of the tutorial design does not list?
- Is any complete solution at the top of the tutorial folder instead of in `design/reference/`?

<details>
<summary>Check your answer</summary>

A script that writes outside its listed places can change shared data or another tutorial's files: ask the agent to fix it before you run anything. A solution at the top level would ship in the learner package and give learners the answer; it belongs in `design/reference/`, and the learner's own copy is listed in `.gitignore`.

</details>

### 3.3 Run from a clean start

**Does the workflow run from the learner's starting state, and what did it print?**

You run the commands; the agent only reads what you return.

**Step 1 — reset and make an evidence folder**

```bash
cd "${cmf_root}/tutorial/tutorialNN_<name_of_activity>"
sh design/reference/tutorialNN_reset.sh
mkdir -p design/records/tutorialNN_13_evidence_<YYYYMMDD>
```

**Step 2 — run each command and keep its output**

Run the commands from record 12 in order. Save each command's terminal output in the evidence folder, for example:

```bash
sh s01_<name>.sh 2>&1 | tee design/records/tutorialNN_13_evidence_<YYYYMMDD>/s01_<name>.log
```

Do the learner's edits by hand, as a learner would, the first time. Before you make an edit, run the script once to see that it stops with its message.

Keep only logs and small printed summaries in the evidence folder; model output stays in `out/`. Add a short `README.md` to the folder saying which run produced the files.

**Step 3 — ask the agent for the run report**

```text
Read the logs in design/records/tutorialNN_13_evidence_<YYYYMMDD>/ and the files
now in out/. Write design/records/tutorialNN_14_report_run_<YYYYMMDD>.md using
Template D: the Git revision, environment, each command and its result, and
any warning or error. Then check, without running the workflow:
- every output listed in Section 5 of the tutorial design exists, with the
  variables, units, and time coordinates in Section 4.1;
- the data each figure plots is saved under out/analysis/;
- nothing was written outside the places Section 5 lists.
Report numbers only as the logs and files show them. Do not interpret results.
```

**Check the result — the run**

- Did every command finish, and did the edit-required script stop before your edit?
- Does the report claim anything the logs do not show?

<details>
<summary>Check your answer</summary>

A failed or skipped command means the workflow does not yet run from a clean start: fix it and run again from Step 1, keeping the failed logs in their own evidence folder. A claim with no log line or file behind it is the agent's guess; remove it from the report.

</details>

### 3.4 Approve figures and write findings

**What does each figure show, in numbers you can point to?**

The manual's discussion of each figure is built only from your findings. Write them now, from the run, before anyone writes manual text.

**Step 1 — review each figure**

Open each figure in `out/figures/` and compare it with the question it answers in Section 4.3 of the tutorial design. If a figure does not answer its question, change the figure or the question now (a design change, recorded as a decision), then rerun the steps it depends on.

**Step 2 — ask for the numbers behind each figure**

```text
For each figure in out/figures/, print the values from out/analysis/ that I
need to describe it: <e.g. the largest difference and where, the values at each
named site, the change over the period>. Show each with its unit and date or
place. Do not describe or interpret them.
```

**Step 3 — write the findings**

In `tutorialNN_manual_design.md`, fill in "Findings" for each figure: two to four short statements, each naming the number or the figure feature that shows it. Write only what this run shows; a statement that needs a run you did not do is not a finding.

**Step 4 — approve the reference figures**

Copy each approved figure to `appendices/reference_figures/` as `tutorialNN_fig<number>_<topic>.png`, and list it in that folder's README as an answer. Record which figures you approved, any you changed and why, and the date, in `design/records/tutorialNN_15_decision_figures_and_findings.md`.

**Check the result — your findings**

- Can each finding be checked against a printed number or a feature of the figure?
- Does any finding explain *why* something happens with a mechanism the run did not test?

<details>
<summary>Check your answer</summary>

A finding without a number or feature behind it cannot be checked by the learner, so the manual cannot ask them to check it. A mechanism the run did not test (for example, a threshold or a cause you expect but did not measure) belongs in an open question for the learner, or in Section 6 of the tutorial design as a limit, not in the findings.

</details>

### 3.5 Update the registry row

Ask the agent:

```text
Update the row for tutorial/tutorialNN_<name_of_activity>/ in
tutorial/tutorial_requirements.csv from the run report and evidence records.
Set R-columns from that evidence; a package check stays NOT_REVIEWED or PARTIAL
until Phase 6. Update remaining_issues. Show me the row before saving.
```

### Phase 3 checklist

- [ ] Learner scripts are at the top level with step prefixes; solutions and `tutorialNN_reset.sh` are in `design/reference/`.
- [ ] Each edit-required script stops with a clear message until the edit is made.
- [ ] Every learner-created file is listed by name in `.gitignore`.
- [ ] You ran the whole workflow from a clean start, and its logs are in an evidence folder with a README.
- [ ] Every output in Section 5 of the tutorial design exists, and every figure's data is saved in `out/analysis/`.
- [ ] Nothing was written outside the places Section 5 lists.
- [ ] Every reference figure is approved and in `appendices/reference_figures/`, listed in its README.
- [ ] Every figure has two to four findings, each backed by a number or feature.
- [ ] Records 11–15 are in `design/records/` and listed in its `README.md`, and the registry row is updated.
- [ ] Every folder README matches its contents.

### Phase 3 common problems

| Problem | What to do |
| --- | --- |
| The agent runs the workflow itself | Ask for the commands instead; evidence is the output you ran |
| A script needs a setting that is not in the tutorial design | Stop; decide it, record it, and add it to the design before continuing |
| The agent writes a new tool where one exists | Ask it to reuse the existing script or Gallery method named in the design |
| A rerun silently replaces earlier results | Ask for the script to stop, or to need an explicit option, before overwriting |
| A figure answers a different question than planned | Change the figure or the question in the design, then rerun |
| A finding states a cause the run did not test | Turn it into an open question for learners, or a limit in Section 6 |

## Phase 4 — Write the manual

In this phase the agent writes the manual from the two approved designs, your findings, and the run records, and the Chat AI reads it as a learner would. Then you follow it yourself from a clean start. The manual adds no results, causes, or comparisons that are not in your findings.

By the end of Phase 4 you will have:

- `tutorialNN_manual.md`, written from [Template C](#template-c--manual) and the [writing rules](#writing-rules).
- The explanation diagrams planned in Phase 2, drawn and approved.
- The appendix pages: what each script reads and writes, and troubleshooting for problems actually met.
- A record of you following the manual from a clean start, and every problem you met fixed.

| Step | Who leads | Produces |
| --- | --- | --- |
| [4.1 Write the manual](#41-write-the-manual) | Agent AI; researcher approves each diagram first | approved diagrams, `tutorialNN_manual.md`, `appendices/` pages, `tutorialNN_16_prompt_diagrams.md`, `tutorialNN_17_decision_diagrams.md`, `tutorialNN_18_prompt_write_manual.md`, `tutorialNN_19_report_write_manual.md` |
| [4.2 Review as a learner](#42-review-as-a-learner) | Chat AI | `tutorialNN_20_chat_manual_review.md`, revised manual |
| [4.3 Follow the manual from a clean start](#43-follow-the-manual-from-a-clean-start) | Researcher | `tutorialNN_21_evidence_<YYYYMMDD>/`, troubleshooting page |
| [4.4 Approve the manual](#44-approve-the-manual) | Researcher | `tutorialNN_22_decision_manual_review.md`, updated READMEs and registry row |

Record numbers continue from Phase 3. Start Phase 4 only when every reference figure is approved and every figure has findings.

### Writing rules

The manual follows [`agent_manual_authoring.md`](agent_manual_authoring.md), including its [writing rules](agent_manual_authoring.md#writing-rules): what to keep, hydrology first, one action per step, the working folder in every section, units and dates, one name for each thing, and how a figure is discussed. Template C shows where each rule applies.

### 4.1 Write the manual

**Can the manual be written from the designs and records alone?**

The agent drafts the diagrams first, and you approve each one before any manual text that uses it is written. Then the agent writes the manual around the approved diagrams.

**Step 1 — ask the agent to draft the diagrams**

Save the filled-in prompt as `design/records/tutorialNN_16_prompt_diagrams.md`, then send it:

```text
Task: draft the explanation diagrams for tutorial/tutorialNN_<name_of_activity>/.

Read first: Section 5 of design/tutorialNN_manual_design.md, the sections that
use each diagram, and Section 2 ("How learners think").

For each diagram in Section 5, draw a simple hand-drawn-style SVG that shows
only the idea it explains, labelled in plain words with units. Save it as
appendices/reference_figures/tutorialNN_diagram<number>_<topic>.svg and list it
in that folder's README as a diagram. Do not write any manual text.
Reply with each file and, for each, the idea it shows.
```

**Step 2 — approve each diagram**

Open each diagram and check that it shows its idea and nothing more, and that it does not contradict the core concept in Section 2. Ask for changes until you approve it. Record each diagram, the changes you asked for, and the date you approved it in `design/records/tutorialNN_17_decision_diagrams.md`. Do not go on to Step 3 until every diagram is approved.

**Step 3 — send the agent the writing prompt**

Save the filled-in prompt as `design/records/tutorialNN_18_prompt_write_manual.md`, then send it:

```text
Task: write the learner manual for tutorial/tutorialNN_<name_of_activity>/.

Read first:
- design/tutorialNN_tutorial_design.md and design/tutorialNN_manual_design.md (approved)
- design/records/README.md, the Phase 3 run report, and its evidence folder
- tutorial/tutorial_development_guide.md: Phase 4 and Template C
- tutorial/agent_manual_authoring.md (including its writing rules),
  tutorial/glossary.md, and the root AGENTS.md

Write:
- tutorialNN_manual.md from Template C, one section per block in Section 4 of
  the manual design, in that order;
- appendices/tutorialNN_scripts.md: what each script reads and writes;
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
- Do not run the workflow, commit, or push.

Reply with: for every command and expected output in the manual, the evidence
file it came from; any section you could not write from the designs alone; and
any finding you needed but did not have.
```

**Step 4 — save the reply**

Save it as `design/records/tutorialNN_19_report_write_manual.md`.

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

Give the Chat AI the manual, the manual design, and the writing rules, then send:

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

Decide which points to accept, and ask the agent to make those changes only. Save the review and your choices as `design/records/tutorialNN_20_chat_manual_review.md`.

### 4.3 Follow the manual from a clean start

**Can you finish the tutorial using only the manual?**

**Step 1 — reset and follow**

```bash
cd "${cmf_root}/tutorial/tutorialNN_<name_of_activity>"
sh design/reference/tutorialNN_reset.sh
mkdir -p design/records/tutorialNN_21_evidence_<YYYYMMDD>
```

Open a new terminal and follow the manual from Section 1, typing or copying exactly what it says. Do not use anything you know from building the tutorial. Save each command's output in the evidence folder, as in Phase 3.

**Step 2 — note every problem**

Write down every place you stopped, guessed, or got a different result, with the section and the step. Compare your figures in `out/figures/` with the reference figures.

**Step 3 — fix and fill the troubleshooting page**

Ask the agent to fix each problem in the manual. For a problem a learner could also meet (an error message, a missed edit, a file that already exists), ask it to add an entry to `appendices/tutorialNN_troubleshooting.md`: the message or symptom, its cause, and the fix. Add only problems someone actually met.

**Check the result — your test run**

- Did any command's output differ from the manual's expected output?
- Did you need anything that only you, as the developer, knew?

<details>
<summary>Check your answer</summary>

A different output means the manual or the scripts changed since Phase 3: find out which, fix it, and keep the new log as evidence. Anything only you knew is a missing step or explanation; add it where learners need it.

</details>

### 4.4 Approve the manual

**Step 1 — record and approve**

Record the problems you met, what was changed, any finding you added, and the date you approved the manual, in `design/records/tutorialNN_22_decision_manual_review.md`.

**Step 2 — update the READMEs and the registry**

```text
Update every folder README in tutorial/tutorialNN_<name_of_activity>/ to match
its contents, including the "Used in" lines. Then update the tutorial's row in
tutorial/tutorial_requirements.csv: manual_design_check, R-columns from the
evidence, and remaining_issues. Show me the row before saving.
```

### Phase 4 checklist

- [ ] Every section of the manual matches a block in Section 4 of the manual design, in the same order.
- [ ] Every command and expected output in the manual came from an evidence file.
- [ ] Every figure discussion uses only that figure's findings, and every caption describes all its panels.
- [ ] The core concept appears word for word as in Section 2 of the manual design.
- [ ] Every number has a unit, and every time is a date.
- [ ] Every diagram in Section 5 of the manual design was approved before the manual text that uses it was written.
- [ ] You followed the manual from a clean start, and every problem you met is fixed.
- [ ] The troubleshooting page has only problems someone actually met.
- [ ] Records 16–22 are in `design/records/` and listed in its `README.md`; every folder README and the registry row are up to date.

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
| [5.4 Check the tutorial still works](#54-check-the-tutorial-still-works) | Researcher | an `evidence` record when outputs changed; updated registry row |
| [5.5 Feed lessons back](#55-feed-lessons-back) | Researcher | a proposed change to a shared guide, if any |

Repeat 5.2–5.4 for each problem. Records take the next free number; a review round may add many.

**Content or wording?** A change is a *content* change if it touches the science, a learning outcome, a section, a figure or its findings, a Learning Check, a command or expected output, or anything in the two designs. Everything else, such as cutting a sentence, a clearer word, or a typo, is a *wording* change: make it, and let the Git commit message say what changed.

### 5.1 List the problems

**What would make a learner stop, guess, or believe something the run does not show?**

**Step 1 — read the manual and collect problems**

Read the manual yourself, and give it to a domain expert and, where possible, a learner. Ask the Chat AI for a second reading:

```text
Review the attached learner manual against its manual design and the shared
writing rules. Do not rewrite it. List, with the section and the exact sentence:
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
Make only this change. Do not run the workflow: if outputs must change, give me
the exact commands, in order. Reply with each file you changed and, for each,
the text before and after. Do not commit or push.
```

**Step 2 — record a content change**

For a content change, save the agent's before-and-after, your reason, and the date as `design/records/tutorialNN_<number>_decision_<topic>.md`. For a wording change, commit it with a message that says what changed.

**Check the result — the change**

- Did the agent change anything the prompt did not ask for?
- If the source was a design, were the files that depend on it updated too?

<details>
<summary>Check your answer</summary>

An extra change has no reason on record: undo it, or list it as its own problem. A design fixed without its manual, or a manual fixed without its design, will disagree the next time the manual is written; update both in the same change.

</details>

### 5.4 Check the tutorial still works

If the change altered a script, a command, or an output, run the commands the agent gave you from a clean start, as in [3.3](#33-run-from-a-clean-start), and save the logs in a new evidence folder. Ask the agent to compare the new expected outputs and numbers in the manual with that evidence. If a figure changed, approve it again and check its findings, as in [3.4](#34-approve-figures-and-write-findings).

At the end of a review round, ask the agent to update the tutorial's row in `tutorial_requirements.csv` from the current evidence and to list what is still open in `remaining_issues`.

### 5.5 Feed lessons back

**Does this problem belong to this tutorial, or to every tutorial?**

If the same problem would appear in any tutorial built with this guide, the fix belongs in a shared guide, not only here: a writing rule in [`agent_manual_authoring.md`](agent_manual_authoring.md), an implementation rule in [`agent_tutorial_development.md`](agent_tutorial_development.md), or a step, check, or template in this guide. Write the proposed change, with the problem that showed it, and agree it before editing the shared file. Improving a template changes only tutorials made afterwards.

### Phase 5 checklist

- [ ] Every problem on the list is fixed, or recorded as open in `remaining_issues` with the reason.
- [ ] Every fix was made at its source, and the files that depend on it agree with it.
- [ ] Every content change has a decision record with its before, after, and reason.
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

By the end of Phase 6 you will have:

- A complete, evidence-based row for the tutorial in `tutorial_requirements.csv`.
- A temporary learner copy that holds exactly the files in [the learner package table](#the-learner-package).
- A record of you following the manual once in that copy.

| Step | Who leads | Produces |
| --- | --- | --- |
| [6.1 Complete the registry row](#61-complete-the-registry-row) | Agent AI | final row in `tutorial_requirements.csv` |
| [6.2 Make a learner copy](#62-make-a-learner-copy) | Agent AI gives commands; researcher runs them | a temporary copy, and its file list as an `evidence` record |
| [6.3 Follow the manual in the copy](#63-follow-the-manual-in-the-copy) | Researcher | `tutorialNN_<number>_report_package_check.md` |
| [6.4 Approve for sharing](#64-approve-for-sharing) | Researcher | `tutorialNN_<number>_decision_ready_to_share.md` |

Start Phase 6 only when Phase 5 has no open content problem, or every open one is recorded in `remaining_issues`.

### 6.1 Complete the registry row

Ask the agent:

```text
Complete the row for tutorial/tutorialNN_<name_of_activity>/ in
tutorial/tutorial_requirements.csv, following the column guide in
tutorial/README.md. Check every educational-design column against the approved
designs, and set every R-column only from evidence in the current files and
records. package_check stays PARTIAL: there is no tutorial package assembler.
Set development_status and remaining_issues. Show me the row before saving.
```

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

Record that the tutorial is ready to share, the date, the package check result, and anything still open, in `design/records/tutorialNN_<number>_decision_ready_to_share.md`. Ask the agent to update `development_status` in the registry row to match, and to add the tutorial to the "Available Tutorials" table in [`tutorial/README.md`](README.md).

### Phase 6 checklist

- [ ] Every column of the registry row is filled from evidence, and `package_check` is `PARTIAL`.
- [ ] The learner copy holds exactly the files in the learner package table, and every file the manual uses.
- [ ] You followed the manual in the learner copy, and every problem you met is fixed.
- [ ] The tutorial is listed in `tutorial/README.md`.
- [ ] The Phase 6 records are in `design/records/` and listed in its `README.md`.

### Phase 6 common problems

| Problem | What to do |
| --- | --- |
| A learner-created file is tracked in Git | Add it to `.gitignore` by name and remove it from Git, keeping your local copy |
| The manual uses a file that only exists in `design/` | Provide a starting version outside `design/`, or change the manual |
| The copy works only because of something on your computer | Add it to Section 0 of the tutorial design and the manual's set-up section |
| A package check is marked `PASS` | Set it to `PARTIAL` until a tutorial package assembler exists |

## Templates

Copy a template into the tutorial folder, rename it as shown, and replace every `<placeholder>` and `NN`. Templates here contain only placeholders: never fill one in inside this guide.

### Template A — Tutorial design

Copy to `design/tutorialNN_tutorial_design.md`.

````markdown
# TutorialNN: <Title — what learners do, as a verb phrase>

**Status:** <draft | checked against repository | approved for implementation>, <YYYY-MM-DD>, <who approved>
<!-- One line only. History goes in design/records/. This file lives at design/tutorialNN_tutorial_design.md. -->

<One paragraph: what learners do, what is run, and what is compared. Say whether
this is a model sensitivity experiment, a workflow demonstration, or an
evaluation against observations.>

## 0. Starting state and prerequisites

What must exist before a learner starts. Name files and environments, not
earlier tutorials; link an earlier tutorial only as one way to get them.

| Requirement | How to check it | Where it comes from |
| --- | --- | --- |
| <model executable built with <options>> | <command and expected result> | <link> |
| <Python environment with <packages>> | <command> | <link> |
| <shared input data> | <path> | <repository / package additional data> |

## 1. Purpose and learning outcomes

By the end, learners should be able to:

1. <Observable outcome: "create…", "explain why… using…", "compare…">
2. <…>
<!-- Aim for 3–6. Each must be supported by an activity in 1.1 and checkable. -->

| Outcome | Learner activity (1.1) | How the learner checks it |
| --- | --- | --- |
| 1 | <activity> | <observable check: a file, a diff, a value, a figure feature, an answer they can compare> |

### 1.1 Required learner activities

| | Activity 1 | Activity 2 |
| --- | --- | --- |
| Starting material (present at start) | <file and its starting state> | |
| Intentionally absent artifact | <file the learner must create> | |
| What the learner does | <edit / copy / write / choose> | |
| Transferable skill | <what they can reuse in their own work> | |
| Completion check | <what they observe that shows it worked> | |

Complete reference solutions are kept in `design/reference/` and excluded from the learner package.

### 1.2 Questions the tutorial examines

Expectations to test, written as questions. They are not required results.

- <Does … when …?>

## 2. Experiment design

| Setting | <Experiment A (`PROJ`)> | <Experiment B (`PROJ`)> |
| --- | --- | --- |
| <the setting that differs> | <value / file> | <value / file> |
| <physics / numerics> | <values> | Same |
| Period and start | <dates; cold start or Restart> | Same |
| Forcing | <file> | Same |
| Output | <variables, frequency, format> | Same |
| Script and output folder | <provided script>, `<out/…>` | <learner-created script>, `<out/…>` |

Reused configuration: <name the existing script or workflow; list only what differs from it>.

What the change does in the model: <code location and relation, marked Verified/Proposed>.

## 3. Domain and input data

### 3.1 Map

<path, grid, extent, variables used; which files are shared and read-only>

### 3.2 Forcing

<path, variable, units, period>

### 3.3 Period and initial state

<dates, spin-up or cold start, Restart handling>

## 4. Outputs and analysis methods

### 4.1 Model output

| Variable | Meaning | Units | Interval mean or snapshot | Time-coordinate convention |
| --- | --- | --- | --- | --- |

### 4.2 Derived data

<each calculation, its inputs, and where it is saved, so figures can be redrawn without recomputing>

### 4.3 Figures

| Figure | Question it answers | Data it reads | Script |
| --- | --- | --- | --- |

## 5. Workflow, files, and deliverables

| Step | Script | Reads | Writes | Learner edits? |
| --- | --- | --- | --- | --- |

Names fixed for this tutorial:

- Folder: `tutorial/tutorialNN_<name_of_activity>/`
- Manual: `tutorialNN_manual.md` <or `tutorialNN_manual_part_a.md`, `_part_b.md`, with the split point>
- Scripts: <`s01_…`, `a01_…`, `v01_…`, in run order>
- Inputs: provided `input/<type>/<file>`; learner-created `input/<type>/<file>` (listed in `.gitignore`)
- Experiments (`PROJ`, also the `out/<runname>/` folder): <names>
- Derived data: `out/analysis/`; learner figures: `out/figures/`

## 6. Scope and limits

What these results can and cannot show. For example: one region and period,
cold start, no observations, provisional sites or regions.

- <limit>

## Appendix A. Verification and open decisions

### A.1 Verification table

| Statement | Evidence (file, function, setting, or run) | Status |
| --- | --- | --- |
| <technical statement> | <source> | Verified / Proposed / Researcher decision needed / Blocked |

### A.2 Open decisions

| # | Decision | Options and trade-offs | Blocks implementation? | Evidence that will settle it | Decided (date, choice) |
| --- | --- | --- | --- | --- | --- |

### A.3 Execution evidence

Link the run report and evidence records instead of copying their numbers here:
<`records/tutorialNN_<number>_report_<topic>.md`>, <`records/tutorialNN_<number>_evidence_<YYYYMMDD>/`>.

## Appendix B. Learner package

Follows the learner-package table in the Tutorial Development Guide. Tutorial-specific entries:

| Included (provided files in `input/`) | Excluded (learner-created files in `input/`) |
| --- | --- |
| <file> | <file> |

External changes outside the tutorial folder, if any, and how they are reversed: <none / details>.
````

### Template B — Manual design

Copy to `design/tutorialNN_manual_design.md`.

````markdown
# TutorialNN Manual Design: <Title, as in the tutorial design>

**Status:** <draft | checked against repository | approved for implementation>, <YYYY-MM-DD>, <who approved>
<!-- One line only. History goes in design/records/. -->

This file plans `tutorialNN_manual.md`. The experiment, scripts, and outputs are
defined in [`tutorialNN_tutorial_design.md`](tutorialNN_tutorial_design.md); this
file decides how learners are taught them. It contains no manual prose and no
results.

## 1. Learners

- **Who they are:** <e.g. "researchers and students with basic hydrology">
- **They can already:** <skills and files from Section 0 of the tutorial design>
- **New to them:** <what this tutorial teaches about CaMa-Flood>

## 2. How learners think

<!-- Copied word for word from design/records/tutorialNN_06_chat_how_learners_think.md.
     Only the researcher changes this section. -->

<researcher's block>

## 3. Outcomes, sections, and checks

| Outcome (tutorial design, Section 1) | Taught in section | Learning Check that assesses it |
| --- | --- | --- |
| 1. <outcome> | <section number and title> | <check, in short> |

## 4. Section plan

<!-- One block per section, in the order learners do the work.
     Titles name what the section holds (not "Before you start" or "If …").
     Every section except the introduction and summary has at least one Learning
     Check; a section with more than one activity or figure has at least two. -->

### Section <n>: <title naming the content>

- **Question:** <the one question this section answers, as learners would ask it>
- **Learners do:** <commands to run and files to edit, in order, one action per step>
- **Activity (if any):** <activity from tutorial design 1.1> — starting file `<path>`; edit: <exact change>; completion check: <what learners see>
- **Ideas explained:** <each idea, where learners first use it; hydrology first, then the variable or file>
- **Diagram (if any):** <diagram number from Section 5>
- **Figure (if any):** <figure from tutorial design 4.3> — question it answers: <question>
- **Findings (researcher, written in Phase 3):** <empty until the runs exist>
- **Learning Checks:**
  - <Ask learners to explain why, or to decide something, using a named file, figure, or printed value. A multi-part check is a bullet list of complete questions, each ending in "?".>

## 5. Explanation diagrams

| # | Idea it explains | Used in section | File |
| --- | --- | --- | --- |
| 1 | <idea> | <section> | `appendices/reference_figures/tutorialNN_diagram01_<topic>.svg` |

## 6. Names used throughout

One name for each thing, used in every section, caption, and check.

| Thing | Name in the manual |
| --- | --- |
| <experiment `PROJ`> | <name> |
| <analysis area or site> | <name, e.g. "the delta study area"> |

## Appendix A. Verification and open decisions

### A.1 Verification table

| Statement | Evidence (file, script, setting, or run) | Status |
| --- | --- | --- |
| <command, path, or file named in Section 4> | <source> | Verified / Proposed / Researcher decision needed / Blocked |

### A.2 Open decisions

| # | Decision | Options and trade-offs | Blocks the manual? | Decided (date, choice) |
| --- | --- | --- | --- | --- |
````

### Template C — Manual

Copy to `tutorialNN_manual.md`. Each `<!-- … -->` note says which [writing rule](#writing-rules) applies; delete the notes when the section is written. Repeat the activity and figure section patterns as often as Section 4 of the manual design needs.

`````markdown
# TutorialNN: <Title, as in the tutorial design>

<One sentence: what learners do, what is run, and what is compared.>

By the end of TutorialNN you will be able to:

- <One short sentence starting with a verb, about one thing.>
<!-- One bullet per learning outcome in the tutorial design; no semicolons. -->

Contents:

1. [<Section 1 title>](#1-<anchor>)
2. [<Section 2 title>](#2-<anchor>)

## Appendices

These are in `appendices/`.

| Appendix | Read it when you want to know… |
| --- | --- |
| [Scripts](appendices/tutorialNN_scripts.md) | which script does each step, and what it reads and writes |
| [Reference figures](appendices/reference_figures/README.md) | what each figure should look like, to check your own |
| [Troubleshooting](appendices/tutorialNN_troubleshooting.md) | what to do if a script stops with a message, or your results look different |

Technical terms are explained in the [shared glossary](../glossary.md).

<One or two sentences from Section 6 of the tutorial design: what these results can and cannot show.>

In expected output, `...` marks lines left out or parts that differ on your computer, such as paths, user names, and times.

## 1. <Introduction and terminal set-up>

**<The question this section answers>**

<What learners need before starting, from Section 0 of the tutorial design, with links.>
At the repository root, set `cmf_root`:

```bash
pwd
cmf_root="$(pwd)"
```

`cmf_root` exists only in this terminal; set it again in a new one.

| Experiment (`PROJ`) | Script | What changes from <the first experiment> |
| --- | --- | --- |
| <name from Section 6 of the manual design> | `<script>` | <change> |

<!-- No Learning Check in the introduction. -->

## <n>. <Activity section: title naming what it holds>

**<The question this section answers>**

<Only the idea learners need for this step, hydrology first; one short paragraph.>

**Step 1 — <verb> <object>**

Open `<file>` in your text editor. On line <n>, change `<old>` to `<new>`.

**Step 2 — run the script**

Save the file, then run the script from the TutorialNN folder:

```bash
cd "${cmf_root}"
cd tutorial/tutorialNN_<name_of_activity>
<command, copied from the run report>
```

<details>
<summary>Expected output</summary>

```text
<output copied from the evidence folder>
```

</details>

<br>

**Step 3 — read the output**

<What the script did, read from its output, with units.>

**Troubleshooting:** [<problem>](appendices/tutorialNN_troubleshooting.md#<anchor>)

### Learning Check

- [ ] I can <explain or decide something, naming the file, line, or output it uses>.

## <n>. <Figure section: title naming what it holds>

**<The question this figure answers>**

<One sentence: why this figure is shown.>

<img src="appendices/reference_figures/tutorialNN_fig<number>_<topic>.png" width="750" alt="Figure <n>: <what it shows>">

*Figure <n>. <Every panel, units, colour scale and line colours, period, and place.>*

Your own figure is `out/figures/<file>`; compare it with Figure <n>.

<One paragraph discussing what the run shows hydrologically, built only from this figure's findings.>

**Check the numbers — <topic>**

<One sentence: what the command prints, and from which file in out/analysis/.>

```bash
cd "${cmf_root}"
cd tutorial/tutorialNN_<name_of_activity>
<command, copied from the run report>
```

- <A complete question about the printed values?>
- <A second question, if needed?>

<details>
<summary>Check your answer</summary>

```text
<output copied from the evidence folder>
```

<Answer in one or two sentences, with units.>

</details>

<br>

**Open question — <topic>**

<A question the run cannot settle, from Section 6 of the tutorial design or a finding.>

<details>
<summary>Think about it, then open</summary>

<Why it is open, and what would settle it.>

</details>

### Learning Check

- [ ] I can <explain why …, using Figure <n> and <file or value>>.

## <last>. Summary and open questions

- <One line per thing learners did, starting with a verb.>

Open questions:

- <A complete question?> (Section <n>)
`````

The two appendix pages start from these:

````markdown
# TutorialNN scripts

| Script | What it does | Reads | Writes | Used in section |
| --- | --- | --- | --- | --- |
| `s01_<name>` | <one line> | `<paths>` | `<paths>` | <n> |
````

````markdown
# TutorialNN troubleshooting

## <The message or symptom, as the learner sees it>

**Cause:** <one sentence>

**Fix:** <the step or command>
````

### Template D — Record

Copy to `design/records/tutorialNN_<number>_<kind>_<topic>.md`, then add one line for it to `design/records/README.md`.

````markdown
# Record <number> — <kind>: <topic>

| Field | Value |
| --- | --- |
| Tutorial | `tutorialNN_<name_of_activity>` |
| Phase | <0–6> |
| Date | <YYYY-MM-DD> |
| Kind | <chat / prompt / report / decision / evidence> |
| Who | <researcher / Chat AI / Agent AI> |
| Related files | <files this record is about, and earlier records it follows> |

## Content

<!--
chat:     a short summary, not the transcript — questions asked, answers given, options rejected and why
prompt:   the exact text sent to the agent or Chat AI
report:   the agent's reply, or a run log: revision, environment, commands, results, limitations
decision: each decision, the choice made, the reason, and who decided
evidence: this record is a folder of raw outputs; put a short README.md in it saying which run produced them
-->

<content>
````

### Template E — Folder README

Copy to `<folder>/README.md`. Keep it short and factual so an AI agent can read it quickly.

````markdown
# `<folder path from the tutorial root>`

**Purpose:** <one sentence: what this folder is for>
**Tutorial:** `tutorialNN_<name_of_activity>`
**In the learner package:** <yes / no / README only / provided files only>
**Used in:** <manual section(s), or "development only">

## Contents

| File or folder | What it is | Created by | Learner edits it? |
| --- | --- | --- | --- |
| `<name>` | <one line> | <provided / learner / script `s01_…` / researcher / agent> | <yes / no> |

## Rules for this folder

- <only what an agent must not get wrong here, e.g. "Only this README is tracked in Git; everything else is generated.">
````

For `out/README.md`, list the subfolders instead of files:

````markdown
| Folder | Created by | What it holds |
| --- | --- | --- |
| `<runname>/` | the run script, one per experiment (`PROJ`) | model output, namelists, logs, restart files |
| `analysis/` | `a01_…` | calculated data, especially comparisons between runs |
| `figures/` | `v01_…` | the learner's figures; compare with `appendices/reference_figures/` |
````

For `design/records/README.md`, keep an index:

````markdown
| # | Kind | File | Phase | One-line summary |
| --- | --- | --- | --- | --- |
| 01 | chat | `tutorialNN_01_chat_idea_brief.md` | 1 | <researcher's idea in their own words> |
````

### Template F — .gitignore

Copy to `.gitignore` in the tutorial folder. The repository's top-level `.gitignore` already ignores every folder named `out/`; these rules bring back only `out/README.md`.

````text
# Everything scripts write goes in out/; keep only its README.
!out/
out/**
!out/README.md

# Files the learner creates: list each one by name.
# input/<type>/<file_the_learner_creates>
# <script_the_learner_creates>.sh
````

## How this guide relates to the shared guides

| Document | What it gives you |
| --- | --- |
| [`README.md`](README.md) | Tutorial principles: learner tasks, files kept inside the tutorial folder, learner packages |
| [`how_to_develop_tutorials.md`](how_to_develop_tutorials.md) | What each specification decides, the review gates, and where feedback belongs |
| [`agent_tutorial_development.md`](agent_tutorial_development.md) | Rules the agent follows when implementing and running a tutorial |
| [`agent_manual_authoring.md`](agent_manual_authoring.md) | Rules the agent follows when writing a learner manual |
| [`glossary.md`](glossary.md) | Shared definitions; add new terms there, not in a tutorial |
| [`tutorial_requirements.csv`](tutorial_requirements.csv) | One row per tutorial: learner tasks and compliance checks |
| This guide | The step-by-step route through those rules, with prompts, the tutorial layout, and templates |

If a lesson from your tutorial applies to every tutorial, propose a change to the shared guide, not to this guide or your tutorial alone.
