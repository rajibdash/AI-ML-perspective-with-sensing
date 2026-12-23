"""Tests for the labs, the experiments and the numbers quoted in the paper.

Run: python -m unittest discover -s tests -v

Author: Rajib Dash
"""
import json
import re
import sys
import unittest
from pathlib import Path

import numpy as np

ROOT = Path(__file__).parent.parent
sys.path.insert(0, str(ROOT / "examples"))
sys.path.insert(0, str(ROOT / "tools"))

import lab1_range_doppler as l1
import lab2_spectrum_sensing as l2
import paper_experiments as pe
from build_pdf import fingerprint


def rng(seed=0):
    """Return a random generator with a fixed seed, so that every test is repeatable."""
    return np.random.default_rng(seed)


class Lab1(unittest.TestCase):
    """Checks the range-Doppler lab against theory, a direct calculation and known targets."""

    def setUp(self):
        """Set the observation length to 64 symbols, because the experiments change it."""
        l1.N_SYM = 64
        l1.VEL_RES = l1.C / l1.FC / (2 * l1.N_SYM * l1.T_SLOT)

    tearDown = setUp

    def test_resolution_matches_theory(self):
        """Range resolution is c / 2B and speed resolution is wavelength / 2T."""
        self.assertAlmostEqual(l1.RANGE_RES, 3e8 / (2 * 98.28e6), places=6)
        self.assertAlmostEqual(l1.VEL_RES, (3e8 / 3.5e9) / (2 * 0.032), places=6)

    def test_box_sum_matches_direct_sum(self):
        """The fast window sum equals a direct sum, also at the edges."""
        x = rng().random((30, 16))
        got = l1.box_sum(x, 2, 3)
        for r, d in [(0, 0), (1, 15), (14, 7), (29, 2)]:
            rows = range(max(r - 2, 0), min(r + 3, 30))
            want = sum(x[i, j % 16] for i in rows for j in range(d - 3, d + 4))
            self.assertAlmostEqual(got[r, d], want, places=9)

    def test_strongest_cell_is_at_the_target(self):
        """A strong object appears at its true range and speed, within one cell."""
        for r, v in [(150, 10), (400, -20), (700, 5)]:
            rd = l1.range_doppler(l1.simulate(rng(), [("t", r, v, 1.0)], []))
            i, j = np.unravel_index(rd.argmax(), rd.shape)
            self.assertLessEqual(abs(i * l1.RANGE_RES - r), l1.RANGE_RES)
            self.assertLessEqual(abs((j - 32) * l1.VEL_RES - v), l1.VEL_RES)

    def test_clutter_removal_cancels_static_echoes(self):
        """Clutter removal lowers static echoes by more than a factor of 1,000."""
        h, _ = pe.scene(rng(), -300, 0, 64, 0)
        zero_speed = l1.range_doppler(h, True)[:, 32].max()
        self.assertLess(zero_speed, 1e-3 * l1.range_doppler(h, False)[:, 32].max())

    def test_demo_finds_both_targets_only_after_cleaning(self):
        """The drone is missed before clutter removal and found after it, without extra detections."""
        h = l1.simulate(rng(7))
        near = lambda hits, r, v: any(abs(a - r) < 3 and abs(b - v) < 1.5 for a, b, _ in hits)
        before, after = l1.cfar(l1.range_doppler(h, False)), l1.cfar(l1.range_doppler(h, True))
        self.assertFalse(near(before, 500, -12))
        self.assertEqual(len(after), 2)
        self.assertTrue(near(after, 500, -12) and near(after, 180, 20))

    def test_noise_alone_rarely_triggers(self):
        """In 60 scenes with noise only, there are at most five false detections."""
        hits = sum(len(l1.cfar(l1.range_doppler(l1.simulate(rng(s), [], [])))) for s in range(60))
        self.assertLessEqual(hits, 5)

    def test_cfar_ignores_overall_scale(self):
        """Multiplying the map by a constant does not change the number of detections."""
        rd = l1.range_doppler(l1.simulate(rng(3)))
        self.assertEqual(len(l1.cfar(rd)), len(l1.cfar(rd * 1000)))

    def test_phase_alignment_restores_the_channel(self):
        """A 4 degree phase error creates false objects, and alignment removes them."""
        clean, drone = pe.scene(rng(4), -31, 12, 64, 0)
        broken, _ = pe.scene(rng(4), -31, 12, 64, 4)
        self.assertGreater(pe.detect(broken, drone, 12, True)[1], 5)
        self.assertEqual(pe.detect(pe.align_phase(broken), drone, 12, True), (True, 0))


