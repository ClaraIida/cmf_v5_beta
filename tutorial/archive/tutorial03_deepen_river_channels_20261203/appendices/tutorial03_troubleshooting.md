# Tutorial03 troubleshooting

Only problems met while building and testing this tutorial are listed.

## ValueError: Edit RIVHGT_INCREMENT_M to 3.0 before creating the approved +3 m map.

**Cause:** `s01_prepare_map.py` still has `RIVHGT_INCREMENT_M = 0.0` on line 19.

**Fix:** follow [Section 3, Step 2](../tutorial03_manual.md#3-make-the-deep-channel-map), then run the script again.

## FileExistsError: Output already exists (use --force to replace)

**Cause:** `input/map/rivhgt_deep.nc` was made by an earlier run of `s01_prepare_map.py`.

**Fix:** keep the existing map, or replace it with `python s01_prepare_map.py --force` from the Tutorial03 folder.

## [ERROR] Outputs already exist in ... (use --force to replace this experiment's known outputs).

**Cause:** the experiment has already run, and its output is in `out/control/` or `out/deep_channel/`.

**Fix:** keep the existing output, or rerun with `sh s02_run_control.sh --force` (or `sh s03_run_deep_channel.sh --force`).

## [ERROR] Run a01_analyze_outputs.py first to select the event.

**Cause:** `a02_downscale_event.sh` needs the flood day from `out/analysis/event_selection.csv`.

**Fix:** run [Section 5, Step 2](../tutorial03_manual.md#5-make-the-analysis-data-and-figures), then `sh a02_downscale_event.sh` again.
