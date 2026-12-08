#!/bin/sh
# Run one CaMa-Flood experiment for 2000 (1 January 2000 to 1 January 2001),
# starting from empty rivers. Copy this file to make another experiment that
# differs only in the settings below.
set -eu

# Folder of this script, and the repository root two folders above it.
SCRIPT_DIR=$(CDPATH= cd "$(dirname "$0")" && pwd -P)
CMF_BASE=$(CDPATH= cd "$SCRIPT_DIR/../.." && pwd -P)

# ==================================================
# User settings
# ==================================================

# Experiment name: also the output folder out/<PROJ>/.
PROJ="control"

# River-channel depth map [m] read by the model (namelist CRIVHGT).
RIVHGT="$CMF_BASE/map/mekong_15min/netcdf/rivhgt.nc"

# ==================================================
# User settings end here
# ==================================================

# Model, map, and runoff.
MODEL="$CMF_BASE/src_main/MAIN_cmf"
MAPDIR="$CMF_BASE/map/mekong_15min"
MAP_NC="$MAPDIR/netcdf"
RUNOFF_DIR="$CMF_BASE/inp/repo-mek_1deg"
INPMAT="$MAPDIR/inpmat_repo-mek_1deg.bin"
DIMINFO="$MAPDIR/diminfo_repo-mek_1deg.txt"

# Run settings shared by every experiment in this tutorial.
OMP_NUM_THREADS=4   # OpenMP threads
DT=600              # base time step [s]; adaptive stepping may shorten it
YEAR=2000           # simulated year

RUNDIR="$SCRIPT_DIR/out/$PROJ"

# --force replaces this experiment's own earlier outputs.
FORCE=0
if [ "$#" -gt 0 ]; then
    [ "$#" -eq 1 ] && [ "$1" = "--force" ] || { echo "Only --force is supported." >&2; exit 2; }
    FORCE=1
fi

for required in "$MODEL" "$INPMAT" "$DIMINFO" "$RUNOFF_DIR/runoff${YEAR}.nc" \
                "$MAP_NC/nextxy_noedge.nc" "$MAP_NC/ctmare.nc" "$MAP_NC/elevtn.nc" \
                "$MAP_NC/nxtdst.nc" "$MAP_NC/rivlen.nc" "$MAP_NC/fldhgt.nc" \
                "$MAP_NC/rivwth_merit.nc" "$MAP_NC/rivman.nc" "$MAP_NC/bifprm.nc" "$RIVHGT"; do
    [ -f "$required" ] || { echo "[ERROR] Required input is missing: $required" >&2; exit 1; }
done
[ -x "$MODEL" ] || { echo "[ERROR] Model executable is not executable: $MODEL" >&2; exit 1; }

mkdir -p "$RUNDIR"
if [ "$FORCE" -eq 0 ] && { [ -e "$RUNDIR/o_outflw${YEAR}.nc" ] || [ -e "$RUNDIR/o_rivdph${YEAR}.nc" ]; }; then
    echo "[ERROR] Outputs already exist in $RUNDIR (use --force to replace this experiment's outputs)." >&2
    exit 1
fi
if [ "$FORCE" -eq 1 ]; then
    rm -f "$RUNDIR"/o_outflw${YEAR}.nc "$RUNDIR"/o_rivdph${YEAR}.nc \
          "$RUNDIR"/o_sfcelv${YEAR}.nc "$RUNDIR"/o_fldfrc${YEAR}.nc \
          "$RUNDIR"/restart*.nc "$RUNDIR"/input_cmf*.nam \
          "$RUNDIR"/console_${YEAR}.log "$RUNDIR"/log_CaMa*.txt \
          "$RUNDIR"/run_time_${YEAR}.log "$RUNDIR"/MAIN_cmf "$RUNDIR"/mapdata.txt
fi

# The model runs in its output folder with its own copy of the executable.
cp "$MODEL" "$RUNDIR/MAIN_cmf"

# Namelist: the model's list of settings.
cat > "$RUNDIR/input_cmf.nam" <<EOF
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
COUTTAG = "$YEAR"
LOUTVEC = .FALSE.
LOUTCDF = .TRUE.
IFRQ_OUT = 24
/
EOF

echo
echo "[STEP 1/1] Running $PROJ with CRIVHGT=$RIVHGT"
START=$(date +%s)
if (cd "$RUNDIR" && OMP_NUM_THREADS="$OMP_NUM_THREADS" ./MAIN_cmf > console_${YEAR}.log 2>&1); then
    STATUS=0
else
    STATUS=$?
fi
ELAPSED=$(($(date +%s) - START))
printf 'Elapsed seconds: %s\nExit status: %s\n' "$ELAPSED" "$STATUS" > "$RUNDIR/run_time_${YEAR}.log"
if [ "$STATUS" -ne 0 ]; then
    echo "[ERROR] $PROJ failed; see $RUNDIR/console_${YEAR}.log" >&2
    tail -80 "$RUNDIR/console_${YEAR}.log" >&2 || true
    exit "$STATUS"
fi

# Keep a dated copy of the namelist and the model log.
cp "$RUNDIR/input_cmf.nam" "$RUNDIR/input_cmf_${YEAR}.nam"
cp "$RUNDIR/log_CaMa.txt" "$RUNDIR/log_CaMa_${YEAR}.txt"

for var in outflw rivdph sfcelv fldfrc; do
    [ -s "$RUNDIR/o_${var}${YEAR}.nc" ] || { echo "[ERROR] Missing model output: $RUNDIR/o_${var}${YEAR}.nc" >&2; exit 1; }
done

echo
echo "[SUCCESS] $PROJ completed in ${ELAPSED} s; outputs are in $RUNDIR"
