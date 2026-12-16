# `design/records/`

**Purpose:** Step-by-step development records, one file per record.
**Tutorial:** `tutorial03_river_depth_sensitivity`
**In the learner package:** no
**Used in:** development only

## Read first

These records explain the tutorial as it is now. Read them before the others.

| Record | What it holds |
| --- | --- |
| 08 | Run settings and the three points (Guide 01 settings, flood day) |
| 21 | Python environment and colour map (viridis) |
| 32, 46 | Approved findings and their reasons (now in the manual design) |
| 43 | The latest full run from a clean start, with every exercise command |
| 61 | Manual review fixes (Vientiane flood-day drop, captions, sea level) |
| 62, 63 | Current layout of Figures 4–6 |
| 64 | Folder names (`design/solutions/`) |
| 65 | Figure numbering, Figure 3 layout, legible figures, "Original Channel" |

A record with a number in "Replaced by" was later changed or reversed: read the newer record for what holds now. A dash means the record still holds.

## Index

The record numbers are in the order the records were saved. The index has two parts: the first draft that the guide produced, and the researcher's edits after it.

### Part 1 — First draft (records 01–51)

Phases 1–4: the idea, the designs, the scripts and runs, the findings, and the manual, up to its approval in record 51.

| # | Kind | File | Phase | One-line summary | Replaced by |
| --- | --- | --- | --- | --- | --- |
| 01 | chat | `tutorial03_01_chat_idea_brief.md` | 1 | Researcher's idea: the sensitivity of deepening river channels by 3 m; the water level need not drop by the same amount, especially near the outlet | — |
| 02 | chat | `tutorial03_02_chat_idea_brief_additions.md` | 1 | Learner task (3 m deeper map + copied run script selecting it); expectation as questions: full 3 m drop everywhere? change from upstream to outlet? | — |
| 03 | chat | `tutorial03_03_chat_design_discussion.md` | 1 | Audience (done T01, T02), Mekong 2000 cold start, +3 m every cell, Control vs Deep Channel, named points chosen by the AI, existing figures, runs < 5 min, shared data unchanged | — |
| 04 | chat | `tutorial03_04_chat_design_discussion_sources.md` | 1 | Nothing reused from Guide 01 or earlier Tutorial 03; figures come from this tutorial's runs; learners briefly see how the original river-depth map is made | — |
| 05 | chat | `tutorial03_05_chat_provided_scripts_and_figures.md` | 1 | Guide 01 example's learner scripts and six figures copied to `design/provided/`; plan all six figures | — |
| 06 | prompt | `tutorial03_06_prompt_design_check.md` | 1 | Exact Step 1.3 prompt: check the draft design against the repository, with the researcher decisions to keep | — |
| 07 | report | `tutorial03_07_report_design_check.md` | 1 | Design checked against the repository: depth rule and model mechanism verified; run script differs from mek02 in river network and time step; five blocking decisions | — |
| 08 | decision | `tutorial03_08_decision_design_review.md` | 1 | Blocking decisions: three points and flood day approved; Guide 01 run settings (nextxy_noedge, DT 600 s) and its two boxes; departure from the guide's same-results rule | — |
| 09 | decision | `tutorial03_09_decision_design_approval.md` | 1 | Tutorial design approved; depth rule shown in one sentence with Figure 1 | — |
| 10 | chat | `tutorial03_10_chat_how_learners_think.md` | 2 | How learners think: AI-drafted at the researcher's request, corrected and approved; AI first draft kept for the manual design section "AI's assumptions on how learner's think" | — |
| 11 | chat | `tutorial03_11_chat_how_learners_think_correction.md` | 2 | Researcher correction: water-depth/water-surface bullet removed; confusion is that the water level may not drop by 3 m when the channel is deepened 3 m | — |
| 12 | decision | `tutorial03_12_decision_guide_title_rules.md` | 2 | Guide and Template B changed: section kinds and title rules; Step 2.2 plan redone from the new rules | — |
| 13 | chat | `tutorial03_13_chat_manual_design_discussion.md` | 2 | Section orders considered; plan from the new title rules; Figure 2, diagram 2, length, and area names decided by the AI by the guide | 14 |
| 14 | decision | `tutorial03_14_decision_eleven_sections.md` | 2 | 11-section plan chosen; guide rule added: few, short headings; figures sharing a topic share a section | — |
| 15 | prompt | `tutorial03_15_prompt_manual_design_check.md` | 2 | Exact Step 2.3 prompt: check the manual design against the repository | — |
| 16 | report | `tutorial03_16_report_manual_design_check.md` | 2 | Manual design checked: statements sourced to provided script lines; rivhgt excerpt needs a tool (ncdump missing); a01 PROVISIONAL labels to remove | — |
| 17 | decision | `tutorial03_17_decision_manual_design_review.md` | 2 | s01 prints shared-map values (option b); figures renumbered; review items A, B, C; manual design approved | 65 (figure numbers) |
| 18 | decision | `tutorial03_18_decision_reference_figures_hidden.md` | 2 | Figures appear only after the plotting command; reference figures mentioned once at the start, never shown; guide and templates changed | — |
| 19 | prompt | `tutorial03_19_prompt_implementation.md` | 3 | Implementation prompt drafted by the Chat AI from records 07, 08, 14–18; awaiting the researcher's corrections | — |
| 20 | report | `tutorial03_20_report_implementation.md` | 3 | Scripts adapted to the layout; solutions, reset, .gitignore, READMEs; syntax checks passed; commands listed; a02 prefix and reset rule raised | — |
| 21 | decision | `tutorial03_21_decision_names_and_colour_map.md` | 3 | a02 name kept; existing Python environment used, so figures use viridis | — |
| 22 | evidence | `tutorial03_22_evidence_20261207/` | 3 | Raw logs of the Step 3.3 run: commands 0–9, output checks, isolation, rerun, reset | 43 |
| 23 | report | `tutorial03_23_report_run_20261207.md` | 3 | Run from a clean start: all commands finished; Control run 389 s, workflow about 11.5 min (over the 5-minute limit); checks passed | — |
| 24 | decision | `tutorial03_24_decision_more_threads.md` | 3 | OMP_NUM_THREADS 4 → 8 to shorten the run | 27 |
| 25 | evidence | `tutorial03_25_evidence_20261207/` | 3 | Raw logs of the rerun with 8 threads, from the reset | 43 |
| 26 | report | `tutorial03_26_report_run_8_threads.md` | 3 | 8 threads slower than 4 (Control 449 s vs 389 s); results identical | — |
| 27 | decision | `tutorial03_27_decision_four_threads.md` | 3 | Back to 4 threads; about 11.5 min accepted; no rerun (results identical) | — |
| 28 | report | `tutorial03_28_report_numbers_behind_figures.md` | 3 | Numbers behind each figure, chosen with Guide 01's manual; the four numbers it prints match this run | — |
| 29 | chat | `tutorial03_29_chat_findings_draft.md` | 3 | Findings for Figures 1–6, AI-drafted at the researcher's request (option c); awaiting approval | 30 |
| 30 | chat | `tutorial03_30_chat_findings_revised.md` | 3 | Findings revised: "outlet" for "mouth"; Section 8 condensed; awaiting approval | 31 |
| 31 | chat | `tutorial03_31_chat_findings_final.md` | 3 | Findings with "river mouth" (not "outlet"); awaiting approval | 32 |
| 32 | decision | `tutorial03_32_decision_figures_and_findings.md` | 3 | Six figures approved and copied to reference_figures; findings approved into the manual design; Section 2 "river mouth" | 65 (figure numbers, redrawn) |
| 33 | report | `tutorial03_33_report_registry_row_phase3.md` | 3 | Registry row checked after Phase 3: R-column values with evidence; CSV still unsaved on disk | — |
| 34 | decision | `tutorial03_34_decision_progress_table.md` | 4 | Progress table: guide rule, Step 0.4 prompt, template design/README.md; filled in here | — |
| 35 | prompt | `tutorial03_35_prompt_diagrams.md` | 4 | Exact Step 4.1 prompt: draft the two explanation diagrams | — |
| 36 | decision | `tutorial03_36_decision_diagrams_revised.md` | 4 | Diagram 1 in a plain font; diagram 2 removed; guide asks for plain sans-serif fonts | 37 |
| 37 | decision | `tutorial03_37_decision_plain_diagrams.md` | 4 | Guide: plain, straightforward diagrams (no hand-drawn style); diagram 1 redrawn with straight lines | 38 |
| 38 | decision | `tutorial03_38_decision_diagrams.md` | 4 | Diagram 1 approved; diagram 2 removed | — |
| 39 | prompt | `tutorial03_39_prompt_write_manual.md` | 4 | Exact Step 4.1 prompt: write the manual from the designs and evidence | — |
| 40 | report | `tutorial03_40_report_write_manual.md` | 4 | Manual, scripts and troubleshooting pages written from the evidence; Learning Checks finalised; glossary: Namelist | — |
| 41 | decision | `tutorial03_41_decision_opening_sentence.md` | 4 | Researcher's opening sentence; guide and Template C: concise, specific opening sentence | — |
| 42 | decision | `tutorial03_42_decision_guide_from_modified_manual.md` | 4 | Comparison with the modified manual; guide, idea brief, Steps 3.3–3.4, and Template B changed to close the gaps | — |
| 43 | evidence | `tutorial03_43_evidence_20261208/` | 4 | Rerun from a clean start with every exercise command (ex02–ex11); results identical to records 22 and 25 | — |
| 44 | chat | `tutorial03_44_chat_findings_reasons_draft.md` | 4 | Reasons added to the findings, and a whole-map summary finding; AI draft awaiting approval | 46 |
| 45 | report | `tutorial03_45_report_manual_revised.md` | 4 | Manual revised to the new guide: opening question, source lines, 18 exercises from recorded commands, places shown, reasons, Yamazaki 2025 | — |
| 46 | decision | `tutorial03_46_decision_reasons_approved.md` | 4 | Reasons and new findings approved; revised manual stands | — |
| 47 | chat | `tutorial03_47_chat_manual_review.md` | 4 | Learner review: nine points, all accepted and applied | — |
| 48 | decision | `tutorial03_48_decision_learner_run_fixes.md` | 4 | Eleven fixes from the researcher's learner run; guide and templates changed | — |
| 49 | decision | `tutorial03_49_decision_captions_and_open_endings.md` | 4 | Captions cut to what the figure does not show; open questions end plainly; guide and Template C changed; record 48 rules checked | — |
| 50 | decision | `tutorial03_50_decision_remove_repeats.md` | 4 | Steps and exercises that only repeat removed; guide rule widened, exercise minimum relaxed | — |
| 51 | decision | `tutorial03_51_decision_manual_review.md` | 4 | Manual approved; Phase 4 closed | — |

