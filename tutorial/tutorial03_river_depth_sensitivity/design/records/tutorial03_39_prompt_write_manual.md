# Record 39 — prompt: write the manual

| Field | Value |
| --- | --- |
| Tutorial | `tutorial03_river_depth_sensitivity` |
| Phase | 4 (Step 4.1, Step 3) |
| Date | 2026-12-08 |
| Kind | prompt |
| Who | researcher (Clara): "approved, go to step 3"; the AI filled in the guide's prompt |
| Related files | designs; records 20–33, 38; evidence records 22 and 25 |

## Content

```text
Task: write the learner manual for tutorial/tutorial03_river_depth_sensitivity/.

Read first:
- design/tutorial03_tutorial_design.md and design/tutorial03_manual_design.md (approved)
- design/records/README.md, the Phase 3 run report, and its evidence folder
- tutorial/tutorial_development_guide.md: Section 5 "Writing style", Section 6
  "Scripts, runs, and evidence", and Phase 4
- tutorial/templates/tutorialNN_manual.md (Template C) and the appendix
  templates tutorialNN_scripts.md and tutorialNN_troubleshooting.md
- tutorial/glossary.md and the root AGENTS.md

Write:
- tutorial03_manual.md from Template C, one section per block in Section 4 of
  the manual design, in that order;
- appendices/tutorial03_scripts.md: what each script reads and writes;
- appendices/tutorial03_troubleshooting.md: only problems in the Phase 3 logs;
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
