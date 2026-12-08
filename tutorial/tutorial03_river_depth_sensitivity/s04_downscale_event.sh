#!/bin/sh
# Redraw each experiment's flood depth on the flood day at 1-minute resolution
# (downscaling), over the lower Mekong map area, with the maintained downscaler
# etc/downscale_flddph/src/downscale_flddph_trib.F90.
set -eu

# Folder of this script, and the repository root two folders above it.
SCRIPT_DIR=$(CDPATH= cd "$(dirname "$0")" && pwd -P)
CMF_BASE=$(CDPATH= cd "$SCRIPT_DIR/../.." && pwd -P)

# ==================================================
# User settings
# ==================================================

# The lower Mekong map area [degrees]. The downscaler also reads five model
# cells around it.
WEST=102
EAST=108
SOUTH=9
NORTH=15
RES=1min   # resolution of the redrawn map

# ==================================================
# User settings end here
# ==================================================

PYTHON="$CMF_BASE/.venv/bin/python"
MAPDIR="$CMF_BASE/map/mekong_15min"
SOURCE="$CMF_BASE/etc/downscale_flddph/src/downscale_flddph_trib.F90"
BIN_DIR="$SCRIPT_DIR/out/bin"
EXE="$BIN_DIR/downscale_flddph_trib"

# --force replaces earlier downscaled maps.
FORCE=0
if [ "$#" -gt 0 ]; then
    [ "$#" -eq 1 ] && [ "$1" = "--force" ] || { echo "Usage: $0 [--force]" >&2; exit 2; }
    FORCE=1
fi

[ -x "$PYTHON" ] || { echo "[ERROR] Python environment missing: $PYTHON" >&2; exit 1; }
[ -f "$SCRIPT_DIR/out/analysis/flood_day_differences.nc" ] || {
    echo "[ERROR] Run a01_analyze_outputs.py first to pick the flood day." >&2; exit 1;
}
for layer in catmxy flddif rivwth downxy; do
    [ -s "$MAPDIR/1min/1min.$layer.bin" ] || { echo "[ERROR] Missing 1-minute layer: $MAPDIR/1min/1min.$layer.bin" >&2; exit 1; }
done
[ -s "$MAPDIR/nextxy.bin" ] && [ -s "$MAPDIR/uparea.bin" ] || {
    echo "[ERROR] Missing network maps the downscaler needs (nextxy.bin, uparea.bin)." >&2; exit 1;
}

# Compile the maintained downscaler once, into out/bin/.
if [ ! -x "$EXE" ]; then
    mkdir -p "$BIN_DIR"
    FC=${FC:-gfortran}   # Fortran compiler; set FC to use another one
    echo
    echo "[STEP] Compiling the downscaler with $FC"
    "$FC" -O3 -Wall -cpp -ffree-line-length-none -fimplicit-none -ftree-vectorize "$SOURCE" -o "$EXE"
fi

STEP=0
for CASE in control deep_channel; do
    STEP=$((STEP + 1))
    WORKDIR="$SCRIPT_DIR/out/downscaling/$CASE/work"
    INPUT="$SCRIPT_DIR/out/downscaling/$CASE/input/flddph_flood_day.bin"
    OUTPUT="$SCRIPT_DIR/out/downscaling/$CASE/flddph_1min.bin"
    mkdir -p "$WORKDIR"

    # The downscaler reads ./map/ from its work folder: link it to the shared map (read-only).
    if [ -L "$WORKDIR/map" ]; then
        [ "$(readlink "$WORKDIR/map")" = "$MAPDIR" ] || { echo "[ERROR] Unexpected map link in $WORKDIR" >&2; exit 1; }
    elif [ -e "$WORKDIR/map" ]; then
        echo "[ERROR] Refusing to replace existing non-link path: $WORKDIR/map" >&2; exit 1
    else
        ln -s "$MAPDIR" "$WORKDIR/map"
    fi

    if [ -e "$OUTPUT" ] && [ "$FORCE" -eq 0 ]; then
        echo "[ERROR] Output exists (use --force to replace): $OUTPUT" >&2; exit 1
    fi
    [ "$FORCE" -eq 0 ] || rm -f "$OUTPUT"

    echo
    echo "[STEP $STEP/2] Downscaling $CASE over ${WEST}-${EAST}°E, ${SOUTH}-${NORTH}°N"
    "$PYTHON" "$SCRIPT_DIR/a02_prepare_downscale_input.py" --case "$CASE" --output "$INPUT"
    (cd "$WORKDIR" && "$EXE" "$WEST" "$EAST" "$SOUTH" "$NORTH" "$RES" "$INPUT" "$OUTPUT" 1)
    [ -s "$OUTPUT" ] || { echo "[ERROR] The downscaler did not write $OUTPUT" >&2; exit 1; }

    # Check the 1-minute map: size, assigned pixels, and no negative depth.
    "$PYTHON" - "$OUTPUT" <<'PY'
import sys
from pathlib import Path
import numpy as np
p = Path(sys.argv[1])
a = np.fromfile(p, dtype='<f4')
expected = 360 * 360
if a.size != expected:
    raise SystemExit(f"[ERROR] Expected {expected} Float32 pixels, got {a.size}")
valid = np.isfinite(a) & (a != -9999.0) & (a != 1.0e20)
if not valid.any():
    raise SystemExit('[ERROR] No assigned pixels in the downscaled map')
if np.any(a[valid] < 0):
    raise SystemExit('[ERROR] Negative flood depth found')
print(f"[CHECK] {a.size} pixels; {valid.sum()} assigned; flood depth {a[valid].min():.2f} m to {a[valid].max():.2f} m")
PY
    echo "[SUCCESS] $CASE: $OUTPUT"
done
