#!/usr/bin/env python3
"""Draw the six Tutorial03 figures into out/figures/.

Reads the two river-depth maps, the model output in out/control/ and
out/deep_channel/, the saved analysis in out/analysis/, and the downscaled
maps in out/downscaling/. Figures are numbered in the order the manual uses them.
"""

from __future__ import annotations

import os
from pathlib import Path
import tempfile

os.environ.setdefault("MPLCONFIGDIR", str(Path(tempfile.gettempdir()) / "cmf-matplotlib-cache"))

import matplotlib
matplotlib.use("Agg")
import matplotlib.dates as mdates
import matplotlib.pyplot as plt
from matplotlib.colors import TwoSlopeNorm
from matplotlib.patches import Rectangle
import numpy as np
import xarray as xr

ROOT = Path(__file__).resolve().parent
REPO = ROOT.parents[1]
OUT = ROOT / "out"
ANALYSIS = OUT / "analysis"
FIGURES = OUT / "figures"

SHARED_MAP = REPO / "map/mekong_15min/netcdf/rivhgt.nc"
DEEP_MAP = ROOT / "input/map/rivhgt_deep.nc"
CTMARE = REPO / "map/mekong_15min/netcdf/ctmare.nc"

# The delta study area (a01_analyze_outputs.py) and the lower Mekong map area
# (s04_downscale_event.sh), in degrees.
DELTA_STUDY_AREA = (104.0, 108.0, 8.0, 13.0)
LOWER_MEKONG_MAP_AREA = (102.0, 108.0, 9.0, 15.0)
FINE_SHAPE = (360, 360)   # 1-minute pixels in the lower Mekong map area

try:
    from cmf_colormap import get_cmap
    FIELD_CMAP = get_cmap("shade_rainbow")
except ImportError:
    FIELD_CMAP = "viridis"
    print("[WARNING] cmf_colormap is not installed in this Python environment; "
          "figures use the viridis colour map instead of shade_rainbow.")
DIFF_CMAP = "coolwarm"
EXPERIMENT_COLORS = {"Control": "#2457A6", "Deep Channel": "#E87500"}
EXPERIMENT_LABELS = {"control": "Control", "deep_channel": "Deep Channel"}


def data_values(da: xr.DataArray) -> np.ndarray:
    """Return the values as float64 with every fill or missing value set to NaN."""
    values = np.asarray(da.values, dtype=np.float64)
    fill = da.attrs.get("_FillValue", da.encoding.get("_FillValue"))
    missing = da.attrs.get("missing_value", da.encoding.get("missing_value"))
    valid = np.isfinite(values)
    for sentinel in (fill, missing):
        if sentinel is not None:
            valid &= values != float(sentinel)
    return np.where(valid, values, np.nan)


def open_var(case: str, name: str) -> xr.DataArray:
    with xr.open_dataset(OUT / case / f"o_{name}2000.nc", decode_times=True, mask_and_scale=True) as ds:
        return ds[name].load()


def label_map_axes(ax: plt.Axes) -> None:
    ax.set_xlabel("Longitude (°E)")
    ax.set_ylabel("Latitude (°N)")


def finish(fig: plt.Figure, name: str) -> None:
    FIGURES.mkdir(parents=True, exist_ok=True)
    fig.savefig(FIGURES / name, dpi=180, bbox_inches="tight")
    plt.close(fig)
    print(f"[SUCCESS] Wrote {FIGURES / name}")


def fig01_channel_depth() -> None:
    base = xr.open_dataset(SHARED_MAP, mask_and_scale=True)["rivhgt"].load()
    deep = xr.open_dataset(DEEP_MAP, mask_and_scale=True)["rivhgt"].load()
    base_v, deep_v = data_values(base), data_values(deep)
    vmin, vmax = float(np.nanpercentile(base_v, 1)), float(np.nanpercentile(base_v, 99))
    fig, axes = plt.subplots(1, 3, figsize=(14, 4.6), constrained_layout=True)
    for ax, data, title in zip(axes[:2], (base_v, deep_v),
                               ("Control: shared river-depth map", "Deep Channel: +3 m")):
        m = ax.pcolormesh(base.lon, base.lat, data, shading="auto", cmap=FIELD_CMAP, vmin=vmin, vmax=vmax)
        ax.set_title(title); label_map_axes(ax)
        fig.colorbar(m, ax=ax, label="Channel depth (m)")
    m = axes[2].pcolormesh(base.lon, base.lat, deep_v - base_v, shading="auto", cmap=DIFF_CMAP, vmin=-3, vmax=3)
    axes[2].set_title("Deep Channel − Control"); label_map_axes(axes[2])
    fig.colorbar(m, ax=axes[2], label="Change in channel depth (m)")
    fig.suptitle("Channel depth of every river cell")
    finish(fig, "tutorial03_fig01_channel_depth.png")


