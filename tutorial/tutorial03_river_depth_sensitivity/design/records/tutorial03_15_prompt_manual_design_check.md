# Prompt: manual design check against the repository

**Record:** 15 · prompt · Phase 2, Step 2.3 · 2026-12-07
**Sent by:** the researcher (Clara), as "then we can proceed"; the AI, in both roles, filled in the guide's Step 2.3 prompt as below. Exact prompt text follows.

```text
Task: check and revise the Manual Design for tutorial/tutorial03_river_depth_sensitivity/
against the current repository. Do not write the manual or change scripts.

Read first:
- tutorial/tutorial03_river_depth_sensitivity/design/tutorial03_manual_design.md (the draft)
- tutorial/tutorial03_river_depth_sensitivity/design/tutorial03_tutorial_design.md (approved)
- tutorial/tutorial03_river_depth_sensitivity/design/records/README.md and the records it lists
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

Revise tutorial03_manual_design.md in place. Mark every technical statement
Verified (with its source), Proposed, Researcher decision needed, or Blocked.
Do not add results, findings, or interpretations. Do not commit or push.

Reply with: the files you inspected; the corrections you made; any section
that cannot be done as planned; and the decisions still needed, blocking ones first.
```
