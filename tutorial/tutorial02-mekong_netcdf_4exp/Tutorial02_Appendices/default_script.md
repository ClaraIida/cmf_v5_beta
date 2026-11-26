# Default script settings

Appendix to Tutorial02 [Part A](../Tutorial_02_Manual_Part_A.md) and [Part B](../Tutorial_02_Manual_Part_B.md). It explains the settings in `mek_default.sh`, the script that defines the Default experiment ([Part A Section 4](../Tutorial_02_Manual_Part_A.md#4-read-the-default-experiment)).

## User settings

The user-settings block at the top of the script:

```text
# User settings
# ----------------------------------------------------------------------
PROJ="mek_default"                 # Experiment name and output directory.
START_YEAR=2000                # First calendar year (spin-up).
END_YEAR=2003                  # Last calendar year; exclusive model end is January 1, 2004.
OMP_NUM_THREADS=4              # OpenMP threads for this non-MPI sample.
DT=600                         # Model timestep [s].
LKINE=".FALSE."              # TRUE: Kinematic Wave; FALSE: Local Inertial routing.
LFPLAIN=".TRUE."            # TRUE: include floodplain storage representation.
LPTHOUT=".TRUE."           # TRUE: activate bifurcation routing.
LDAMOUT=".FALSE."               # TRUE: enable reservoir operation.
LFLDOUT=".TRUE."                # TRUE: enable high-water channel flow.
LSLPMIX=".FALSE."               # TRUE: use mixed kinematic/local-inertial routing.
LADPSTP=".TRUE."           # TRUE: adaptive timestep; FALSE: fixed DT.

# ----------------------------------------------------------------------
# User settings end here. Input paths and annual execution follow.
```


## The four experiment switches

| Switch | In Default (`mek_default`) | What it controls | Type |
| --- | --- | --- | --- |
| `LKINE` | `.FALSE.` | Routing equation. `.FALSE.` is Local Inertial, which accounts for water-surface slope and can produce reverse flow (water flowing upstream); `.TRUE.` is Kinematic Wave, a simpler equation that keeps the slope positive, so it is not expected to represent reverse flow in the same way. | physical (what the model includes) |
| `LPTHOUT` | `.TRUE.` | Bifurcation flow: extra paths, read from `bifprm.nc`, that let water split between channels or spread overland. | physical (what the model includes) |
| `LFPLAIN` | `.TRUE.` | Floodplain storage: whether water can spread from the channel onto a floodplain. | physical (what the model includes) |
| `LADPSTP` | `.TRUE.` | Adaptive timestep: the model shortens its step when flow is fast. It does not add or remove anything in the river. | numerical (how the time step is chosen) |

`LFLDOUT` looks similar to `LFPLAIN` but controls water flowing across the floodplain, not floodplain storage; it stays `.TRUE.` in all four experiments.

## Time step

`DT=600` is the model's time step: it moves the water forward 600 seconds (10 minutes) at a time. With adaptive stepping on (`LADPSTP=".TRUE."`), the model takes smaller steps when the water is moving fast; with it off, it always takes 10-minute steps.

## Paths and namelist

Below the separator the script sets paths and writes a complete model namelist for each year. Two path lines matter:

```text
RUNDIR="${SCRIPT_DIR}/out/${PROJ}"
# Reuse the NetCDF-enabled model already built in Tutorial01; do not compile here.
EXEC_CMF="${CMF_BASE}/src_main/MAIN_cmf"
```

`EXEC_CMF` is the program checked in [Part A Section 2](../Tutorial_02_Manual_Part_A.md#2-check-the-netcdf-enabled-executable-and-set-up-python); the script copies it into `RUNDIR` and runs the copy there. Inside the namelist, `LMAPCDF`, `CROFFREQ`, `LOUTCDF`, and `LRESTCDF` select NetCDF maps, yearly runoff files, NetCDF output, and NetCDF Restarts (starting states for the next year). `CVARSOUT` lists what the model saves:

```text
CVARSOUT = "outflw,pthflw"   ! Daily means: grid discharge and bifurcation-path discharge [m3/s].
```
