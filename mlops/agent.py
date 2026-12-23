"""Operations agent: watches a deployed detector and keeps it trustworthy.

The agent repeats three steps: observe, decide, act. Its rules are explicit code, not a language
model, so each decision can be explained and tested. It never sees the true labels. It judges the
detectors on idle captures, which are recorded while the channel is known to be silent.

Author: Rajib Dash
"""
from dataclasses import asdict, dataclass

import numpy as np

from .model import TARGET_FALSE_ALARM, l2, train_model, validate


@dataclass
class Policy:
    """Limits that control the agent. Change these values, not the code.

    Attributes:
        max_false_alarm: Highest acceptable share of idle captures reported as signals.
        max_shift_db: Level change that triggers a recalibration.
        shadow_cycles: Healthy cycles a new model needs in shadow mode before it goes live.
        min_agreement: Lowest acceptable agreement between a shadow model and the classical detector.
        max_retrains: Limit on automatic retraining, so that a fault cannot cause an endless loop.
    """
    max_false_alarm: float = 0.125
    max_shift_db: float = 0.5
    shadow_cycles: int = 3
    min_agreement: float = 0.8
    max_retrains: int = 3


@dataclass
class Observation:
    """What the agent measured in one cycle.

    Attributes:
        valid: False if the receiver delivered unusable samples.
        level_db: Average idle energy.
        spread_db: Estimated level variation between captures (plus or minus).
        live_false_alarm: False alarm share of the live model with the present correction.
        recalibrated_false_alarm: The same share if the correction were updated now.
        classical_false_alarm: False alarm share of the classical detector.
    """
    valid: bool
    level_db: float = 0.0
    spread_db: float = 0.0
    live_false_alarm: float = 0.0
    recalibrated_false_alarm: float = 0.0
    classical_false_alarm: float = 0.0


