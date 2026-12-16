# Record 61 — decision: fixes from the review of the manual with figures

| Field | Value |
| --- | --- |
| Tutorial | `tutorial03_river_depth_sensitivity` |
| Phase | 5 |
| Date | 2026-12-16 |
| Kind | decision |
| Who | researcher (Clara); review and edits by the AI |
| Related files | `v01_plot_results.py`; `tutorial03_manual.md`; `tutorial03_manual_with_figures.md`; `design/tutorial03_manual_design.md`; `appendices/tutorial03_reference_figures.md`; `appendices/reference_figures/tutorial03_fig06_flooded_area.png` |

## Content

The researcher asked: "relook over the manual with figures, anything else to edit?" The AI listed 13 points; the researcher answered "apply al of thse changes please". During the work she added:

> also please notice the white spacing in figure 6 that is epearting the left figures from their flooded area bar

## Changes

- **Figure 6 (`v01_plot_results.py`):** each map row has one colour bar on the right, shared by its two maps (they already shared one scale); figure 10 → 9 inches wide. This removes the white gap between the left maps and the right column. Data and colours unchanged. Reference PNG redrawn from the 15 December run.
- **Summary table (Section 10):** figure numbers updated to the manual's numbering (2; 3, 5; 3, 5; 6; 7).
- **Vientiane on the flood day:** line in Section 7 said the water depth at Vientiane "does not change". That holds for the yearly mean only. On 21 September the drop is 4.20 m, because the discharge is 2,331 m³/s lower: the Deep Channel passes the water earlier (higher in June–July, lower August–October, same yearly mean; read from `out/analysis/three_points.nc`). The text now says "yearly mean", and the Check the numbers answer explains the 4.20 m.
- **New finding for Figure 4:** the water-surface-elevation map follows the land height, 0 m near the river mouth to 5,062 m in the north (from `out/control/o_sfcelv2000.nc`, 21 September 2000). Added as a bullet, so the Section 8 Learning Check about this map has an answer in the text.
- **Section 7:** a second Learning Check (the point with the smallest drop).
- **Sea level (Section 10):** "The model has no sea level at the river mouth" → "The model is given no sea level: the water level just beyond the river mouth is fixed at 0.0 m", matching Section 7.
- **Captions:** Figure 2 names its three maps; Figure 3 names its columns and line colours; Figure 6 names its rows, shared colour bars, dashed box, and line colours. Reference-figures page copies them.
- **Wording:** "Figures 2 to 7" in the introduction; "Figure 4/5 shows" instead of "The first/second figure"; "the" before Deep Channel in two sentences; "water-surface-elevation graphs (third column)" instead of "right column", because the map is now the right column.

## Checked

Figure 6 drawn in a scratch folder from the 15 December run and viewed at 700 px: no gap, text legible, colour bars aligned with their rows. Both manuals received the same edits (each edit matched exactly once). `out/` was not touched.

## Not done

The researcher's own `out/figures/` still holds the old Figure 6 until she runs `python v01_plot_results.py` again.
