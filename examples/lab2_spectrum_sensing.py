"""Lab 2: is this channel free? Classical detectors versus a small learned one.

The receiver does not know its noise level exactly, which is what breaks the energy detector.
Synthetic data only. Run: python examples/lab2_spectrum_sensing.py

Author: Rajib Dash
"""
import numpy as np

N_FFT, N_CP, N_SYM = 64, 16, 20     # a small OFDM signal
PFA = 0.05                          # allowed false alarm rate
SNRS = (-12, -9, -6, -3, 0)


def ofdm(rng, n):
    """Create random OFDM signals with QPSK data and an average power of 1.

    Args:
        rng: NumPy random generator.
        n: Number of signals.

    Returns:
        Complex array with one signal per row. Each symbol starts with a copy of its own last
        N_CP samples, the cyclic prefix.
    """
    bits = rng.integers(0, 2, (2, n, N_SYM, N_FFT)) * 2 - 1
    x = np.fft.ifft((bits[0] + 1j * bits[1]) / np.sqrt(2), axis=-1) * np.sqrt(N_FFT)
    return np.concatenate([x[..., -N_CP:], x], axis=-1).reshape(n, -1)


def capture(rng, n, snr_db=None, uncertainty_db=1.0):
    """Simulate what the receiver records.

    Args:
        rng: NumPy random generator.
        n: Number of captures.
        snr_db: Signal strength relative to noise, as one value or one per capture. None means that
            nobody transmits and the capture holds noise only.
        uncertainty_db: The level of each capture varies by up to plus or minus this value.

    Returns:
        Complex array with one capture per row.
    """
    size = (n, N_SYM * (N_FFT + N_CP))
    x = (rng.normal(size=size) + 1j * rng.normal(size=size)) / np.sqrt(2)
    if snr_db is not None:
        snr = np.broadcast_to(np.asarray(snr_db, float), n)[:, None]
        x = x + ofdm(rng, n) * 10 ** (snr / 20)
    return x * 10 ** (rng.uniform(-uncertainty_db, uncertainty_db, (n, 1)) / 20)


def features(x):
    """Reduce each capture to the two numbers used by the detectors.

    Args:
        x: Output of capture().

    Returns:
        Array with the columns [energy in dB, prefix correlation from 0 to 1]. The second value is
        divided by the power, so a change in receiver level does not affect it.
    """
    power = np.mean(np.abs(x) ** 2, axis=1)
    s = x.reshape(len(x), N_SYM, -1)
    prefix = np.abs(np.mean(s[..., :N_CP] * s[..., -N_CP:].conj(), axis=(1, 2))) / power
    return np.stack([10 * np.log10(power), prefix], axis=1)


def train(rng, n=4000, steps=3000, lr=0.5):
    """Train the learned detector: a logistic regression on both features.

    Args:
        rng: NumPy random generator.
        n: Number of noise captures and of signal captures.
        steps: Number of gradient descent steps.
        lr: Step size (learning rate).

    Returns:
        A function that takes a feature array and returns one score per capture. A higher score
        means that a signal is more likely.
    """
    f = np.vstack([features(capture(rng, n)), features(capture(rng, n, rng.uniform(-12, 0, n)))])
    y = np.r_[np.zeros(n), np.ones(n)]
    mu, sd = f.mean(0), f.std(0)
    z = np.c_[(f - mu) / sd, np.ones(2 * n)]
    w = np.zeros(3)
    for _ in range(steps):
        w -= lr * z.T @ (1 / (1 + np.exp(-z @ w)) - y) / len(y)
    return lambda q: np.c_[(q - mu) / sd, np.ones(len(q))] @ w


def evaluate(seed=1, n=3000):
    """Compare the three detectors under equal conditions.

    Args:
        seed: Random seed.
        n: Number of signal captures per SNR.

    Returns:
        (false alarm rates, detection rates per SNR, false alarm rates after a 2 dB drift).
        The rates are dictionaries keyed by detector name.
    """
    rng = np.random.default_rng(seed)
    learned = train(rng)
    detectors = {"energy": lambda f: f[:, 0], "prefix": lambda f: f[:, 1], "learned": learned}
    calib, noise = features(capture(rng, 20000)), features(capture(rng, 20000))
    limit = {k: np.quantile(d(calib), 1 - PFA) for k, d in detectors.items()}
    pfa = {k: np.mean(d(noise) > limit[k]) for k, d in detectors.items()}
    pd = {}
    for snr in SNRS:
        f = features(capture(rng, n, snr))
        pd[snr] = {k: np.mean(d(f) > limit[k]) for k, d in detectors.items()}
    # Same thresholds, but the receiver noise has drifted up by 2 dB in the field
    drift = features(capture(rng, 20000) * 10 ** (2 / 20))
    pfa_drift = {k: np.mean(d(drift) > limit[k]) for k, d in detectors.items()}
    return pfa, pd, pfa_drift


def main():
    """Print the comparison as a table."""
    pfa, pd, drift = evaluate()
    row = lambda name, v: print(f"{name:<28}" + "".join(f"{v[k]:>9.0%}" for k in pfa))
    print(f"{'':<28}" + "".join(f"{k:>9}" for k in pfa))
    row("False alarms (target 5%)", pfa)
    for snr in SNRS:
        row(f"Detected at {snr} dB SNR", pd[snr])
    row("False alarms, +2 dB drift", drift)


if __name__ == "__main__":
    main()
