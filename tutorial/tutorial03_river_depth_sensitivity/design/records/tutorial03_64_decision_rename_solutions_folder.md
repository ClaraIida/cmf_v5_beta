# Record 64 — decision: `design/reference/` renamed `design/solutions/`

| Field | Value |
| --- | --- |
| Tutorial | `tutorial03_river_depth_sensitivity` |
| Phase | 5 |
| Date | 2026-12-16 |
| Kind | decision |
| Who | researcher (Clara); edits by the AI |
| Related files | `design/solutions/`; `.gitignore`; `README.md`; `design/README.md`; `design/tutorial03_tutorial_design.md`; `../tutorial_development_guide.md`; `../AGENTS.md`; `../templates/` |

## Content

The researcher asked whether the reference figures should move to `design/reference/`. The AI advised against it: `design/` is not in the learner package, so the appendix page would lose its images, and that folder holds answers learners must not see. It suggested renaming the folder instead, because "reference" was used for two different things (answer files and reference figures). The researcher: "yes rename it to design/solutions".

## Changes

- Folder `design/reference/` → `design/solutions/` in this tutorial and in the template folder.
- Path updated in `.gitignore` (both answer files still ignored), the tutorial and design READMEs, the tutorial design, the guide, `tutorial/AGENTS.md`, and the templates.
- Not changed: earlier records (never rewritten; they keep the old path), the archive, and Tutorial02 (paused).
- The reference figures stay in `appendices/reference_figures/`.

## Checked

`tutorial03_reset.sh` finds the tutorial folder from its own place two levels down, so it works unchanged (`bash -n` passed). `git check-ignore` confirms both answer files in `design/solutions/` are ignored. No mention of `design/reference` is left outside the records, archive, and Tutorial02.
