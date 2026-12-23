"""Train, describe and validate the learned signal detector.

A model here is a small, readable record: weights, scaling, threshold and the conditions it was
trained for. Nothing is hidden in a binary file, so each released model can be inspected.

Author: Rajib Dash
"""
import hashlib
import json
from dataclasses import asdict, dataclass, field

import numpy as np

from . import ROOT  # noqa: F401  (makes examples/ importable)
import lab2_spectrum_sensing as l2

TARGET_FALSE_ALARM = l2.PFA
FEATURES = {"energy": 0, "prefix": 1}      # column of each input in lab 2's feature table


@dataclass
class Model:
    """A signal detector together with everything needed to reproduce and judge it.

    Attributes:
        version: Name shown in the catalog, such as "v1".
        inputs: Features the model uses, chosen from FEATURES.
        weights: One weight per input, followed by the bias.
        mean, std: Scaling applied to each input before weighting.
        threshold: Scores above this value are reported as "signal".
        reference_level_db: Average idle energy the model was calibrated for.
        trained_spread_db: Largest level change per capture seen in training (plus or minus).
        seed: Random seed of the training data, so that training can be repeated.
        metrics: Results of the validation step.
        stage: Position in the life cycle: candidate, rejected, shadow, live or retired.
    """
    version: str
    inputs: list
    weights: list
    mean: list
    std: list
    threshold: float
    reference_level_db: float
    trained_spread_db: float
    seed: int
    metrics: dict = field(default_factory=dict)
    stage: str = "candidate"

    def score(self, features, offset_db=0.0):
        """Rate how signal-like each capture is.

        Args:
            features: Array with one row per capture and the columns [energy, prefix].
            offset_db: Known receiver drift, subtracted from the energy before scoring.

        Returns:
            One number per capture. Higher means more likely to contain a signal.
        """
        x = features - np.array([offset_db, 0.0])
        x = x[:, [FEATURES[name] for name in self.inputs]]
        return np.c_[(x - self.mean) / self.std, np.ones(len(x))] @ np.array(self.weights)

    def flag(self, features, offset_db=0.0):
        """Decide "signal" (True) or "free" (False) for each capture. Arguments as in score()."""
        return self.score(features, offset_db) > self.threshold

    def fingerprint(self):
        """Return a short hash of the parameters, used to prove which model is running."""
        fixed = {k: v for k, v in asdict(self).items() if k not in ("stage", "metrics")}
        return hashlib.sha256(json.dumps(fixed, sort_keys=True).encode()).hexdigest()[:12]


def train_model(version, spread_db, seed, inputs=("energy", "prefix"), n=2000, steps=2000, rate=0.5):
    """Train a detector on simulated captures and set its threshold.

    Args:
        version: Name for the new model.
        spread_db: Level variation to train for. A wider value gives a more robust model.
        seed: Random seed for the training data.
        inputs: Features to use.
        n: Number of noise captures and of signal captures.
        steps, rate: Length and step size of the gradient descent.

    Returns:
        A Model in stage "candidate". It must pass validate() before it is used.
    """
    rng = np.random.default_rng([7, seed])
    noise = l2.features(l2.capture(rng, n, None, spread_db))
    signal = l2.features(l2.capture(rng, n, rng.uniform(-12, 0, n), spread_db))
    x = np.vstack([noise, signal])[:, [FEATURES[name] for name in inputs]]
    y = np.r_[np.zeros(n), np.ones(n)]
    mean, std = x.mean(0), x.std(0)
    z, w = np.c_[(x - mean) / std, np.ones(2 * n)], np.zeros(len(inputs) + 1)
    for _ in range(steps):
        w -= rate * z.T @ (1 / (1 + np.exp(-z @ w)) - y) / len(y)
    model = Model(version, list(inputs), w.tolist(), mean.tolist(), std.tolist(), 0.0, 0.0, float(spread_db), seed)
    calibration = l2.features(l2.capture(rng, 10000, None, spread_db))      # not used for training
    model.threshold = float(np.quantile(model.score(calibration), 1 - TARGET_FALSE_ALARM))
    model.reference_level_db = float(calibration[:, 0].mean())
    return model


def validate(model, seed=1000, n=4000):
    """Test a model on new data and decide whether it may be released.

    The gates follow requirement R5 of the paper: test under drift before release. Drift is
    tested with the recalibration that the agent performs in operation. The false alarm rate
    without it is recorded too, because it shows how much the model depends on that step.

    Args:
        model: The candidate. Its metrics and stage are updated.
        seed: Random seed of the validation data. Keep it different from training seeds.
        n: Number of captures per test.

    Returns:
        True if every gate is passed. Otherwise False, and the stage becomes "rejected".
    """
    rng = np.random.default_rng([8, seed])
    spread = model.trained_spread_db
    noise = l2.features(l2.capture(rng, n, None, spread))
    drifted = noise + np.array([2.0, 0.0])
    offset = drifted[:200, 0].mean() - model.reference_level_db
    signal = l2.features(l2.capture(rng, n, -6, spread))
    m = {"false_alarm": float(model.flag(noise).mean()),
         "false_alarm_drift_2db": float(model.flag(drifted).mean()),
         "false_alarm_drift_2db_recalibrated": float(model.flag(drifted, offset).mean()),
         "detection_minus_6db": float(model.flag(signal).mean())}
    gates = {"false_alarm": m["false_alarm"] <= 0.08,
             "false_alarm_drift_2db_recalibrated": m["false_alarm_drift_2db_recalibrated"] <= 0.08,
             "detection_minus_6db": m["detection_minus_6db"] >= 0.95}
    passed = all(gates.values())
    model.metrics = {**m, "failed_gates": [k for k, ok in gates.items() if not ok]}
    if not passed:
        model.stage = "rejected"
    return passed
