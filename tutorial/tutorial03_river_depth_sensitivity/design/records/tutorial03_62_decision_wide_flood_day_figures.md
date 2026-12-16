# Record 62 — decision: Figures 4–6 wide again, maps in one row

| Field | Value |
| --- | --- |
| Tutorial | `tutorial03_river_depth_sensitivity` |
| Phase | 5 |
| Date | 2026-12-16 |
| Kind | decision |
| Who | researcher (Clara); edits by the AI |
| Related files | `v01_plot_results.py`; `tutorial03_manual.md`; `tutorial03_manual_with_figures.md`; `appendices/tutorial03_reference_figures.md`; `appendices/reference_figures/tutorial03_fig04–06_*.png`; `../tutorial_development_guide.md` |

## Content

> the figures look good in vs code, put now they are way too vertical oriented in the github browser (figures 4-6) can you please keep their sizing how the used to be

Before the true-shape rule, Figures 4 and 5 were drawn 12 × 9 inches and Figure 6 12 × 11, with stretched maps. Going back to those sizes with true-shape maps left wide white gaps between the map columns (checked in a scratch render). So the AI kept the old wide shape by a new layout instead.

## Changes

- **Figures 4 and 5:** the four maps in one row, colour bars below them, 13 × 6 inches; panel titles on two lines.
- **Figure 6:** the four maps in one row (flooded fraction pair, flooded area pair, each pair with one colour bar below it), the graph below, 13 × 10 inches.
- **Manuals:** Figures 4–6 shown at `width="100%"`; Figure 6 caption describes the pairs.
- **Guide:** a manual is judged at GitHub's width (about 850–900 px), not a 1,000 px preview; figures should be wider than tall where the content allows; tall maps go side by side in one row.

## Checked

All three drawn from the 15 December run in a scratch folder and viewed at 864 px: wide, no gaps, no overlapping text. Data and colours unchanged.
