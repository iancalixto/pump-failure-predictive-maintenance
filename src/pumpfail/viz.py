"""Matplotlib implementation of the FH Kufstein dataviz-playbook theme."""

import matplotlib.pyplot as plt
import numpy as np

INK = "#22303C"
MUTED = "#5F6B76"
GREY = "#9AA5AE"
LIGHT = "#E6EAED"
MAIN = "#14345A"
ACCENT = "#D55E00"  # Okabe-Ito vermilion: reserved strictly for the key finding
OKABE_ITO = ["#0072B2", "#E69F00", "#009E73", "#CC79A7", "#56B4E9", "#D55E00"]


def use_playbook_theme() -> None:
    """Apply clean grey-first, high-data-ink styling (Few / Tufte)."""
    plt.rcParams.update({
        "figure.facecolor": "white",
        "axes.facecolor": "white",
        "axes.edgecolor": LIGHT,
        "axes.spines.top": False,
        "axes.spines.right": False,
        "axes.grid": False,
        "font.sans-serif": ["Arial", "Helvetica", "DejaVu Sans"],
        "text.color": INK,
        "axes.labelcolor": MUTED,
        "xtick.color": MUTED,
        "ytick.color": INK,
        "axes.prop_cycle": plt.cycler(color=OKABE_ITO),
    })


def ranked_barh(
    ax: plt.Axes,
    categories: list[str],
    values: list[float],
    highlight: str | None = None,
    fmt: str = "{:,.0f}",
) -> plt.Axes:
    """Sorted horizontal bars from zero with direct labels and one accent bar."""
    order = np.argsort(values)
    cats = [categories[i] for i in order]
    vals = [float(values[i]) for i in order]
    colors = [
        ACCENT if c == highlight else (MAIN if highlight is None else GREY)
        for c in cats
    ]

    bars = ax.barh(cats, vals, color=colors, height=0.62)
    max_v = max(vals) if vals else 1.0
    ax.set_xlim(0, max_v * 1.20)
    ax.xaxis.set_visible(False)
    ax.spines["bottom"].set_visible(False)

    for bar, v in zip(bars, vals):
        weight = "bold" if highlight and cats[bars.index(bar)] == highlight else "normal"
        ax.text(
            v + max_v * 0.018,
            bar.get_y() + bar.get_height() / 2,
            fmt.format(v),
            va="center",
            ha="left",
            fontsize=10,
            fontweight=weight,
            color=INK,
        )
    return ax


def add_header_and_source(
    fig: plt.Figure,
    finding_title: str,
    subtitle: str,
    source: str,
) -> None:
    """Add left-aligned finding title, unit/period subtitle, and source footer."""
    fig.text(0.01, 0.97, finding_title, fontsize=13.5, fontweight="bold", color=INK, va="top")
    fig.text(0.01, 0.91, subtitle, fontsize=10, color=MUTED, va="top")
    fig.text(0.01, 0.01, f"Source: {source}", fontsize=8.5, color=MUTED, va="bottom")