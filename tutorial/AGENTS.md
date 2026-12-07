# Instructions for `tutorial/`

Follow the repository-wide rules in [`../AGENTS.md`](../AGENTS.md), including
approval, branch, data, research, and publication requirements. Use the
[development rules index](../docs/development_rules_index.md) to find guidance
for work that spans components.

For tutorial implementation, read
[`agent_tutorial_development.md`](agent_tutorial_development.md) and the target
tutorial's design specification. For learner-facing manuals, also read
[`agent_manual_authoring.md`](agent_manual_authoring.md). The human workflow is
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
- Scripts read shared data from `map/` and `inp/` without changing it, read
  tutorial inputs from `input/`, and write only to `out/`. The one exception
  is a tutorial that teaches a maintained map tool which writes into `map/`
  (for example, an input matrix for a new runoff dataset). Its design must
  name the new files, and existing files in `map/` are never changed.
- Files and scripts the learner creates are listed by name in the tutorial's
  `.gitignore`.
- Records go in `design/records/` as `tutorialNN_<number>_<kind>_<topic>.md`,
  are never rewritten, and are listed in `design/records/README.md`.
- Nothing about a specific tutorial is ever written into the guide.
