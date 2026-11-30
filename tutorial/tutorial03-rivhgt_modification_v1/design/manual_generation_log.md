# Tutorial03 v1 Manual Generation Log

Developer record for `../Tutorial_03_Manual (modified).md` and `../Tutorial03_Appendices/`.
Not part of the learner package.

## 2026-11-26 — v1 manual from the reviewed Manual Design

**Purpose.** Write the v1 manual from [`manual_design.md`](manual_design.md)
after the researcher's review (decisions 1–8), using the Tutorial02 writing
conventions. Every expected output comes from the run below.

**Revision and environment.** Repository `global-hydrodynamics/cmf_v5_beta`,
branch `v5-tutorial-clara`, HEAD `b7ed82db` (Tutorial03 files uncommitted).
Linux 6.6.87.2 (WSL2); GNU Fortran 15.2.0; `src_main/MAIN_cmf` built
2026-11-24 with NetCDF; Python 3.14.4 in the repository `.venv` (numpy 2.5.5,
netCDF4 1.7.5.1.post1, xarray 2026.9.0, pandas 3.1.1, matplotlib 3.11.2).
`cmf_colormap` was not importable, so the figures drawn here use `viridis`.

**Starting state.** Clean learner start in this folder: empty `map_modify/`,
`analysis/`, `figure/`; no `out/`; `RIVHGT_INCREMENT_M = 0.0`; no
`run-deep-channel.sh`.

**Commands run, in manual order** (outputs in `evidence_v1/`; the file prefix
is the manual section):

| Section | Command | Evidence | Result |
| --- | --- | --- | --- |
| 2 | `ls -lhF` in `map/mekong_15min/netcdf/` | `s02_ls_netcdf.txt` | `outclm.nc`, `rivhgt.nc` present |
| 2 | Channel-depth summary (Python) | `s02_rivhgt_summary.txt` | 6,566 river cells; 5,031 at 1.0 m; max 10.85 m |
| 3 | Edit line 19 to `3.0`; `python s01-prepare_map.py` | `s03_s01.txt` | Checksums identical to the baseline run |
| 5 | `cp`, two-line edit, `diff` | `s05_diff.txt`, `run-deep-channel.sh.txt` | `19,20c19,20` only |
| 6 | `bash s02-run_control.sh`; `bash run-deep-channel.sh` | `s06_control.txt`, `s06_deep.txt` | 43 s and 50 s (about 20 s each in the baseline run; machine load) |
| 6 | Listings; namelist `diff`; rerun refusal | `s06_ls_out.txt`, `s06_ls_deep.txt`, `s06_diff_nam.txt`, `s06_rerun.txt` | Namelists differ in `CRIVHGT`, `CRESTDIR`, `COUTDIR` only |
| 8 | Figure 1 command (before `a01`) | `s08_fig1.txt` | Works without analysis files |
| 8 | Change summary (Python) | `s08_numbers.txt` | 3.00 to 3.00 m; deepest 10.85 → 13.85 m |
| 9 | `a01 --validate-only`; `a01` | `s09_a01_validate.txt`, `s09_a01.txt` | Flood day 2000-09-21; sites as in the baseline run |
| 9–12 | Figure 2–5 commands | `s09_fig2.txt` … `s12_fig5.txt` | One `[SUCCESS] Wrote` line each |
| 10 | Three-site values (Python) | `s10_numbers.txt` | Phnom Penh +2.38 m depth, −0.62 m surface |
| 11 | Flooded-area values (Python) | `s11_numbers.txt` | 38,149 vs 34,383 km²; smaller on 355 of 366 days |
| 12 | Discharge differences (Python) | `s12_numbers.txt` | Higher 1,130, lower 2,140; cap 1,804 m³/s |
| 13 | `bash s04-downscale_event.sh`; Figure 6 command | `s13_s04.txt`, `s13_fig6.txt` | 95,543 pixels assigned; max 17.5362 / 16.0039 m; four compiler warnings |

Messages for the troubleshooting page that this run did not trigger
(the map script not edited, the map already existing, downscaling before the
analysis) were copied from the baseline evidence run of the same scripts
(`from_baseline_*.txt`).

**Figure checks.** Figures 2, 3, 4, and 5 drawn in this run were inspected to
write the Check the result answers. Figure 4's planned question (small and
large catchments in the fraction and area rows) was not clearly answerable from
the figure, so the manual asks when the two regional series agree and differ
instead (largest difference 8,775 km² on 15 November).

**Learner start restored afterwards.** `RIVHGT_INCREMENT_M` set back to `0.0`
(byte-identical to the source) and `run-deep-channel.sh` removed (kept here as
`evidence_v1/run-deep-channel.sh.txt`). Generated outputs remain in ignored
folders.

**Other work.** Teaching diagram `../explanation_figure/channel_cross_section.svg`
(well-formed XML; no SVG renderer is installed, so it was not rendered here).
Six terms added to `tutorial/glossary.md`: Channel depth, Downscaling, Flooded
fraction, Map parameter, Sensitivity experiment, Water-surface elevation.

**Checks.** All links and section anchors in the manual and appendix pages
resolve, including those into Tutorial01 and Tutorial02. Every line in the
manual's output blocks matches the evidence, with the repository path shown as
`...`. Sentences over about 30 words were shortened, except the opening sentence
and one Learning Check, which come from the design.

**Limitations.** The run was made by the Agent AI, not by a learner. The sites,
flood day, region, and downscaling crop remain provisional. No observations are
used.
