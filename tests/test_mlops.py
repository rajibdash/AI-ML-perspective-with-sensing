"""Tests for the operations code: model, catalog, agent and sensing service.

Run: python -m unittest discover -s tests -v

Author: Rajib Dash
"""
import ast
import json
import sys
import tempfile
import unittest
from datetime import datetime, timedelta, timezone
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))

from mlops.agent import Observation, Policy, SensingAgent
from mlops.catalog import Catalog
from mlops.model import l2, train_model, validate
from mlops.run_demo import site_captures
from mlops.service import Permission, SensingError, SensingService, l1, process_echoes

T0 = datetime(2027, 1, 10, 9, 0, tzinfo=timezone.utc)


class WithCatalog(unittest.TestCase):
    """Base class that gives each test a temporary catalog with one live model."""

    @classmethod
    def setUpClass(cls):
        """Train one model and share it, because training takes the most time."""
        cls.trained = train_model("v1", 1.0, seed=2)
        cls.passed = validate(cls.trained)

    def setUp(self):
        """Create a fresh catalog and put a copy of the shared model live."""
        self.folder = tempfile.TemporaryDirectory()
        self.addCleanup(self.folder.cleanup)
        self.path = Path(self.folder.name) / "catalog.json"
        self.catalog = Catalog(self.path)
        self.model = self.copy("v1")
        self.catalog.add(self.model)
        self.catalog.move("v1", "shadow")
        self.catalog.move("v1", "live")

    def copy(self, version):
        """Return a new candidate with the shared model's parameters and another version name."""
        return type(self.trained)(**{**vars(self.trained), "version": version, "stage": "candidate"})


class ModelTests(WithCatalog):
    """Checks training, the release gates and the effect of recalibration."""

    def test_good_model_passes_the_gates(self):
        """The two-input model meets every release gate."""
        self.assertTrue(self.passed)
        self.assertEqual(self.trained.metrics["failed_gates"], [])

    def test_energy_only_model_is_rejected(self):
        """A model that uses energy alone misses too many signals."""
        weak = train_model("weak", 1.0, seed=1, inputs=("energy",), steps=500)
        self.assertFalse(validate(weak))
        self.assertEqual(weak.stage, "rejected")

    def test_offset_cancels_a_known_drift(self):
        """Correcting for a drift gives the same scores as having no drift."""
        f = np.array([[0.1, 0.05], [0.8, 0.2]])
        np.testing.assert_allclose(self.model.score(f), self.model.score(f + [2, 0], 2.0))


class CatalogTests(WithCatalog):
    """Checks that the catalog protects the release process."""

    def test_stages_cannot_be_skipped(self):
        """A candidate must pass through shadow mode before it goes live."""
        self.catalog.add(self.copy("v2"))
        with self.assertRaises(ValueError):
            self.catalog.move("v2", "live")

    def test_only_one_model_is_live(self):
        """Promoting a model retires the previous one."""
        self.catalog.add(self.copy("v2"))
        self.catalog.move("v2", "shadow")
        self.catalog.move("v2", "live")
        self.assertEqual([m.stage for m in self.catalog.models.values()], ["retired", "live"])

    def test_versions_are_never_overwritten(self):
        """Adding an existing version is refused."""
        with self.assertRaises(ValueError):
            self.catalog.add(self.copy("v1"))

    def test_reload_and_tamper_detection(self):
        """A saved catalog loads again, and a manual change to a model is noticed."""
        self.assertEqual(Catalog(self.path).live().fingerprint(), self.model.fingerprint())
        data = json.loads(self.path.read_text())
        data["models"][0]["threshold"] += 1
        self.path.write_text(json.dumps(data))
        with self.assertRaises(ValueError):
            Catalog(self.path)


class AgentTests(WithCatalog):
    """Checks each decision rule and the complete recovery path."""

    def cycle(self, agent, seed, level=0, spread=1, tone=0.0):
        """Run one agent cycle on simulated captures and return (flags, truth)."""
        rng = np.random.default_rng(seed)
        idle, _ = site_captures(rng, 200, level, spread, tone, 0)
        traffic, truth = site_captures(rng, 400, level, spread, tone, 0.5)
        return agent.step(idle, traffic), truth

    def test_healthy_system_is_left_alone(self):
        """Without a problem, the agent does nothing."""
        agent = SensingAgent(self.catalog)
        self.cycle(agent, 1)
        self.assertEqual((agent.log[-1]["action"], agent.mode), ("none", "learned"))

    def test_level_shift_is_recalibrated(self):
        """A 2 dB shift is corrected in the same cycle and false alarms stay low."""
        agent = SensingAgent(self.catalog)
        flags, truth = self.cycle(agent, 2, level=2)
        self.assertEqual(agent.log[-1]["action"], "recalibrate")
        self.assertAlmostEqual(agent.offset_db, 2, delta=0.2)
        self.assertLess(flags[~truth].mean(), 0.12)

    def test_unstable_level_leads_to_a_new_live_model(self):
        """The agent falls back, retrains, tests in shadow mode and promotes the new model."""
        agent = SensingAgent(self.catalog)
        for seed in range(6):
            self.cycle(agent, 10 + seed, spread=4)
        self.assertEqual([e["action"] for e in agent.log][:5],
                         ["fall back", "retrain", "shadow test", "shadow test", "shadow test"])
        self.assertEqual((self.catalog.live().version, agent.mode), ("v2", "learned"))

    def test_person_can_block_a_release(self):
        """Without approval, the new model stays in shadow mode."""
        agent = SensingAgent(self.catalog, approve=lambda model: False)
        for seed in range(6):
            self.cycle(agent, 10 + seed, spread=4)
        self.assertEqual((self.catalog.live().version, agent.mode), ("v1", "classical"))

    def test_interference_suspends_and_then_resumes(self):
        """No decisions are made while no detector can be trusted."""
        agent = SensingAgent(self.catalog)
        self.assertIsNone(self.cycle(agent, 3, tone=1.0)[0])
        self.assertIsNotNone(self.cycle(agent, 4)[0])
        self.assertEqual([e["action"] for e in agent.log], ["suspend", "resume"])

    def test_broken_receiver_suspends(self):
        """Samples that are not numbers never reach a detector."""
        agent = SensingAgent(self.catalog)
        bad = np.full((5, l2.N_SYM * (l2.N_FFT + l2.N_CP)), np.nan, complex)
        self.assertIsNone(agent.step(bad, bad))

    def test_retraining_is_limited(self):
        """After the permitted number of attempts, the agent waits for a person."""
        agent = SensingAgent(self.catalog, Policy(max_retrains=0))
        agent.mode = "classical"
        bad = Observation(True, 0, 4, 0.3, 0.3, 0.05)
        self.assertEqual(agent.decide(bad), ("none", "waiting for a person"))


