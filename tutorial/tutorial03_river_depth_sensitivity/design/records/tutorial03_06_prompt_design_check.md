# Prompt: design check against the repository

**Record:** 06 · prompt · Phase 1, Step 1.3 · 2026-12-07
**Sent by:** the researcher (Clara), as "go ahead with step 1.3"; the AI, in both roles, filled in the guide's Step 1.3 prompt as below. Exact prompt text follows.

```text
Task: check and revise the Tutorial Design for tutorial/tutorial03_river_depth_sensitivity/
against the current repository. Do not implement the tutorial.

Read first:
- tutorial/tutorial03_river_depth_sensitivity/design/tutorial03_tutorial_design.md (the draft)
- tutorial/tutorial03_river_depth_sensitivity/design/records/tutorial03_01_chat_idea_brief.md,
  tutorial03_02_chat_idea_brief_additions.md, tutorial03_03_chat_design_discussion.md,
  tutorial03_04_chat_design_discussion_sources.md and
  tutorial03_05_chat_provided_scripts_and_figures.md (the reasons for the decisions)
- tutorial/tutorial_development_guide.md (layout, naming rules, Section 6
  "Scripts, runs, and evidence") and
  tutorial/templates/tutorialNN_tutorial_design.md (Template A)
- tutorial/README.md (the registry column guide) and the root AGENTS.md

Researcher decisions — keep these unchanged; report a contradiction instead
of working around it:
- Learners have done Tutorials 01 and 02.
- Mekong, one year: 1 January 2000 to 1 January 2001; Control and Deep Channel
  both start cold, with no restart file, and read inp/repo-mek_1deg/runoff2000.nc.
- 3 m is added to every river cell.
- Two experiments, Control and Deep Channel; only the river depth differs.
- A few named river points; the AI chooses them, using common sense.
- All six provided figures (design/provided/figures/) are used.
- The provided scripts in design/provided/scripts/ are the starting material.
- Learners see briefly how the original river-depth map is made.
- Runs are short (under 5 minutes).
- Shared map and runoff data stay unchanged.

Investigate, at least:
- Inputs: map/mekong_15min/ and inp/repo-mek_1deg/runoff2000.nc — paths, format,
  variables, units, missing values, and which files are shared (read-only).
- Configuration: how a run selects the river-depth file (RIVHGT), how the
  starting river depth is made, and which existing script or workflow the
  tutorial should reuse (the provided run-experiment.sh versus the maintained
  GOSH sample).
- Outputs: outflw, rivdph, sfcelv, fldfrc — units, whether each is an interval
  mean or a snapshot, time-coordinate convention, and missing values; how the
  outlet water level is set.
- Tools: the provided analysis, downscaling, and plotting scripts — what each
  reads and writes, and the inputs the high-resolution flood map needs; do not
  propose writing a new tool where one exists.
- Learner tasks: whether each can start from a file present in the repository
  and produce a file absent at the start.
- The named points, the flood day, and the delta study area: where each falls
  on the river network.

Read the README.md in each tutorial folder first; it lists what the folder holds.
Revise tutorial03_tutorial_design.md in place. Keep the template's headings. Mark every
technical statement as one of:
- Verified — give the file, function, variable, or setting that shows it
- Proposed — an implementable choice not yet approved
- Researcher decision needed — the repository cannot settle it
- Blocked — a file, tool, or behaviour you could not inspect or run

Do not choose sites / regions / dates / thresholds yourself: list options with
trade-offs in Appendix A.2 (exception: the researcher asked the AI to propose
the named points). Do not run simulations, create data or figures, change
model source code, commit, or push.

Reply with: the files you inspected; the main corrections to the draft; the
researcher decisions still needed, blocking ones first; and a proposed list of
small implementation tasks for Phase 3.
```
