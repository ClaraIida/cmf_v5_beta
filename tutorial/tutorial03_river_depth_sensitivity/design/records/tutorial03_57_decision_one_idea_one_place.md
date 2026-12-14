# Record 57 — decision: one idea, one place; water surface elevation

| Field | Value |
| --- | --- |
| Tutorial | `tutorial03_river_depth_sensitivity` |
| Phase | 5 |
| Date | 2026-12-10 |
| Kind | decision |
| Who | researcher (Clara); edits by the AI |
| Related files | `tutorial03_manual_ste_trial.md` (Simplified Technical English trial); guide Section 5 |

## Content

The researcher asked for a trial of ASD-STE100 Simplified Technical English on the manual, in a separate file, `tutorial03_manual_ste_trial.md`. `tutorial03_manual.md` is not changed. The trial is not approved yet.

The researcher's corrections in the trial:

> you should not that water surface elevation and water surface are different. do not use water surface when explaining water surface elevation.

> deeper channel --> less flood --> more discharge at same day when further downstream --> deeper water --> hence WSE converges to default depth run

> this isn't necessarily a large part of the understanding for the tutorial, yet i feel like it keeps being mentioned

In the trial, Section 7 now explains the smaller downstream drop once: the relation, one table of yearly means (3 m minus the increase in water depth gives the drop), and two sentences. The flood-day table, the numbered chain, the Vientiane flood-day paragraph, the second Learning Check, a Section 8 clause, and the repeat in the summary were cut.

## Guide changes (outside this tutorial)

- Section 5 "Keep only what is needed": new rules **One idea, one place** and **Main and secondary ideas**.
- Section 5 "Figures, tables, and diagrams": new rule **Let a model relation carry the reason**.
- Two examples changed from "water surface" to "water surface elevation" ("Explain the hydrology" and the "Read a figure" title example).

## Not changed

The scripts `a01_analyze_outputs.py` and `v01_plot_results.py` still label `sfcelv` "Water surface". The STE rules are not in the guide; the researcher decides after reading the trial.