class ServiceTests(unittest.TestCase):
    """Checks permissions, notifications and fault reports of the sensing service."""

    def setUp(self):
        """Create a service with one application that may sense from 300 to 700 m."""
        l1.N_SYM = 64
        l1.VEL_RES = l1.C / l1.FC / (2 * l1.N_SYM * l1.T_SLOT)
        self.service = SensingService({"app": Permission({"OBJECT_DETECTION"}, 300, 700, T0, T0 + timedelta(hours=8))})
        self.inbox = []
        self.drone = l1.simulate(np.random.default_rng(7))
        self.empty = l1.simulate(np.random.default_rng(1), [])

    def request(self, mode="EVENT", **changes):
        """Return a valid request with optional changes."""
        return {"afId": "app", "sensingType": "OBJECT_DETECTION", "targetArea": {"minM": 400, "maxM": 600},
                "timeWindow": {"start": T0.isoformat(), "end": (T0 + timedelta(hours=1)).isoformat()},
                "reporting": {"mode": mode}, **changes}

    def test_refusals_are_logged(self):
        """Unknown applications, forbidden requests and incomplete requests are refused and logged."""
        bad = [self.request(afId="other"), self.request(sensingType="OBJECT_TRACKING"),
               self.request(targetArea={"minM": 0, "maxM": 600}), self.request(targetArea={"minM": 600, "maxM": 400}),
               self.request(timeWindow={"start": T0.isoformat(), "end": (T0 + timedelta(days=2)).isoformat()}),
               self.request(timeWindow={"start": "2027-01-10T09:00", "end": "2027-01-10T10:00"}),
               self.request(mode="OTHER"), {"afId": "app"}, None]
        for request in bad:
            with self.assertRaises(SensingError):
                self.service.subscribe(request, self.inbox.append)
        self.assertEqual([a["accepted"] for a in self.service.audit], [False] * len(bad))

    def test_event_is_sent_once_on_entry(self):
        """An object that stays in the area causes one alert, and the car outside causes none."""
        self.service.subscribe(self.request(), self.inbox.append)
        for i, h in enumerate((self.empty, self.drone, self.drone)):
            self.service.process(h, T0 + timedelta(seconds=i))
        self.assertEqual(len(self.inbox), 1)
        self.assertEqual([o["rangeM"] for o in self.inbox[0]["objects"]], [500.6])

    def test_periodic_result_can_be_empty(self):
        """"Nothing detected" is a valid result."""
        self.service.subscribe(self.request("PERIODIC"), self.inbox.append)
        self.service.process(self.empty, T0)
        self.assertEqual((self.inbox[0]["type"], self.inbox[0]["objects"]), ("RESULT", []))

    def test_fault_is_reported_and_object_is_announced_again(self):
        """A failure is not silent, and an object still present afterwards is reported again."""
        self.service.subscribe(self.request(), self.inbox.append)
        for i, h in enumerate((self.drone, np.full_like(self.drone, np.nan), self.drone)):
            self.service.process(h, T0 + timedelta(seconds=i))
        self.assertEqual([m.get("status", "RESULT") for m in self.inbox], ["RESULT", "SENSOR_FAULT", "OK", "RESULT"])

    def test_missing_echo_is_a_fault(self):
        """Pure noise means that the fixed reflectors have disappeared."""
        noise = l1.simulate(np.random.default_rng(2), [], [])
        self.assertEqual(process_echoes(noise)[1]["status"], "SENSOR_FAULT")

    def test_no_messages_outside_window_or_after_cancelling(self):
        """The service stays silent when the time window is over or the subscription ends."""
        sub = self.service.subscribe(self.request("PERIODIC"), self.inbox.append)
        self.service.process(self.drone, T0 + timedelta(hours=2))
        self.service.unsubscribe(sub)
        self.service.process(self.drone, T0)
        self.assertEqual(self.inbox, [])


class Documentation(unittest.TestCase):
    """Checks that the source code stays documented."""

    def test_everything_has_a_description_and_author(self):
        """Every module names its author, and every class, function and method has a docstring."""
        for path in [p for d in ("examples", "mlops", "tests", "tools") for p in (ROOT / d).glob("*.py")]:
            tree = ast.parse(path.read_text(encoding="utf-8"))
            self.assertIn("Author: Rajib Dash", ast.get_docstring(tree) or "", path.name)
            for node in ast.walk(tree):
                if isinstance(node, (ast.FunctionDef, ast.ClassDef)):
                    self.assertTrue(ast.get_docstring(node), f"{path.name}: {node.name}")


if __name__ == "__main__":
    unittest.main()
