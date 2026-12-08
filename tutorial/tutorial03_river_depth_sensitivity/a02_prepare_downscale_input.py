#!/usr/bin/env python3
"""Prepare one experiment's flood depth on the flood day for the downscaler.

Flood depth above the bank = max(water depth - channel depth, 0), from the
experiment's o_rivdph2000.nc and its own river-depth map. Written as one
Float32 map record, the format the maintained downscaler reads.
Called by s04_downscale_event.sh; helper, not run directly.
"""

from __future__ import annotations

import argparse
import os
from pathlib import Path
import tempfile

import numpy as np
import pandas as pd
import xarray as xr

ROOT = Path(__file__).resolve().parent
REPO = ROOT.parents[1]
FLOOD_DAY_FILE = ROOT / "out/analysis/flood_day_differences.nc"
RIVER_DEPTH_MAP = {
    "control": REPO / "map/mekong_15min/netcdf/rivhgt.nc",
    "deep_channel": ROOT / "input/map/rivhgt_deep.nc",
}


def flood_day_model_time(path: Path) -> pd.Timestamp:
    if not path.is_file():
        raise FileNotFoundError(f"Run a01_analyze_outputs.py first: {path}")
    with xr.open_dataset(path) as ds:
        return pd.Timestamp(ds.attrs["flood_day_model_time"])


def prepare_input(rivdph_path: Path, rivhgt_path: Path, model_time: pd.Timestamp,
                  output_path: Path) -> dict[str, object]:
    target = model_time.to_datetime64()
    with xr.open_dataset(rivdph_path, decode_times=True, mask_and_scale=True) as output_ds, \
         xr.open_dataset(rivhgt_path, decode_times=False, mask_and_scale=True) as map_ds:
        water_depth = output_ds["rivdph"]
        channel_depth = map_ds["rivhgt"]
        if water_depth.attrs.get("units") != "m" or channel_depth.attrs.get("units") != "m":
            raise ValueError("rivdph and rivhgt must both be in m")
        if not (np.array_equal(water_depth.lat.values, channel_depth.lat.values)
                and np.array_equal(water_depth.lon.values, channel_depth.lon.values)):
            raise ValueError("rivdph output grid does not match the river-depth map")
        matches = np.flatnonzero(output_ds.time.values == target)
        if len(matches) != 1:
            raise ValueError(f"Flood day {model_time} matched {len(matches)} time records")
        index = int(matches[0])
        q = np.asarray(water_depth.isel(time=index).values, dtype=np.float64)
        h = np.asarray(channel_depth.values, dtype=np.float64)
        valid = np.isfinite(q) & np.isfinite(h)
        if not valid.any():
            raise ValueError("No cells have both a water depth and a channel depth")
        flddph = np.full(q.shape, np.float32(1.0e20), dtype=np.float32)
        flddph[valid] = np.maximum(q[valid] - h[valid], 0.0).astype(np.float32)

        output_path.parent.mkdir(parents=True, exist_ok=True)
        fd, temp_name = tempfile.mkstemp(prefix=f".{output_path.name}.", dir=output_path.parent)
        os.close(fd)
        temp_path = Path(temp_name)
        try:
            # (lat, lon) in C order puts longitude fastest, as the downscaler reads it.
            flddph.astype("<f4", copy=False).tofile(temp_path)
            if temp_path.stat().st_size != q.size * 4:
                raise ValueError("Written file size does not match one Float32 map record")
            os.replace(temp_path, output_path)
        finally:
            if temp_path.exists():
                temp_path.unlink()

    return {"valid_cells": int(valid.sum()), "minimum_m": float(flddph[valid].min()),
            "maximum_m": float(flddph[valid].max())}


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--case", choices=tuple(RIVER_DEPTH_MAP), required=True)
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    model_time = flood_day_model_time(FLOOD_DAY_FILE)
    flood_day = model_time - pd.Timedelta(days=1)
    result = prepare_input(ROOT / "out" / args.case / "o_rivdph2000.nc",
                           RIVER_DEPTH_MAP[args.case], model_time, args.output)
    print(f"[SUCCESS] {args.case}: flood depth above the bank on {flood_day:%d %B %Y}, "
          f"{result['valid_cells']} cells, {result['minimum_m']:.2f} m to {result['maximum_m']:.2f} m")


if __name__ == "__main__":
    main()
