# Instructions for `tutorial/`

Follow the repository-wide rules in [`../AGENTS.md`](../AGENTS.md), including
approval, branch, data, research, and publication requirements. Use the
[development rules index](../docs/development_rules_index.md) to find guidance
for work that spans components.

For any tutorial work, read
[`tutorial_development_guide.md`](tutorial_development_guide.md) and the target
tutorial's designs. The guide now holds the rules that were in
`agent_tutorial_development.md` and `agent_manual_authoring.md`; those files
only point to it. The older human workflow is
[`how_to_develop_tutorials.md`](how_to_develop_tutorials.md).

For tutorial figures, consult the Visualization Gallery and catalog for
scientifically suitable existing methods, and apply the
[`cama-visualization` Skill](../.agents/skills/cama-visualization/SKILL.md).
Creating or reviewing a tutorial figure does not authorize Gallery publication.

## Building or changing a tutorial

Follow [`tutorial_development_guide.md`](tutorial_development_guide.md):
Section 2 (tutorial layout), Section 3 (naming rules), and the phase the
tutorial is in. Do not break these rules:

- Each tutorial is its own folder `tutorial/tutorialNN_<name_of_activity>/`
  with the Section 2 layout.
- Every folder has a `README.md`, updated in the same change as the files in
  that folder.
- Learner scripts sit at the top of the tutorial folder with `s01_`, `a01_`, or
  `v01_` prefixes. Solutions and the reset script go in `design/reference/`.
- Every script and figure is reused, adapted, or new, with its source in
  Section 4.4 of the tutorial design. Originals of adapted files are kept
  unchanged in `design/provided/`. See "Reuse, adapt, or create" in Section 6 of
  the guide.
- Scripts read shared data from `map/` and `inp/`, read tutorial inputs from
  `input/`, and write to `out/` by default. Writing outside the tutorial
  folder is allowed only where the tutorial design names the files and gives
  the reason. See "Where scripts write" in Section 2 of the guide. Agents
  never edit `map/`, `inp/`, or `src_main/` themselves.
- Files and scripts the learner creates, and their solutions in
  `design/reference/`, are listed in the tutorial's `.gitignore` by their path,
  starting with `/`: answers are never in Git. The reset script stays in Git.
- A tutorial has one manual, `tutorialNN_manual.md`. A tutorial too long for
  one manual becomes two tutorials, each with its own row in
  `tutorial_requirements.csv`.
- Agents follow Section 4 "Working with the agent" of the guide in every
  phase: one step at a time, stop at every researcher step, run and verify the
  workflow from a clean start with its output saved as evidence, and never
  change `tutorial_requirements.csv`.
- Manuals follow Section 5 "Writing style" of the guide. Scripts, runs, and
  the facts in a manual follow Section 6 "Scripts, runs, and evidence".
  Templates are only in `templates/`; copy them from there.
- Records go in `design/records/` as `tutorialNN_<number>_<kind>_<topic>.md`,
  are never rewritten, and are listed in `design/records/README.md`.
- Nothing about a specific tutorial is ever written into the guide.
