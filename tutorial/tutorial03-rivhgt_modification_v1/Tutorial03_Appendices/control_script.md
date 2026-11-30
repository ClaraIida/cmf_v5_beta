# Control script settings

Appendix to the [Tutorial03 manual](<../Tutorial_03_Manual (modified).md>). It lists every setting in `run-experiment.sh`, the Control experiment, from [Section 4](<../Tutorial_03_Manual (modified).md#4-read-the-control-experiment>).

## Settings at the top of the script

These lines set the paths, the time step, the year, and the experiment. Deep Channel changes only `PROJ` and `RIVHGT` ([Section 5](<../Tutorial_03_Manual (modified).md#5-create-the-deep-channel-experiment>)).

```sh
SCRIPT_DIR=$(CDPATH= cd "$(dirname "$0")" && pwd -P)
CMF_BASE=$(CDPATH= cd "$SCRIPT_DIR/../.." && pwd -P)
PYTHON="$CMF_BASE/.venv/bin/python"
# Reuse the NetCDF-enabled model built in Tutorial01, as in Tutorial02.
MODEL="$CMF_BASE/src_main/MAIN_cmf"
MAPDIR="$CMF_BASE/map/mekong_15min"
MAP_NC="$MAPDIR/netcdf"
RUNOFF_DIR="$CMF_BASE/inp/repo-mek_1deg"
INPMAT="$MAPDIR/inpmat_repo-mek_1deg.bin"
DIMINFO="$MAPDIR/diminfo_repo-mek_1deg.txt"
OMP_NUM_THREADS=4
DT=600
YEAR=2000

# Control settings. Copy this file to create another independent experiment.
PROJ="control"
RIVHGT="$MAP_NC/rivhgt.nc"
RUNDIR="$SCRIPT_DIR/out/$PROJ"
FORCE=0
```

| Setting | What it is |
| --- | --- |
| `SCRIPT_DIR` | The folder that holds the script (the Tutorial03 folder) |
| `CMF_BASE` | The repository root, found from the script's own folder |
| `PYTHON` | The repository's Python environment; the script checks that it exists |
| `MODEL` | Tutorial01's model program, `src_main/MAIN_cmf`; each run copies it into its output folder |
| `MAPDIR`, `MAP_NC` | The shared Mekong map, and its NetCDF files |
| `RUNOFF_DIR`, `INPMAT`, `DIMINFO` | The runoff files, and the two files that pass runoff onto the river map |
| `OMP_NUM_THREADS` | How many processor cores the model uses |
| `DT` | The model's time step, 600 seconds (10 minutes) |
| `YEAR` | The year the run covers |
| `PROJ` | The experiment's name, also the name of its output folder |
| `RIVHGT` | The river-depth file the model reads |
| `RUNDIR` | The output folder, `out/` followed by `PROJ` |
| `FORCE` | Set to 1 when the script is run with `--force`, to replace an earlier run's outputs |

## How the river-depth file reaches the model

`RIVHGT` is written into the namelist line `CRIVHGT = "$RIVHGT"`. When the script writes the namelist, `$RIVHGT` is replaced by the full path, as the two runs' namelists show in [Section 6](<../Tutorial_03_Manual (modified).md#6-run-control-and-deep-channel>). The model reads that path exactly as written.

## The namelist the script writes

The script writes this namelist into the output folder as `input_cmf.nam`, and keeps a copy as `input_cmf_2000.nam`. Names starting with `$` are replaced by the settings above.

```text
&NRUNVER
LKINE = .FALSE.
LFPLAIN = .TRUE.
LPTHOUT = .TRUE.
LDAMOUT = .FALSE.
LFLDOUT = .TRUE.
LSLPMIX = .FALSE.
LADPSTP = .TRUE.
LRESTART = .FALSE.
LLEAPYR = .TRUE.
/
&NDIMTIME
CDIMINFO = "$DIMINFO"
DT = $DT
IFRQ_INP = 24
/
&NPARAM
PMANRIV = 0.03D0
PMANFLD = 0.10D0
PDSTMTH = 10000.D0
PCADP = 0.7D0
/
&NSIMTIME
SYEAR = $YEAR
SMON = 1
SDAY = 1
SHOUR = 0
EYEAR = 2001
EMON = 1
EDAY = 1
EHOUR = 0
/
&NMAP
LMAPCDF = .FALSE.
CNEXTXY = "$MAP_NC/nextxy_noedge.nc"
CGRAREA = "$MAP_NC/ctmare.nc"
CELEVTN = "$MAP_NC/elevtn.nc"
CNXTDST = "$MAP_NC/nxtdst.nc"
CRIVLEN = "$MAP_NC/rivlen.nc"
CFLDHGT = "$MAP_NC/fldhgt.nc"
CRIVWTH = "$MAP_NC/rivwth_merit.nc"
CRIVHGT = "$RIVHGT"
CRIVMAN = "$MAP_NC/rivman.nc"
CPTHOUT = "$MAP_NC/bifprm.nc"
/
&NRESTART
CRESTSTO = "NONE"
CRESTDIR = "$RUNDIR/"
CVNREST = "restart"
LRESTCDF = .TRUE.
IFRQ_RST = 0
/
&NFORCE
LINPCDF = .TRUE.
CROFFREQ = "YEAR"
LINTERP = .TRUE.
CINPMAT = "$INPMAT"
DROFUNIT = 86400000
CVNTIME = "time"
CVNROF = "runoff"
CROFDIR = "$RUNOFF_DIR"
CROFPRE = "runoff"
CROFSUF = ".nc"
/
&NOUTPUT
CMF_BASE = "$CMF_BASE"
COUTVAR_TABLE = ""
COUTDIR = "$RUNDIR/"
CVARSOUT = "outflw,rivdph,sfcelv,fldfrc"
COUTTAG = "2000"
LOUTVEC = .FALSE.
LOUTCDF = .TRUE.
IFRQ_OUT = 24
/
```

The main settings, in plain words:

| Setting | Value | Meaning |
| --- | --- | --- |
| `LKINE` | `.FALSE.` | Local Inertial routing equation, as in Tutorial02's Default |
| `LFPLAIN` | `.TRUE.` | Water can spread onto floodplains |
| `LPTHOUT` | `.TRUE.` | Water can split into side channels (bifurcation) |
| `LADPSTP` | `.TRUE.` | The model shortens its time step when the water moves fast |
| `LRESTART` | `.FALSE.` | Cold start: no Restart file |
| `SYEAR` … `EHOUR` | 2000-01-01 00:00 to 2001-01-01 00:00 | One calendar year |
| `CRIVHGT` | `$RIVHGT` | The river-depth map, the only setting that differs between the two runs |
| `CVARSOUT` | `outflw,rivdph,sfcelv,fldfrc` | The four daily outputs |
| `LOUTCDF`, `IFRQ_OUT` | `.TRUE.`, `24` | Outputs written as NetCDF, once a day |
