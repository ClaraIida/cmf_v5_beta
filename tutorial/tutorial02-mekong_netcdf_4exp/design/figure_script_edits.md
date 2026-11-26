# Figure script edits — tracking and undo record

Developer-only record of every change made to Dai Yamazaki's Tutorial02 figure
scripts on the `Tutorial2-Edits` branch. These edits were made at the
researcher's (Clara's) request on 2026-11-18 **before permission to edit the
scripts had been obtained from the script owner**. The first and second edits
were later committed on `Tutorial2-Edits` in `5017e6dc`; the third edit
(2026-11-24) and the fourth edit (2026-11-25) are not committed.
Keep this file and `figure_script_edits.patch` up to date with any further
change, so the edits can be removed or reapplied exactly.

## Baseline

- Original scripts: the committed versions at `HEAD` (last change to
  `v01-network_maps.py`: `3eac3e53`). `git diff HEAD` on the files below shows
  only the edits listed here.
- Full diff of every script change: [`figure_script_edits.patch`](figure_script_edits.patch)
  (431 lines; checked with `git apply --check -R`).

## Files changed

| File | Status | What changed |
| --- | --- | --- |
| `v00-visualize_all.sh` | modified | User-settings block `FIG_WIDTH=0`, `FIG_HEIGHT=0`, `DPI=200`, exported to Python; `[STEP n/4]` and `[SUCCESS]` lines |
| `v01-network_maps.py` | modified | Titles `t02-f01a`–`f01d` with method and option; axis labels `Longitude`/`Latitude`; size from `figure_size()`; full-canvas save (was `bbox_inches="tight"`, DPI 240); one tick interval per map; f01a and f01d colorbars match map height (were `shrink=0.72`/`0.8`) |
| `v02-spinup_comparison.py` | modified | Title `t02-f02 …` plus "Negative values indicate flow opposite to the model-defined direction"; dashed zero line; size from settings; title kept inside the canvas; full-canvas save (was tight, DPI 180) |
| `v03-discharge_comparison.py` | modified | Title `t02-f03 …` plus the negative-values line; dashed zero line; size from settings; full-canvas save (was tight, DPI 180) |
| `v04-annual_max_discharge.py` | modified | Title `t02-f04 …`; axis labels `Longitude`/`Latitude`; size from settings; one tick interval per map; row colorbars match the map area (were 84% of the panel box); full-canvas save (was tight, DPI 180) |
| `figure_settings.py` | **new** | Shared settings reader and helpers (`figure_size`, `save_full_canvas`, `set_geographic_ticks`, `add_aligned_colorbar`) |

No data, calculations, colours, extents, or output file names were changed.

## Related documentation changes (undo together with the scripts)

- `tutorial_design.md` §5: the paragraph starting "`v00-visualize_all.sh` has user settings `FIG_WIDTH`…".
- `design/manual_design.md`: Package list now names `figure_settings.py`; Gap 3 describes the out-of-date `sample_figure/` references after these edits.
- `design/manual_generation_log.md`: entries "Figure scripts: guideline settings and layout (second edit)" and "Figure scripts: one-time edits to match the gallery".

## Manual temporarily shows `updated_figure/`

**Superseded 2026-11-24:** at the researcher's request, Part B's seven images now point to `figure/` (the latest run, git-ignored) with captions "Your figure from `figure/`."; the `updated_figure/` PNGs are no longer linked. This is a temporary review setting; see `design/manual_design.md`, "Part B images come from `figure/` for review".

At the researcher's request (2026-11-18), the manual shows previews made with
the edited scripts instead of the approved references. `sample_figure/` is
unchanged. The scripts still write to `figure/`; the researcher copies the
reviewed PNGs into the new `updated_figure/` folder with the same file names.

| File | Old text | New text |
| --- | --- | --- |
| `tutorial02_results.md` (7 images) | `![…](sample_figure/….png)` | `<img src="updated_figure/….png" width="…" alt="…">` (also sized: 450 for 1a–1d, 750 for 2–3, 100% for 4) |
| `tutorial02_results.md` (7 captions) | `Reference figure from the maintainer's run.*` | `Preview figure from the updated figure scripts.*` |
| `tutorial02_results.md` (B0) | The figures below are reference copies from `sample_figure/`, produced from the maintainer's run; your own are in `figure/`. | The figures below are previews in `updated_figure/`, made with the updated figure scripts; your own are in `figure/`. |
| `tutorial02_manual.md` (A9) | Part B shows reference copies of these figures from `sample_figure/`, made from the maintainer's run. | Part B shows preview copies of these figures from `updated_figure/`, made with the updated figure scripts. |
| `design/manual_design.md` | — | Figures convention notes the temporary `updated_figure/` previews |

