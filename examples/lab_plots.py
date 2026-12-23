"""Plots for the two labs. Needs matplotlib.

Run: python examples/lab_plots.py   (writes three images to figures/)

Author: Rajib Dash
"""
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

import lab1_range_doppler as l1
import lab2_spectrum_sensing as l2

OUT = Path(__file__).parent.parent / "figures"
BLUE, ORANGE, AQUA, INK, SOFT = "#257de0", "#f47230", "#00b894", "#191919", "#666666"
plt.rcParams.update({"font.size": 9, "text.color": INK, "axes.labelcolor": INK, "xtick.color": SOFT,
                     "ytick.color": SOFT, "axes.edgecolor": "#bbbbbb", "axes.spines.top": False,
                     "axes.spines.right": False, "legend.frameon": False})


def save(fig, name):
    """Write a figure to the figures folder under the given file name and close it."""
    OUT.mkdir(exist_ok=True)
    fig.savefig(OUT / name, dpi=200, facecolor="white", metadata={"Author": "Rajib Dash"})
    plt.close(fig)
    print("wrote", OUT / name)


def lab1_maps():
    """Plot 1: the same scene before and after clutter removal, with each CFAR detection circled."""
    h = l1.simulate(np.random.default_rng(7))
    fig, axes = plt.subplots(1, 2, figsize=(8.4, 4.4), sharey=True, layout="constrained")
    for ax, clean, title in zip(axes, (False, True), ("(a) Before clutter removal", "(b) After clutter removal")):
        rd = l1.range_doppler(h, clean)
        db = 10 * np.log10(rd / np.median(rd) + 1e-12)
        speed = (np.arange(l1.N_SYM) - l1.N_SYM // 2) * l1.VEL_RES
        distance = np.arange(len(rd)) * l1.RANGE_RES
        img = ax.pcolormesh(speed, distance, db, cmap="Blues", vmin=0, vmax=35, shading="nearest", rasterized=True)
        hits = l1.cfar(rd)
        ax.scatter([v for _, v, _ in hits], [r for r, _, _ in hits], s=110, facecolors="none",
                   edgecolors=ORANGE, linewidths=1.8, label="CFAR detection")
        for name, r, v, _ in l1.TARGETS:
            found = any(abs(r - a) < 3 and abs(v - b) < 2 for a, b, _ in hits)
            ax.annotate(name if found else f"{name} (missed)", (v, r), (v - 3, r + 45), ha="right", fontsize=9,
                        arrowprops=dict(arrowstyle="-", color=SOFT, linewidth=0.8))
        ax.set_title(title, loc="left", fontsize=10)
        ax.set_xlabel("Speed toward the radio [m/s]")
    axes[0].set_ylabel("Range [m]")
    axes[0].legend(loc="upper right")
    fig.colorbar(img, ax=axes, label="Power above noise [dB]")
    save(fig, "lab1-range-doppler.png")


def lab1_threshold():
    """Plot 2: echo power at the drone's speed, with the threshold that CFAR computes for each distance."""
    rd = l1.range_doppler(l1.simulate(np.random.default_rng(7)))
    noise, n = l1.background(rd)
    col = l1.N_SYM // 2 + int(np.rint(-12 / l1.VEL_RES))
    limit = l1.cfar_factor(n) * noise
    ref = np.median(rd)
    distance = np.arange(len(rd)) * l1.RANGE_RES
    fig, ax = plt.subplots(figsize=(8.4, 3.2), layout="constrained")
    ax.plot(distance, 10 * np.log10(rd[:, col] / ref), color=BLUE, linewidth=1, label="Measured power")
    ax.plot(distance, 10 * np.log10(limit[:, col] / ref), color=ORANGE, linewidth=2, label="CFAR threshold")
    ax.annotate("drone", (500, 10 * np.log10(rd[:, col].max() / ref)), (560, 20), arrowprops=dict(arrowstyle="-", color=SOFT))
    ax.set(xlabel="Range [m]", ylabel="Power above noise [dB]", ylim=(-25, 28))
    ax.grid(color="#e8e8e8"); ax.legend(loc="lower right", ncol=2)
    save(fig, "lab1-threshold.png")


def lab2_features():
    """Plot 3: both inputs of the learned detector, its decision line, and noise moved by a 2 dB drift."""
    rng = np.random.default_rng(1)
    learned = l2.train(rng)
    noise = l2.features(l2.capture(rng, 4000))
    limit = np.quantile(learned(noise), 1 - l2.PFA)
    groups = [(noise, BLUE, "o", "Noise only"),
              (l2.features(l2.capture(rng, 4000, -6)), ORANGE, "^", "Signal at −6 dB"),
              (noise + [2, 0], AQUA, "s", "Noise only, +2 dB drift")]
    fig, ax = plt.subplots(figsize=(8.4, 4.4), layout="constrained")
    for f, c, m, label in groups:
        rate = np.mean(learned(f) > limit)
        ax.scatter(f[:400, 0], f[:400, 1], s=13, color=c, marker=m, alpha=0.65, linewidths=0, label=f"{label}: {rate:.0%} flagged")
    x, y = np.linspace(-1.5, 4, 200), np.linspace(0, 0.42, 200)
    gx, gy = np.meshgrid(x, y)
    score = learned(np.c_[gx.ravel(), gy.ravel()]).reshape(gx.shape)
    ax.contour(gx, gy, score, levels=[limit], colors=INK, linewidths=2)
    ax.plot([], [], color=INK, linewidth=2, label="Decision line: above it, \"signal\"")
    ax.set(xlabel="Energy [dB]", ylabel="Prefix correlation", xlim=(-1.5, 4), ylim=(0, 0.42))
    ax.grid(color="#e8e8e8"); ax.set_axisbelow(True); ax.legend(loc="upper right")
    save(fig, "lab2-features.png")


if __name__ == "__main__":
    lab1_maps()
    lab1_threshold()
    lab2_features()
