"""Plain black line-art style for charts and drawings in official documents.

Usage:
    import sys; sys.path.insert(0, "<skill>/scripts")
    import plot_style; plot_style.apply()
    fig, ax = plot_style.figure(width_pt=440, aspect=0.5)
    ax.plot(x, y, label="Series A")                  # black, solid, hollow markers
    plot_style.hollow_bars(ax, labels, values)        # outline-only bars
    plot_style.save(fig, "figure1.png")               # 300 dpi PNG on white

Rules enforced: black only, no colour, no fills or shading, no gridlines or other
background lines, no chart borders on the top or right, no legend frame, serif text
matching the document. Series are told apart by line style and marker shape, never colour.
"""
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from cycler import cycler

LINESTYLES = ["-", "--", ":", "-."]
MARKERS = ["o", "s", "^", "D"]


def apply(font_size=10):
    plt.rcParams.update({
        "font.family": "serif",
        "font.serif": ["Times New Roman", "Liberation Serif", "DejaVu Serif"],
        "font.size": font_size,
        "text.color": "black",
        "axes.edgecolor": "black",
        "axes.labelcolor": "black",
        "axes.facecolor": "white",
        "axes.grid": False,                      # no gridlines (no horizontal or vertical background lines)
        "axes.spines.top": False,
        "axes.spines.right": False,
        "axes.linewidth": 0.8,
        "axes.prop_cycle": cycler(color=["black"] * 4) + cycler(linestyle=LINESTYLES) + cycler(marker=MARKERS),
        "lines.linewidth": 1.0,
        "lines.markersize": 4.5,
        "lines.markerfacecolor": "none",         # hollow markers: no fill
        "lines.markeredgecolor": "black",
        "patch.edgecolor": "black",
        "patch.facecolor": "none",               # bars, boxes, wedges are outlines only
        "patch.force_edgecolor": True,
        "hatch.color": "black",
        "xtick.color": "black",
        "ytick.color": "black",
        "legend.frameon": False,
        "figure.facecolor": "white",
        "savefig.facecolor": "white",
        "savefig.dpi": 300,
        "savefig.bbox": "tight",
        "image.cmap": "gray",
    })


def figure(width_pt=440, aspect=0.5):
    """Figure sized for the page: width in points (text width is about 487 pt)."""
    w_in = width_pt / 72.0
    return plt.subplots(figsize=(w_in, w_in * aspect))


def hollow_bars(ax, labels, values, **kw):
    """Outline-only bars (no fill)."""
    return ax.bar(labels, values, facecolor="none", edgecolor="black", linewidth=1.0, **kw)


def save(fig, path):
    fig.savefig(path)
    plt.close(fig)
    return path
