"""A static figure for the GitHub report. Dollar errors use forecast minus actual."""
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
from matplotlib import pyplot as plt
from matplotlib.ticker import FuncFormatter
import numpy as np
import pandas as pd

NAVY = "#15334a"
TEAL = "#00756e"
RUST = "#bd4927"
GREY = "#4f687a"


def plot(test: pd.DataFrame, key: str, label: str, path: Path) -> None:
    x = np.arange(len(test))
    actual = test.actual.to_numpy() / 1e6
    chosen = test[key].to_numpy() / 1e6
    gap = chosen - actual
    worst = int(np.argmax(abs(gap)))
    ticks = [0, 9, 17, 26, 35, 44, len(x) - 1]
    dollars = FuncFormatter(lambda y, _: f"{y:g}")
    with plt.rc_context({"font.family": "DejaVu Sans", "font.size": 11,
                         "svg.fonttype": "none", "svg.hashsalt": "weekly-sales"}):
        fig, (a, b) = plt.subplots(2, 1, figsize=(11.6, 6.3), sharex=True,
                                  gridspec_kw={"height_ratios": [2.2, 1]})
        fig.subplots_adjust(left=.072, right=.965, top=.802, bottom=.115, hspace=.37)
        fig.text(.07, .92, "Weekly sales across 45 stores", color=NAVY,
                 fontsize=21, weight="bold")
        fig.text(.07, .862, "52 one-week forecasts   /   USD millions", color=GREY)
        a.plot(x, actual, lw=2.65, label="Actual", color=NAVY)
        a.plot(x, chosen, lw=2.15, label=label, ls=(0, (4, 2)), color=TEAL)
        a.legend(loc="lower right", bbox_to_anchor=(1.0, 1.035), frameon=False,
                 ncols=2, labelcolor=NAVY, borderaxespad=0)
        a.set_ylim(35, 86)
        a.set_yticks([40, 50, 60, 70, 80])
        peak = int(np.argmax(actual))
        a.annotate(f"{test.index[peak]:%d %b %Y}  /  ${actual[peak]:.1f}M actual",
                   (peak, actual[peak]),
                   xytext=(12, 75), color=NAVY, fontsize=10.5,
                   arrowprops={"arrowstyle": "-", "color": GREY, "shrinkA": 3})
        b.bar(x, gap, width=.73, color=np.where(gap >= 0, TEAL, RUST))
        b.axhline(0, color=GREY, lw=.8)
        b.set_title("Forecast error   /   above zero = too high, below zero = too low",
                    loc="left", fontsize=11, pad=10, color=NAVY)
        b.set_ylim(-7, 7)
        b.set_yticks([-5, 0, 5])
        b.annotate(f"{test.index[worst]:%d %b %Y}  /  {gap[worst]:+.2f}M",
                   (worst, gap[worst]), xytext=(worst+4, -5.7), fontsize=10,
                   arrowprops={"arrowstyle": "-", "color": RUST}, color=RUST)
        for ax in [a, b]:
            ax.set_xlim(-.75, len(x) - .25)
            ax.spines[:].set_visible(False)
            ax.yaxis.set_major_formatter(dollars)
            ax.grid(axis="y", color="#dbe5eb", lw=.85)
            ax.set_axisbelow(True)
            ax.tick_params(length=0, pad=7, labelcolor=GREY)
        b.set_xticks(ticks, [test.index[i].strftime("%b %Y") for i in ticks])
        fig.savefig(path, format="svg", metadata={"Date": None, "Title": "One-week sales forecasts",
                    "Description": "Observed and predicted aggregate USD millions with signed errors."})
        plt.close(fig)
