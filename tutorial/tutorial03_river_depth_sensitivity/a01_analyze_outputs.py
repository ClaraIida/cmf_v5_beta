#!/usr/bin/env python3
"""Compare the Original Channel and Deep Channel runs and save what the figures plot.

Writes three NetCDF files to out/analysis/:
- three_points.nc: daily discharge, water depth, and water surface elevation at
  three river points, in both experiments;
- flooded_area.nc: the daily flooded area of the delta study area, in both
  experiments;
- flood_day_differences.nc: Deep Channel minus Original Channel on the flood day, the
  day the Original Channel water surface elevation is highest at Phnom Penh.
"""

from __future__ import annotations

from pathlib import Path

import numpy as np
import pandas as pd
import xarray as xr

ROOT = Path(__file__).resolve().parent
REPO = ROOT.parents[1]
MAP_DIR = REPO / "map/mekong_15min"
OUT = ROOT / "out"
ANALYSIS = OUT / "analysis"
EXPERIMENTS = ("control", "deep_channel")
VARIABLES = ("outflw", "rivdph", "sfcelv", "fldfrc")

# Three river points on the main Mekong, upstream to near the mouth (record 08).
# Each is read from the nearest routed model cell.
POINTS = (
    ("Vientiane", 102.613, 17.929),
    ("Phnom Penh", 104.932, 11.562),
    ("Can Tho", 105.79775, 10.058),
)
FLOOD_DAY_POINT = "Phnom Penh"

# The delta study area: cells whose centre lies inside (east and north edges excluded).
DELTA_STUDY_AREA = {"west": 104.0, "east": 108.0, "south": 8.0, "north": 13.0}


def valid_values(array: xr.DataArray) -> np.ndarray:
    """Return the values as float64 with every fill or missing value set to NaN."""
    values = np.asarray(array.values, dtype=np.float64)
    fill = array.attrs.get("_FillValue", array.encoding.get("_FillValue"))
    missing = array.attrs.get("missing_value", array.encoding.get("missing_value"))
    valid = np.isfinite(values)
    for sentinel in (fill, missing):
        if sentinel is not None:
            valid &= values != float(sentinel)
    return np.where(valid, values, np.nan)


def open_outputs(case: str) -> tuple[xr.Dataset, dict[str, xr.DataArray]]:
    folder = OUT / case
    datasets: dict[str, xr.Dataset] = {}
    arrays: dict[str, xr.DataArray] = {}
    for variable in VARIABLES:
        path = folder / f"o_{variable}2000.nc"
        if not path.is_file():
            raise FileNotFoundError(f"Missing {case} output: {path} (run the experiment first)")
        ds = xr.open_dataset(path, decode_times=True, mask_and_scale=True)
        if variable not in ds:
            raise ValueError(f"{path} has no variable named {variable}")
        datasets[variable] = ds
        arrays[variable] = ds[variable].load()
    reference = datasets[VARIABLES[0]]
    for variable in VARIABLES[1:]:
        for coordinate in ("time", "lat", "lon"):
            if not np.array_equal(reference[coordinate].values, datasets[variable][coordinate].values):
                raise ValueError(f"{case}: {variable} coordinate {coordinate} differs across output files")
    return reference, arrays


def nearest_cell(lon2d: np.ndarray, lat2d: np.ndarray, valid: np.ndarray,
                 target_lon: float, target_lat: float) -> tuple[int, int, float]:
    dy = lat2d - target_lat
    dx = (lon2d - target_lon) * np.cos(np.deg2rad(target_lat))
    distance2 = dx * dx + dy * dy
    distance2[~valid] = np.inf
    row, col = np.unravel_index(np.argmin(distance2), distance2.shape)
    return int(row), int(col), float(np.sqrt(distance2[row, col]) * 111.195)


