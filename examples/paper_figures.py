"""Draw the figures of PAPER.md from results/results.json. Needs matplotlib.

Run: python examples/paper_figures.py

Author: Rajib Dash
"""
import json
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

ROOT = Path(__file__).parent.parent
R = json.loads((ROOT / "results" / "results.json").read_text())
BLUE, ORANGE, AQUA, YELLOW, MAGENTA = "#257de0", "#f47230", "#00b894", "#f2a600", "#ee7fac"
INK, SOFT = "#191919", "#666666"
plt.rcParams.update({"font.family": "DejaVu Sans", "font.size": 9, "text.color": INK, "axes.labelcolor": INK,
                     "xtick.color": SOFT, "ytick.color": SOFT, "axes.edgecolor": "#bbbbbb",
                     "axes.spines.top": False, "axes.spines.right": False, "axes.grid": True,
                     "grid.color": "#e8e8e8", "grid.linewidth": 0.8, "axes.axisbelow": True,
                     "legend.frameon": False, "svg.hashsalt": "paper"})


def wilson(k, n, z=1.96):
    """Return the 95% Wilson confidence interval of a proportion, in percent.

    Args:
        k: Number of successes.
        n: Number of trials.
        z: Width in standard deviations. 1.96 gives 95%.
    """
    p, d = k / n, 1 + z * z / n
    mid, half = (p + z * z / (2 * n)) / d, z * np.sqrt(p * (1 - p) / n + z * z / (4 * n * n)) / d
    return 100 * (mid - half), 100 * (mid + half)


def line(ax, x, rows, key, color, marker, label):
    """Draw a detection rate as a line with its confidence band.

    Args:
        ax: Matplotlib axes.
        x: Horizontal positions.
        rows: Results of one experiment.
        key: Variant to draw, such as "clean".
        color, marker, label: Appearance and legend text.
    """
    k, n = np.array([r[key]["found"] for r in rows]), rows[0][key]["trials"]
    lo, hi = wilson(k, n)
    ax.fill_between(x, lo, hi, color=color, alpha=0.18, linewidth=0)
    ax.plot(x, 100 * k / n, color=color, marker=marker, markersize=6, linewidth=2, label=label)


def finish(fig, name):
    """Save a figure as figures/<name>.png and close it."""
    fig.tight_layout()
    (ROOT / "figures").mkdir(exist_ok=True)
    fig.savefig(ROOT / "figures" / f"{name}.png", dpi=200, facecolor="white", metadata={"Author": "Rajib Dash"})
    plt.close(fig)


def percent(ax, title, xlabel, ylabel):
    """Set the title and axis labels of a plot whose vertical axis runs from 0 to 100%."""
    ax.set(ylim=(-3, 103), xlabel=xlabel, ylabel=ylabel)
    ax.set_title(title, loc="left", fontsize=10)


fig, ax = plt.subplots(1, 2, figsize=(8.4, 3.5))
rows = R["snr"]; x = [r["snr"] for r in rows]
line(ax[0], x, rows, "clean", BLUE, "o", "With clutter removal")
line(ax[0], x, rows, "raw", ORANGE, "s", "Without")
percent(ax[0], "(a) Clutter removal", "Drone echo SNR per sample [dB]", "Drone detected [%]"); ax[0].legend(loc="upper left"); ax[0].set_xticks(x)
for m, c, k in ((128, BLUE, "o"), (64, ORANGE, "s"), (32, AQUA, "^")):
    rows = [r for r in R["speed"] if r["n_sym"] == m]
    line(ax[1], [r["speed"] for r in rows], rows, "clean", c, k, f"{m / 2:.0f} ms")
percent(ax[1], "(b) Observation time", "Radial speed [m/s]", "Drone detected [%]"); ax[1].legend(title="Observed for", loc="lower right")
finish(fig, "fig2-detection")

fig, ax = plt.subplots(1, 2, figsize=(8.4, 3.5))
rows = R["phase"]; x = [r["phase"] for r in rows]
for key, c, k, lab in (("aligned", BLUE, "o", "With phase alignment"), ("clean", ORANGE, "s", "Without")):
    line(ax[0], x, rows, key, c, k, lab)
    ax[1].plot(x, [r[key]["extra"] for r in rows], color=c, marker=k, markersize=6, linewidth=2, label=lab)
percent(ax[0], "(a) Drone detected", "Phase error [degrees]", "Drone detected [%]"); ax[0].legend(loc="lower left")
ax[1].set(xlabel="Phase error [degrees]", ylabel="False detections per map")
ax[1].set_title("(b) False detections", loc="left", fontsize=10); ax[1].legend(loc="upper left")
finish(fig, "fig3-phase")

S = R["spectrum"]
styles = {"energy": (BLUE, "o"), "prefix": (ORANGE, "s"), "learned": (AQUA, "^"),
          "learned, wide training": (YELLOW, "D"), "learned, recalibrated": (MAGENTA, "v")}
fig, ax = plt.subplots(1, 2, figsize=(8.4, 4.1))
for a, m, x in ((ax[0], "pd", S["snrs"]), (ax[1], "pfa", S["drift"])):
    for name, (c, k) in styles.items():
        v = 100 * np.array([s[name][m] for s in S["seeds"]])
        a.errorbar(x, v.mean(0), v.std(0, ddof=1), color=c, marker=k, markersize=5.5, linewidth=2, elinewidth=1,
                   capsize=2, label=name[0].upper() + name[1:])
percent(ax[0], "(a) Detection, no drift", "Signal SNR [dB]", "Signal detected [%]")
percent(ax[1], "(b) False alarms under drift", "Receiver level drift [dB]", "False alarms [%]")
ax[1].axhline(5, color=SOFT, linewidth=1, linestyle="--"); ax[1].text(-2.1, 7.5, "5% target", color=SOFT, fontsize=8)
fig.legend(*ax[0].get_legend_handles_labels(), loc="lower center", ncol=3)
fig.tight_layout(rect=(0, 0.13, 1, 1)); fig.savefig(ROOT / "figures" / "fig4-spectrum.png", dpi=200, facecolor="white", metadata={"Author": "Rajib Dash"})
