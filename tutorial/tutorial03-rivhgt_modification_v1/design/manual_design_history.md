# Manual Design history — kept for the reasons behind each rule

*This is the full manual design as it stood on 2026-12-02, before it was restructured into writing rules, building blocks, section specs, and adaptation steps. It is not used to write the manual: [manual_design.md](manual_design.md) is. Keep it for the dates and reasons behind each decision.*

---

# Manual Design — Tutorial03 v1: Modify the River-Depth Map

*Reviewed 2026-11-26. The v1 manual, `../Tutorial_03_Manual (modified).md`, was written
from this design the same day ([generation log](manual_generation_log.md)).*

This design follows the Tutorial02 [Manual Design](../../tutorial02-mekong_netcdf_4exp/design/manual_design.md)
and its writing rules. The experiment itself is defined in
[`../tutorial_design.md`](../tutorial_design.md); this file only decides how to
teach it. The earlier AI-generated manual is kept for comparison as
[`../../Tutorial_03_original/manual_tutorial03-rivhgt_modification_old.md`](../../Tutorial_03_original/manual_tutorial03-rivhgt_modification_old.md).

Numbers below come from the 2026-11-26 run of the same scripts
([run log](../../Tutorial_03_original/design/manual_generation_log.md)).
They will be checked again in a fresh v1 run before the manual is written.

---

## Decisions

