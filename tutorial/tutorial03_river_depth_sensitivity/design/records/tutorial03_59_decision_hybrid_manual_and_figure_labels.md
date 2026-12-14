# Record 59 — decision: hybrid manual adopted; figure labels say "water surface elevation"

| Field | Value |
| --- | --- |
| Tutorial | `tutorial03_river_depth_sensitivity` |
| Phase | 5 |
| Date | 2026-12-10 |
| Kind | decision |
| Who | researcher (Clara); edits by the AI |
| Related files | `tutorial03_manual.md`; `tutorial03_manual_with_figures.md`; `a01_analyze_outputs.py`; `v01_plot_results.py`; both designs; `appendices/tutorial03_reference_figures.md`; `appendices/tutorial03_troubleshooting.md`; records 57–58 |

## Content

> instead of saying this:  "Water surface" shows the water surface elevation., can you please fix the figure. also i like the hydrbid version, feel free to implement into tutorial 03

## Changes

- **Manual:** the hybrid version (records 57–58) is now `tutorial03_manual.md`. The trial file `tutorial03_manual_ste_trial.md` is removed. The sentences that explained the "Water surface" label are removed, and the expected `[FLOOD DAY]` line says "water surface elevation".
- **Manual with figures:** rebuilt from the new manual (banner, approved-figure paths, one sentence after the plotting step).
- **Scripts:** `v01_plot_results.py` labels `sfcelv` "Water surface elevation, end of day" in Figures 2–4 and in the title of Figure 2. `a01_analyze_outputs.py` says "water surface elevation" in its docstring, its NetCDF title and flood-day rule attributes, and its `[FLOOD DAY]` line. The attribute name `control_peak_water_surface_m` is not changed. Values and file names are not changed.
- **Manual design:** "water surface" → "water surface elevation" for the quantity, except in the AI's first-draft block (kept as history) and where it means the top of the water. Section 7 gives the researcher's chain as the reason and lists what the manual no longer discusses. Learning Checks and section questions copied from the manual.
- **Tutorial design:** the same rename, except the researcher's quoted question from record 02.
- **Appendices:** reference-figure captions copied from the manual; troubleshooting rewritten to the STE rule (numbered fix steps, condition first).

## Not done yet

The AI could not rerun `a01_analyze_outputs.py` and `v01_plot_results.py`, because the run was not permitted in this session. Until the researcher reruns them, the figures in `out/figures/` and `appendices/reference_figures/` still show the old label, and the new `[FLOOD DAY]` line has no recorded output. Save the rerun output as `tutorial03_60_evidence_<date>/` and copy Figures 2–4 to `appendices/reference_figures/`.
