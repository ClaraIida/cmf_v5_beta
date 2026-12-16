#!/bin/sh
# Return tutorial03_river_depth_sensitivity/ to the learner starting state.
# Deletes only the generated paths named below; keeps every other file.
set -eu

# The tutorial folder, two folders above this script.
TUTORIAL_DIR=$(CDPATH= cd "$(dirname "$0")/../.." && pwd -P)
cd "$TUTORIAL_DIR"

echo "[STEP 1/4] Removing everything in out/ except out/README.md"
find out -mindepth 1 -maxdepth 1 ! -name README.md -exec rm -rf {} +

echo "[STEP 2/4] Removing the learner's map: input/map/rivhgt_deep.nc"
rm -f input/map/rivhgt_deep.nc

echo "[STEP 3/4] Removing the learner's run script: s03_run_deep_channel.sh"
rm -f s03_run_deep_channel.sh

echo "[STEP 4/4] Setting RIVHGT_INCREMENT_M back to 0.0 in s01_prepare_map.py"
sed -i 's/^RIVHGT_INCREMENT_M = .*/RIVHGT_INCREMENT_M = 0.0/' s01_prepare_map.py
grep -q '^RIVHGT_INCREMENT_M = 0.0$' s01_prepare_map.py || { echo "[ERROR] s01_prepare_map.py was not reset" >&2; exit 1; }

echo
echo "[SUCCESS] Learner starting state restored in $TUTORIAL_DIR"
