# Figure script edits — tracking and undo record

Developer-only record of every change made to Dai Yamazaki's Tutorial02 figure
scripts on the `Tutorial2-Edits` branch. These edits were made at the
researcher's (Clara's) request on 2026-11-18 **before permission to edit the
scripts had been obtained from the script owner**. Nothing here is committed.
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

## Pending figure edits (not made yet)

The researcher is listing edits one at a time; Claude makes them all together
when asked, then the researcher reruns the scripts. Record each here first.

| # | Requested | Edit | Where in the scripts | Knock-on |
| --- | --- | --- | --- | --- |
| 1 | 2026-11-18 (revised the same day) | ~~Remove town/station name labels from the maps~~ **Replaced by #3:** the researcher decided to keep the station names on the Figure 1 maps. | — | Part B's "find Vientiane" (B1) and "find Can Tho" (B2) tasks stay as they are |
| 2 | 2026-11-18 | Make every legend **slightly bigger** (about +1 pt) | `v01`: legends at `fontsize=7` (f01a–f01c) and `6.5` (f01d); `v02`: legend at the default size; `v03`: `fig.legend` at the default size; `v04`: `fig.legend(..., fontsize=8)` | Check the f01d legend below the map still fits the canvas |
| 3 | 2026-11-18 | Station **name labels on the maps: slightly bigger** (about 8 pt → 9.5 pt) **on a semi-transparent white box** (about 70% opaque, no border) so each name stays readable over the map colours | `v01-network_maps.py`: the `ax.annotate(station["name"], …, fontsize=8, …)` call in `add_station_markers` (used by f01a–f01d); add a `bbox` | Check the boxes do not hide the station markers or nearby rivers; Vientiane and Can Tho/My Thuan labels sit close together |
| 4 | 2026-11-18 | **Less white border** around the figures: set tighter fixed margins so the plotting area fills more of the saved canvas, keeping the full-canvas save the guideline asks for | `v01`: the `plt.subplots` figures (1a, 1b, 1c; 1d already sets `bottom=0.28`) and the `subplots_adjust(right=0.80)` added for 1a/1d; `v02`: the space reserved above the panels for the title; `v03`: `tight_layout(rect=…)` and legend position; `v04`: `subplots_adjust(left=0.055, …)` and the row-label positions | Recheck after the rerun: no clipped titles, labels, legends, or colorbar text; seen so far: wide margins on 1a, about 1 inch under the f02 title and under the f03 legend, row labels far from the f04 maps |
| 5 | 2026-11-19 | **Plain figure titles, IDs kept.** The gallery method/option names are not explained anywhere in Tutorial02, so replace them with what each figure shows: f01a `Upstream Drainage Area`; f01b `Downstream Links Between Cells`; f01c `Outlets, Main Channels, and Bifurcations`; f01d `Catchments in the Delta`; f02 `Spin-up Year vs Later Years (Default)`; f03 `Daily Discharge at Six Sites, Four Experiments`; f04 `Largest Daily Discharge in 2001`. Keep each `t02-fNN` ID and the existing second title lines (f02 Feb 29 note, negative-values line on f02/f03). Departs from the gallery guideline's "ID, method, option" format (`visualization/figure_making_guideline.md`, Clear communication) — researcher's decision | `v01`: `ax.set_title(...)` for f01a–f01d; `v02`: first line of `fig.suptitle`; `v03`: first line of `fig.suptitle` (move the date range 1 May 2001 – 31 March 2002 to the second line); `v04`: `fig.suptitle` | Shorter titles may leave extra space above the panels, so recheck together with #4; the manual quotes no title text, so no manual change |
| 6 | 2026-11-19 | **Figure 1c: remove the headwater guides**, both the thin gray lines on the map and the "Headwater catchment guide" legend entry (researcher's choice: lines and legend, so nothing on the map is unexplained) | `v01-network_maps.py`, `plot_panel_c`: the `guide_collection = LineCollection(headwater_guides, …)` block and `ax.add_collection(guide_collection)`; the `Line2D(…, label="Headwater catchment guide")` legend handle; the comment "all four classes exceed the 0.7-pt headwater guides". Decide with the researcher whether `compute_headwater_guides`, the "Panel (c) headwater guides: …" print and the map-edge `WARNING` (which only describes the guides) also go | **Docs, update together:** B2 paragraph in `tutorial02_results.md` ("…and the thin gray lines are headwater guides…"); `explanation_figure/outlets_bifurcations.svg` (gray guide line and its key entry) and its alt text; B2 entry and item 5 diagram list in `design/manual_design.md` ("Explain that headwater guides in 1c are visual aids"); `tutorial_design.md` §5 panel (c) text; if the `WARNING` goes, B1 expected output ("the `WARNING` about map-edge cells is expected"); glossary "Headwater" if nothing else uses it |
| 7 | 2026-11-19 | **Figure 1c legend: show all five river-basin colours.** Replace the single patch `Basin color class (bsncol.nc)` (`#DDE6EF`) with five small patches in the real colours `#DCE8E1`, `#E8E3D7`, `#DDE6EF`, `#EDE0E5`, `#E4E8D5` (drawn at the map's alpha 0.72), labelled as river basins, e.g. "River basin (5 display colours, `bsncol.nc`)". The colours mark river basins (which large river a cell drains to), not unit catchments; all five occur in the 1c extent (cells per colour 1–5: 16, 85, 319, 31, 2) | `v01-network_maps.py`, `plot_panel_c`: the `Patch(facecolor="#DDE6EF", …)` legend handle; colours from `basin_cmap` | Five patches in one legend row may need a custom handler (e.g. a tuple of patches with `HandlerTuple`); check the legend still fits the lower-left corner; B2 text and appendix row (c) may need "river basin" wording |

## Undo

From the repository root (run these yourself):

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
