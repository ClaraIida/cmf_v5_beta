# Decision: figures appear only when learners make them; reference figures hidden

**Record:** 18 · decision · Phase 2, Step 2.4 · 2026-12-07
**Decided by:** the researcher (Clara).

> i should only mention i only want the figures to be created when the user runs the command to create the figures, the reference_figures should be "hidden" from users. you can mention them at the beginnign of the document. please apply to the tutorial guideline

Read as: result figures appear in the manual only from `out/figures/`, after the learner runs the plotting command; the approved answer figures in `appendices/reference_figures/` are mentioned once, at the start of the manual (the Appendices table), and never shown or linked in a section, exercise, or Learning Check. "Hidden" is read as "out of sight in the manual", not as a hidden folder or removal from the learner package. Explanation diagrams are not answers and are still shown where used.

## Changes outside this tutorial's folder

- `tutorial/tutorial_development_guide.md`: Section 5 "Figures, tables, and diagrams" — learner figures exist only after the plotting command; new rule "Reference figures stay out of sight"; Section 2 layout comments for `reference_figures/` and `out/figures/`.
- `tutorial/templates/tutorialNN_manual.md` (Template C): Appendices row reworded ("if yours is missing or looks different") with a comment that it is the only mention.
- `tutorial/templates/tutorialNN_name_of_activity/appendices/README.md` and `appendices/reference_figures/README.md`: purpose and rules reworded to match.

## Changes in this tutorial

- `appendices/README.md`, `appendices/reference_figures/README.md`: same rewording.
- Tutorial design Section 1: outcome checks 5 and 6 are "the figures appear in `out/figures/`" plus the answers, not "match the reference figures".
- Manual design Section 1: the reference figures are mentioned once, in the Appendices table.

## Departure

As in records 12 and 14: the guide changed during this build.