| # | Decision | Status |
| --- | --- | --- |
| 1 | Tutorial02 is required first. §1 reminds learners to set `cmf_root` at the repository root (2026-12-01, replaces "no reminder" from 2026-11-26); later commands simply use it | Decided 2026-12-01 |
| 2 | Control is run with `bash s02-run_control.sh`, as in the old manual; §4 says in one sentence that it runs `run-experiment.sh` | Decided 2026-11-26 |
| 3 | All analysis scripts run once in §7 (`a01`, `s04`, then `python v01-plot_results.py` for all six figures), as Tutorial02 Part B does with `v00`; §8–§13 only read their figure (see [Making the figures in §7](#making-the-figures-in-7)). Replaces the 2026-11-26 decision to run one Python block per figure section, which showed learners Python internals (`runpy`) | Decided 2026-12-01 |
| 4 | The figure sections (§8–§13) show the learner's own figures from `figure/`; the reference figures go on an appendix page | Decided 2026-11-26 |
| 5 | One teaching diagram: a channel cross-section | Decided 2026-11-26 |
| 6 | The "add 3 m vs change the formula" comparison stays in the main text, for now | Decided 2026-11-26 |
| 7 | Script names stay as they are; the learner's script is `run-deep-channel.sh` | Decided 2026-11-26 |
| 8 | One manual file, `Tutorial_03_Manual (modified).md`, sections 1–14; not split into parts (Tutorial02 is being split into two separate tutorials) | Decided 2026-11-26 |

---

## Who the manual is for

Learners who have finished Tutorial01 and Tutorial02, with a basic
understanding of hydrology (discharge, hydrographs, floodplains, how a flood
wave travels downstream). Questions may ask them to reason hydrologically;
what is new to them is how CaMa-Flood represents rivers. They can already set
`cmf_root`, switch on the Python environment, read a GOSH script, copy it with
a new `PROJ`, compare files with `diff`, and read a NetCDF file with a short
Python command.

New to them: changing a map parameter, the channel shape the model assumes
(bed, bank top, water depth, water surface), flooded fraction versus flooded
area, difference maps, and downscaling.

## What learners should be able to do

1. Say what the river-depth map means for the river, and how the map tools make it.
2. Explain why adding 3 m to the map is not the same as changing the formula.
3. Make a deeper copy of the map without changing the shared map, and check it.
4. Point a copied experiment at the new map, with nothing else changed.
5. Tell discharge, water depth, water-surface height, and flooded fraction apart, and say which is a daily average.
6. Explain how water in a deeper channel can be deeper while its surface is lower.
7. Turn flooded fraction into flooded area and add it up over a region.
8. Analyse a difference map whose sign changes across the basin.
9. Say what one-minute downscaling adds, and what it does not show.
10. Say why the comparison shows the model's sensitivity, not a real channel project.

Learning Checks never ask learners to predict a result, judge accuracy, compare
with real rivers, or settle an open question.

## How the manual is written

These are the writing edits made in Tutorial02, carried over in full. The
source and dates of each are in the Tutorial02 Manual Design.

**Layout**

- Each section: the question in bold → the idea → commands → output → what it
  means → exercise → troubleshooting link → Learning Check.
- Working folder (researcher request, 2026-12-01): the first command block of
  every section that runs commands starts with `cd "${cmf_root}"` and
  `cd tutorial/tutorial03-rivhgt_modification_v1` (or the folder it needs).
  Repeat the pair when a command follows one that moved into another folder
  (§6: `diff` after the `out/deep_channel` listing).
- One manual file; sections numbered 1–14 (`## 1.`); subheadings `### 2.1`;
  `### Learning Check` is not numbered.
- Titles say what the section contains. No "If…", "When…", "Before you
  start", "Getting started", or "Next steps".
- Discuss every figure's findings right after it (researcher requests,
  2026-12-01: first "explain every figure as in Figure 1", then "interpret the
  results in a hydrology approach", as Yamazaki (2025) discusses each figure
  and its findings after it). One or two short paragraphs: what the figure
  shows, with the run's numbers, and the hydrological reason in plain words
  (explanation rule above). This replaces the per-panel bullets for Figures
  2–6; Figure 1 keeps Clara's bullets. Exercises the discussion answers are
  removed; the ones kept ask what it does not say (Check the numbers commands,
  §12's Can Tho question, open questions).
- Captions of Figures 2–5 say "Blank cells have no output in this run", not
  "have no river": the run computes 3,453 of the 6,566 map cells, and Figure 1
  shows all 6,566. Why the others are left out is not yet known (most drain off
  the map's edge, but not all); ask the maintainer before explaining it.
- Titles do not name the figure (researcher request, 2026-12-01): "Compare
  the river through time", not "… (Figure 3)". The text introduces it.
- Opening: a two-sentence summary, "By the end of Tutorial03 you will be able
  to:" bullets, the linked outline of all sections, the `## Appendices` table,
  the "simulated" statement, and the note that `...` marks left-out lines or
  parts that differ on each computer.
- Bullets start with a capital letter.
- "By the end" bullets (Clara's wording, 2026-12-02): one short sentence each,
  starting with a verb, one thing per bullet, ending with a full stop, no
  semicolons. Current wording:
  - Explain how the map tools set each channel's depth.
  - Make every channel 3 m deeper in a new map, leaving Control's map unchanged.
  - Create the Deep Channel experiment from the Control script, and show the two runs differ only in channel depth.
  - Compare the two runs: water depth, water-surface elevation, discharge and flooding.
  - Explain what the one-minute flood maps add, and what the results can't tell you about the real rivers.

**Wording**

- Hydrology first: say what the water or the channel does, then name the
  variable or file. Programming words only in steps and commands.
- Plain openings: start each section in everyday words; setting names and
  values go in the editing steps.
- Water level, not "the river falls/rises" (researcher request, 2026-12-01):
  write "the water level drops/rises", "the water rises above the banks".
- Units after every number (researcher request, 2026-12-01): in text, tables,
  and printed output, every number carries its unit ("Control 38149 km2,
  Deep Channel 34383 km2", "6,300 m³/s to 7,700 m³/s"), not a unit in a
  label or header such as "Flooded area (km2): 38149".
- Dates, not day counts (researcher request, 2026-12-01): where a figure has
  calendar dates, name dates ("21 September", "4–6 June"), not counts such as
  "355 of 366 days", and give every count its unit ("170 flooded catchments").
  §11 Check the numbers prints the dates when Deep Channel's flooded area is
  not smaller, instead of a count.
- Explanations (researcher request, 2026-12-01, after the §10 rewrite): one
  short paragraph, no extra tables. Name the two things that get mixed up
  before using them (channel depth and water depth); say which one the learner
  changed and which the model calculates; give one chain of reasons, each
  sentence following from the last, and end with the rule; give the reason in
  physical words ("make up for the lower bed"), not arithmetic comparisons
  ("more than 3 m greater than Control's"). Write "channel depth" and "water
  depth" in full.
- Figure work is *analysing*, not *reading*: "Analyse the four model outputs",
  not "Read Figure 2". Whenever "analyse" or "analysis" is used,
  say what is being analysed ("Scripts for Analysing the Two Runs", not
  "Analysis Scripts").
- New terms get a two-to-five-word explanation in brackets the first time.
- Plain words for tools: "the Python environment, switched on", not "with
  `.venv` active"; "the differences", not "the `diff` output". Say what a
  command name stands for the first time (`diff`, short for difference).
- Precise verbs: the script *writes* the map; the run *reads* `CRIVHGT`; the
  environment is *switched on*; `cmf_root` is *set*.
- Give the fact, then the cause. Name the file an excerpt comes from in the
  sentence before it.
- For data in a CSV file, name the file and show the needed values as a small
  table; do not print it with `cat` or explain how to open it.
- No comparisons with real rivers or gauges; questions are about the model's
  choices.
- "Simulated, not observed": at the start of the manual and in each comparison
  section.
- `cmf_root` is set once in §1 (with the note that a new terminal needs it
  set again); later commands use it without reminders.

**Length**

- Sentences about 30 words or fewer, one idea each.
- Notes and explanations after outputs: at most two sentences.
- Idea paragraphs and open-question explanations: at most three sentences.
- Keep only what the learner needs for that step or that section's Learning
  Check; cut background and restatements.

**Exercises and boxes**

- Labels, each a bold line on its own: **Check the result — topic** (checking
  something just done, or a figure the learner made), **Find …** (going to look
  for something), **Check the numbers — topic** (testing a figure against
  printed or saved values).
- Open questions ask learners to reason about why: why a model choice was
  made, why a result depends on it, or why a figure cannot settle it
  ("Why do you think there is a minimum depth of 1 m?"). Not yes/no questions
  with an obvious "not necessarily" answer ("Is X the only choice?"). The box
  gives the reasoning, then says what is still open (researcher request,
  2026-11-30, all tutorials).
- One skeleton for exercises and open questions: label; question in plain
  sentences; any command; a collapsed box (`Check your answer` or `Think about
  it, then open`); a `<br>` line unless a heading follows. No quoted (`>`)
  boxes and no `More detail` dropdowns.
- A question with more than one part is written as a short lead-in followed
  by one bullet per part, and each bullet is a complete question ending in
  "?" ("In that folder:" → "- Which file holds the channel depths?", "- Which
  file holds the long-term mean discharge?"). No bare "Why" bullets: say what
  the why is about (researcher requests, 2026-11-27; full questions
  2026-11-30).
- Inside a box: any output first, then one paragraph that starts with the
  direct answer ("Two:", "No:") and gives the reason in one or two sentences.
  An open-question answer also says what not to conclude, and that the question
  is still open.
- Checking your own work (a `diff`, a folder listing) is a **Check the result**
  exercise, with the output inside the answer box.
- A blank line after every `<summary>` line; `<code>` for file names in a
  summary line.

**Commands and output**

- `cd "${cmf_root}"`, then a relative `cd`; `pwd` before `ls -lhF`. Shell
  scripts run from their folder with `bash <script>`; Python scripts with
  `python <script>`.
- After an edit, just say to save the file ("Save the file."), with no reason
  sentence; then "Run the script from the TutorialNN folder:" (researcher
  request, 2026-11-30, all tutorials). No editor commands or save keys: learners open and edit
  scripts in their own text editor (no `nano` lines; researcher request,
  2026-11-30, all tutorials).
- Concise throughout (researcher request, 2026-11-30): say each point once, in
  the fewest sentences; no lead-in that repeats a table, caption, or the
  answer just above; drop sentences that restate the one before.
- Edits of two or more lines are a numbered **Required** list in script order,
  each showing the new line. A single edit is one sentence (line number, old
  value → new value) and the new line, without the list or the old line shown
  separately (researcher request, 2026-11-30).
- Output that only shows a command worked goes in a collapsed `Expected output`
  box, then a `<br>` and one or two visible sentences on what it shows.
- Folder listings: a few example files as a file tree, with `...` for the
  rest. `diff` outputs and short program outputs are shown in full.
- Every expected output comes from a real run of the exact command.

**Tables, figures, and diagrams**

- One short sentence before every table, figure, or diagram says what it shows
  and why it is needed. A heading, caption, or box does not count. Never two
  figures or diagrams in a row.
- Figures (§8–§13) are the learner's own, from `figure/`, shown with
  `<img … width="750">`, so they appear once the learner has made them. The
  reference figures are on an appendix page for comparison.
- The italic caption describes the figure fully (researcher request,
  2026-12-01, as in Tutorial02's caption rule): what each panel, row, or
  column shows and where it is; variable and units; how the colour scale is
  set (shared, own, capped, percentiles); every line colour and symbol; the
  period; the place in words; which experiment is which; what blank or grey
  cells are. No map extents. The text after the figure discusses the findings
  and does not describe the figure again.
- The delta study area (researcher request, 2026-12-01): the rectangle `a01`
  adds flooding over (104–108°E, 8–13°N, catchments counted by cell centre) is
  always called "the delta study area", defined once with its corners in §7
  and named the same way in §11's text, Figure 4's caption, the open
  question, the Learning Check, §14, and the appendix. Not "the region".
- Learners analyse the figures; they are not taught to change them.

**Where things go**

- Say each thing once, where the learner uses it; later sections link back to
  it instead of repeating it.
- Look-up material goes in `Tutorial03_Appendices/`, one page per topic, each
  with a title naming its content and a first line linking back to the manual.
  The manual lists the pages under `## Appendices` (**Appendix** | **Read it
  when you want to know…**), then links to the shared glossary.
- Troubleshooting is a one-line **Troubleshooting:** with links at the end of
  the subsection; each problem on the troubleshooting page has **Symptom:**,
  **Likely cause:**, and **Fix:**.
- Glossary: the shared `tutorial/glossary.md`, one plain sentence per term, no
  Tutorial03-only values.

**Learning Checks** (Tutorial02 rules 1–17, in short)

- Test the idea and name one piece of evidence ("I can explain why …, using …").
- One to three per section, at least one that explains why or what happens;
  at least two in a section with a figure or two or more exercises (2026-12-01).
- Specific, plain, direct; no word with two meanings; one idea per check.
- Only what the learner has seen, answerable from that section, not answered
  by the line just above it.
- No predictions, accuracy judgments, or open questions.
- Say the mechanism directly; write task checks with the steps in brackets;
  compare experiments by what the water does.
- Checks that analyse a figure may use the technical terms the section taught.

**Names.** Control (`control`) and Deep Channel (`deep_channel`): short name
first, `PROJ` in brackets the first time in each section.

**New terms** (explained the first time, and added to the glossary where
marked ✱): river-channel depth ✱, bank top and channel bed, map parameter ✱,
sensitivity experiment ✱, long-term mean discharge, checksum, channel water
depth, water-surface elevation ✱, flooded fraction ✱, catchment area,
difference map, downscaling ✱, floodplain depth.

**Teaching diagram.** `explanation_figure/channel_cross_section.svg`: one
channel for Control and one for Deep Channel. It labels the bank top
(`elevtn`), the bed (`elevtn − rivhgt`), the water depth (`rivdph`), and the
water surface (`sfcelv`), with the bed 3 m lower in Deep Channel. It is shown
in §2, and §9 and §10 link back to it.

**Where the sites are** (researcher requests, 2026-12-01: the maps never
showed where the three towns are; a hand-drawn sketch and then a map drawn
from the grid were tried and dropped in favour of a figure learners already
know). §7 shows the learner's own Tutorial02 Figure 1a
(`../tutorial02-mekong_netcdf_4exp/figure/f01a-upstream_area.png`, made in
Tutorial02 Part B), which marks the Tutorial02 stations on the same grid and
axes as the Tutorial03 maps. Vientiane (51, 69) and Can Tho (64, 100) are the
same cells in both tutorials; Phnom Penh (60, 94) is not marked, and is the
cell just south of Prek Kdam's (60, 93). (Checked against
`station_map_locations.csv`; this answers the §A.2 note that the cells "could
differ".)

---

## Background reading

Yamazaki, D. (2025). Advancing global river hydrodynamics simulations by
catchment-based macro-scale floodplain modeling approach. *Geoscience Letters*,
12:72. https://doi.org/10.1186/s40562-025-00452-z (open access, CC BY 4.0).

A review of the approach behind CaMa-Flood by its main developer. The points
Tutorial03 uses:

| Point in the article | Page | Where Tutorial03 uses it |
| --- | --- | --- |
| Channel width, depth, and roughness cannot be seen in elevation data, so they are estimated from observations or empirical relationships | p. 5 (step 5) | §2.1, the map tools' depth formula; why channel depth is a parameter worth testing |
| Water depth is measured from the outlet pixel's elevation, giving an absolute water-surface elevation; surface slope drives the flow (Local Inertial) | p. 5–6 | §2, the cross-section diagram; §10, `sfcelv = elevtn − rivhgt + rivdph` |
| Floodplain storage slows and flattens a flood wave (Óbidos, Fig. 3) | p. 6 | Q3, the flood wave |
| Discharge alone has low sensitivity to channel cross-section parameters; water-surface elevation and flood extent are much more sensitive (Modi et al. 2022) | p. 11 | Q1, the opening question and §14 |
| Channel depth can be estimated from satellite water levels (Zhou et al. 2022); runoff and channel cross-sections are the two main sources of uncertainty | p. 12, 15 | §14, why the comparison matters beyond this tutorial |
| Downscaling reprojects outlet depth and water surface onto high-resolution pixels | p. 7, Fig. 4 | §13 |
| Tonle Sap and Mekong delta flooding (Fig. 7) | p. 10–11 | Q6 (where the surface can rise) |

Cite it in learner text only in plain words ("research on CaMa-Flood shows…"),
with the reference in §14. Other papers that would help, if available:
Yamazaki et al. (2011) on floodplain storage, Modi et al. (2022) on sensitivity
to channel parameters, and Zhou et al. (2022) on correcting channel depth.

## Questions for learners

Questions that ask learners to reason hydrologically, with answers they can
check from their own figures and numbers (researcher request, 2026-11-27: not
obvious, not confusing). Q1, Q4, and Q5 are in the manual; Q2, Q3, and Q6 are **proposed** and need
the researcher's choice before they go in. Each would be a **Think about it**
box (it has an answer), with bullets for multi-part questions and no question
marks on bullets. Numbers are from the v1 run.

**Q1 — which output shows the change (opening question, §1 and §14; in the manual).**
After making every channel 3 m deeper, which output changes the most, and
which the least: discharge, water-surface elevation, or flooded area?
→ Averaged over all river cells and the year: discharge +2% (494 → 502 m³/s),
water surface 2.45 m lower, flooded fraction −32% (0.0152 → 0.0104). Discharge
changes least, so discharge alone says little about whether channel depths are
right (article p. 11). Exception: Can Tho's peak +32% (Q4).

**Q2 — same water, different timing (§10, proposed).**
"At Vientiane the river carries exactly the same water over the year in both
runs. – How can its discharge on the flood day differ by 20% – What does that
tell you about what deeper channels change."
→ Yearly mean 5,055 m³/s in both (no branches upstream, same runoff), but the
flood day 11,410 → 9,079 m³/s, and the yearly peak 23,581 → 24,395 m³/s
(+3.5%). Deeper channels do not add or remove water; they change *when* it
passes, so the flood rises and falls a little differently. Needs a short
command that prints each site's yearly mean and peak discharge.

**Q3 — the flood wave (§10, proposed).**
"Floodplains store water and slow a flood down. If deeper channels keep more
water off the floodplain, what would you expect for the flood peak
downstream: – Its size – Its timing."
→ Less storage, less slowing: the peak is a little larger and earlier (Phnom
Penh +5%, two days earlier; the flood rises about four days earlier). Same
idea as the article's Fig. 3. The tutorial does not prove the cause; say "is
consistent with".

**Q4 — where Can Tho's extra water comes from (§12; in the manual 2026-11-27).**
"Both runs get exactly the same runoff, yet over the year Deep Channel sends
25% more water past Can Tho. Where can that extra water come from."
→ Not new water: Vientiane's yearly flow is unchanged. Over a whole year,
storage cannot make up the difference, so the water must have reached the sea
by another branch of the delta in Control. Deeper channels change how the delta
shares its water between branches. Which branch lost it is left as an open
question. Needs the same yearly-mean command as Q2.

**Q5 — why the delta still floods (§11; in the manual 2026-11-27).**
"Every channel in Deep Channel is 3 m deeper, so it holds more water before
it spills. Why does the delta still flood?" (2026-12-01: "3 m more water"
mixed a depth with an amount of water.)
→ The flood is bigger than the extra room: on the flood day the floodplain
water in the delta region is more than 3 m deep in many cells (median about
2.5 m, and over 3 m in 71 of the 170 flooded cells in Control). Deeper
channels stop flooding in some cells (170 → 129 flooded) but not the rest, so
the flooded area falls by only 10% (38,149 → 34,383 km²).

**Q6 — can the water surface ever rise (§12, proposed; the earlier opening question).**
"The water surface drops in most places. – Could it ever rise somewhere – If
so, where and when."
→ Only where the water deepens by more than 3 m: 16 of 3,453 cells on the flood
day. Mostly early in the flood season (June–July), as the flood rises a few
days earlier in Deep Channel (Phnom Penh briefly up to 0.23 m higher in late
June); most around the Tonle Sap and in central Thailand. Why is an open
question.

---

## What learners change

| File | Line | Change | Why |
| --- | --- | --- | --- |
| `s01-prepare_map.py` | 19 | `RIVHGT_INCREMENT_M = 0.0` → `3.0` | Sets the 3 m change |
| `run-deep-channel.sh` (copy of `run-experiment.sh`) | 19 | `PROJ="control"` → `PROJ="deep_channel"` | Results go to their own folder |
| `run-deep-channel.sh` | 20 | `RIVHGT="$MAP_NC/rivhgt.nc"` → `RIVHGT="$SCRIPT_DIR/map_modify/rivhgt_deep.nc"` | The model reads the deeper map |

Nothing else changes. Learners edit a tracked file (`s01-prepare_map.py`), so
§3 says once that this is expected and that the shared map is never touched.

---

## Manual sections

File: `Tutorial_03_Manual (modified).md`, one file, sections 1–14. Sections 1–6 make the
deeper channel and run the two experiments; sections 7–14 analyse the results
and figures of the two runs. The outline lists all 14 in one numbered list,
without part headings.

**Opening:** "In this tutorial you make every river channel in the Mekong map
3 m deeper, run the model for 2000 with the original and the deeper channels,
and compare how the rivers and floodplains respond." Then five "you will be
able to" bullets, the outline, the appendices table, the "simulated"
statement, and the `...` note.

### 1. Introduction and Terminal Set-up

**Question:** What does Tutorial03 change, and what will it compare?

- Link to Tutorial01 and Tutorial02. Open a terminal at the repository root,
  set `cmf_root` (`pwd`, `cmf_root="$(pwd)"`) and switch on the Python
  environment, in one block; then one line: `cmf_root` exists only in this
  terminal, so set it again in a new one (2026-12-01, as Tutorial02 §1).
- One bullet per experiment, then a small table (name, `PROJ`, script, what changes).
- Each run covers 2000 from a cold start and takes under half a minute.
- End with the opening question (chosen 2026-11-27, question Q1 in
  [Questions for learners](#questions-for-learners)): "Channel depth is hard to
  measure, so modellers often check it against other outputs. After making every
  channel 3 m deeper: – which output changes the most: discharge,
  water-surface elevation, or flooded area – which one changes the least."
  §14 answers it. The earlier opening question (can the water surface ever
  rise?) is kept as Q6.
- Front matter (2026-12-02, concise): "By the end" bullets as in "How the
  manual is written"; "You will run two experiments…" lead-in cut, the table follows the set-up
  block directly.

No Learning Check.

### 2. Read the river-depth map

**Question:** What does the river-depth map tell the model about each channel?

**Idea:** Each river cell has a channel of fixed depth. The bed sits at the
bank-top height minus the depth (`elevtn − rivhgt`). *(Diagram here.)*

**§2.1 How the map tools set the depth.** Bigger rivers get deeper channels;
no channel is shallower than 1 m. Show the four depth settings from
`s01-channel_params.sh`.

**Find the river-depth map:** list `map/mekong_15min/netcdf/`.
→ `rivhgt.nc` and `outclm.nc` are among the files.

**Check the numbers — channels at the minimum:** a short Python command prints
the map's size and depths. How many river cells have the smallest depth?
→ 5,031 of 6,566 river cells (77%) are at 1.0 m; these are exactly the cells
with long-term mean discharge below 100 m³/s. Only the large rivers are deeper, up to
10.85 m near the Mekong mouth.

**Open question — the 1 m minimum** (added 2026-11-30; reworded the same day:
the earlier/later-flooding version was too obvious). Ask learners to reason
about why the minimum exists, not to predict an obvious direction. Lead-in:
77% of river cells share the same 1 m channel because 1 m is the smallest
depth the map tools allow. Don't explain what a channel or floodplain is.
Question: Why do you think the map tools set a minimum channel depth of 1 m?
→ Without it, the formula would give the smallest streams channels only a few
centimetres to tens of centimetres deep (0.1 m at 1 m³/s), so they would spill
onto their floodplains at almost any flow and flood far too early in the wet
season. 1 m is a default of the map tools, not a depth measured for each
river, so how early the small rivers flood in the model partly reflects this
choice. Which minimum suits the Mekong's small rivers is still an open
question.

*(Removed 2026-12-02, Clara: make the beginning more concise.)* The open
question "Why might a modeller deepen every channel by the same amount rather
than change the formula?" repeated §3.1. Its one new point, that a uniform
change is easy to trace, is now the §3 idea sentence. Also removed from the
§14 list.

**§2 intro (2026-12-02, concise):** two sentences before the sketch: the bed is
the bank-top height minus the channel depth (`elevtn − rivhgt`); `rivhgt` is
stored in the map, read once at the start, never changed.

**Open question answer — the 1 m minimum (2026-12-02, concise):** two sentences:
without it the smallest streams get channels 0.1 m deep at 1 m³/s and spill at
almost any flow; 1 m is a default, not a measured depth, so how early small
rivers flood partly reflects it. Then "still an open question".

**Learning Check**
- [ ] I can explain how a 3 m deeper channel changes where the water can go before it spills onto the floodplain, using `elevtn − rivhgt`.
  → The bed (`elevtn − rivhgt`) is 3 m lower while the bank top (`elevtn`) stays where it is, so the channel holds 3 m more water before it spills. (Reworded 2026-11-27: the old check asked what happens to the bank top, whose answer is "nothing".)
- [ ] I can explain why a big river gets a deeper channel than a small one in the map tools' formula.
  → Depth grows with long-term mean discharge, so rivers carrying more water get deeper channels.

### 3. Create the Deep Channel map

**Question:** What is the one change between Control and Deep Channel?
(Reworded 2026-11-30: the old question, about not changing the shared map, was
a file-handling point, not something to reason about.)

**Idea:** Every river channel is 3 m deeper; nothing else changes, so every
difference between the runs comes from the deeper channels (2026-12-02: the
point kept from the removed §2 open question).

**§3.1 Add 3 m, or change the formula?** One paragraph, no table (researcher
request, 2026-12-01, explanation rule): name the two ways (add 3 m to the
finished map, or set `HO=3.0` in the formula); they differ because of the 1 m
minimum. Walk one small river (25 m³/s) through both: `HO=3.0` adds the 3 m
before the minimum (0.5 + 3 = 3.5 m); adding to the map adds it after the
river was raised to 1 m (4 m). A large river is above the minimum, so both
give the same depth. Most channels are at the minimum, so the choice matters
for most of the map. Changing the formula would also rewrite the shared map files.
(2026-12-02, concise: same content in shorter sentences.)

**§3.2 Make the map**, in three short steps (researcher requests, 2026-11-30:
one action per step; explain what a script did after it runs; code terms are
fine where learners edit or read code, as in the older Tutorial03 draft):
- **Step 1 — edit the script:** open `s01-prepare_map.py` in your text editor;
  on line 19, change `RIVHGT_INCREMENT_M = 0.0` to `RIVHGT_INCREMENT_M = 3.0`.
  (2026-12-02: "approved setting … stops until it is changed" cut; the
  Troubleshooting link covers the stop message.)
- **Step 2 — run the script:** save the file, then run the script from the
  Tutorial03 folder (`python s01-prepare_map.py`); collapsed expected output.
- **Step 3 — read the output:** the `SOURCE` / `OUTPUT` lines, then the older
  draft's first sentence only: same 6,566 river cells and 3,034 cells with no river (`missing`)
  cells, every river cell 3.0 m deeper (checksum and "not scientifically
  preferable" sentences cut 2026-11-30 as unnecessary).
- No Check the result here: Step 3 already answers it (removed 2026-11-30).

**Troubleshooting:** map script asks you to edit the change · map already exists.

**Learning Check**
- [ ] I can describe how I made the Deep Channel map (the line I changed, the script I ran, the file it wrote), and how its checks show that only river channels changed.
  → Changed the increment to 3.0, ran the script, which wrote `map_modify/rivhgt_deep.nc`; the checks show the same 6,566 river cells and +3.0 m.
- [ ] I can explain why adding 3 m to the map does not give the same depths as setting `HO = 3`.
  → Where the formula gives less than 1 m, the map edit gives 4 m but `HO = 3` gives less.

### 4. Read the Control experiment

**Question:** How does an experiment tell the model which river-depth map to use?

**Idea:** The `RIVHGT` setting at the top of `run-experiment.sh` is written into
the namelist line `CRIVHGT`. The model reads exactly that path.

Concise (researcher request, 2026-11-30): one excerpt, the
`PROJ`/`RIVHGT`/`RUNDIR` lines, then two sentences (`PROJ` → output folder;
`RIVHGT` → namelist → read exactly). Other settings are Tutorial02's Default,
run for one year; link to Tutorial02 §4. Don't show the `CRIVHGT` line: the
exercise asks learners to find it. No `CVARSOUT` (§9 lists the outputs) and no
`s02-run_control.sh` sentence (§6 runs it).

**Find the river-depth line:** Which namelist line passes `RIVHGT` to the model?
→ `CRIVHGT = "$RIVHGT"`, in `&NMAP`; `$MAP_NC` is the shared map folder.

**Learning Check**
- [ ] I can explain how `run-experiment.sh` tells the model which river-depth map to read, using the `RIVHGT` and `CRIVHGT` lines.
  → `RIVHGT` holds the path; the script writes it into `CRIVHGT`, which the model reads.
- [ ] I can explain why Control and Deep Channel must share the same runoff, start, and settings.
  → Then the map is the only difference, so any change in the river comes from the deeper channels.

### 5. Create the Deep Channel experiment

**Question:** How do you point a copied experiment at the new map?

**Idea:** Deep Channel is a copy of the Control script with two lines changed:
`PROJ` (its own folder) and `RIVHGT` (the deeper map). Keeping everything else
the same is what makes the comparison fair.

In three short steps (researcher request, 2026-11-30, as in §3.2):
- **Step 1 — copy the Control script:** `cp run-experiment.sh run-deep-channel.sh`.
- **Step 2 — edit the copy:** **Required** list, lines 19 and 20. Explain
  `$SCRIPT_DIR` in one sentence under line 20: the script's own folder, so the
  path still works when the model runs in its run folder. Then "Save the file."
- **Step 3 — compare the copy with the original:** run `diff`, then explain how
  to read it (`<`, `>`, `19,20c19,20`) after the command, before the check.

**Check the result — two changed lines:** Which lines does your comparison show?
→ Only `19,20c19,20`; any other line is an accidental edit.

**Learning Check**
- [ ] I can tell from my comparison with `run-experiment.sh` whether I made an accidental edit.
  → Only lines 19 and 20 should appear.
- [ ] I can explain why `RIVHGT` needs `$SCRIPT_DIR` in front of the new map's name.
  → The model runs in its own folder and uses the path as written, so the path must be complete.

### 6. Run Control and Deep Channel

**Question:** How can you confirm the two runs differ only in the river-depth map?

**Idea:** Each run saves the namelist it was given. Comparing the two shows
what the model actually used.

Concise (researcher request, 2026-11-30): no lead-in before the run; run
`bash s02-run_control.sh`, then `bash run-deep-channel.sh`. After the output:
`s02-run_control.sh` runs `run-experiment.sh`; the `[STEP]` line shows which
depth file each run reads. One sentence reminds learners of the end-of-day time
stamps, with a link to Tutorial02 §5. The namelist point ("each run saved the
namelist it was given") goes just before the `diff`, and the questions after
the command.

**Find the output folders:** list `out/` and `out/deep_channel/`.
→ The four `o_*2000.nc` files, the namelist, the log, and the Restart file.

**Check the result — what the model was given:** run `diff` on the two
`input_cmf_2000.nam` files. Which lines differ, and why?
→ `CRIVHGT` (the map), plus `CRESTDIR` and `COUTDIR` (each run's own folder).

**Open question:** Both runs start from the same artificial state. Why might
the first months of 2000 mix the start-up with the effect of deeper channels?
→ Deep Channel's rivers have more room to fill from the same start, so early
differences combine filling with the change itself; how long, still open.

**Troubleshooting:** outputs already exist · required input is missing · a run fails.

**Learning Check**
- [ ] I can show, from the two runs' namelists, that the river-depth map is the only setting the model was given differently.
  → Only `CRIVHGT` differs, apart from the two folder lines.
- [ ] I can explain how the two runs keep their results apart, using the `COUTDIR` lines in their namelists.
  → Each run's `PROJ` becomes its own output folder (`out/control/`, `out/deep_channel/`), written into `COUTDIR`, so neither run overwrites the other.

---

### Making the figures in §7

Researcher decision, 2026-12-01 (replaces "Running scripts by section",
2026-11-26). §7 runs the three scripts once, in order, as Tutorial02 Part B
runs `v00` once in §B1:

1. `python a01-analyze_outputs.py --validate-only`, then
   `python a01-analyze_outputs.py` (checks the runs; chooses sites, flood day,
   region);
2. `bash s04-downscale_event.sh` (downscales the flood day for both runs);
3. `python v01-plot_results.py` (draws all six figures; needs steps 1 and 2).

The figures are the learner's own, in `figure/` (ignored by Git), as in
Tutorial02. §8–§13 show and read them and run only their Check the numbers
commands. Why: the old per-section block (`runpy.run_path`,
`v01["plot_…"](v01["load_event"]())`) was Python plumbing, not CaMa-Flood,
and needed no script change to remove.

### 7. Make the six figures

**Question:** How do you make the figures that Sections 8–13 read?

What learners need: both runs from §6, the Python environment switched on,
and the Tutorial03 folder as the working directory. One line before the
steps: each of the next six sections reads one figure, and three scripts make
them all now.

**Step 1 — check the runs and choose the sites and flood day:**
`python a01-analyze_outputs.py --validate-only`, then
`python a01-analyze_outputs.py`. After the expected output (explain after the
run), say what each command did: the first only checks that the two runs line
up (366 days, same grid); the second picks what the next sections look at and
saves it in `analysis/`. Name each choice in river terms, as bullets:
- three sites: the river cells nearest Vientiane (upstream, one channel),
  Phnom Penh (where the Mekong starts to split into the delta), and Can Tho
  (in the delta), to follow the river from upstream to the sea;
  after the three bullets, Tutorial02 Figure 1a, introduced by one sentence
  (learners made it in Tutorial02; same grid and axes as the maps), then one
  sentence on which cells match (see "Where the sites are");
- the flood day: 21 September 2000, Control's highest water level at Phnom Penh;
- the region: a rectangle over the lower Mekong and the delta, where flooded
  area is added up. Then: "Provisional" means chosen by a simple rule that
  has not been reviewed yet.

**Step 2 — downscale the flood day:** `bash s04-downscale_event.sh`. After the
expected output: it spread the flood day's water over a fine terrain map for
both runs (explained in §13); the first time it also builds the program, and
the four `Warning` lines from that build do not stop it.
**Troubleshooting:** downscaling asks for the flood day first · downscaler
cannot be built.

**Step 3 — draw the figures:** `python v01-plot_results.py`; expected output:
six `[SUCCESS] Wrote …/figure/f0N-….png` lines. Then: the figures are saved in
`figure/` and appear in Sections 8–13; compare with the reference figures
page. Keep this terminal open: §13 asks about the `[CHECK]` lines printed in
Step 2.

**Troubleshooting:** maps in different colours from the references.

No Learning Check.

### 8. Analyse the river-depth change

**Question:** Did the map change only the river channels, by the same amount?

**Idea:** Figure 1 shows the old and new depths on one colour scale, and their
difference: 3 m on every river cell, blank where there is no river.

Explain the three maps in figure order (left, centre, right): one sentence on
what the colours show, then one bullet per map with a bold label naming the
map ("**Left map (Control).**"), then one line on the blank cells. Learners
expect to see rivers as lines, so they are confused by the coloured land and
the solid red map. (Format and wording from Clara, 2026-12-01.)

**Left and centre maps — what the colours show:**
- every land cell in CaMa-Flood is a river cell, with one channel draining its
  own small catchment, and the whole cell is coloured by that channel's depth;
- most cells are at the 1 m minimum (Section 2), the lowest colour, so they
  merge into the dark purple that fills the land; the lines are chains of
  cells along the larger, deeper rivers;
- in the centre map those channels are 4 m, so the land turns blue-green;
- the large rivers look almost the same in both maps because the colour scale
  stops at 8.8 m (from Control's depths): every deeper channel is the same
  yellow, 66 in Control and 179 in Deep Channel;
- the blank cells are sea.

**Right map — why it is solid red:** every channel, from the 1 m streams to
the Mekong main stem, is 3 m deeper, so the map is one colour, the red at
+3 m on its colour bar.

Do not explain why 3 m matters more on small rivers here; the new question
after Check the numbers tests it.

**Show the figure** (made in §7).

**Check the result:** (two bullets)
- Where in the basin are the deepest channels?
- Why are the channels deepest in those places?
→ On the largest rivers, deepest near the Mekong mouth (10.85 m, now 13.85 m),
where long-term mean discharge is largest.

No Check the numbers (cut 2026-12-01): its output, 3.00 m everywhere and the
deepest channel 10.85 → 13.85 m, repeated Section 3's map checks, Section 2's
10.85 m, and the solid red map.

**Check the result — small and large rivers** (the questions give the
10.85 m → 13.85 m themselves):
- A 1 m channel becomes 4 m deep. How much more water can it hold before it spills onto the floodplain?
- The deepest channel goes from 10.85 m to 13.85 m. Why does the extra 3 m matter less there?
→ Width and length stay the same, so the water a channel holds before it
spills grows with its depth: the 4 m channel holds four times as much; the
13.85 m channel about 28% more, because 3 m is small next to 10.85 m. 77% of
river cells are at 1 m, so the change matters most for the small rivers.
(Reworded 2026-12-01: "Why does the same 3 m change a small river's channel
more…" was confusing, since both channels change by exactly 3 m.)

**Learning Check**
- [ ] On Figure 1, I can explain why every land cell is coloured, not only the large rivers.
  → Every land cell has a river channel, and its colour is that channel's depth; most are 1 m (the lowest colour), and all of them are 3 m deeper in Deep Channel.
- [ ] I can explain why the same 3 m deepening matters more for a small river than for the Mekong main stem, using the water each channel holds before it spills.
  → Width and length stay the same, so a 1 m channel made 4 m holds four times as much water; the 10.85 m channel holds only about 28% more.

### 9. Analyse the four model outputs

**Question:** What does each output measure in the river?

**Idea:** Discharge (`outflw`) is the day's average flow. Water depth
(`rivdph`), water-surface height (`sfcelv`), and flooded fraction (`fldfrc`)
are the state at the end of the day.

The flood day, sites and region were chosen in §7 Step 1.

**Show the figure** (made in §7).

**Check the result:** Which map shows mostly the land's height, and why?
→ Water-surface height: it is measured from sea level, so it ranges from about
5,060 m in the mountains to near zero in the delta.

**Think about it — two kinds of discharge** (researcher request, 2026-11-27):
how can channel sizes come from discharge (`outclm.nc`, §2) if the model needs
the channels to calculate discharge (`outflw`)? → Two different discharges: the
map tools make a rough long-term average from runoff added up along the network
(`param_channel_calc_outclm.F90`) to size the channels, before any run; the
model then calculates the daily discharge. The answer box is one paragraph in
the order the two are made (2026-12-01: the comparison table was replaced, per
the explanation rule). Unlike an open question, this one has
an answer.

**Learning Check**
- [ ] I can say which output is a daily average and which are end-of-day values, and why that matters when comparing them on one day.
  → Discharge is averaged; the other three describe the end of the day.
- [ ] I can explain the difference between water depth and water-surface height, using the cross-section diagram.
  → Depth is measured from the bed; surface height from sea level.

### 10. Compare the river through time

**Question:** Does a deeper channel always mean a higher water surface?

**Idea (researcher requests, 2026-12-01: replaces the two-bullet version,
which was hard to follow; then no tables, explanation only):** One short
paragraph: two depths are easy to mix up, the channel depth (changed) and the
water depth (calculated); the water surface is the bed plus the water depth
(`sfcelv = elevtn − rivhgt + rivdph`); the bed is 3 m lower, so the water depth
has to go up by 3 m just to make up for it and reach Control's water surface;
more than 3 m → higher, less → lower. Write "water depth" and "channel depth"
in full. Do not give the real result here (the exercises and §12 ask for it). The three
sites, chosen by `a01` in §7, are the
nearest river cells to Vientiane, Phnom Penh, and Can Tho; show them in a small
table (site, model cell, distance from the city to the cell centre; the city
coordinates are in `a01`'s `SITES`). (2026-12-01: the header "Distance from the
place" was unclear.)

**Show the figure** (made in §7).

**Check the result:** At Phnom Penh in the flood season, is Deep Channel's
water deeper or shallower, and its surface higher or lower?
→ Deeper, but lower.

**Check the numbers — Phnom Penh on the flood day:**
→ Depth 19.95 → 22.33 m (+2.38); surface 12.50 → 11.88 m (−0.62 = 2.38 − 3);
discharge 54,900 → 57,347 m³/s. At Vientiane, discharge and depth go down
instead (11,410 → 9,079 m³/s).

**Think about it — upstream and near the sea** (researcher request,
2026-12-01): on Figure 3's water-depth column, why does Vientiane's water
depth hardly change while Can Tho's goes up by almost 3 m?
→ One paragraph, explanation rule. At Vientiane the bed is 3 m lower all along
the river, so the slope is unchanged and the same water arrives from upstream;
the river needs the same water depth to carry it, so the water surface drops
with the bed (2000 means: water depth +0.09 m, water surface −2.91 m). Near
the sea the river must end at sea level, the same in both runs, so the water
surface cannot drop and the water depth goes up instead (Can Tho +2.74 m;
Phnom Penh in between, +2.43 m). Numbers from `provisional_timeseries.csv`.

**Open question:** Why might choosing a different cell for Phnom Penh also
change the flood day?
→ The flood day is Control's highest water level at this cell; a neighbouring
cell peaks on its own day, changing every flood-day result in §9–13; still open.

**Learning Check**
- [ ] I can use `sfcelv = elevtn − rivhgt + rivdph` to explain how water in the deeper channel can be deeper while its surface is lower.
  → The bed drops 3 m, so the water must deepen by more than 3 m for the surface to rise.
- [ ] I can explain why the sites are labelled provisional, and what that means for analysing Figure 3.
  → They were picked by a simple rule; Figure 3 shows those model cells, and the flood day depends on the choice.

### 11. Turn flooded fraction into flooded area

**Question:** How do you add up flooding over a region?

**Idea:** Name the two flood numbers first: flooded fraction (a share of one
catchment) and flooded area (km²). Catchments differ in size, so the same
fraction can mean very different areas; fraction × catchment area (`ctmare`)
gives an area, and areas can be added up.
The region, chosen by `a01` in §9, is a rectangle over the lower Mekong and
delta (210 cells, counted by cell centre).

**Show the figure** (made in §7).

**Check the result:** In which row of Figure 4 do small and large catchments
look alike, and in which do large ones stand out?
→ Alike in the fraction row; large ones stand out in the area row.

**Check the numbers — the delta on the flood day:**
→ 38,149 km² (Control) and 34,383 km² (Deep Channel). Deep Channel is lower on
355 of 366 days.

**Open question:** Why does the difference in flooded area depend on where the
region's edges are drawn?
→ Point first (2026-12-01: the old answer was hard to follow): the 3,766 km² is
the difference for this rectangle only, not for the delta as a whole. Then the
reason: the edges cut through catchments, each counted in full if its centre
is inside and left out if not; another rectangle, or counting only the part
inside, adds up other catchments and gives another total. Still open.

**Learning Check**
- [ ] I can explain why flooded fraction must be multiplied by `ctmare` before it can be added up.
  → Each fraction is a share of a different-sized catchment.
- [ ] I can explain why a regional flooded area should be given with its region and edge rule.
  → Another region or rule includes other catchments and gives another total.

### 12. Analyse the differences between the two runs

**Question:** Do deeper channels change the river the same way everywhere?

**Idea:** Each map is Deep Channel minus Control on the flood day: red where
Deep Channel is larger, blue where smaller. Colours stop at a cap (shown on the
colour bar), so the largest differences all look the same.

**Show the figure** (made in §7).

**Check the result** (2026-12-01: the figure explanation now says the
water-surface map is almost all blue, so the question asks only why): The
water-surface map is almost all blue, while the water-depth map is mostly red.
Why is the water surface lower almost everywhere, even where the water is
deeper?
→ The bed is 3 m lower everywhere, and the water depth almost never goes up by
enough to make up for it (lower in 3,394 of 3,453 cells).

**Check the numbers — discharge goes both ways:**
→ Higher in 1,130 cells, lower in 2,140; from −5,011 to +6,547 m³/s; cap
1,804 m³/s.

**Open question:** Why can Figure 5 show where discharge changes, but not why
it changes there?
→ The depth changes everywhere at once, not one process at a time; still open.

**Learning Check**
- [ ] On Figure 5, I can describe how the discharge difference changes sign across the basin, without saying what causes it.
  → Names an area of each sign.
- [ ] I can explain what the colour cap in Figure 5 hides.
  → Values beyond the cap all show the end colour.

### 13. Analyse the one-minute flood depth

**Question:** What does downscaling add to the coarse flood result?

**Idea:** Model cells are about 25 km wide. Downscaling spreads the floodplain
water over a 2 km terrain map, so it lies in low ground. Name the two depths
first: water depth is measured from the channel bed, floodplain depth from the bank
top. Water only floods once it rises above the bank, so floodplain depth is water
depth minus channel depth, `max(rivdph − rivhgt, 0)`, and zero while the river
stays in its channel. It is not a new model run.

**Show the figure** (downscaled and drawn in §7). Before Check the numbers,
say that for each run the first `[CHECK]` line printed in §7 Step 2 describes
the floodplain depth on the model grid, and the second the one-minute result.

**Check the result:** Do the two experiments look alike?
→ Broadly, yes. Looking alike is not the same as being identical.

**Check the numbers — the deepest pixel** (from the `s04` output above):
→ 17.54 m (Control) and 16.00 m (Deep Channel).

**Learning Check**
- [ ] I can explain how floodplain depth is made from water depth and channel depth, and why it is never below zero.
  → It is the water above the bank top; none while the river stays in its channel.
- [ ] I can explain what Figure 6 adds to Figure 4, and what it cannot show.
  → Where the water lies on fine terrain; it is not a new run and does not test the model.

### 14. Summary and open questions

Answer the §1 question with one short table (each output, what deeper
channels did, which figure), with the yearly means in the same rows. Then one
sentence on what it means: discharge changes least, so channel depths are
checked with water levels or flood extent (Yamazaki 2025). List all open
questions. Repeat the limits once: one year, cold start, provisional choices,
no observations.

(2026-12-02, Clara: make the end more concise.) The two tables were merged into
one; "Back to the question from Section 1", the Can Tho exception (already in
§10 and §12) and the sentence introducing the table were cut.

No Learning Check.

---

## Appendix pages

| Page | Contents |
| --- | --- |
| `figure_scripts.md` | Each script that analyses the runs or draws a figure, what it reads and writes, and its section |
| `reference_figures.md` | The six reference figures |
| `troubleshooting.md` | One heading per problem, each with Symptom, Likely cause, Fix |

**Troubleshooting problems,** with the real messages:

| Problem | Message |
| --- | --- |
| Map script asks you to edit the change | `Edit RIVHGT_INCREMENT_M to 3.0 before creating the approved +3 m map.` |
| Map already exists | `Output already exists (use --force to replace)` |
| Outputs already exist | `[ERROR] Outputs already exist in … (use --force …)` |
| Required input is missing | `[ERROR] Required input is missing: <path>` |
| A run fails | `[ERROR] <PROJ> failed; inspect …/console_2000.log` |
| Downscaling asks for the flood day first | `[ERROR] Run a01-analyze_outputs.py first to select the event.` |
| Downscaler cannot be built | `gfortran` missing |
| Maps in different colours from the references | No message; `cmf_colormap` is missing, so the maps use `viridis` |

## Package

- **Learners get:** the scripts (with the increment at `0.0`), the manual,
  the appendix pages, the diagram, the reference figures, and empty
  `map_modify/`, `analysis/`, and `figure/` folders.
- **Learners do not get:** `design/`, the `_old` files, the deeper map, the
  Deep Channel script, or any outputs.
- The reset script does not set the increment back to `0.0` or delete
  `run-deep-channel.sh`.

## Before writing the manual

1. Your review of the rest of this design (the decisions above are made). *Done.*
2. A fresh run in this folder, recorded in `design/manual_generation_log.md`. *Done 2026-11-26.*
3. Test the short Python commands for §2, §8, §10, §11, and §12. *Done.*
4. Draw the cross-section diagram. *Done; not rendered here, preview it in VS Code.*
5. Add the new terms to the glossary. *Done.*
6. Fix `cmf_colormap` in your Python environment so your figures match the references. *Still to do (yours).*

**Changed while writing the manual:** §11's Check the result asks when the two
regional series agree and differ most, instead of comparing the fraction and
area rows, which the figure does not show clearly.

## Figure discussions (2026-12-01)

What each discussion says, and which exercises it replaced. Numbers from the
v1 run.

- **§9, Figure 2 (Control on the flood day).** Discharge grows downstream
  (about 11,000 m³/s at Vientiane, 55,000 at Phnom Penh) because each cell
  carries everything upstream; water depth follows the same large rivers;
  water-surface elevation mostly shows the land's height (about 5,000 m in the
  north-west to near 0 at the coast); flooding is around Tonle Sap lake and in
  the delta, where low, flat land lets water spread once it overtops. Removed:
  Check the result — the land's height.
- **§10, Figure 3.** Upstream (Vientiane) the same water and slope need the
  same water depth, so the water surface drops about 3 m with the bed; near the
  sea, sea level holds the surface up, so the deeper channel fills instead
  (2000 means: water depth +2.4 m at Phnom Penh, +2.7 m at Can Tho), still less
  than 3 m, so the surface is a little lower. Discharge changes most at Can Tho;
  §12 asks where that water comes from. Removed: Check the result — Phnom Penh
  in the flood season; Think about it — upstream and near the sea. Check the
  numbers now asks whether the flood-day numbers fit the 3 m rule.
- **§11, Figure 4.** Deeper channels reduce flooding in the region on almost
  every day, but only partly: smaller floods stay in the channel (on 21 September, 170
  flooded catchments in Control, 129 in Deep Channel), while where the flood is deeper than the extra room the river
  still overtops. Almost no flooding before June in either run; the runs differ
  most after the peak (November–December), because the lower water surface in
  the deeper channels lets floodplain water drain back sooner. Removed: Check
  the result — when the runs differ; Think about it — why the delta still
  floods. Kept: Check the numbers (flood-day areas, days smaller), region open
  question.
- **§12, Figure 5.** Water surface lower in 3,394 of 3,453 cells (depth rarely
  rises by 3 m); water depth rises most in the flat lowlands, where the level is held up
  by the water downstream and in the end the sea (as at Can Tho), hardly at all
  in the steep mountains (as at Vientiane); discharge
  lower along the main stem below Vientiane and higher on some delta reaches,
  without saying why; flooded fraction falls in patches in the lowlands and
  delta. Removed: Check the result — deeper water, lower surface. Kept: Check
  the numbers, Can Tho's extra water, open question on the cause.
- **§13, Figure 6.** Flooding follows the low ground in both runs (Tonle Sap
  lake, the Mekong above Phnom Penh, the delta); the maps look alike because
  the flood is far bigger than the extra 3 m, so it overtops in the same places;
  the differences are mostly in depth, shallower in Deep Channel along the
  Mekong above Phnom Penh. Removed: Check the result — two similar maps. Kept:
  Check the numbers — the deepest pixel.
