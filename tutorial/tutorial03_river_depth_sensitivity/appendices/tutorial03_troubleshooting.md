# Tutorial03 troubleshooting

[Back to the manual](../tutorial03_manual.md)

## The script stops with `[STOP] RIVHGT_INCREMENT_M is 0.0 m`

**Symptom:**

```text
[STOP] RIVHGT_INCREMENT_M is 0.0 m. Set it to 3.0 in s01_prepare_map.py, save the file, and run the script again.
```

**Likely cause:** `s01_prepare_map.py` still has its starting value, or the edit was not saved.

**Fix:** set line 26 to `RIVHGT_INCREMENT_M = 3.0`, save the file, and run `python s01_prepare_map.py` again ([Section 3](../tutorial03_manual.md#3-deepen-the-river-channels)).

## A run stops with `[ERROR] Outputs already exist`

**Symptom:**

```text
[ERROR] Outputs already exist in .../out/deep_channel (use --force to replace this experiment's outputs).
```

**Likely cause:** the experiment has run before; the script does not overwrite earlier results.

**Likely cause, if the message names `out/control` while you run `s03_run_deep_channel.sh`:** the copy still has `PROJ="control"`: it was run before its edits were saved, so it tried to write into Control's folder.

**Fix:** to run it again and replace only that experiment's outputs, add `--force`, for example `bash s03_run_deep_channel.sh --force`. The other experiment's folder is not touched.

**Fix, if the message names `out/control` while you run `s03_run_deep_channel.sh`:** save the two edits in `s03_run_deep_channel.sh` ([Section 4](../tutorial03_manual.md#4-run-both-experiments)), check them with `diff s02_run_control.sh s03_run_deep_channel.sh`, and run it again; do not use `--force`, which would replace Control's results.

## The compiler prints warnings

**Symptom:** the first time `s04_downscale_event.sh` runs, `gfortran` prints lines such as:

```text
Warning: Possible change of value in conversion from REAL(8) to REAL(4) at (1) [-Wconversion]
```

**Likely cause:** the compiler checks the downscaler's source with all warnings switched on.

**Fix:** none needed if the script then prints `[CHECK]` and `[SUCCESS]` for both experiments.

## The plotting script prints `[WARNING] cmf_colormap is not installed`

**Symptom:**

```text
[WARNING] cmf_colormap is not installed in this Python environment; figures use the viridis colour map instead of shade_rainbow.
```

**Likely cause:** the optional CaMa-Flood colour-map package is not in the Python environment.

**Fix:** none needed: the figures are drawn with the viridis colour map, as the reference figures are.
