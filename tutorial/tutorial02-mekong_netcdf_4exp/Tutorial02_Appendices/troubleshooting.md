# Troubleshooting

Appendix to Tutorial02 [Part A](../Tutorial_02_Manual_Part_A.md) and [Part B](../Tutorial_02_Manual_Part_B.md). Each problem names the step it comes from, then gives its symptom, likely cause, and fix.

> **Draft status.** Blocks marked `[EXPECTED OUTPUT — to be captured from a real run]` will be replaced with real terminal output once the workflow has been run. Do not treat them as output you should see.

## Executable not found

From [Part A Section 2.1](../Tutorial_02_Manual_Part_A.md#21-check-the-executable).

**Symptom:** `src_main/MAIN_cmf` is not listed, or a run script stops straight away with this message:

```text
[ERROR] Tutorial01 model executable not found: .../src_main/MAIN_cmf
```

**Likely cause:** The Tutorial01 build has not been done in this checkout.

**Fix:** Build the model as in [Tutorial01 Section 3](../../tutorial01-get_started/manual_tutorial01-get_started.md#3-build-the-model), then check again.

## No NetCDF line in `config/Mkinclude`

From [Part A Section 2.1](../Tutorial_02_Manual_Part_A.md#21-check-the-executable).

**Symptom:** `grep "^DCDF" config/Mkinclude` prints nothing.

**Likely cause:** `config/Mkinclude` was not made by `s01-setup_fortran.sh`, or NetCDF was turned off in it.

**Fix:** Activate the `Mkinclude` that `s01-setup_fortran.sh` writes, as in [Tutorial01 Section 2](../../tutorial01-get_started/manual_tutorial01-get_started.md#2-prepare-the-local-environment), then rebuild from scratch. `make clean` is needed because changing `config/Mkinclude` alone does not make `make all` rebuild:

```bash
cd "${cmf_root}"
cd src_main
make clean
make all
```

`[EXPECTED OUTPUT — to be captured from a real run]`

## Run stops in 2000

From [Part A Section 9](../Tutorial_02_Manual_Part_A.md#9-run-the-three-new-experiments).

**Symptom:** The run stops at the start of 2000:

```text
[STEP] Configure and run 2000
...
Exit status: 9
[ERROR] mek_kine failed in year 2000; see .../out/mek_kine/console_2000.log
```

`console_2000.log` only says `STOP 9`.

**Likely cause:** You set `LPTHOUT=".FALSE."` but did not change `CVARSOUT`. The model log `out/<PROJ>/log_CaMa.txt` gives the reason:

```text
 CMF::OUTPUT_INIT: ERROR: pthflw requires LPTHOUT=.TRUE.
```

**Fix:** Fix `CVARSOUT` in that script ([Part A Section 6](../Tutorial_02_Manual_Part_A.md#6-create-the-no-bifurcation-experiment)), save it, and run it again; your other experiments are not affected.

## Run keeps repeating 2000

From [Part A Section 9](../Tutorial_02_Manual_Part_A.md#9-run-the-three-new-experiments).

**Symptom:** The script prints the 2000 step and its success message again and again.

**Likely cause:** The `YEAR=$NEXT_YEAR` line under the success message was deleted, so the run never moves on to 2001.

**Fix:** Stop it with Ctrl+C, put `    YEAR=$NEXT_YEAR` back on the line after the two `printf` lines ([Part A Section 6](../Tutorial_02_Manual_Part_A.md#6-create-the-no-bifurcation-experiment), step 4), save the file, and check that your comparison with `mek_default.sh` ends with `171,172c171,172`. Then run the script again.
