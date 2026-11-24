#!/bin/sh
# Generate Tutorial 02 map figures and comparisons from map data and completed runs.
set -eu
SCRIPT_DIR=$(CDPATH= cd "$(dirname "$0")" && pwd -P)  # Folder that contains this script.
PYTHON=${PYTHON:-python3}  # ${VAR:-default}: use $PYTHON if set, otherwise python3.

# User settings: size and resolution of every saved figure.
FIG_WIDTH=0    # Complete figure width [inches]; 0 = automatic.
FIG_HEIGHT=0   # Complete figure height [inches]; 0 = automatic (both 0 keep each figure's designed size).
DPI=200        # PNG resolution [dots per inch].

# ----------------------------------------------------------------------
# User settings end here. The figure scripts read the settings below.
# ----------------------------------------------------------------------

export FIG_WIDTH FIG_HEIGHT DPI

printf '\n[STEP 1/4] Draw the river-network maps (Figures 1a-1d).\n'
"$PYTHON" "$SCRIPT_DIR/v01-network_maps.py"

printf '\n[STEP 2/4] Draw the spin-up comparison (Figure 2).\n'
"$PYTHON" "$SCRIPT_DIR/v02-spinup_comparison.py"

printf '\n[STEP 3/4] Draw the six-site discharge comparison (Figure 3).\n'
"$PYTHON" "$SCRIPT_DIR/v03-discharge_comparison.py"

printf '\n[STEP 4/4] Draw the annual maximum discharge maps (Figure 4).\n'
"$PYTHON" "$SCRIPT_DIR/v04-annual_max_discharge.py"

printf '\n[SUCCESS] Figures written to %s/figure\n' "$SCRIPT_DIR"
