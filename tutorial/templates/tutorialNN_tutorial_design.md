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

<path, grid, extent, variables used; which files are shared and read-only, and any shared file the tutorial changes (named in Section 5)>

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
| 1 | <question> | <file in `out/analysis/`> | <`v01_…`> |

How each figure looks. The researcher approves this before any plotting code is written.

**Figure 1 — <topic>**

- **Panels:** <what each panel shows, in order>
- **Map area or places:** <named area or points>
- **Dates:** <day or period>
- **Colours:** <colour map and range; which panels share a scale; line colour of each experiment>
- **Labels:** <titles, axis labels, and units>
- **Approved:** <researcher, YYYY-MM-DD>

### 4.4 Where the scripts and figures come from

Choose reuse, adapt, or create for each one, as "Reuse, adapt, or create" in Section 6 of the guide says.

| Script or figure | Reused, adapted, or new | Source (path, or what was searched) | What changes | Approved (researcher, date) |
| --- | --- | --- | --- | --- |
| <`s01_…`> | <adapted> | <original path; copy in `design/provided/<file>`> | <what changes> | <name, YYYY-MM-DD> |
| <Figure 1> | <new> | <folders searched> | — | <name, YYYY-MM-DD> |

## 5. Workflow, files, and deliverables

| Step | Script | Reads | Writes | Learner edits? |
| --- | --- | --- | --- | --- |

Names fixed for this tutorial:

- Folder: `tutorial/tutorialNN_<name_of_activity>/`
- Manual: `tutorialNN_manual.md` (one manual; a longer tutorial becomes two tutorials)
- Scripts: <`s01_…`, `a01_…`, `v01_…`, in run order>
- Inputs: provided `input/<type>/<file>`; learner-created `input/<type>/<file>` (listed in `.gitignore` as `/input/<type>/<file>`)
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

Files written outside `out/` (see the guide's "Where scripts write"): <none / each file, with why: the learner's task in `input/<type>/`; a new file a maintained map tool adds to `map/`; or another outside change, with its reason, how the tutorial's files are told apart, how shared data and other tutorials are protected, and how to reproduce and undo it>.