def fig02_water_at_three_points() -> None:
    ds = xr.open_dataset(ANALYSIS / "three_points.nc").load()
    columns = [("outflw", "Discharge, daily mean (m³/s)"),
               ("rivdph", "Water depth, end of day (m)"),
               ("sfcelv", "Water surface elevation, end of day (m)")]
    points = list(ds.point.values)
    fig, axes = plt.subplots(len(points), len(columns), figsize=(14, 10), sharex=True, constrained_layout=True)
    for r, point in enumerate(points):
        for c, (variable, label) in enumerate(columns):
            ax = axes[r, c]
            for experiment in ds.experiment.values:
                name = EXPERIMENT_LABELS[str(experiment)]
                values = ds[variable].sel(experiment=experiment, point=point).values
                ax.plot(ds.day.values, values, color=EXPERIMENT_COLORS[name],
                        lw=1.6 if name == "Control" else 1.2, label=name)
            if r == 0:
                ax.set_title(label)
            if c == 0:
                lon = float(ds.cell_lon.sel(point=point)); lat = float(ds.cell_lat.sel(point=point))
                ax.set_ylabel(f"{point}\n({lon:.3f}°E, {lat:.3f}°N)")
            ax.grid(alpha=0.25)
            if r == 0 and c == 0:
                ax.legend(frameon=False)
    for ax in axes[-1, :]:
        ax.set_xlabel("Month in 2000")
        ax.xaxis.set_major_locator(mdates.MonthLocator(interval=2))
        ax.xaxis.set_major_formatter(mdates.DateFormatter("%b"))
    fig.suptitle("Discharge, water depth, and water surface elevation at three river points, 2000")
    finish(fig, "tutorial03_fig02_water_at_three_points.png")


def flood_day_index(da: xr.DataArray, model_time: str) -> int:
    return int(np.flatnonzero(da.time.values == np.datetime64(model_time))[0])


def fig03_control_flood_day(flood_day: str, model_time: str) -> None:
    panels = [("outflw", "Discharge, daily mean", "m³/s"),
              ("rivdph", "Water depth, end of day", "m"),
              ("sfcelv", "Water surface elevation, end of day", "m"),
              ("fldfrc", "Flooded fraction, end of day", "fraction of the cell")]
    fig, axes = plt.subplots(2, 2, figsize=(12, 9), constrained_layout=True)
    for ax, (name, title, unit) in zip(axes.flat, panels):
        da = open_var("control", name)
        values = data_values(da.isel(time=flood_day_index(da, model_time)))
        if name == "fldfrc":
            vmin, vmax = 0.0, 1.0
        else:
            vmin, vmax = float(np.nanpercentile(values, 1)), float(np.nanpercentile(values, 99))
        m = ax.pcolormesh(da.lon, da.lat, values, shading="auto", cmap=FIELD_CMAP, vmin=vmin, vmax=vmax)
        ax.set_title(title); label_map_axes(ax)
        fig.colorbar(m, ax=ax, label=unit)
    fig.suptitle(f"Control on the flood day, {flood_day}")
    finish(fig, "tutorial03_fig03_control_flood_day.png")


def fig04_flood_day_differences(flood_day: str) -> None:
    panels = [("outflw", "Discharge, daily mean", "m³/s"),
              ("rivdph", "Water depth, end of day", "m"),
              ("sfcelv", "Water surface elevation, end of day", "m"),
              ("fldfrc", "Flooded fraction, end of day", "fraction of the cell")]
    with xr.open_dataset(ANALYSIS / "flood_day_differences.nc") as ds:
        fig, axes = plt.subplots(2, 2, figsize=(12, 9), constrained_layout=True)
        for ax, (name, title, unit) in zip(axes.flat, panels):
            data = np.asarray(ds[f"delta_{name}"].values, dtype=np.float64)
            vmax = float(np.nanpercentile(np.abs(data), 98))
            if not np.isfinite(vmax) or vmax == 0:
                vmax = 1.0
            m = ax.pcolormesh(ds.lon, ds.lat, data, shading="auto", cmap=DIFF_CMAP,
                              norm=TwoSlopeNorm(vmin=-vmax, vcenter=0.0, vmax=vmax))
            ax.set_title(f"{title}: Deep Channel − Control"); label_map_axes(ax)
            fig.colorbar(m, ax=ax, label=f"{unit} (scale capped at ±{vmax:.3g})")
        fig.suptitle(f"Deep Channel minus Control on the flood day, {flood_day}")
        finish(fig, "tutorial03_fig04_flood_day_differences.png")


