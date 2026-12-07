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

<!-- Copied word for word from design/records/tutorialNN_<number>_chat_how_learners_think.md.
     Only the researcher changes this section. -->

<researcher's block>

## 3. Outcomes, sections, and checks

| Outcome (tutorial design, Section 1) | Taught in section | Learning Check that assesses it |
| --- | --- | --- |
| 1. <outcome> | <section number and title> | <check, in short> |

## 4. Section plan

<!-- One block per section, in the order learners do the work.
     Write titles, questions, and Learning Checks by Section 5 "Writing style" of
     the guide. Titles name what the section holds (not "Before you start" or "If …").
     One to three Learning Checks per section; at least two in a section with a
     figure or with two or more exercises; none in the introduction, the
     figure-making section, or the summary. -->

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
