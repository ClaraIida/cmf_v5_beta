# Tutorial03 Manual Generation Log

Developer record for `../manual_tutorial03-rivhgt_modification.md`. Not part of
the learner package.

## 2026-11-26 — AI-generated baseline manual and evidence run

**Purpose.** Produce an AI-generated baseline of the Tutorial03 manual by
following Guide01 (Step 22 implementation run, Step 25 manual writing) and the
shared guides as the maintainer wrote them, before commit `b7ed82db`. The
researcher will revise this baseline separately and compare the two.

**Revision and environment.**

| Item | Value |
| --- | --- |
| Repository | `global-hydrodynamics/cmf_v5_beta`, branch `v5-tutorial-clara`, HEAD `b7ed82db`; Tutorial03 files uncommitted |
| System | Linux 6.6.87.2 (WSL2), 8 CPUs; `OMP_NUM_THREADS=4` from the run script |
| Fortran | GNU Fortran 15.2.0 (Ubuntu); `src_main/MAIN_cmf` built 2026-11-24 with `DCDF = -DUseCDF_CMF` |
| Python | 3.14.4 in the repository `.venv`; numpy 2.5.5, netCDF4 1.7.5.1.post1, xarray 2026.9.0, pandas 3.1.1, matplotlib 3.11.2 |
| `cmf_colormap` | Not importable (see Limitations) |

**Starting state.** `map_modify/`, `analysis/`, and `figure/` contained only
`.gitkeep`; `out/` did not exist; `s01-prepare_map.py` had
`RIVHGT_INCREMENT_M = 0.0`; no `run-deep-channel.sh`.

**Commands run** (from `tutorial/tutorial03-rivhgt_modification/`, `.venv`
activated). Raw outputs are in `evidence_2026-11-26/` (file numbers in
brackets).

1. Edited `RIVHGT_INCREMENT_M` to `3.0`; `python s01-prepare_map.py` [01];
   reran without `--force` to capture the exists message [01b]. The
   not-edited message [01c] was captured with the unedited Guide01 copy and
   `--output` in a scratch folder (no file written).
2. `cp run-experiment.sh run-deep-channel.sh` and the two-line edit;
   `diff` [02]; the copy is kept as `run-deep-channel.sh.txt`.
3. `sh s02-run_control.sh` [03] (18 s); `sh run-deep-channel.sh` [04] (19 s).
4. Namelist `diff` [05]; `ls -lhF out/control` [06]; rerun refusal [07];
   eight-file inspection [08]. No warning or error lines in either
   `log_CaMa_2000.txt`.
5. `sh s04-downscale_event.sh` before the analysis, to capture its refusal [09].
6. `python a01-analyze_outputs.py --validate-only` [10]; `python a01-analyze_outputs.py` [11].
7. Comparison with `reference_analysis/` (the Guide01 reference run) [12].
8. `sh s04-downscale_event.sh` [13] (16 s including the build).
9. `python v01-plot_results.py` [14].
10. `python -m unittest design/test_downscale_input.py`: 1 test, OK.
11. Read-only checks for Section 2 and 3: `ls -lF src_main/MAIN_cmf` [00_main_cmf],
    `rivhgt.nc` summary [00_rivhgt_summary], and a check that the sample
    `rivhgt.nc` equals `max(1.0, 0.1 × √outclm)` for all 6,566 cells (maximum
    absolute difference 5.7 × 10⁻⁷ m).

**Results.**

- Map: 120 × 80, 6,566 valid and 3,034 missing cells; source and output
  SHA-256 identical to the Guide01 reference run.
- Namelists differ only in `CRIVHGT`, `CRESTDIR`, and `COUTDIR`.
- All eight outputs: `(time, lat, lon) = (366, 120, 80)`, first and last time
  2000-01-02 and 2001-01-01.
- Event: Phnom Penh cell (60, 94), interval end 2000-09-22 (represented
  2000-09-21), Control `sfcelv` 12.497422 m (reference run 12.497420 m).
- Compared with the reference run, the analysis series differ by at most
  0.18 m³/s in site discharge, 0.0001 m in site depths and elevations, and
  87 km² in daily regional flooded area. The event-day values quoted in the
  manual are identical at the precision shown.
- Downscaling: 129,600 pixels, 95,543 assigned per case; maximum depth
  17.5362 m (Control) and 16.0039 m (Deep Channel), identical to the reference
  run.
- The first `s04` run printed four `-Wconversion` compiler warnings for
  `downscale_flddph_trib.F90`; the build and run succeeded.

**Learner start restored afterwards.** `RIVHGT_INCREMENT_M` set back to `0.0`
(byte-identical to the Guide01 source), and `run-deep-channel.sh` deleted.
Generated outputs remain under `out/`, `map_modify/`, `analysis/`, and
`figure/`; all are ignored by Git (checked with `git check-ignore`).

**Limitations.**

- `cmf_colormap` could not be imported: the `.venv` editable install points to
  the repository's former folder name (`~/clara-v5-beta`). `v01-plot_results.py`
  then silently uses `viridis` instead of `shade_rainbow`, so the figures from
  this run differ in colour from `sample_figure/`; the plotted values are the
  same. The manual shows the `sample_figure/` images and notes the fallback.
  `sample_figure/` was not regenerated.
- The figure comparison was visual (Figure 1 inspected); no pixel comparison.
- The run was made by the Agent AI in the developer checkout, not by a learner
  from a package. Learner reproduction (R8) has not been reviewed.
- Scientific choices (sites, event, region, crop) remain provisional; see
  `../tutorial_design.md` Section 9.
