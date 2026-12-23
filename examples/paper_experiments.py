"""Experiments for PAPER.md. Synthetic data only.

Run: python examples/paper_experiments.py   (about 3 minutes on 4 cores; writes results/results.json)

Author: Rajib Dash
"""
import json
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path

import numpy as np

import lab1_range_doppler as l1
import lab2_spectrum_sensing as l2

TRIALS = 200                                   # scenes per point, experiments 1 to 3
SEEDS = range(10)                              # independent repeats, experiment 4
SNR_DB = (-46, -43, -40, -37, -34, -31, -28)   # drone echo per sample
SPEEDS = (0, 0.5, 1, 1.5, 2, 3, 4, 6)          # drone radial speed [m/s]
SYMBOLS = (32, 64, 128)                        # observation length in slots
PHASE_DEG = (0, 0.5, 1, 2, 4, 8)               # phase error per symbol (standard deviation)
DRIFT_DB = (-2, -1, 0, 1, 2, 3)                # change in receiver noise after calibration


# --- Experiments 1 to 3: finding a drone among buildings ---------------------------------

def scene(rng, snr_db, speed, n_sym, phase_deg):
    """Create one random scene with a drone and ten static reflectors.

    Args:
        rng: NumPy random generator.
        snr_db: Strength of the drone's echo per sample, relative to noise.
        speed: Radial speed of the drone in m/s.
        n_sym: Number of symbols observed, one per 0.5 ms slot.
        phase_deg: Standard deviation of the phase error per symbol, in degrees.

    Returns:
        (channel estimates, true drone range in m).
    """
    f, t = np.arange(l1.N_SC) * l1.SCS, np.arange(n_sym) * l1.T_SLOT
    size = (l1.N_SC, n_sym)
    drone = rng.uniform(100, 700)
    paths = [(drone, speed, 10 ** (snr_db / 20))]
    paths += [(r, 0.0, a) for r, a in zip(rng.uniform(50, 750, 10), 10 ** rng.uniform(-0.5, 0.5, 10))]
    h = np.zeros(size, complex)
    for r, v, a in paths:
        delay = np.exp(-2j * np.pi * f * 2 * r / l1.C + 2j * np.pi * rng.uniform())
        h += a * np.outer(delay, np.exp(2j * np.pi * 2 * v * l1.FC / l1.C * t))
    h *= np.exp(1j * np.deg2rad(phase_deg) * rng.normal(size=n_sym))
    return h + (rng.normal(size=size) + 1j * rng.normal(size=size)) / np.sqrt(2), drone


def align_phase(h):
    """Remove the phase error that is common to all subcarriers of a symbol.

    The static reflectors act as the reference: their echo should not change over time, so any common
    rotation must come from the radio. Call this before clutter removal, which deletes the reference.

    Args:
        h: Channel estimates with one column per symbol.

    Returns:
        Corrected array of the same shape.
    """
    ref = h.mean(axis=1, keepdims=True)
    return h * np.exp(-1j * np.angle(np.sum(h * ref.conj(), axis=0, keepdims=True)))


def detect(h, drone, speed, clean):
    """Run the detector on one scene and compare the result with the truth.

    Args:
        h: Channel estimates. The number of columns sets the observation time.
        drone: True range in m.
        speed: True radial speed in m/s.
        clean: Whether to remove clutter first.

    Returns:
        (True if the drone was found, number of other detections).
    """
    l1.N_SYM = h.shape[1]
    l1.VEL_RES = l1.C / l1.FC / (2 * l1.N_SYM * l1.T_SLOT)
    hits = l1.cfar(l1.range_doppler(h, clean))
    match = [abs(r - drone) <= 2 * l1.RANGE_RES and abs(v - speed) <= 1.5 * l1.VEL_RES for r, v, _ in hits]
    return any(match), len(hits) - sum(match)


def radar_point(job):
    """Measure one point of experiments 1 to 3 over many random scenes.

    Args:
        job: Tuple of (experiment name, index, SNR in dB, speed, symbols, phase error in degrees).

    Returns:
        (experiment name, dictionary with the settings and the counts for each variant).
    """
    name, i, snr, speed, n_sym, phase = job
    rng = np.random.default_rng([ord(name[0]), i])
    out = {"raw": [], "clean": [], "aligned": []}
    for _ in range(TRIALS):
        h, drone = scene(rng, snr, speed, n_sym, phase)
        if name == "snr":
            out["raw"].append(detect(h, drone, speed, False))
        out["clean"].append(detect(h, drone, speed, True))
        if name == "phase":
            out["aligned"].append(detect(align_phase(h), drone, speed, True))
    res = {k: {"found": int(sum(a for a, _ in v)), "trials": len(v), "extra": float(np.mean([b for _, b in v]))}
           for k, v in out.items() if v}
    return name, dict(snr=snr, speed=speed, n_sym=n_sym, phase=phase, **res)


def masking(scenes=300, near_m=20):
    """Test whether the drone is lost when a static reflector is close to it in range.

    Args:
        scenes: Number of random scenes, processed without clutter removal.
        near_m: Distance that counts as close.

    Returns:
        Dictionary with [scenes where the drone was found, all scenes] for "near" and "far".
    """
    out = {"near": [0, 0], "far": [0, 0]}                 # [found, scenes]
    for s in range(scenes):
        peek = np.random.default_rng([5, s])              # same draws as in scene()
        drone = peek.uniform(100, 700)
        gap = np.abs(peek.uniform(50, 750, 10) - drone).min()
        h, _ = scene(np.random.default_rng([5, s]), -31, 12, 64, 0)
        group = out["near" if gap <= near_m else "far"]
        group[0] += int(detect(h, drone, 12, False)[0])
        group[1] += 1
    return out