class SensingAgent:
    """Runs the live detector and changes how it is operated when conditions change.

    Modes:
        learned: The live model from the catalog makes the decisions.
        classical: The prefix detector makes them, because the live model is not reliable.
        suspended: No decisions are made, because no detector can be trusted.
    """

    def __init__(self, catalog, policy=None, approve=lambda model: True):
        """Prepare the agent.

        Args:
            catalog: Catalog that already contains a live model.
            policy: Limits to apply. Defaults to Policy().
            approve: Called with a model before it goes live. Return False to keep it in shadow
                mode. Connect this to a person if releases need human approval.
        """
        if catalog.live() is None:
            raise ValueError("the catalog needs a live model")
        self.catalog, self.policy, self.approve = catalog, policy or Policy(), approve
        self.mode, self.offset_db = "learned", 0.0
        self.healthy_shadow_cycles, self.retrains, self.log = 0, 0, []
        quiet = l2.features(l2.capture(np.random.default_rng([9, 0]), 10000))
        self.classical_threshold = float(np.quantile(quiet[:, 1], 1 - TARGET_FALSE_ALARM))

    def classical(self, features):
        """Decide with the prefix detector only. It does not depend on the receiver level."""
        return features[:, 1] > self.classical_threshold

    def observe(self, idle):
        """Measure the health of the receiver and of both detectors.

        Args:
            idle: Complex samples, one row per capture, recorded while nobody transmits.

        Returns:
            An Observation.
        """
        power = np.mean(np.abs(idle) ** 2, axis=1)
        if not np.all(np.isfinite(power)) or np.any(power <= 0):
            return Observation(valid=False)
        f, live = l2.features(idle), self.catalog.live()
        level = float(f[:, 0].mean())
        return Observation(True, level, float(f[:, 0].std() * np.sqrt(3)),       # uniform spread
                           float(live.flag(f, self.offset_db).mean()),
                           float(live.flag(f, level - live.reference_level_db).mean()),
                           float(self.classical(f).mean()))

    def decide(self, obs):
        """Choose one action. This method only decides and changes nothing.

        The rules run from most to least severe:
            1. Nothing can be trusted: suspend.
            2. Trust has returned: resume.
            3. The level moved and a new correction is enough: recalibrate.
            4. The live model is unreliable: fall back to the classical detector.
            5. A replacement is needed: retrain, or continue the shadow test.
            6. Otherwise: none.

        Returns:
            (action, reason), both as text.
        """
        p, live = self.policy, self.catalog.live()
        if not obs.valid:
            return "suspend", "the receiver delivers unusable samples"
        if obs.classical_false_alarm > p.max_false_alarm:
            return "suspend", f"even the classical detector has {obs.classical_false_alarm:.0%} false alarms"
        if self.mode == "suspended":
            return "resume", "the classical detector is reliable again"
        shift = obs.level_db - live.reference_level_db - self.offset_db
        fixable = obs.recalibrated_false_alarm <= p.max_false_alarm
        if abs(shift) > p.max_shift_db and (fixable or self.mode == "classical"):
            return "recalibrate", f"the level moved by {shift:+.1f} dB"
        if self.mode == "learned" and obs.live_false_alarm > p.max_false_alarm:
            return "fall back", f"the live model has {obs.live_false_alarm:.0%} false alarms"
        if self.catalog.find("shadow"):
            return "shadow test", "a new model is being compared"
        if self.mode == "classical" and obs.live_false_alarm <= TARGET_FALSE_ALARM * 1.5:
            return "return to model", "the live model is reliable again"
        if self.mode == "classical" and self.retrains < p.max_retrains:
            return "retrain", f"the level now varies by ±{obs.spread_db:.1f} dB"
        return "none", "healthy" if self.mode == "learned" else "waiting for a person"

    def act(self, action, obs, idle, traffic):
        """Carry out the chosen action.

        Args:
            action: Name returned by decide().
            obs: The current Observation.
            idle, traffic: Features of the idle and the normal captures of this cycle.

        Returns:
            Extra detail for the log, or an empty text.
        """
        live = self.catalog.live()
        if action == "suspend":
            self.mode, self.healthy_shadow_cycles = "suspended", 0
        elif action in ("resume", "fall back"):
            self.mode = "classical"
        elif action == "return to model":
            self.mode = "learned"
        elif action == "recalibrate":
            self.offset_db = obs.level_db - live.reference_level_db
        elif action == "retrain":
            return self.retrain(obs)
        elif action == "shadow test":
            return self.shadow_test(idle, traffic)
        return ""

    def retrain(self, obs):
        """Train for the level variation now seen, validate, and start a shadow test if it passes."""
        self.retrains += 1
        version = f"v{len(self.catalog.models) + 1}"
        spread = float(np.ceil(max(obs.spread_db, 1.0)))
        model = train_model(version, spread, seed=len(self.catalog.models) + 1)
        passed = validate(model)
        self.catalog.add(model)
        if not passed:
            return f"{version} rejected: {model.metrics['failed_gates']}"
        self.catalog.move(version, "shadow")
        self.healthy_shadow_cycles = 0
        return f"{version} trained for ±{spread:.0f} dB and validated, now in shadow mode"

    def shadow_test(self, idle, traffic):
        """Compare the shadow model with the classical detector, then promote or reject it.

        The shadow model sees the same data as the live system, but its decisions are not used.
        """
        model, p = self.catalog.find("shadow"), self.policy
        offset = self.offset_db
        false_alarm = model.flag(idle, offset).mean()
        agreement = np.mean(model.flag(traffic, offset) == self.classical(traffic))
        detail = f"{model.version}: {false_alarm:.0%} false alarms, {agreement:.0%} agreement"
        if false_alarm > p.max_false_alarm or agreement < p.min_agreement:
            self.catalog.move(model.version, "rejected")
            return detail + ", rejected"
        self.healthy_shadow_cycles += 1
        if self.healthy_shadow_cycles < p.shadow_cycles:
            return detail
        if not self.approve(model):
            return detail + ", waiting for approval"
        self.catalog.move(model.version, "live")
        self.mode = "learned"
        return detail + ", promoted to live"

    def step(self, idle, traffic):
        """Run one full cycle: observe, decide, act, then classify the traffic.

        Args:
            idle: Captures recorded in known silent periods.
            traffic: Captures to classify.

        Returns:
            One True (signal) or False (free) per traffic capture, or None while suspended.
        """
        obs = self.observe(idle)
        action, reason = self.decide(obs)
        f_idle = l2.features(idle) if obs.valid else None
        f_traffic = l2.features(traffic) if obs.valid else None
        detail = self.act(action, obs, f_idle, f_traffic)
        self.log.append({"cycle": len(self.log) + 1, "action": action, "reason": reason, "detail": detail,
                         "mode": self.mode, "model": self.catalog.live().version,
                         "offset_db": round(self.offset_db, 2), "observation": asdict(obs)})
        if self.mode == "suspended":
            return None
        if self.mode == "classical":
            return self.classical(f_traffic)
        return self.catalog.live().flag(f_traffic, self.offset_db)
