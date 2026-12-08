# Report: manual design check against the repository

**Record:** 16 · report · Phase 2, Step 2.3 · 2026-12-07
**By:** the AI as Agent AI, answering record 15. No script was changed, nothing run, nothing committed.

## Files inspected

- `design/tutorial03_manual_design.md` (draft, 11 sections), `design/tutorial03_tutorial_design.md` (approved), records 01–15.
- `design/provided/scripts/`: `s01-prepare_map.py` (lines 16, 19, 31–33, 98, 120–126), `run-experiment.sh` (lines 19–21, 49, 91, 97, 117, 126–145), `a01-analyze_outputs.py` (lines 25, 146–148, 219–221), `s04-downscale_event.sh` (lines 14–17, 39, 62, 79, 81), `v01-plot_results.py` (lines 26, 62, 65–230).
- `variable_table/output_variables.csv`; the guide (Sections 2, 5, 6) and Template B.
- Tools on the path: `ncdump` (absent), `cdo` (present), `gfortran` (present).

## Corrections made to the manual design

1. The note at the top: learner scripts do not exist yet; statements about them are Proposed, each with the provided line that supports it.
2. Section 2: learners find the exact `SOURCE = …` line in `s01_prepare_map.py`; how they see the `rivhgt.nc` excerpt is now open decision A.2 #6.
3. Section 7: the blank-cell idea now points to the `CNEXTXY = …nextxy_noedge.nc` line learners see in Section 4, so the Learning Check about blank cells can be answered from what they have seen.
4. Appendix A.1 rewritten: each statement now has its source line and status.

Section 2 "How learners think", the section order, and every section question are unchanged.

## Sections that cannot be done as planned

- Section 2, first step: the planned excerpt of `rivhgt.nc` needs a tool. `ncdump` is not installed (A.2 #6).
- Section 6: `a01` prints its choices with "PROVISIONAL" labels. The choices are now decided (record 08), so the labels would mislead learners; Phase 3 removes them (Proposed).

Every other step names a provided file or line, or a file the tutorial design says a script or the learner creates.

## Decisions still needed (blocking first)

1. A.2 #6 (blocks Section 2): how learners see the `rivhgt.nc` excerpt: a `python -c` line, `s01_prepare_map.py` printing a few values, or `cdo info`.
2. A.2 #5 (not blocking): reference figures numbered in the manual's reading order, with the tutorial design's 4.3 table updated to match.
3. A.2 #4 (not blocking): figure-section Learning Checks are provisional until the findings exist.

## Guide gaps

- Step 2.3 asks whether each named file "exists, or is listed in Section 5 of the tutorial design". When learner scripts are adapted from provided files in Phase 3, neither is quite true; this report marks them Proposed with the provided line as evidence.
- Step 2.3 Step 2 again uses `git diff` on a folder not yet in Git.
