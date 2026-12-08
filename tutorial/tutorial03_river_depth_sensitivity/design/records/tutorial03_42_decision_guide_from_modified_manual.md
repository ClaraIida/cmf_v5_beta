# Record 42 — decision: guide changes from the researcher's modified manual

| Field | Value |
| --- | --- |
| Tutorial | `tutorial03_river_depth_sensitivity` |
| Phase | 4 (after Step 4.1) |
| Date | 2026-12-08 |
| Kind | decision |
| Who | researcher (Clara); comparison and edits by the AI |
| Related files | `tutorial/tutorial03-rivhgt_modification_v1/Tutorial_03_Manual (modified).md` (read at the researcher's request); `tutorial03_manual.md`; guide Section 5, Steps 1.1, 3.3, 3.4; Template B |

## Content

> i want you to reat the tutorial 03 manual (modified), compare how you think it does a better job, then change the tutorial guidleine to help reach the most optimal version of the tutorial

### Where the modified manual does better

| # | The modified manual | This tutorial's manual | Cause in the guide |
| --- | --- | --- | --- |
| 1 | Ends Section 1 with a question to carry ("Which output changes the most…?") and answers it in the summary | no opening question | not asked for |
| 2 | Shows the map tool's settings lines (`HC`, `HP`, `HMIN`) where it explains the depth rule | the rule in one sentence | "Source first" covers excerpts, not the maintained file behind a value |
| 3 | Many exercises with commands (Find, Check the numbers), answers holding the printed output | almost no exercise commands | exercise commands were never run in Phase 3, so the manual had no evidence for them |
| 4 | Discussions give the hydrological reason ("discharge grows downstream because each cell carries the water from everything upstream"; "nearer the sea, the water downstream holds the surface up") | numbers with few reasons | "Give a cause only when the results show it" and number-only findings |
| 5 | Model-choice questions: why a 1 m minimum; add 3 m to the map or to the formula (`HO=3.0`); two kinds of discharge | one open question | no rule asking for them |
| 6 | Shows where the sites are (recalls Tutorial02 Figure 1a) and gives each cell and distance | places never shown | no rule asking for it |
| 7 | Turns numbers into meaning: a 1 m channel made 4 m deep holds four times the water, a 10.85 m one about 28 % more | raw numbers | no rule asking for it |
| 8 | Summary answers the opening question with one research-backed conclusion and Further reading (Yamazaki 2025) | no reference | no reference asked for in the designs |
| 9 | Several exercises per section | none in most sections | no minimum |

Where this tutorial's manual follows rules the modified one predates (kept): reference figures out of sight; no "provisional" labels; scripts and folders in the new layout; "river mouth" naming; the researcher's opening sentence.

### Guide and template changes (outside this tutorial)

- Section 5 "Words": **Source first** also asks for the few lines of the maintained file that set a value; **Research** reference comes from the idea brief and appears as Further reading, linked to one conclusion.
- Section 5 "Titles and layout": new **opening question** rule.
- Section 5 "Figures": "Only what the run shows" replaced by **Explain the hydrology, from what supports it** (a "because" from the model's relations, other outputs of the run, or basic hydrology; otherwise an open question); new **Numbers that carry meaning** and **Show where the places are**.
- Section 5 "Exercises": new **How many**, **Model-choice questions**, **Exercise commands are evidence too**.
- Step 1.1 idea brief: "Research to cite".
- Step 3.3 prompt: also run every exercise command the manual design plans, and save its output.
- Step 3.4 findings: each finding with its reason where supported; unsupported reasons go to open questions.
- Template B: "Opening question" and "Research to cite" in Section 1; "Exercises" and "Places shown" in each section block; Findings carry reasons.

### Not changed

This tutorial's manual and designs are not yet revised to these rules; that needs a reference from the researcher, planned exercise commands run as evidence, and findings with reasons.