# --- Experiment 4: spectrum sensing under noise drift -------------------------------------

def fit(f, y, use, steps=3000, lr=0.5):
    """Train a logistic regression on selected features.

    Args:
        f: Feature array, one row per capture.
        y: Labels, 1 for signal and 0 for noise.
        use: Columns of f to use.
        steps, lr: Length and step size of the gradient descent.

    Returns:
        A function that takes a feature array and returns one score per capture.
    """
    mu, sd = f[:, use].mean(0), f[:, use].std(0)
    prep = lambda q: np.c_[(q[:, use] - mu) / sd, np.ones(len(q))]
    z, w = prep(f), np.zeros(len(use) + 1)
    for _ in range(steps):
        w -= lr * z.T @ (1 / (1 + np.exp(-z @ w)) - y) / len(y)
    return lambda q: prep(q) @ w


def spectrum_seed(seed, n=2000, n_noise=10000):
    """Run experiment 4 once, with its own training, calibration and test data.

    Args:
        seed: Number of the repeat.
        n: Number of signal captures per SNR.
        n_noise: Number of noise captures for calibration and for testing.

    Returns:
        Dictionary with detection rates per SNR and false alarm rates per drift, for each detector.
    """
    rng = np.random.default_rng([99, seed])
    y = np.r_[np.zeros(n), np.ones(n)]

    def training(unc):
        """Return training features for a level variation of plus or minus unc dB: noise rows, then signals."""
        return np.vstack([l2.features(l2.capture(rng, n, None, unc)),
                          l2.features(l2.capture(rng, n, rng.uniform(-12, 0, n), unc))])

    narrow, wide = training(1.0), training(3.0)
    det = {"energy": lambda q: q[:, 0], "prefix": lambda q: q[:, 1],
           "learned": fit(narrow, y, [0, 1]), "learned, wide training": fit(wide, y, [0, 1])}
    calib, noise = (l2.features(l2.capture(rng, n_noise)) for _ in range(2))
    limit = {k: np.quantile(d(calib), 1 - l2.PFA) for k, d in det.items()}
    signal = {s: l2.features(l2.capture(rng, n, s)) for s in l2.SNRS}
    idle = l2.features(l2.capture(rng, 20))[:, 0].mean()      # 20 idle captures after the drift
    idle_ref = calib[:, 0].mean()

    def rate(k, f, drift, fix=False):
        # A change in receiver gain or noise scales a whole capture, so it only moves the energy
        """Return the share of captures flagged as signal by detector k.

        Args:
            k: Detector name.
            f: Features before the drift.
            drift: Level change in dB.
            fix: Whether to correct the energy with the 20 idle captures.
        """
        f = f + [drift - (drift + idle - idle_ref if fix else 0), 0]
        return float(np.mean(det[k](f) > limit[k]))

    out = {}
    for name, k, fix in [(k, k, False) for k in det] + [("learned, recalibrated", "learned", True)]:
        out[name] = {"pd": [rate(k, signal[s], 0, fix) for s in l2.SNRS],
                     "pfa": [rate(k, noise, d, fix) for d in DRIFT_DB]}
    return out


def main():
    """Run all experiments in four processes, save results/results.json and print a summary."""
    jobs = [("snr", i, s, 12, 64, 0) for i, s in enumerate(SNR_DB)]
    jobs += [("speed", i, -31, v, m, 0) for i, (v, m) in enumerate((v, m) for m in SYMBOLS for v in SPEEDS)]
    jobs += [("phase", i, -31, 12, 64, p) for i, p in enumerate(PHASE_DEG)]
    with ProcessPoolExecutor(4) as pool:
        spectrum = pool.map(spectrum_seed, SEEDS)
        radar = list(pool.map(radar_point, jobs))
        spectrum = list(spectrum)
        masked = pool.submit(masking).result()
    res = {k: [r for n, r in radar if n == k] for k in ("snr", "speed", "phase")}
    res["spectrum"] = {"snrs": l2.SNRS, "drift": DRIFT_DB, "seeds": spectrum}
    res["masking"] = masked
    res = {"author": "Rajib Dash", **res}
    path = Path(__file__).parent.parent / "results" / "results.json"
    path.parent.mkdir(exist_ok=True)
    path.write_text(json.dumps(res, indent=1))

    print("masking [found, scenes]", masked)
    for k in ("snr", "speed", "phase"):
        for r in res[k]:
            print(k, {a: (b if not isinstance(b, dict) else f"{b['found']}/{b['trials']} extra {b['extra']:.2f}") for a, b in r.items()})
    for k in spectrum[0]:
        for m in ("pd", "pfa"):
            v = np.array([s[k][m] for s in spectrum]) * 100
            print(f"{k:<24}{m:<4}", "  ".join(f"{a:5.1f}±{b:3.1f}" for a, b in zip(v.mean(0), v.std(0, ddof=1))))


if __name__ == "__main__":
    main()
