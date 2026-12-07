# `tutorial/templates/`

**Purpose:** Starting files for a new tutorial, copied from the templates in [`../tutorial_development_guide.md`](../tutorial_development_guide.md).
**In the learner package:** no
**Used in:** Tutorial Development Guide, Phase 1 onwards

## Contents

| File or folder | What it is | Guide template | When it is copied |
| --- | --- | --- | --- |
| `tutorialNN_name_of_activity/` | Empty tutorial folder with the Section 2 layout: every folder, its `README.md`, and `.gitignore` | E, F | Phase 1, Step 1.1 |
| `tutorialNN_tutorial_design.md` | Tutorial design | A | Phase 1, Step 1.2, to `design/tutorialNN_tutorial_design.md` |
| `tutorialNN_manual_design.md` | Manual design | B | Phase 2, Step 2.2, to `design/tutorialNN_manual_design.md` |
| `tutorialNN_manual.md` | Learner manual | C | Phase 4, Step 4.1, to `tutorialNN_manual.md` |
| `tutorialNN_scripts.md` | Appendix: what each script reads and writes | C | Phase 4, Step 4.1, to `appendices/tutorialNN_scripts.md` |
| `tutorialNN_troubleshooting.md` | Appendix: problems actually met | C | Phase 4, Step 4.1, to `appendices/tutorialNN_troubleshooting.md` |
| `tutorialNN_number_kind_topic.md` | One development record | D | Each record, to `design/records/tutorialNN_<number>_<kind>_<topic>.md` |

## How to use the tutorial folder

From the repository root:

```bash
cp -r tutorial/templates/tutorialNN_name_of_activity tutorial/tutorialNN_<name_of_activity>
```

Then, in the new folder, replace every `NN` and `<placeholder>`, and delete the `<!-- … -->` notes once they are done.

## Rules for this folder

- Templates contain only placeholders. Nothing about a specific tutorial is ever written here.
- Change a template here and in the guide in the same change, so they stay the same.
- Changing a template affects only tutorials made afterwards.
