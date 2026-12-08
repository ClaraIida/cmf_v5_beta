# Decision: script names kept; existing Python environment used

**Record:** 21 · decision · Phase 3, Step 3.2 · 2026-12-07
**Decided by:** the researcher (Clara).

> keep the same of existing files and scripts. since this isn't a visualization tutorial or figure buidling tutorial, use the python settings that exist

## Decisions

- `a02_prepare_downscale_input.py` keeps its name, as in the approved tutorial design, although the guide (Section 2) says a helper has no step prefix. Recorded as a departure from the guide.
- Tutorial design A.2 #8 (colour map): nothing is installed; the existing `.venv` is used. `cmf_colormap` is not in it, so `v01_plot_results.py` prints its `[WARNING]` line and draws with `viridis`. Reason: the tutorial teaches a model sensitivity, not figure making.
