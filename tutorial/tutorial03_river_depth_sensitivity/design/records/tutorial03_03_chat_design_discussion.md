# Design discussion: river-depth sensitivity

**Record:** 03 · chat · Phase 1, Step 1.2 · 2026-12-07
**Who:** the researcher (Clara) and the AI acting as Chat AI. A summary, not a transcript. The researcher's answers are quoted word for word.

## Questions asked and the researcher's answers

| # | Question (Chat AI) | Researcher's answer |
| --- | --- | --- |
| 1 | Audience: what have learners done before; which files and environments do they start with? | "learners have already done tutorial 01 and 02." |
| 2 | Region, period, cold start or restart? | "Tutorial03 runs one year: 2000, from 1 January 2000 to 1 January 2001. Both Control and Deep Channel start cold, with no Restart file, and read the runoff file inp/repo-mek_1deg/runoff2000.nc." The researcher also asked: "Is this not clear from the data given?" |
| 3 | Deepen every river cell, or only some? Show how the original river-depth map is made? | "add to every cell." (Whether to show how the original map is made was not answered.) |
| 4 | Two experiments with only the river depth different? Names? | "yes two experiments, only river depth has changed". Names used in the answer to question 2: Control and Deep Channel. |
| 5 | Named points, a river profile, or a basin map for upstream versus near the outlet? Who chooses the points? | "a few named river points. you can choose the points, but use your common sense." |
| 6 | Which results and figures besides the water surface; downscaling? | "you have the figures that are generated, those should be used in the tutorial. that will help guid you what you should teach." |
| 7 | Constraints: run time; shared data unchanged? | "short run times (less than 5 mins)"; "shared map and runoff data stay unchanged" |

## Decisions recorded

- Learners have done Tutorials 01 and 02.
- Region: Mekong (`inp/repo-mek_1deg/`), one year, 1 January 2000 to 1 January 2001; both experiments start cold, with no restart file; runoff `inp/repo-mek_1deg/runoff2000.nc`. Not verified yet (Step 1.3).
- Deepening: 3 m added to every river cell.
- Two experiments, Control and Deep Channel, differing only in river depth.
- Comparison along the river: a few named river points. The researcher delegates the choice of points to the AI ("use your common sense"); the agent proposes them in Step 1.3 from the repository, and the researcher approves them in Step 1.4.
- Figures: the existing generated figures set what the tutorial teaches. Which folder they come from is asked in the next turn (record 04 or later).
- Run time under 5 minutes per tutorial run (to be checked in Step 1.3 and Phase 3).
- Shared map and runoff data stay unchanged.

## Options rejected and why

- Deepening only some rivers: rejected; the researcher chose every cell.
- A river profile or a basin-wide map for the upstream–outlet comparison: not chosen; the researcher chose named points.

## Still open

- Whether learners see how the original river-depth map is made (question 3, second part).
- Which existing scripts and figures to reuse, and from which folder (question 6).