### Part 2 — Edits after the first draft (records 52 onward)

Phase 5 onward, grouped by topic. Within a topic, records are in number order.

#### Content and accuracy

Review rounds, findings, and fixes to what the manual says.

| # | Kind | File | Phase | One-line summary | Replaced by |
| --- | --- | --- | --- | --- | --- |
| 52 | chat | `tutorial03_52_chat_review_round1.md` | 5 | Review round 1: seven problems (four content, three wording) | — |
| 53 | decision | `tutorial03_53_decision_review_round1_fixes.md` | 5 | Review round 1 fixed: designs synced with the manual, summary claim, Phnom Penh wording checked, long sentences split; Yamazaki claim open | 54 (citation) |
| 54 | decision | `tutorial03_54_decision_no_citation.md` | 5 | Yamazaki (2025) removed; guide makes research citations optional and checked | — |
| 61 | decision | `tutorial03_61_decision_manual_review_fixes.md` | 5 | Fixes from the manual review: Figure 6 shared colour bars (gap removed), summary figure numbers, Vientiane flood-day drop explained, Figure 4 water-surface-elevation bullet, captions, sea-level wording | 62 (Figure 6 layout) |

#### Writing style

How the manual is worded.

| # | Kind | File | Phase | One-line summary | Replaced by |
| --- | --- | --- | --- | --- | --- |
| 57 | decision | `tutorial03_57_decision_one_idea_one_place.md` | 5 | STE trial manual (not approved); guide: one idea, one place; main and secondary ideas; model relation carries the reason; "water surface elevation" in examples | 58 |
| 58 | decision | `tutorial03_58_decision_ste_where_it_applies.md` | 5 | Guide: where STE applies (steps, captions, lists) and plain English (explanations, Learning Checks); trial manual revised to it | 59 |
| 59 | decision | `tutorial03_59_decision_hybrid_manual_and_figure_labels.md` | 5 | Hybrid manual adopted; scripts and designs say "water surface elevation"; captions and troubleshooting synced; rerun of a01/v01 pending | 65 (rerun) |

