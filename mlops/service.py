"""Mock sensing service: the subscribe and notify contract of section 3 of the guide.

It imitates the role of the SenF in 3GPP TS 23.137 for one simulated radio site. It is a teaching
model, not an implementation of the standard. It is simplified in two ways: an area is a distance
interval instead of a map shape, and results carry distance and radial speed instead of coordinates.

Author: Rajib Dash
"""
import itertools
from dataclasses import dataclass
from datetime import datetime

import numpy as np

from . import ROOT  # noqa: F401  (makes examples/ importable)
import lab1_range_doppler as l1
from paper_experiments import align_phase


class SensingError(Exception):
    """Raised when a request is refused. The message holds the cause."""


@dataclass
class Permission:
    """What one application may sense.

    Attributes:
        types: Allowed sensing types, such as {"OBJECT_DETECTION"}.
        min_m, max_m: Allowed distance interval in metres.
        start, end: Allowed time period, with time zone.
    """
    types: set
    min_m: float
    max_m: float
    start: datetime
    end: datetime


def process_echoes(h):
    """Turn channel estimates of one site into moving objects, and judge the sensor's health.

    The phase is aligned before clutter removal, as section 7.2 of the paper recommends.

    Args:
        h: Complex channel estimates with one row per subcarrier and one column per symbol.

    Returns:
        (objects, health). Objects is a list of (range in m, speed in m/s, strength in dB).
        Health holds "status" (OK or SENSOR_FAULT) and the measured phase error in degrees.
        Object list is empty when there is a fault.
    """
    if h.shape != (l1.N_SC, l1.N_SYM) or not np.all(np.isfinite(h)):
        return [], {"status": "SENSOR_FAULT", "phaseErrorDeg": None}
    fixed = align_phase(h)
    # Fixed buildings must be visible. Without them there is no echo path or no phase reference.
    static = np.sum(np.abs(fixed.mean(axis=1)) ** 2) / np.sum(np.mean(np.abs(fixed) ** 2, axis=1))
    if static < 0.1:
        return [], {"status": "SENSOR_FAULT", "phaseErrorDeg": None}
    phase = np.angle(np.sum(h * fixed.conj(), axis=0))
    phase_error = float(np.rad2deg(np.angle(np.exp(1j * phase) / np.mean(np.exp(1j * phase))).std()))
    return l1.cfar(l1.range_doppler(fixed)), {"status": "OK", "phaseErrorDeg": round(phase_error, 2)}


class SensingService:
    """Accepts subscriptions, checks permissions and notifies applications of results."""

    def __init__(self, permissions):
        """Create the service.

        Args:
            permissions: Dictionary from application ID to its Permission.
        """
        self.permissions, self.subscriptions = permissions, {}
        self.ids, self.reports = itertools.count(1), itertools.count(1)
        self.audit = []

    def authorize(self, request):
        """Check the application first, then this request. Raises SensingError on refusal."""
        rule = self.permissions.get(request["afId"])
        if rule is None:
            raise SensingError("application is not authorized for sensing")
        area, window = request["targetArea"], request["timeWindow"]
        start, end = (datetime.fromisoformat(window[k]) for k in ("start", "end"))
        if request["sensingType"] not in rule.types:
            raise SensingError("sensing type is not allowed")
        if not rule.min_m <= area["minM"] < area["maxM"] <= rule.max_m:
            raise SensingError("area is not allowed")
        if start.tzinfo is None or end.tzinfo is None:
            raise SensingError("times need a time zone")
        if not rule.start <= start < end <= rule.end:
            raise SensingError("time window is not allowed")
        if request["reporting"]["mode"] not in ("PERIODIC", "EVENT"):
            raise SensingError("reporting mode is not supported")

    def subscribe(self, request, notify):
        """Start a sensing service.

        Args:
            request: Dictionary with the fields shown in section 3.1 of the guide.
            notify: Function that receives each notification as a dictionary.

        Returns:
            The subscription ID. Every attempt, accepted or refused, is written to the audit log.
        """
        try:
            try:
                self.authorize(request)
            except (KeyError, TypeError, ValueError) as error:
                raise SensingError(f"invalid request: {error}") from error
        except SensingError as error:
            app = request.get("afId") if isinstance(request, dict) else None
            self.audit.append({"afId": app, "accepted": False, "cause": str(error)})
            raise
        sub_id = f"s-{next(self.ids)}"
        self.subscriptions[sub_id] = {"request": request, "notify": notify, "status": "OK", "inside": False}
        self.audit.append({"afId": request["afId"], "accepted": True, "cause": sub_id})
        return sub_id

    def unsubscribe(self, sub_id):
        """Stop a sensing service. Raises SensingError if the ID is unknown."""
        if self.subscriptions.pop(sub_id, None) is None:
            raise SensingError("unknown subscription")

    def process(self, h, now):
        """Handle one observation of the site and notify every matching subscription.

        A periodic subscription always gets a result, even an empty one. An event subscription is
        told when an object enters the area. Both are told when the sensor fails or recovers, so
        that silence never hides a fault.

        Args:
            h: Channel estimates, as in process_echoes().
            now: Time of the observation, with time zone.
        """
        objects, health = process_echoes(h)
        for sub in list(self.subscriptions.values()):
            req = sub["request"]
            start, end = (datetime.fromisoformat(req["timeWindow"][k]) for k in ("start", "end"))
            if not start <= now <= end:
                continue
            if health["status"] != sub["status"]:
                sub["status"], sub["inside"] = health["status"], False      # report objects again later
                sub["notify"]({"type": "STATUS", **health})
            if health["status"] != "OK":
                continue
            area = req["targetArea"]
            seen = [o for o in objects if area["minM"] <= o[0] <= area["maxM"]]
            entered, sub["inside"] = bool(seen) and not sub["inside"], bool(seen)
            if req["reporting"]["mode"] == "PERIODIC" or entered:
                sub["notify"]({"type": "RESULT", "reportId": f"r-{next(self.reports)}",
                               "objects": [{"rangeM": round(float(r), 1), "radialSpeedMps": round(float(v), 1),
                                            "detectedAt": now.isoformat()} for r, v, _ in seen]})
