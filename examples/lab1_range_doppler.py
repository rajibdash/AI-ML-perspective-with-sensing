"""Lab 1: find a small drone in a 5G-like OFDM signal.

Pipeline: channel estimate -> clutter removal -> range-Doppler map -> CFAR detection.
Synthetic data only. Run: python examples/lab1_range_doppler.py

Author: Rajib Dash
"""
import numpy as np

C = 3e8
FC = 3.5e9            # carrier frequency [Hz]
SCS = 30e3            # subcarrier spacing [Hz]
N_SC = 3276           # active subcarriers, about 98 MHz
N_SYM = 64            # one sensing symbol per slot
T_SLOT = 0.5e-3       # time between sensing symbols [s]
MAX_RANGE = 800.0     # only search this far [m]

RANGE_RES = C / (2 * N_SC * SCS)
VEL_RES = C / FC / (2 * N_SYM * T_SLOT)

# name, range [m], closing speed [m/s], amplitude relative to noise (per sample)
TARGETS = [("car", 180.0, 20.0, 0.10), ("drone", 500.0, -12.0, 0.03)]
CLUTTER = [(60.0, 3.0), (185.0, 2.0), (495.0, 1.5)]   # static buildings: range, amplitude


def simulate(rng, targets=TARGETS, clutter=CLUTTER):
    """Create the channel estimates of one scene.

    Args:
        rng: NumPy random generator. The same seed gives the same scene.
        targets: Moving objects as (name, range in m, closing speed in m/s, amplitude).
        clutter: Static reflectors as (range in m, amplitude).

    Returns:
        Complex array with one row per subcarrier and one column per symbol. Each value is the
        received signal divided by the transmitted one, plus noise with an average power of 1.
    """
    f = np.arange(N_SC)[:, None] * SCS
    t = np.arange(N_SYM)[None, :] * T_SLOT
    h = (rng.normal(size=(N_SC, N_SYM)) + 1j * rng.normal(size=(N_SC, N_SYM))) / np.sqrt(2)
    paths = [(r, v, a) for _, r, v, a in targets] + [(r, 0.0, a) for r, a in clutter]
    for r, v, a in paths:
        phase = rng.uniform(0, 2 * np.pi)
        h += a * np.exp(1j * (phase - 2 * np.pi * f * 2 * r / C + 2 * np.pi * (2 * v * FC / C) * t))
    return h


def range_doppler(h, remove_clutter=True):
    """Convert channel estimates into a map of echo power by distance and speed.

    Args:
        h: Output of simulate().
        remove_clutter: Subtract the average over time first, which removes everything static.

    Returns:
        Power array. Row r is the distance r * RANGE_RES. Column d is the speed
        (d - N_SYM / 2) * VEL_RES, where positive means approaching.
    """
    if remove_clutter:
        h = h - h.mean(axis=1, keepdims=True)
    h = h * np.hanning(N_SC)[:, None] * np.hanning(N_SYM)[None, :]
    rd = np.fft.fftshift(np.fft.fft(np.fft.ifft(h, axis=0), axis=1), axes=1)
    return np.abs(rd[: int(MAX_RANGE / RANGE_RES)]) ** 2


def box_sum(x, hr, hd):
    """Sum the values in a window around every cell, quickly, using running totals.

    Args:
        x: Two-dimensional array.
        hr: Half height of the window. It covers 2 * hr + 1 rows. Rows outside the array count as zero.
        hd: Half width of the window. It covers 2 * hd + 1 columns. Columns wrap around, because the
            highest and lowest speed are neighbours in a Doppler map.

    Returns:
        Array of the same shape as x.
    """
    p = np.pad(np.pad(x, ((hr, hr), (0, 0))), ((0, 0), (hd, hd)), mode="wrap")
    s = np.pad(p.cumsum(0).cumsum(1), ((1, 0), (1, 0)))
    a, b = 2 * hr + 1, 2 * hd + 1
    return s[a:, b:] - s[:-a, b:] - s[a:, :-b] + s[:-a, :-b]


def background(power, guard=(3, 3), train=(10, 8)):
    """Estimate the background power around each cell.

    Args:
        power: Map from range_doppler().
        guard: Rows and columns next to the cell that are skipped, so a target does not hide itself.
        train: Rows and columns beyond the guard area that are averaged.

    Returns:
        (average background power, number of cells averaged), both shaped like power.
    """
    outer = (guard[0] + train[0], guard[1] + train[1])
    ones = np.ones_like(power)
    n = box_sum(ones, *outer) - box_sum(ones, *guard)
    noise = (box_sum(power, *outer) - box_sum(power, *guard)) / n
    return noise, n


def cfar_factor(n, pfa=1e-7):
    """Return how far above the background a cell must be to count as a detection.

    Args:
        n: Number of cells used for the background estimate.
        pfa: Accepted chance of a false alarm per cell, for independent noise.
    """
    return n * (pfa ** (-1 / n) - 1)


def cfar(power):
    """Detect objects with a cell-averaging constant false alarm rate (CFAR) detector.

    The threshold follows the local background, so it adapts to changing noise. Neighbouring cells
    above the threshold are merged by keeping only the strongest one.

    Args:
        power: Map from range_doppler().

    Returns:
        List of (range in m, speed in m/s, strength in dB above the background).
    """
    noise, n = background(power)
    hits = power > cfar_factor(n) * noise
    found = []
    for r, d in np.argwhere(hits):                    # keep only local peaks
        rows = slice(max(r - 3, 0), r + 4)
        cols = np.arange(d - 3, d + 4) % N_SYM
        if power[r, d] == power[rows][:, cols].max():
            found.append((r * RANGE_RES, (d - N_SYM // 2) * VEL_RES, 10 * np.log10(power[r, d] / noise[r, d])))
    return found


def main():
    """Run the scene with and without clutter removal, and print the detections next to the truth."""
    h = simulate(np.random.default_rng(7))
    print(f"Range resolution {RANGE_RES:.2f} m, speed resolution {VEL_RES:.2f} m/s")
    for clean in (False, True):
        print(f"\nClutter removal {'ON' if clean else 'OFF'}")
        for r, v, snr in cfar(range_doppler(h, clean)):
            print(f"  range {r:6.1f} m   speed {v:6.1f} m/s   {snr:4.1f} dB above noise")
    print("\nTruth:", ", ".join(f"{n} at {r:.0f} m, {v:.0f} m/s" for n, r, v, _ in TARGETS))


if __name__ == "__main__":
    main()
