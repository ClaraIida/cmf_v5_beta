# Decision: guide change to title rules during Step 2.2

**Record:** 12 · decision · Phase 2, Step 2.2 · 2026-12-07
**Decided by:** the researcher (Clara). Edits made by the AI on her instruction ("yes, apply it with your three changes").

## Why

The researcher found the first section titles inaccurate ("create", "make", "meet the two experiments") and "analyse" overused. She said "everything should be coming from the tutorial guidelines" and pasted a proposal to tighten the guide's title rules. The Chat AI found the proposal's premise partly out of date (the rules are in the guide's Section 5, not `agent_manual_authoring.md`) and proposed three changes: replace the "Analyse the <what>" rule instead of adding beside it; add a title rule for figure sections; drop the duplicate rule about the bold question.

## What changed (outside this tutorial's folder)

- `tutorial/tutorial_development_guide.md`, Section 5 "Titles and layout": the verb-and-object rule and the "Analyse the <what>" rule are replaced by section kinds (do / explain / read a figure), each with its title rule; titles use only words already known; one section, one job; a file, map, or setting is explained in an earlier section than the one where learners change it. The rule against "If…", "Before you start" and figure names in titles is kept.
- Same file, Step 2.2 prompt (Step 1, item 1): give each section its kind before its title; the explain-before-change order.
- Same file, Step 2.4 review prompt: read the titles alone, as a list.
- Same file, Phase 2 checklist: the titles-as-a-list check.
- Same file, Phase 2 common problems: two rows (task titles that lose the idea; every figure title with the same verb).
- `tutorial/templates/tutorialNN_manual_design.md` (Template B), Section 4: a **Kind** line, and the title placeholder names the three kinds.

## Departure

Tutorial 03 is no longer built from one version of the guide: Phase 1 used the guide before this change; Phase 2 from Step 2.2 on uses the guide after it. The section plan is redone from the new rules, starting from a clean list, as a test of the rules (the proposal's own suggestion).