class Lab2(unittest.TestCase):
    """Checks the signal generator, the features and the training of the spectrum sensing lab."""

    def test_noise_power_and_snr(self):
        """Noise has a power of 1, and a 3 dB signal adds the expected power."""
        self.assertAlmostEqual(np.mean(np.abs(l2.capture(rng(), 500, None, 0)) ** 2), 1, places=1)
        power = np.mean(np.abs(l2.capture(rng(), 500, 3, 0)) ** 2)
        self.assertAlmostEqual(power, 1 + 10 ** 0.3, delta=0.05)

    def test_prefix_repeats_the_symbol_end(self):
        """The first samples of each symbol equal its last samples."""
        s = l2.ofdm(rng(), 3).reshape(3, l2.N_SYM, -1)
        np.testing.assert_allclose(s[..., :l2.N_CP], s[..., -l2.N_CP:])

    def test_drift_moves_energy_only(self):
        """A 2 dB level change moves the energy by exactly 2 dB and leaves the prefix unchanged."""
        x = l2.capture(rng(), 50, -3)
        shift = l2.features(x * 10 ** (2 / 20)) - l2.features(x)
        np.testing.assert_allclose(shift[:, 0], 2, atol=1e-9)
        np.testing.assert_allclose(shift[:, 1], 0, atol=1e-9)

    def test_training_is_repeatable(self):
        """The same seed gives the same model, and a clear signal scores higher than noise."""
        q = np.array([[0.0, 0.05], [1.0, 0.2]])
        a, b = l2.train(rng(1), 500, 300)(q), l2.train(rng(1), 500, 300)(q)
        np.testing.assert_array_equal(a, b)
        self.assertGreater(a[1], a[0])


class PaperNumbers(unittest.TestCase):
    """The paper must quote exactly what results.json contains."""

    @classmethod
    def setUpClass(cls):
        """Load the stored results and the text of the paper once."""
        cls.res = json.loads((ROOT / "results" / "results.json").read_text())
        cls.paper = (ROOT / "PAPER.md").read_text(encoding="utf-8")

    def test_table_7(self):
        """Table 7 of the paper matches the stored phase error results."""
        rows = {r["phase"]: r for r in self.res["phase"]}
        for p in (0, 1, 2, 4, 8):
            cells = re.search(rf"^\| {p}° \|(.+)\|$", self.paper, re.M)[1].split("|")
            got = [float(c.strip(" %")) for c in cells]
            r = rows[p]
            self.assertEqual(got[0], r["clean"]["found"] / 2)
            self.assertEqual(got[1], r["aligned"]["found"] / 2)
            self.assertAlmostEqual(got[2], r["clean"]["extra"], delta=0.051)
            self.assertAlmostEqual(got[3], r["aligned"]["extra"], delta=0.0051)

    def test_table_8(self):
        """Table 8 of the paper matches the mean and standard deviation of the stored results."""
        spec = self.res["spectrum"]
        for name in spec["seeds"][0]:
            title = name[0].upper() + name[1:]
            cells = re.search(rf"^\| {title} \|(.*±.*)\|$", self.paper, re.M)[1].replace("*", "").split("|")
            pick = [("pd", 0), ("pd", 1), ("pfa", 2), ("pfa", 4), ("pfa", 5)]
            for cell, (kind, i) in zip(cells, pick, strict=True):
                v = 100 * np.array([s[name][kind][i] for s in spec["seeds"]])
                self.assertEqual(cell.strip(), f"{v.mean():.1f} ± {v.std(ddof=1):.1f}")

    def test_table_10(self):
        """Table 10 of the paper matches the ten stored agent runs."""
        runs = json.loads((ROOT / "results" / "ops_summary.json").read_text())["runs"]
        for phase in runs[0]["phases"]:
            cells = re.search(rf"^\| {re.escape(phase)} \|(.*±.*)\|$", self.paper, re.M)[1].split("|")
            for cell, key in zip(cells, ("alone_false_alarm", "agent_false_alarm", "alone_detection", "agent_detection"), strict=True):
                v = [r["phases"][phase][key] for r in runs]
                want = "Suspended" if None in v else f"{100 * np.mean(v):.1f} ± {100 * np.std(v, ddof=1):.1f}"
                self.assertEqual(cell.strip(), want)

    def test_pdf_is_up_to_date(self):
        """PAPER.pdf was built from the present PAPER.md and figures. If not, run tools/build_pdf.py."""
        self.assertIn(fingerprint().encode(), (ROOT / "PAPER.pdf").read_bytes())

    def test_headline_counts(self):
        """The counts quoted in section 7.1 match the stored results."""
        at31 = next(r for r in self.res["snr"] if r["snr"] == -31)
        self.assertEqual((at31["clean"]["found"], at31["raw"]["found"]), (200, 102))
        self.assertEqual(self.res["masking"], {"near": [0, 138], "far": [155, 162]})
        for text in ("**200 of 200**", "**102 of 200**", "**0 of 138**", "**155 of 162**"):
            self.assertIn(text, self.paper)
        speed = {(r["n_sym"], r["speed"]): r["clean"]["found"] / 2 for r in self.res["speed"]}
        self.assertEqual([speed[m, 0.5] for m in (32, 64, 128)], [0, 13, 100])
        self.assertEqual([speed[m, 0] for m in (32, 64, 128)], [0, 0, 0])

    def test_experiment_code_reproduces_a_stored_point(self):
        """Computing one stored point again from scratch gives the identical result."""
        i = pe.PHASE_DEG.index(2)
        _, got = pe.radar_point(("phase", i, -31, 12, 64, 2))
        self.assertEqual(got, self.res["phase"][i])


if __name__ == "__main__":
    unittest.main()
