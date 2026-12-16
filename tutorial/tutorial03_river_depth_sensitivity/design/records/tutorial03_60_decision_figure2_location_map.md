# Record 60 — decision: Figure 2 shows where the three points are

| Field | Value |
| --- | --- |
| Tutorial | `tutorial03_river_depth_sensitivity` |
| Phase | 5 |
| Date | 2026-12-15 |
| Kind | decision |
| Who | researcher (Clara); edits by the AI |
| Related files | `v01_plot_results.py`; both designs; `tutorial03_manual.md`; `tutorial03_manual_with_figures.md`; `appendices/tutorial03_reference_figures.md`; `appendices/reference_figures/README.md` |

## Content

> pnhom pen isnt is the figure, make sure when you make a graph of the point, the users know where that point is, figure 2 is good but would it be too crowded to put the image of Figure 1a and 2 into one, do the discharge is directly pointing to the the spot it is located, maybe lets actually make a cusotm figure here and dont use the one from tutorial 02

The AI drew a layout mockup (map beside the 3 × 3 graphs). Lines from each point to its row crossed the delta, because Phnom Penh and Can Tho are close together. The researcher chose: **map in Figure 2, numbered points, no connector lines.**

## Changes

- **Figure 2 (`v01_plot_results.py`):** a map column on the left shows the upstream drainage area (shared `uparea.nc`, 99–109.5°E, 8–22°N, grey, log scale, colour bar in km²). The three points are numbered 1–3 from upstream, with boxed names. Each row of graphs is labelled with the same number. Data, colours, and the file name are not changed.
- **Tutorial design 4.3:** Figure 2 row names the map and its data.
- **Manual design Section 5:** the Tutorial02 location map and the "Find the three points" exercise are removed (Phnom Penh is not on that map); the table of points stays. Section 7: Figure 2 includes the map.
- **Manuals:** the exercise is replaced by one line pointing to Figure 2. Figure 2's lead sentence, alt text, and caption describe the map and the numbers. Reference-figures page caption copied from the manual.

## Checked

Figure 2 was drawn from placeholder time series in a scratch folder: the map, numbers, names, and colour bar fit without overlap. `out/` was not touched.

## Not done yet

`out/` is empty, so the real Figure 2 is not drawn. The researcher reruns the workflow, then `a01_analyze_outputs.py` and `v01_plot_results.py` (this also clears the pending rerun of record 59), checks Figure 2, and copies Figures 2–4 to `appendices/reference_figures/`. Save the output as record 61 (evidence).
