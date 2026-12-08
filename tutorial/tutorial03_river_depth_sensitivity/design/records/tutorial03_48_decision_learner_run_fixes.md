# Record 48 — decision: fixes from the researcher's learner run

| Field | Value |
| --- | --- |
| Tutorial | `tutorial03_river_depth_sensitivity` |
| Phase | 4 (Step 4.3) |
| Date | 2026-12-08 |
| Kind | decision |
| Who | researcher (Clara); fixes by the AI |
| Related files | `tutorial03_manual.md`; `appendices/`; manual and tutorial designs; guide Section 5 and Step 4.1; Templates C and folder |

## Content

The researcher followed the manual and listed eleven points (her words, shortened). Her test run's output was not saved, so there is no evidence folder for it.

| # | Researcher | Change in this tutorial | Guide or template change |
| --- | --- | --- | --- |
| 1 | "this wording is weird: spill onto the floodplain almost at once" | "a stream carrying 1 m³/s would get a channel only 0.1 m deep, so even a little extra water would overflow onto its floodplain" | — |
| 2 | "can the section titles be a bit more concise" | titles of two to five words (e.g. "Compare channel depth", "Map the flood day") | headings: two to five words |
| 3 | Section 4 repeats Section 3's question; "put this all into section 3 or 5 and make it more concise" | copying and editing the run script merged into "Run both experiments" (now Section 4); 11 sections became 10 | a do section covers one task from preparation to result; no two sections answer near-identical questions |
| 4 | "I don't always think that the prompt question should be necessary" | bold questions removed from the do sections (1, 3, 4, 5) | bold question only in explain and figure sections and the summary; Template C |
| 5 | "this section is [not] contributing … Step 4 — compare the two namelists" | removed; the `diff` of the two run scripts shows the difference; tutorial design outcome 4 check changed accordingly | no check that repeats one already shown |
| 6 | "why arent there the figures in the reference figures appendix" | new page `appendices/tutorial03_reference_figures.md` shows the six figures with their captions; the Appendices table links to it | appendix page `tutorialNN_reference_figures.md` in the layout, the figure rule, Template C, and the Step 4.1 list |
| 7 | `[ERROR] Outputs already exist in …/out/control …` | likely cause: `s03_run_deep_channel.sh` run before its edits were saved (still `PROJ="control"`); troubleshooting entry added, warning not to use `--force` in that case | — |
| 8 | "the cmf root is always followed by a prompt to go to the tutorial 03 folder" | Section 1 also sets `t03`; every command block in the tutorial folder starts with `cd "${t03}"` | the manual sets `tNN` beside `cmf_root`; command blocks start with `cd "${tNN}"`; Template C |
| 9 | "make a note to refresh the tutorial window for the figures to appear after running v01" | one line after the plotting step | rule in "Figures, tables, and diagrams" |
| 10 | "is this necessary?" ("Think about it — blank cells later") | removed (the captions say what blank cells are); replaced by "Check the numbers — the deepest channels", from the lines `s01` prints | each exercise adds something the text and captions do not say |
| 11 | "Section 9 and 10 setting are very similar" | separated by scale: Section 8 "Map the flood day" (the basin, Figures 3–4); Section 9 "Measure flooding in the delta" (Figures 5–6) | — |

The manual design keeps its section blocks with a note on the renumbering and merge; the manual is the current text. Commands now start with `cd "${t03}"` instead of the two `cd` lines of the evidence run (record 43); their output is unchanged.
