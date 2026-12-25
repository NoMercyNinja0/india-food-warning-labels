"""The chart styles used in analysis.ipynb. Each function draws one chart and saves it in charts/."""
import textwrap

import matplotlib.pyplot as plt
from matplotlib import font_manager

RED, BLUE, ORANGE = "#c8102e", "#257de0", "#f47230"
INK, GREY, OTHER, GRID, TRACK = "#191919", "#666666", "#b9b9b9", "#e7e7e7", "#f1f1f1"

have = {font.name for font in font_manager.fontManager.ttflist}
plt.rcParams.update({
    "font.family": next(name for name in ["Inter", "Helvetica Neue", "Arial", "DejaVu Sans"] if name in have),
    "font.size": 11, "text.color": INK, "axes.labelcolor": GREY, "xtick.color": GREY, "ytick.color": INK,
    "axes.spines.top": False, "axes.spines.right": False, "axes.spines.left": False, "axes.edgecolor": GRID,
    "xtick.major.size": 0, "ytick.major.size": 0, "axes.axisbelow": True, "figure.facecolor": "white",
})


def start(title, subtitle, height, width=9.0):
    """A blank chart with the finding as its title."""
    fig, ax = plt.subplots(figsize=(width, height), dpi=100)
    top = 1 - 0.16 / height
    for line in textwrap.wrap(title, 76):
        fig.text(0.02, top, line, fontsize=15, fontweight="bold", va="top")
        top -= 0.27 / height
    fig.text(0.02, top - 0.04 / height, subtitle, fontsize=10.5, color=GREY, va="top")
    return fig, ax, top - 0.4 / height


def finish(fig, ax, top, file, left, bottom=0.34):
    height = fig.get_size_inches()[1]
    fig.subplots_adjust(left=left, right=0.96, top=top, bottom=bottom / height)
    fig.savefig(f"charts/{file}.png", dpi=200, facecolor="white")
    plt.show()


def percent_axis(ax):
    ax.set_xlim(0, 100)
    ax.set_xticks([0, 25, 50, 75, 100], ["0%", "25%", "50%", "75%", "100%"])
    ax.grid(axis="x", color=GRID, linewidth=1)


def key(fig, top, items):
    """Names the two colours, above the chart."""
    x, width = 0.02, fig.get_size_inches()[0]
    height = fig.get_size_inches()[1]
    for colour, name in items:
        fig.text(x, top, "●", color=colour, fontsize=12, va="center")
        fig.text(x + 0.17 / width, top, name, fontsize=10.5, va="center")
        x += (0.42 + 0.083 * len(name)) / width
    return top - 0.24 / height


def label(value):
    return ">99" if 99 < value < 100 else f"{value:.0f}"


def dumbbells(labels, first, second, names, title, subtitle, file, left=0.27):
    """Two values per row, joined by a line. `first` is blue and `second` is orange."""
    fig, ax, top = start(title, subtitle, 1.65 + 0.27 * (len(title) > 76) + 0.34 * len(labels))
    top = key(fig, top, [(BLUE, names[0]), (ORANGE, names[1])])
    rows = range(len(labels))
    percent_axis(ax)
    ax.hlines(rows, first, second, color="#c9c9c9", linewidth=2.5, zorder=2)
    ax.scatter(first, rows, s=75, color=BLUE, edgecolor="white", linewidth=1.5, zorder=3)
    ax.scatter(second, rows, s=75, color=ORANGE, edgecolor="white", linewidth=1.5, zorder=3)
    for row, a, b in zip(rows, first, second):
        low, high = min(a, b), max(a, b)
        ax.text(low - 2, row, label(low), ha="right", va="center", fontsize=9.5, color=GREY)
        ax.text(high + 2, row, label(high), ha="left", va="center", fontsize=9.5, color=GREY)
    ax.set_yticks(list(rows), labels)
    ax.set_ylim(len(labels) - 0.5, -0.5)
    ax.set_xlim(-4, 106)
    finish(fig, ax, top, file, left)


def bars(labels, values, title, subtitle, file, left=0.27, colour=RED, form="{:.0f}%", limit=100, colours=None, line=None):
    """One bar per row, with its value at the end. `line` adds a named limit."""
    fig, ax, top = start(title, subtitle, 1.05 + 0.27 * (len(title) > 76) + 0.3 * bool(line) + 0.4 * len(labels))
    rows = range(len(labels))
    ax.barh(rows, [limit] * len(labels), height=0.52, color=TRACK)
    ax.barh(rows, values, height=0.52, color=colours or colour)
    for row, value in zip(rows, values):
        at = line[0] if line and value < line[0] < value + limit * 0.08 else value  # keep clear of the limit line
        ax.text(at + limit * 0.012, row, form.format(value), va="center", fontsize=11, fontweight="bold")
    if line:
        ax.axvline(line[0], color=INK, linewidth=1.5, linestyle=(0, (4, 3)))
        ax.annotate(line[1], (line[0], 1), xycoords=("data", "axes fraction"), xytext=(0, 4), textcoords="offset points", ha="center", va="bottom", fontsize=10)
        top -= 0.2 / fig.get_size_inches()[1]
    ax.set_yticks(list(rows), labels)
    ax.set_ylim(len(labels) - 0.45, -0.55)
    ax.set_xlim(0, limit)
    ax.set_xticks([])
    ax.spines["bottom"].set_visible(False)
    finish(fig, ax, top, file, left, bottom=0.12)


def curve(x, y, marks, title, subtitle, file, xlabel):
    """One line, with a few named points on it."""
    fig, ax, top = start(title, subtitle, 4.6)
    ax.plot(x, y, color=RED, linewidth=2.5, zorder=3)
    for at, value, text, side in marks:
        ax.scatter([at], [value], s=80, color=RED, edgecolor="white", linewidth=2, zorder=4)
        ax.annotate(text, (at, value), xytext=(10 if side == "left" else -10, 8 if side == "left" else -8),
                    textcoords="offset points", ha=side, va="bottom" if side == "left" else "top", fontsize=10.5)
    ax.set_ylim(0, 102)
    ax.set_yticks([0, 25, 50, 75, 100], ["0%", "25%", "50%", "75%", "100%"])
    ax.tick_params(axis="y", colors=GREY)
    ax.grid(axis="y", color=GRID, linewidth=1)
    ax.set_xlabel(xlabel, fontsize=10.5)
    finish(fig, ax, top, file, 0.075, bottom=0.68)