def fig05_flooded_area(flood_day: str, model_time: str) -> None:
    west, east, south, north = DELTA_STUDY_AREA
    ctmare = data_values(xr.open_dataset(CTMARE, mask_and_scale=True)["ctmare"].load())
    fractions, areas = {}, {}
    for case in ("control", "deep_channel"):
        da = open_var(case, "fldfrc")
        frac = data_values(da.isel(time=flood_day_index(da, model_time)))
        fractions[case] = frac
        areas[case] = frac * ctmare / 1.0e6
        lon, lat = da.lon, da.lat
    # One colour scale for both flooded-area maps, so they can be compared.
    area_vmax = max(float(np.nanpercentile(np.concatenate([a[np.isfinite(a)] for a in areas.values()]), 99)), 1e-5)

    fig = plt.figure(figsize=(12, 11), constrained_layout=True)
    grid = fig.add_gridspec(3, 2, height_ratios=(1, 1, 0.8))
    for col, case in enumerate(("control", "deep_channel")):
        for row, (data, label, vmax) in enumerate(((fractions[case], "Flooded fraction", 1.0),
                                                   (areas[case], "Flooded area of each cell (km²)", area_vmax))):
            ax = fig.add_subplot(grid[row, col])
            m = ax.pcolormesh(lon, lat, data, shading="auto", cmap=FIELD_CMAP, vmin=0, vmax=vmax)
            ax.add_patch(Rectangle((west, south), east - west, north - south,
                                   fill=False, ec="black", lw=1.2, ls="--"))
            ax.set_title(f"{EXPERIMENT_LABELS[case]}: {label.lower()}, {flood_day}")
            label_map_axes(ax)
            fig.colorbar(m, ax=ax, label=label)
    ds = xr.open_dataset(ANALYSIS / "flooded_area.nc").load()
    ax = fig.add_subplot(grid[2, :])
    for experiment in ds.experiment.values:
        name = EXPERIMENT_LABELS[str(experiment)]
        ax.plot(ds.day.values, ds.flooded_area.sel(experiment=experiment).values,
                color=EXPERIMENT_COLORS[name], lw=1.5, label=name)
    ax.set_ylabel("Flooded area (km²)")
    ax.set_xlabel("Month in 2000")
    ax.xaxis.set_major_locator(mdates.MonthLocator(interval=2))
    ax.xaxis.set_major_formatter(mdates.DateFormatter("%b"))
    ax.set_title(f"Flooded area of the delta study area ({west:.0f}–{east:.0f}°E, {south:.0f}–{north:.0f}°N; dashed box)")
    ax.grid(alpha=0.25); ax.legend(frameon=False)
    finish(fig, "tutorial03_fig05_flooded_area.png")


def fig06_flood_depth_fine(flood_day: str) -> None:
    arrays = []
    for case in ("control", "deep_channel"):
        path = OUT / "downscaling" / case / "flddph_1min.bin"
        if not path.is_file():
            raise FileNotFoundError(f"Run s04_downscale_event.sh first: {path}")
        raw = np.fromfile(path, dtype="<f4")
        if raw.size != FINE_SHAPE[0] * FINE_SHAPE[1]:
            raise ValueError(f"{path} has {raw.size} pixels; expected {FINE_SHAPE}")
        arrays.append(raw.reshape(FINE_SHAPE))
    valid_vals = np.concatenate([x[np.isfinite(x) & (x != -9999.0)] for x in arrays])
    vmax = float(np.nanpercentile(valid_vals, 98))
    cmap = plt.get_cmap(FIELD_CMAP).copy()
    cmap.set_bad("#f4f4f4")
    west, east, south, north = LOWER_MEKONG_MAP_AREA
    fig, axes = plt.subplots(1, 2, figsize=(11, 5), constrained_layout=True)
    for ax, values, name in zip(axes, arrays, ("Control", "Deep Channel")):
        masked = np.ma.masked_where(~np.isfinite(values) | (values == -9999.0), values)
        m = ax.imshow(masked, extent=(west, east, south, north), origin="upper", cmap=cmap,
                      vmin=0, vmax=vmax, interpolation="nearest", aspect="auto")
        ax.set_title(name); label_map_axes(ax)
        fig.colorbar(m, ax=ax, label="Flood depth (m)")
    fig.suptitle(f"Flood depth at 1-minute resolution in the lower Mekong map area, {flood_day}")
    finish(fig, "tutorial03_fig06_flood_depth_fine.png")


def main() -> None:
    for required in (ANALYSIS / "three_points.nc", ANALYSIS / "flooded_area.nc",
                     ANALYSIS / "flood_day_differences.nc"):
        if not required.is_file():
            raise FileNotFoundError(f"Run a01_analyze_outputs.py first: {required}")
    with xr.open_dataset(ANALYSIS / "flood_day_differences.nc") as ds:
        flood_day = str(ds.attrs["flood_day"])
        model_time = str(ds.attrs["flood_day_model_time"])
    fig01_channel_depth()
    fig02_water_at_three_points()
    fig03_control_flood_day(flood_day, model_time)
    fig04_flood_day_differences(flood_day)
    fig05_flooded_area(flood_day, model_time)
    fig06_flood_depth_fine(flood_day)


if __name__ == "__main__":
    main()
