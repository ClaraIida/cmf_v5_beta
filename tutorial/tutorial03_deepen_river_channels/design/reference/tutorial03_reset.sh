#!/bin/sh
# Return tutorial03_deepen_river_channels to the learner starting state.
# Removes only files the learner or the scripts create; shared data is never touched.
set -eu
# CDPATH= keeps cd quiet; $(...) stores the folder two levels up (the tutorial folder).
TUTORIAL_DIR=$(CDPATH= cd "$(dirname "$0")/../.." && pwd -P)
cd "$TUTORIAL_DIR"

printf '\n[STEP 1/3] Restore the provided s01_prepare_map.py (increment 0.0)\n'
git checkout -- s01_prepare_map.py

printf '\n[STEP 2/3] Remove learner-created files\n'
rm -f s03_run_deep_channel.sh input/map/rivhgt_deep.nc

printf '\n[STEP 3/3] Remove everything the scripts wrote under out/, keeping out/README.md\n'
find out -mindepth 1 -maxdepth 1 ! -name README.md -exec rm -rf {} +

printf '\n[SUCCESS] Learner starting state restored in %s\n' "$TUTORIAL_DIR"
