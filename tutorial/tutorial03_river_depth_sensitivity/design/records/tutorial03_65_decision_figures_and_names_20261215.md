# Record 65 — decision: figure layout, legibility, numbering, and "Original Channel" (15–16 December)

| Field | Value |
| --- | --- |
| Tutorial | `tutorial03_river_depth_sensitivity` |
| Phase | 5 |
| Date | 2026-12-16 (records decisions made 2026-12-15 and 2026-12-16) |
| Kind | decision |
| Who | researcher (Clara); edits by the AI |
| Related files | `v01_plot_results.py`; `a01_analyze_outputs.py`; both manuals; both designs; `appendices/`; `../tutorial_development_guide.md`; `../templates/tutorialNN_manual.md` |

## Why this record

These decisions were made in conversation after record 60 and applied to the files, but no record was saved at the time. This record collects them, so that the "Replaced by" column of the index can point to them. Quotes are the researcher's words.

## Decisions

1. **Every figure has a caption; diagrams are figures.** "whenever there is a figure, there needs to be a caption, even in just the example figure"; "call the diagrams figures". The channel diagram is Figure 1, and the result figures are Figures 2–7 in one sequence; files renamed `tutorial03_fig02_…` to `tutorial03_fig07_…`. Replaces the numbering of records 17 and 32.
2. **Three-points figure (now Figure 3) layout.** After record 60: the upstream-area map keeps the blue–green colours of Tutorial02 Figure 1a ("i want the colors to stay"), sits on the right, aligned with the top, with more white border and more space from the graphs; no numbers ("the points are obvious you dont need to add numvers"); larger title; more space between the graphs; names in semi-transparent white boxes. Replaces the grey map, left position, and numbers of record 60.
3. **Discussion points to the figure.** "use the figures colors and outputs, visually, to explain what is happening"; no lead-in sentences such as "change in the two directions". Added to the guide.
4. **Legible figures, true map shape, clear legends.** "make this a univerival rule, apply to this tutorial and the tutroial guideline"; "make the legend more clear, put figures in teh right crs". 12 pt text set once in the script, display width = drawn inches × 72 (or 100 %), maps drawn with aspect 1 / cos(middle latitude), one titled legend below the graphs. Added to the guide and template. (Later width and layout changes: records 62 and 63.)
5. **Results in the manual from the 15 December run.** The reference figures were redrawn from the researcher's run of 15 December (`out/`, unchanged since), not from a new run. This replaces the evidence record that record 60 asked for.
6. **"Control" renamed "Original Channel"** in words, figure labels, and printed output; `PROJ="control"`, folder, script, and file names unchanged. "the Original Channel" in sentences ("make sure you ad "the" Orignal Channel where it makes sense"). Added to the guide as a naming rule (name experiments by their difference).
7. **Tutorial02 paused.** "dont worry about tutorial 02 for now i will remake it later". Changes go to the guide and Tutorial03 only.

## Checked

Each figure was drawn from the 15 December run and viewed at full width; `py_compile` of `a01_analyze_outputs.py` and `v01_plot_results.py` passed; the yearly means at the three points in the manual match `out/analysis/three_points.nc`.
