# Troubleshooting

Appendix to the [Tutorial03 manual](<../Tutorial_03_Manual (modified).md>). Each problem names the step it comes from, then gives its symptom, likely cause, and fix.

## Map script asks you to edit the change

From [Section 3.2](<../Tutorial_03_Manual (modified).md#32-make-the-map>).

**Symptom:** `python s01-prepare_map.py` stops without writing a map, and ends with:

```text
ValueError: Edit RIVHGT_INCREMENT_M to 3.0 before creating the approved +3 m map.
```

**Likely cause:** Line 19 still says `RIVHGT_INCREMENT_M = 0.0`, or you changed it but did not save the file.

**Fix:** Set line 19 to `RIVHGT_INCREMENT_M = 3.0`, save the file, and run the script again.

## Map already exists

From [Section 3.2](<../Tutorial_03_Manual (modified).md#32-make-the-map>).

**Symptom:** `python s01-prepare_map.py` stops and ends with:

```text
FileExistsError: Output already exists (use --force to replace): .../map_modify/rivhgt_deep.nc
```

**Likely cause:** You have already made the Deep Channel map. The script does not replace it without being asked.

**Fix:** Nothing is needed if the first run succeeded. To make the map again on purpose:

```bash
python s01-prepare_map.py --force
```

## Outputs already exist

From [Section 6](<../Tutorial_03_Manual (modified).md#6-run-control-and-deep-channel>).

**Symptom:** A run script stops straight away with:

```text
[ERROR] Outputs already exist in .../out/control (use --force to replace this experiment's known outputs).
```

**Likely cause:** That experiment has already run. The script does not replace its results without being asked.

**Fix:** Nothing is needed if the first run succeeded. To run that experiment again on purpose, add `--force`; only that experiment's results are replaced:

```bash
bash s02-run_control.sh --force
bash run-deep-channel.sh --force
```

## Required input is missing

From [Section 6](<../Tutorial_03_Manual (modified).md#6-run-control-and-deep-channel>).

**Symptom:** A run script stops straight away with:

```text
[ERROR] Required input is missing: <path>
```

**Likely cause:** The file named in the message does not exist yet. For Deep Channel this is usually `map_modify/rivhgt_deep.nc`, because the map has not been made, or `RIVHGT` in `run-deep-channel.sh` has a typing mistake.

**Fix:** If the path ends in `rivhgt_deep.nc`, make the map ([Section 3.2](<../Tutorial_03_Manual (modified).md#32-make-the-map>)) and compare your script with `run-experiment.sh` ([Section 5](<../Tutorial_03_Manual (modified).md#5-create-the-deep-channel-experiment>)). If it ends in `src_main/MAIN_cmf`, build the model as in [Tutorial01 Section 3](../../tutorial01-get_started/manual_tutorial01-get_started.md#3-build-the-model). If it ends in `.venv/bin/python`, set up the Python environment as in Tutorial02.

## A run fails

From [Section 6](<../Tutorial_03_Manual (modified).md#6-run-control-and-deep-channel>).

**Symptom:** A run script prints a message like this, followed by the end of the model's log:

```text
[ERROR] deep_channel failed; inspect .../out/deep_channel/console_2000.log
```

**Likely cause:** The model stopped. The reason is written in `log_CaMa.txt` in the same output folder.

**Fix:** Search `log_CaMa.txt` for the word ERROR, for example `grep ERROR out/deep_channel/log_CaMa.txt`. Check that your script differs from `run-experiment.sh` only in lines 19 and 20 (Section 5), save it, and run it again with `--force`.

## Downscaling asks for the flood day first

From [Section 13.1](<../Tutorial_03_Manual (modified).md#131-downscale-the-flood-day>).

**Symptom:** `bash s04-downscale_event.sh` stops straight away with:

```text
[ERROR] Run a01-analyze_outputs.py first to select the event.
```

**Likely cause:** The flood day has not been chosen yet, because `a01-analyze_outputs.py` has not run.

**Fix:** Run `python a01-analyze_outputs.py` ([Section 9.1](<../Tutorial_03_Manual (modified).md#91-check-the-runs-and-choose-the-flood-day>)), then run `s04-downscale_event.sh` again.

## Downscaler cannot be built

From [Section 13.1](<../Tutorial_03_Manual (modified).md#131-downscale-the-flood-day>).

**Symptom:** `bash s04-downscale_event.sh` stops after `[STEP] Building existing downscaler with gfortran`, with a message that `gfortran` is not found.

**Likely cause:** The Fortran compiler is not installed or not on your path.

**Fix:** Check the Fortran setup as in [Tutorial01 Section 2](../../tutorial01-get_started/manual_tutorial01-get_started.md#2-prepare-the-local-environment), then run `s04-downscale_event.sh` again. The four `Warning: Possible change of value in conversion` lines are normal and do not need fixing.

## Maps in different colours from the references

From [Section 7](<../Tutorial_03_Manual (modified).md#7-scripts-for-analysing-the-two-runs>).

**Symptom:** Your maps in Figures 1, 2, 4, and 6 run from purple to yellow, while the [reference figures](reference_figures.md) use rainbow colours. No message is printed.

**Likely cause:** The `cmf_colormap` package is missing from the Python environment, so `v01-plot_results.py` uses Matplotlib's default colours instead. The values in the figures are the same.

**Fix:** From the repository root, with the Python environment switched on, install the package, then draw the figures again:

```bash
cd "${cmf_root}"
python -m pip install -e ./visualization/cmf_colormap
```
