<h1 align="center" id="code-guide">Code Guide: Labs, Experiments and Tests</h1>

<p align="center"><b>Author:</b> Rajib Dash</p>

---

This guide explains what each script does, how the main functions work, and how to read every plot. The code uses synthetic data, so you need no radio hardware.

## Quick Start

You need Python 3.10 or newer. Run everything from the repository root.

```bash
python -m pip install -r requirements.txt
python -m unittest discover -s tests -v
python examples/lab1_range_doppler.py
python examples/lab2_spectrum_sensing.py
python examples/lab_plots.py
```

| Script | What it does | Time on a laptop |
|---|---|---|
| [lab1_range_doppler.py](lab1_range_doppler.py) | Finds a drone hidden among buildings | Seconds |
| [lab2_spectrum_sensing.py](lab2_spectrum_sensing.py) | Compares three ways to tell a signal from noise | Seconds |
| [lab_plots.py](lab_plots.py) | Draws the three plots below | Seconds |
| [paper_experiments.py](paper_experiments.py) | Runs every experiment in the [paper](../PAPER.md) | About 3 minutes |
| [paper_figures.py](paper_figures.py) | Draws the paper's figures from the saved results | Seconds |
| [../tests/](../tests/) | Checks the code and the numbers quoted in the paper | Under a minute |

```mermaid
flowchart LR
    L1["lab1_range_doppler.py"] --> P["lab_plots.py"]
    L2["lab2_spectrum_sensing.py"] --> P
    L1 --> E["paper_experiments.py"]
    L2 --> E
    E --> R[("results.json")]
    R --> F["paper_figures.py"]
    P --> G["figures/"]
    F --> G
    R --> T["test_all.py<br/>compares with PAPER.md"]
```

---

## Lab 1: Range-Doppler Detection

### How the code works

| Step | Function | What happens |
|:-:|---|---|
| **1** | `simulate` | Builds the echo of each object. Distance rotates the phase across subcarriers, and speed rotates it across symbols |
| **2** | `range_doppler` | Subtracts the average over time, which removes anything static. Two Fourier transforms then turn the rotations into distance and speed |
| **3** | `background` | Averages the power around each cell, skipping the nearest cells so a target does not hide itself |
| **4** | `cfar` | Keeps cells far above their background, and only the highest cell of each peak |

`box_sum` makes step 3 fast. It uses running totals, so the cost does not depend on the window size.

**Two formulas to know**

```math
\text{range resolution} = \frac{c}{2B} = 1.53\ \text{m}
\qquad
\text{speed resolution} = \frac{\lambda}{2\,T_{obs}} = 1.34\ \text{m/s}
```

More bandwidth $B$ separates objects that are close together. A longer observation time $T_{obs}$ separates similar speeds.

### Plot 1: The map before and after cleaning

![Two range-Doppler maps. Before cleaning, three buildings and the car are detected and the drone is missed. After cleaning, only the car and the drone are detected.](../figures/lab1-range-doppler.png)

- **Each cell** is one combination of distance and speed. Darker means a stronger echo.
- **The dark marks at zero speed** in (a) are three buildings.
- **The drone is faintly visible in (a) but not detected**, because the building at 495 m raises the threshold around it.
- **In (b)** the buildings are gone, and only the moving objects remain.

### Plot 2: How the threshold works

![Line chart of power against range at the drone's speed. The drone's peak at 500 m is the only point above the threshold line.](../figures/lab1-threshold.png)

- **The blue line** is a vertical slice through map (b) at the drone's speed.
- **The orange line** is the threshold. It follows the local background instead of staying fixed.
- **Only the drone crosses it.** The small bumps on both sides appear because the drone's own echo enters the background average there.

---

## Lab 2: Spectrum Sensing

### How the code works

| Step | Function | What happens |
|:-:|---|---|
| **1** | `ofdm` | Creates random OFDM symbols and copies the end of each one to its front (the cyclic prefix) |
| **2** | `capture` | Adds noise, then varies the overall level to imitate an uncertain receiver |
| **3** | `features` | Reduces 1,600 samples to two numbers: energy, and how well each prefix matches the symbol's end |
| **4** | `train` | Fits a logistic regression with plain gradient descent |
| **5** | `evaluate` | Sets each threshold for 5% false alarms, then measures detection and the effect of drift |

### Plot 3: Why drift breaks the learned detector

![Scatter plot of energy against prefix correlation. Noise lies below the sloping decision line, signals lie above it. After a 2 dB drift, part of the noise crosses the line.](../figures/lab2-features.png)

- **Each point** is one capture. Points above the black line are reported as "signal".
- **The line slopes** because the model learned to use energy as well as the prefix.
- **Drift moves noise to the right.** Nothing about the prefix has changed, yet 38% of the noise captures now cross the line.
- **A flat line would be immune to drift.** That is the prefix detector: slightly weaker, but robust.

---

## Paper Experiments

`paper_experiments.py` repeats the labs under controlled changes. All parameters are at the top of the file, and fixed seeds make the results repeatable.

| Experiment | Question | Result | Figure |
|---|---|---|---|
| Echo strength | How weak can the drone be? | [Section 7.1](../PAPER.md#71-clutter-removal-and-observation-time) | [Fig. 2a](../figures/fig2-detection.png) |
| Speed and observation time | How slow can it fly? | [Section 7.1](../PAPER.md#71-clutter-removal-and-observation-time) | [Fig. 2b](../figures/fig2-detection.png) |
| Masking | Do nearby buildings hide it? | [Section 7.1](../PAPER.md#71-clutter-removal-and-observation-time) | In the text |
| Phase error | What does an unstable oscillator do? | [Section 7.2](../PAPER.md#72-phase-error) | [Fig. 3](../figures/fig3-phase.png) |
| Level drift | When does the learned model fail? | [Section 7.3](../PAPER.md#73-spectrum-sensing-under-drift) | [Fig. 4](../figures/fig4-spectrum.png) |

---

## Tests

| Group | What it checks |
|---|---|
| **Lab 1** (8 tests) | Resolution against theory, the fast window sum against a direct sum, target positions, clutter removal, false alarms on pure noise, phase alignment |
| **Lab 2** (4 tests) | Noise power and SNR, the cyclic prefix, that drift changes energy only, repeatable training |
| **Operations** (20 tests) | Release gates, catalog rules, each agent decision, permissions, alerts and fault reports |
| **Documentation** (1 test) | Every class, function and method has a description, and every source file names its author |
| **Paper numbers** (6 tests) | Tables 7, 8 and 10 and the headline counts in the paper match `results.json`, one stored result is computed again from scratch, and the PDF matches the present text |

If you change an experiment, run `paper_experiments.py` and `paper_figures.py` again. The paper tests then fail until the text matches the new results. After any change to `PAPER.md`, rebuild the PDF with `python tools/build_pdf.py`. It needs Google Chrome, an internet connection and the package `pypdf`. A test fails while the PDF is out of date.

The model life cycle and the agent have their own [Operations Guide](../mlops/README.md).

## Limits

The labs simplify reality: one antenna, no multipath, and errors with a simple shape. Use them to understand the behavior, not to plan coverage. The paper lists all [threats to validity](../PAPER.md#10-threats-to-validity).

---

**Disclaimer:** for education and research only, not for operational use. See the [full disclaimer](../README.md#disclaimer).