#### Figures and names

Figure layout, legibility, numbering, and experiment names.

| # | Kind | File | Phase | One-line summary | Replaced by |
| --- | --- | --- | --- | --- | --- |
| 60 | decision | `tutorial03_60_decision_figure2_location_map.md` | 5 | Figure 2 gets a map of the three points, numbered 1–3 to match its rows; Tutorial02 location map and "Find the three points" removed; rerun pending | 65 |
| 62 | decision | `tutorial03_62_decision_wide_flood_day_figures.md` | 5 | Figures 4–6 wide again (too tall on GitHub): maps in one row with colour bars below; guide judges figures at GitHub width | 63 (Figure 6 spacing) |
| 63 | decision | `tutorial03_63_decision_figure6_spacing.md` | 5 | Figure 6: white space between the maps and their colour bars removed | — |
| 65 | decision | `tutorial03_65_decision_figures_and_names_20261215.md` | 5 | Decisions of 15–16 Dec saved late: captions and one figure sequence, Figure 3 layout, legible figures in true shape, "Original Channel", results from the 15 Dec run | — |

#### Process and folders

Workflow steps, phase decisions, and folder names.

| # | Kind | File | Phase | One-line summary | Replaced by |
| --- | --- | --- | --- | --- | --- |
| 55 | decision | `tutorial03_55_decision_guide_design_sync.md` | 5 | Guide Steps 4.2–4.3: fixes update the manual design in the same change; Phase 5 closed | — |
| 56 | decision | `tutorial03_56_decision_ready.md` | 6 | Phase 6 skipped; tutorial ready for learners; guide makes Phase 6 optional | — |
| 64 | decision | `tutorial03_64_decision_rename_solutions_folder.md` | 5 | `design/reference/` renamed `design/solutions/` (tutorial, template, guide), so "reference" means only the reference figures | — |

## Rules for this folder

- Records are `tutorial03_<number>_<kind>_<topic>.md`; `<number>` is the next free number in the index above, and `<kind>` is `chat`, `prompt`, `report`, `decision`, or `evidence`.
- A record is never rewritten; add a new one, and add one line for it to the index above.
- A record saved after the manual's first approval goes in Part 2, under the topic it is mostly about (add a topic if none fits).
- When a new record changes or reverses an earlier one, write the new number in the earlier record's "Replaced by" cell, and update the "Read first" list.