To undo this part, reverse each row (old ← new) and delete `updated_figure/`.
`updated_figure/` is not ignored by Git, so its PNGs would be committed if
added; keep it out of any commit until the script owner decides.

## Third edit: listed edits 2–7, plus 8–11 (made 2026-11-24, not committed)

The researcher listed these edits one at a time and asked for them all on
2026-11-24. Diff against `5017e6dc`:
[`figure_script_edits_round3.patch`](figure_script_edits_round3.patch)
(534 lines; checked with `git apply --check -R`; also covers `figure_settings.py`). The researcher reruns the
scripts and checks the PNGs; until then `updated_figure/` shows the previous
previews.

| # | Requested | Edit | Where in the scripts | Knock-on |
| --- | --- | --- | --- | --- |
| 1 | 2026-11-18 (revised the same day) | ~~Remove town/station name labels from the maps~~ **Replaced by #3:** the researcher decided to keep the station names on the Figure 1 maps. | — | Part B's "find Vientiane" (B1) and "find Can Tho" (B2) tasks stay as they are |
| 2 | 2026-11-18 | Make every legend **slightly bigger** (about +1 pt) | `v01`: legends at `fontsize=7` (f01a–f01c) and `6.5` (f01d); `v02`: legend at the default size; `v03`: `fig.legend` at the default size; `v04`: `fig.legend(..., fontsize=8)` | Check the f01d legend below the map still fits the canvas |
| 3 | 2026-11-18 | Station **name labels on the maps: slightly bigger** (about 8 pt → 9.5 pt) **on a semi-transparent white box** (about 70% opaque, no border) so each name stays readable over the map colours | `v01-network_maps.py`: the `ax.annotate(station["name"], …, fontsize=8, …)` call in `add_station_markers` (used by f01a–f01d); add a `bbox` | Check the boxes do not hide the station markers or nearby rivers; Vientiane and Can Tho/My Thuan labels sit close together |
| 4 | 2026-11-18 | **Less white border** around the figures: set tighter fixed margins so the plotting area fills more of the saved canvas, keeping the full-canvas save the guideline asks for | `v01`: the `plt.subplots` figures (1a, 1b, 1c; 1d already sets `bottom=0.28`) and the `subplots_adjust(right=0.80)` added for 1a/1d; `v02`: the space reserved above the panels for the title; `v03`: `tight_layout(rect=…)` and legend position; `v04`: `subplots_adjust(left=0.055, …)` and the row-label positions | Recheck after the rerun: no clipped titles, labels, legends, or colorbar text; seen so far: wide margins on 1a, about 1 inch under the f02 title and under the f03 legend, row labels far from the f04 maps |
| 5 | 2026-11-19 | **Plain figure titles, IDs kept.** The gallery method/option names are not explained anywhere in Tutorial02, so replace them with what each figure shows: f01a `Upstream Drainage Area`; f01b `Downstream Links Between Cells`; f01c `Outlets, Main Channels, and Bifurcations`; f01d `Catchments in the Delta`; f02 `Spin-up Year vs Later Years (Default)`; f03 `Daily Discharge at Six Sites, Four Experiments`; f04 `Largest Daily Discharge in 2001`. Keep each `t02-fNN` ID and the existing second title lines (f02 Feb 29 note, negative-values line on f02/f03). Departs from the gallery guideline's "ID, method, option" format (`visualization/figure_making_guideline.md`, Clear communication) — researcher's decision | `v01`: `ax.set_title(...)` for f01a–f01d; `v02`: first line of `fig.suptitle`; `v03`: first line of `fig.suptitle` (move the date range 1 May 2001 – 31 March 2002 to the second line); `v04`: `fig.suptitle` | Shorter titles may leave extra space above the panels, so recheck together with #4; the manual quotes no title text, so no manual change |
| 6 | 2026-11-19 | **Figure 1c: remove the headwater guides**, both the thin gray lines on the map and the "Headwater catchment guide" legend entry (researcher's choice: lines and legend, so nothing on the map is unexplained) | `v01-network_maps.py`, `plot_panel_c`: the `guide_collection = LineCollection(headwater_guides, …)` block and `ax.add_collection(guide_collection)`; the `Line2D(…, label="Headwater catchment guide")` legend handle; the comment "all four classes exceed the 0.7-pt headwater guides". Decide with the researcher whether `compute_headwater_guides`, the "Panel (c) headwater guides: …" print and the map-edge `WARNING` (which only describes the guides) also go | **Docs, update together:** B2 paragraph in `tutorial02_results.md` ("…and the thin gray lines are headwater guides…"); `explanation_figure/outlets_bifurcations.svg` (gray guide line and its key entry) and its alt text; B2 entry and item 5 diagram list in `design/manual_design.md` ("Explain that headwater guides in 1c are visual aids"); `tutorial_design.md` §5 panel (c) text; if the `WARNING` goes, B1 expected output ("the `WARNING` about map-edge cells is expected"); glossary "Headwater" if nothing else uses it |
| 7 | 2026-11-19 | **Figure 1c legend: show all five river-basin colours.** Replace the single patch `Basin color class (bsncol.nc)` (`#DDE6EF`) with five small patches in the real colours `#DCE8E1`, `#E8E3D7`, `#DDE6EF`, `#EDE0E5`, `#E4E8D5` (drawn at the map's alpha 0.72), labelled as river basins, e.g. "River basin (5 display colours, `bsncol.nc`)". The colours mark river basins (which large river a cell drains to), not unit catchments; all five occur in the 1c extent (cells per colour 1–5: 16, 85, 319, 31, 2) | `v01-network_maps.py`, `plot_panel_c`: the `Patch(facecolor="#DDE6EF", …)` legend handle; colours from `basin_cmap` | Five patches in one legend row may need a custom handler (e.g. a tuple of patches with `HandlerTuple`); check the legend still fits the lower-left corner; B2 text and appendix row (c) may need "river basin" wording |

### How the third edit was made

| # | Made as |
| --- | --- |
| 2 | Legends +1 pt: `v01` 7 → 8 (1a–1c) and 6.5 → 7.5 (1d); `v02` legend and its title 11 pt; `v03` `fig.legend` 11 pt; `v04` 8 → 9 |
| 3 | `v01` `add_station_markers`: names 9.5 pt on `bbox=dict(boxstyle="round,pad=0.15", facecolor="white", edgecolor="none", alpha=0.7)` |
| 4 | `v01`: designed sizes 1a 7.9 × 10.6, 1b 7.3 × 8.4, 1c 7.9 × 9.2, 1d 9.0 × 9.3 in, each with fixed `subplots_adjust` margins sized to the map's shape; 1d legend moved up (`bbox_to_anchor=(0.5, -0.085)`). `v02`, `v03`: `layout="constrained"` instead of `tight_layout(rect=…)`, which had reserved the title space twice; `v03` legend uses `loc="outside lower center"` (below the panels; at the top it overlapped the title in the first rerun). `v04`: width 20 → 15.6 in, margins `left=0.061, right=0.905, top=0.945, bottom=0.085, wspace=0.15`; row labels and colorbars placed from the drawn map positions; footnote split into two lines to fit the narrower canvas |
| 5 | Titles as listed; `v03` title now three lines (title, date range, negative-values line) |
| 6 | Researcher's choice (2026-11-24): guides removed **everywhere**, from 1c and 1d with their legend entries, plus `compute_headwater_guides`, the "Panel (c) headwater guides" print, the map-edge `WARNING`, and "visible headwater guides" in the Panel (d) print. Also removed from `explanation_figure/outlets_bifurcations.svg` (line and key entry) |
| 7 | One legend row of five patches (`HandlerTuple`), labelled "River basin (5 display colors, bsncol.nc)" |
| 8 | Requested 2026-11-24 after the first rerun: **all figure text 2 pt bigger.** `figure_settings.py` sets `matplotlib.rcParams["font.size"] = 12` (`BASE_FONT_SIZE`; Matplotlib default 10), so default-sized titles, axis and tick labels grow in every script; explicit sizes +2: `v01` station names 9.5 → 11.5; `v04` difference titles 9 → 11, row labels 10 → 12, footnote 8 → 10, colorbar labels 8 → 10, colorbar ticks 7 → 9. To fit: 1d legend in two columns (canvas 9.0 × 9.3 in, `bottom=0.20`); `v04` footnote in three lines, legend at `y=0.045`, `bottom=0.105` |
| 9 | Same request: **legends a little bigger**, +3 pt from the sizes after edit 2: `v01` 8 → 11 (1a–1c) and 7.5 → 10.5 (1d); `v02` legend and title 11 → 14; `v03` 11 → 14; `v04` 9 → 12 |
| 10 | Requested 2026-11-24: **ID in brackets after the main title**, e.g. `Outlets, Main Channels, and Bifurcations (t02-f01c)`, for all seven figures. f02 becomes `Spin-up Year vs Later Years, Default Experiment (t02-f02)` to avoid two bracket groups. Departs further from the gallery guideline's ID-first title format (researcher's decision) |
| 11 | Requested 2026-11-24: **remove self-evident legend entries.** Only "15-minute grid boundary" qualified, in 1c and 1d; the grid lines stay on the maps. Every other entry (stations, links, channels, bifurcations, catchment boundaries, unassigned land, basin colors, year and experiment lines) labels something a reader could not infer, so they stay |

Layout was checked with placeholder-data mock-ups at the new sizes and margins
(nothing clipped; no overlaps). The researcher's first rerun (2026-11-24, 16:24) showed the `v03` legend overlapping the title and about 0.6 in spare under the 1d legend; both were fixed, and `v04` did not run because the shell's `python3` was not the repository `.venv`.

Documentation changed with it (undo together): Part B §2 (`WARNING` sentence),
§3 (guide sentence replaced by a river-basin sentence; diagram alt text), the
§3 map-file dropdown row 1c; `design/manual_design.md` diagram list, §B2 and
§B3 entries; `tutorial_design.md` Section 4.3 panel (c), the panel paragraph,
and the network-visualization row.

## Fourth edit: listed edits 12–15 (made 2026-11-25, not committed)

The researcher listed these edits one at a time and asked for them all on
2026-11-25. Diff against the scripts after the third edit:
[`figure_script_edits_round4.patch`](figure_script_edits_round4.patch)
(63 lines; `v01` and `v02` only; checked with `git apply --check -R`). The scripts are frozen again;
future edits go into a new pending list first.

| # | Requested | Edit | Where in the scripts | Knock-on |
| --- | --- | --- | --- | --- |
| 12 | 2026-11-25 | **Figure 1c: station labels off the outlet squares.** The "Can Tho" and "Prek Kdam" boxes cover their outlets, so learners cannot see what starts there. Move each label so its outlet stays visible; Stung Treng and My Thuan are already clear. | `v01`: `LABEL_OFFSETS` (line 40), used by `add_station_markers` for all four Figure 1 maps, so check 1a, 1b and 1d after the change, or give 1c its own offsets | None in the manual: Part B §3 **Check the result** now uses My Thuan in Figure 1d (2026-11-25), so it does not depend on this edit; the edit only makes the Figure 1c labels easier to read |
| 13 | 2026-11-25 | **Figure 2: short title only.** Keep the first line without the experiment name, `Spin-up Year vs Later Years (t02-f02)`, and remove the two descriptive lines ("2000 Feb 29 omitted from overlay; interannual runoff also differs" and "Negative values indicate flow opposite to the model-defined direction"); the caption carries them (researcher: description belongs in the caption). The dashed zero line stays. | `v02`: `fig.suptitle` (line 127) | Done in the manual already (2026-11-25): Part B Figure 2 caption names Default, the omitted 29 February, and what negative discharge means; the runoff point is in the sentence after the figure. Check the reclaimed space above the panels after the change |
| 14 | 2026-11-25 | **Figure 2: site names as panel titles, discharge on the y axis.** Put each site's name (e.g. "Prek Kdam (Tonle Sap)") as a title above its panel, and label every y axis `Discharge (m³/s)` instead of the site name and unit. Matches Figure 3, which already titles each panel with its site. | `v02`: in the plotting loop (lines 119–122), replace `ax.set_ylabel(f"{name}\n(m³/s)")` with `ax.set_title(name, loc="left")` and `ax.set_ylabel("Discharge (m³/s)")` | Check that the 2000–2003 legend in the top panel does not cover the Vientiane title, and that the six titles fit with the constrained layout. No manual change: the caption already says "at six sites" and "Daily discharge (m³/s)" |
| 15 | 2026-11-25 | **Figure 2 legend: no title, off the plot lines.** Remove the legend title "Model year" and move the legend out of the top panel, where its text covers the Vientiane curves, to one row below the panels, as in Figure 3. | `v02` line 123: replace `axes[0].legend(ncol=4, title="Model year", frameon=False, fontsize=14, title_fontsize=14)` with `handles, labels = axes[0].get_legend_handles_labels()` and `fig.legend(handles, labels, loc="outside lower center", ncol=4, frameon=False, fontsize=14)` (same call as `v03` line 208; works with the constrained layout, Matplotlib 3.11.2 in `.venv`) | Check that the legend sits below the month labels without overlapping them. No manual change: the caption already says the thick line is 2000, the spin-up year |

### How the fourth edit was made

| # | Made as |
| --- | --- |
| 12 | `v01`: new `OUTLET_MAP_LABEL_OFFSETS` (Prek Kdam `(-72, -4)`, Can Tho `(-58, -4)`, others as `LABEL_OFFSETS`) and a `label_offsets` argument to `add_station_markers`, passed only by Figure 1c; 1a, 1b and 1d unchanged. Both names now sit left of the station cross |
| 13 | `v02`: `fig.suptitle("Spin-up Year vs Later Years (t02-f02)")`, one line |
| 14 | `v02`: `ax.set_title(name, loc="left")` and `ax.set_ylabel("Discharge (m³/s)")` for every panel |
| 15 | `v02`: `fig.legend(handles, labels, loc="outside lower center", ncol=4, frameon=False, fontsize=14)`, no legend title |

Checked by drawing Figures 1a–1d and Figure 2 into a scratch folder from the map files and the saved `out/analysis/v02_spinup_station_discharge.nc` (the learner's `figure/` and `out/analysis/` were not touched): both outlets in 1c are visible; in Figure 2 the six titles, y labels and the legend below the month labels fit without overlap. The researcher reruns `v00` to regenerate `figure/`.

Documentation changed with it (undo together): Part B Figure 2 caption (negative-discharge sentence) and §3 **Check the result** (My Thuan in Figure 1d); `design/manual_design.md` §B3 and §B4 entries.

## Undo

**Fourth edit only** (back to the scripts after the third edit):

```bash
cd "${cmf_root}"
git apply -R tutorial/tutorial02-mekong_netcdf_4exp/design/figure_script_edits_round4.patch
```

**Third edit** (undo the fourth edit first; back to the committed `5017e6dc` scripts):

```bash
cd "${cmf_root}"
git apply -R tutorial/tutorial02-mekong_netcdf_4exp/design/figure_script_edits_round3.patch
```

Then remove the documentation changes listed under "How the third edit was made".

**First and second edits** (now committed in `5017e6dc`; undo the third edit
first). The commands below date from before that commit: `git restore` now
returns to the committed edited scripts, so use
`git apply -R tutorial/tutorial02-mekong_netcdf_4exp/design/figure_script_edits.patch`
instead. Original instructions, from the repository root (run these yourself):

```bash
cd "${cmf_root}"
cd tutorial/tutorial02-mekong_netcdf_4exp
git restore v00-visualize_all.sh v01-network_maps.py v02-spinup_comparison.py v03-discharge_comparison.py v04-annual_max_discharge.py
rm figure_settings.py
rm -rf __pycache__
git status --short .
```

`git status` should then list no `v0*` files and no `figure_settings.py`.
Figures generated with the edited scripts stay in `figure/` until the
original scripts are run again. Remove the documentation lines listed above by
hand, or ask for them to be removed.

## Reapply (after permission is given)

```bash
cd "${cmf_root}"
git apply tutorial/tutorial02-mekong_netcdf_4exp/design/figure_script_edits.patch
```

## Change log

| Date | Change | By |
| --- | --- | --- |
| 2026-11-18 | First edit: titles with IDs, `Longitude`/`Latitude`, dashed zero line and negative-values line on hydrographs | Claude, at Clara's request |
| 2026-11-18 | Second edit: size/DPI settings, `figure_settings.py`, full-canvas save, aligned colorbars, tick intervals | Claude, at Clara's request |
| 2026-11-18 | Patch and this record created; scripts not changed further | Claude, at Clara's request |
| 2026-11-18 | Manual image links and captions point to new `updated_figure/` (previews); `sample_figure/` unchanged | Claude, at Clara's request |
| 2026-11-18 | The seven PNGs from Clara's 13:56 `v00` run (edited scripts, defaults `FIG_WIDTH=0`, `FIG_HEIGHT=0`, `DPI=200`) copied from `figure/` to `updated_figure/`; all Part B image links resolve. Known layout issue: extra white space (f01a margins, about 1 inch under the f02 title and the f03 legend) | Claude, at Clara's request |
| 2026-11-24 | Third edit: listed edits 2–7 made together; guides removed everywhere (researcher's choice); patch `figure_script_edits_round3.patch`; record notes that the first two edits were committed in `5017e6dc` | Claude, at Clara's request |
| 2026-11-25 | Fourth edit: listed edits 12–15 made together (Figure 1c label positions; Figure 2 short title, site-name panel titles, `Discharge (m³/s)` axis labels, legend below the panels); patch `figure_script_edits_round4.patch` | Claude, at Clara's request |
