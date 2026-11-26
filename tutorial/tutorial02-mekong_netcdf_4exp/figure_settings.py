#!/usr/bin/env python3
"""Shared output settings for the Tutorial 02 figure scripts.

v00-visualize_all.sh sets FIG_WIDTH, FIG_HEIGHT, and DPI and passes them as
environment variables, so each setting is maintained in one place. The rules
follow visualization/figure_making_guideline.md: complete-figure dimensions in
inches with 0 meaning automatic, the full canvas saved without automatic
trimming, colorbars as long as their map, and one longitude/latitude tick
interval per map.
"""
import os

import matplotlib
from matplotlib.ticker import MultipleLocator


def _setting(name, default):
    """Read a numeric setting from the environment; empty or unset uses the default."""
    value = os.environ.get(name, "").strip()
    return float(value) if value else default


FIG_WIDTH = _setting("FIG_WIDTH", 0.0)    # Complete figure width [inches]; 0 = automatic.
FIG_HEIGHT = _setting("FIG_HEIGHT", 0.0)  # Complete figure height [inches]; 0 = automatic.
DPI = _setting("DPI", 200.0)              # PNG resolution [dots per inch].
BASE_FONT_SIZE = 12.0                     # Default text size [pt]; Matplotlib's default is 10.

# Titles, axis labels, and tick labels scale from this size in every figure script.
matplotlib.rcParams["font.size"] = BASE_FONT_SIZE


def figure_size(default_width, default_height):
    """Return the complete figure size in inches.

    Both settings 0: the script's designed size. One setting fixed: keep the
    designed width-to-height ratio. Both fixed: use them as given; map axes
    keep their geographic aspect inside that box.
    """
    if FIG_WIDTH > 0 and FIG_HEIGHT > 0:
        return FIG_WIDTH, FIG_HEIGHT
    if FIG_HEIGHT > 0:
        return FIG_HEIGHT * default_width / default_height, FIG_HEIGHT
    if FIG_WIDTH > 0:
        return FIG_WIDTH, FIG_WIDTH * default_height / default_width
    return default_width, default_height


def geographic_tick_step(xmin, xmax, ymin, ymax):
    """Choose one intuitive degree interval for both axes from the shorter map side."""
    span = min(xmax - xmin, ymax - ymin)
    for shortest_side, step in ((15.0, 5.0), (6.0, 2.0), (3.0, 1.0)):
        if span >= shortest_side:
            return step
    return 0.5


def set_geographic_ticks(ax, extent):
    """Use the same longitude and latitude major-tick interval on a map."""
    step = geographic_tick_step(*extent)
    ax.xaxis.set_major_locator(MultipleLocator(step))
    ax.yaxis.set_major_locator(MultipleLocator(step))


def add_aligned_colorbar(fig, ax, mappable, label, pad=0.015, width=0.022, **kwargs):
    """Add a vertical colorbar whose top and bottom match the map area.

    The figure is drawn first so the map's geographic aspect ratio is applied
    before its plotting area is measured.
    """
    fig.canvas.draw()
    box = ax.get_position()
    color_ax = fig.add_axes([box.x1 + pad, box.y0, width, box.height])
    return fig.colorbar(mappable, cax=color_ax, label=label, **kwargs)


def save_full_canvas(fig, path):
    """Save the complete canvas at the selected DPI, without automatic trimming."""
    fig.savefig(path, dpi=DPI)