def main() -> None:
    control_ds, control = open_outputs("control")
    deep_ds, deep = open_outputs("deep_channel")
    for coordinate in ("time", "lat", "lon"):
        if not np.array_equal(control_ds[coordinate].values, deep_ds[coordinate].values):
            raise ValueError(f"Original Channel and Deep Channel {coordinate} coordinates differ")
    if control_ds.sizes.get("time") != 366:
        raise ValueError(f"Expected 366 daily records for 2000; got {control_ds.sizes.get('time')}")

    # Each model time marks the end of the day it represents.
    times = pd.to_datetime(control_ds.time.values)
    days = times - pd.Timedelta(days=1)
    lon, lat = control_ds.lon.values, control_ds.lat.values
    lon2d, lat2d = np.meshgrid(lon, lat)

    ctmare = xr.open_dataset(MAP_DIR / "netcdf/ctmare.nc", decode_times=False, mask_and_scale=True)["ctmare"].load()
    if not (np.array_equal(ctmare.lon.values, lon) and np.array_equal(ctmare.lat.values, lat)):
        raise ValueError("Catchment-area map grid does not match the model output grid")
    area = valid_values(ctmare)

    # Routed cells: cells with model output in both experiments.
    routed = np.isfinite(valid_values(control["sfcelv"].isel(time=0)))
    for variable in VARIABLES:
        if not np.array_equal(np.isfinite(valid_values(control[variable].isel(time=0))),
                              np.isfinite(valid_values(deep[variable].isel(time=0)))):
            raise ValueError(f"Original Channel and Deep Channel have different routed cells for {variable}")

    # ---- Three river points ----
    names, rows, cols, cell_lon, cell_lat, dist = [], [], [], [], [], []
    for name, target_lon, target_lat in POINTS:
        r, c, d = nearest_cell(lon2d, lat2d, routed, target_lon, target_lat)
        names.append(name); rows.append(r); cols.append(c)
        cell_lon.append(float(lon[c])); cell_lat.append(float(lat[r])); dist.append(d)

    point_vars = {}
    for variable in ("outflw", "rivdph", "sfcelv"):
        data = np.empty((len(EXPERIMENTS), len(POINTS), len(times)), dtype=np.float32)
        for e, arrays in enumerate((control, deep)):
            values = valid_values(arrays[variable])
            for p, (r, c) in enumerate(zip(rows, cols)):
                data[e, p, :] = values[:, r, c]
        point_vars[variable] = (("experiment", "point", "day"), data, {
            "long_name": control[variable].attrs.get("long_name", variable),
            "units": control[variable].attrs.get("units", ""),
        })
    points_ds = xr.Dataset(point_vars, coords={
        "experiment": ("experiment", list(EXPERIMENTS)),
        "point": ("point", names),
        "day": ("day", days.values, {"long_name": "calendar day each value represents"}),
        "cell_lon": ("point", cell_lon, {"units": "degrees_east", "long_name": "centre of the model cell used"}),
        "cell_lat": ("point", cell_lat, {"units": "degrees_north", "long_name": "centre of the model cell used"}),
        "distance_km": ("point", dist, {"units": "km", "long_name": "distance from the named place to the cell centre"}),
    }, attrs={
        "title": "Daily discharge, water depth, and water surface elevation at three river points",
        "source": "out/control/o_<var>2000.nc and out/deep_channel/o_<var>2000.nc",
        "processing": "nearest routed model cell to each named place; outflw is a daily mean, "
                      "rivdph and sfcelv are end-of-day values; day = model time minus 1 day",
        "period": "2000-01-01 to 2000-12-31",
    })

    # ---- Flood day ----
    pp = names.index(FLOOD_DAY_POINT)
    pp_sfcelv = valid_values(control["sfcelv"])[:, rows[pp], cols[pp]]
    peak = float(np.nanmax(pp_sfcelv))
    flood_index = int(np.flatnonzero(pp_sfcelv == peak)[0])  # earliest day if tied
    flood_time = pd.Timestamp(times[flood_index])
    flood_day = pd.Timestamp(days[flood_index])

    # ---- Flooded area of the delta study area ----
    a = DELTA_STUDY_AREA
    inside = ((lon2d >= a["west"]) & (lon2d < a["east"]) & (lat2d >= a["south"]) & (lat2d < a["north"])
              & routed & np.isfinite(area))
    flooded = np.empty((len(EXPERIMENTS), len(times)), dtype=np.float64)
    for e, arrays in enumerate((control, deep)):
        frac = valid_values(arrays["fldfrc"])
        flooded[e, :] = np.nansum(frac[:, inside] * area[inside], axis=1) / 1.0e6
    area_ds = xr.Dataset({
        "flooded_area": (("experiment", "day"), flooded, {
            "long_name": "flooded area of the delta study area (flooded fraction x catchment area)",
            "units": "km2"}),
    }, coords={
        "experiment": ("experiment", list(EXPERIMENTS)),
        "day": ("day", days.values, {"long_name": "calendar day each value represents"}),
    }, attrs={
        "title": "Daily flooded area of the delta study area",
        "delta_study_area": f"{a['west']}-{a['east']} E, {a['south']}-{a['north']} N; cells by centre",
        "cells_included": int(inside.sum()),
        "source": "o_fldfrc2000.nc of both experiments; map/mekong_15min/netcdf/ctmare.nc",
        "period": "2000-01-01 to 2000-12-31",
    })

    # ---- Deep Channel minus Original Channel on the flood day ----
    diff_vars = {}
    for variable in VARIABLES:
        c = valid_values(control[variable].isel(time=flood_index))
        d = valid_values(deep[variable].isel(time=flood_index))
        diff_vars[f"delta_{variable}"] = (("lat", "lon"), (d - c).astype(np.float32), {
            "long_name": f"Deep Channel minus Original Channel {variable}",
            "units": control[variable].attrs.get("units", ""),
        })
    diff_ds = xr.Dataset(diff_vars, coords={"lat": control_ds.lat, "lon": control_ds.lon}, attrs={
        "title": "Deep Channel minus Original Channel on the flood day",
        "flood_day": flood_day.date().isoformat(),
        "flood_day_model_time": flood_time.isoformat(),
        "flood_day_rule": f"day of the highest Original Channel water surface elevation at {FLOOD_DAY_POINT}",
        "control_peak_water_surface_m": peak,
    })

    ANALYSIS.mkdir(parents=True, exist_ok=True)
    for ds, name in ((points_ds, "three_points.nc"), (area_ds, "flooded_area.nc"),
                     (diff_ds, "flood_day_differences.nc")):
        ds.attrs["flood_day"] = flood_day.date().isoformat()
        ds.attrs["flood_day_model_time"] = flood_time.isoformat()
        ds.to_netcdf(ANALYSIS / name, engine="netcdf4")

    print("[SUCCESS] Both experiments read: 366 daily records each for 2000.")
    for name, lo, la, d in zip(names, cell_lon, cell_lat, dist):
        print(f"[POINT] {name}: model cell {lo:.3f}°E, {la:.3f}°N ({d:.1f} km away)")
    print(f"[FLOOD DAY] {flood_day:%d %B %Y}: the Original Channel water surface elevation at {FLOOD_DAY_POINT} "
          f"is highest that day ({peak:.2f} m).")
    print(f"[AREA] Delta study area {a['west']:.0f}–{a['east']:.0f}°E, {a['south']:.0f}–{a['north']:.0f}°N: "
          f"{int(inside.sum())} cells")
    print(f"[SUCCESS] Wrote {ANALYSIS / 'three_points.nc'}, flooded_area.nc, and flood_day_differences.nc")


if __name__ == "__main__":
    main()
