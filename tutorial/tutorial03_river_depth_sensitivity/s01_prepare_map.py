#!/usr/bin/env python3
"""Make the Deep Channel river-depth map: the shared map with every channel deeper.

Reads the shared river-depth map (read-only) and writes a tutorial-owned copy to
input/map/rivhgt_deep.nc. Before it writes anything, it prints a few values of
the shared map. It stops until RIVHGT_INCREMENT_M is set to 3.0.
"""

from __future__ import annotations

import argparse
import hashlib
import os
from pathlib import Path
import sys
import tempfile

import netCDF4
import numpy as np

SCRIPT_DIR = Path(__file__).resolve().parent
SOURCE = SCRIPT_DIR.parents[1] / "map/mekong_15min/netcdf/rivhgt.nc"
OUTPUT = SCRIPT_DIR / "input/map/rivhgt_deep.nc"

# Learner activity: change this to 3.0 before making the Deep Channel map.
RIVHGT_INCREMENT_M = 0.0


def sha256(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as stream:
        for block in iter(lambda: stream.read(1024 * 1024), b""):
            digest.update(block)
    return digest.hexdigest()


def read_source(source_path: Path) -> tuple[np.ndarray, np.ndarray, np.ndarray, np.ndarray, object]:
    """Return rivhgt values, the valid-cell mask, lon, lat, and the fill value."""
    if not source_path.is_file():
        raise FileNotFoundError(f"Shared river-depth map not found: {source_path}")
    with netCDF4.Dataset(source_path, "r") as src:
        if "rivhgt" not in src.variables:
            raise ValueError(f"Missing variable 'rivhgt' in {source_path}")
        var = src.variables["rivhgt"]
        var.set_auto_mask(False)
        values = np.asarray(var[:])
        fill = getattr(var, "_FillValue", getattr(var, "missing_value", None))
        if values.dtype != np.dtype("float32"):
            raise ValueError(f"Expected Float32 rivhgt; found {values.dtype}")
        if fill is None:
            raise ValueError("Shared rivhgt has no _FillValue or missing_value")
        valid = np.isfinite(values) & (values != np.float32(fill))
        missing_value = getattr(var, "missing_value", fill)
        valid &= values != np.float32(missing_value)
        if not valid.any():
            raise ValueError("Shared rivhgt contains no valid cells")
        lon = np.asarray(src.variables["lon"][:])
        lat = np.asarray(src.variables["lat"][:])
    return values, valid, lon, lat, fill


def print_source_summary(source_path: Path) -> None:
    """Print a few values of the shared river-depth map, each with its unit."""
    values, valid, lon, lat, _ = read_source(source_path)
    depths = values[valid]
    at_minimum = int(np.isclose(depths, 1.0).sum())
    print(f"[MAP] Shared river-depth map: {source_path}")
    print("[MAP] Variable: rivhgt (river-channel depth), units: m")
    print(f"[MAP] River cells: {depths.size} cells; at the 1.0 m minimum: {at_minimum} cells")
    print(f"[MAP] Median depth: {np.median(depths):.2f} m; largest depth: {depths.max():.2f} m")
    print("[MAP] The five deepest channels:")
    rows, cols = np.nonzero(valid)
    order = np.argsort(values[rows, cols])[::-1][:5]
    for k in order:
        r, c = rows[k], cols[k]
        print(f"[MAP]   {lon[c]:.3f}°E, {lat[r]:.3f}°N: {values[r, c]:.2f} m")


def build_map(source_path: Path, output_path: Path, force: bool = False) -> dict[str, object]:
    if output_path.exists() and not force:
        raise FileExistsError(f"Output already exists (use --force to replace): {output_path}")

    source_hash_before = sha256(source_path)
    values, valid, _, _, fill = read_source(source_path)
    output_path.parent.mkdir(parents=True, exist_ok=True)

    modified = values.copy()
    modified[valid] = (modified[valid] + np.float32(RIVHGT_INCREMENT_M)).astype(np.float32)

    with netCDF4.Dataset(source_path, "r") as src:
        fd, tmp_name = tempfile.mkstemp(prefix=".rivhgt_deep.", suffix=".nc", dir=output_path.parent)
        os.close(fd)
        tmp_path = Path(tmp_name)
        try:
            with netCDF4.Dataset(tmp_path, "w", format="NETCDF4") as dst:
                for name, dim in src.dimensions.items():
                    dst.createDimension(name, None if dim.isunlimited() else len(dim))
                for name in src.ncattrs():
                    dst.setncattr(name, src.getncattr(name))
                dst.setncattr("history_tutorial03",
                              f"rivhgt + {RIVHGT_INCREMENT_M:.1f} m in every river cell, "
                              f"made by s01_prepare_map.py from {source_path.name}")
                for name, var in src.variables.items():
                    var.set_auto_mask(False)
                    options = {}
                    if name == "rivhgt" and "_FillValue" in var.ncattrs():
                        options["fill_value"] = var.getncattr("_FillValue")
                    target = dst.createVariable(name, var.datatype, var.dimensions, **options)
                    for attr in var.ncattrs():
                        if attr != "_FillValue":
                            target.setncattr(attr, var.getncattr(attr))
                    target.set_auto_mask(False)
                    target[:] = modified if name == "rivhgt" else var[:]

            # Check the new file before it replaces anything.
            with netCDF4.Dataset(tmp_path, "r") as check:
                out_var = check.variables["rivhgt"]
                out_var.set_auto_mask(False)
                out = np.asarray(out_var[:])
                if out.shape != values.shape or out.dtype != values.dtype:
                    raise ValueError("Output rivhgt dimensions or dtype changed")
                out_valid = np.isfinite(out) & (out != np.float32(fill))
                if not np.array_equal(out_valid, valid):
                    raise ValueError("Output missing-value mask differs from the shared map")
                delta = out[valid] - values[valid]
                if not np.allclose(delta, np.float32(RIVHGT_INCREMENT_M), rtol=0.0, atol=1e-6):
                    raise ValueError("Output does not contain the configured change")
                for coord in ("lon", "lat"):
                    if not np.array_equal(check.variables[coord][:], src.variables[coord][:]):
                        raise ValueError(f"Coordinate {coord} changed")
            if sha256(source_path) != source_hash_before:
                raise RuntimeError("Shared map checksum changed while the map was made")
            os.replace(tmp_path, output_path)
        finally:
            if tmp_path.exists():
                tmp_path.unlink()

    return {
        "source_sha256": source_hash_before,
        "output_sha256": sha256(output_path),
        "valid_cells": int(valid.sum()),
        "missing_cells": int(valid.size - valid.sum()),
        "shape": tuple(int(n) for n in values.shape),
    }


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--force", action="store_true", help="Replace input/map/rivhgt_deep.nc if it exists")
    args = parser.parse_args()

    print_source_summary(SOURCE)

    if RIVHGT_INCREMENT_M != 3.0:
        print()
        print(f"[STOP] RIVHGT_INCREMENT_M is {RIVHGT_INCREMENT_M:.1f} m. "
              "Set it to 3.0 in s01_prepare_map.py, save the file, and run the script again.")
        sys.exit(1)

    result = build_map(SOURCE, OUTPUT, args.force)
    print()
    print(f"[SUCCESS] Wrote {OUTPUT}")
    print(f"[SUCCESS] Shape={result['shape']}; river cells={result['valid_cells']}; "
          f"missing={result['missing_cells']}")
    print(f"[CHECK] Shared map SHA-256 (unchanged): {result['source_sha256']}")
    print(f"[CHECK] New map SHA-256: {result['output_sha256']}")
    print(f"[CHECK] +{RIVHGT_INCREMENT_M:.1f} m in every river cell; "
          "missing cells, grid, and data type unchanged.")


if __name__ == "__main__":
    main()
