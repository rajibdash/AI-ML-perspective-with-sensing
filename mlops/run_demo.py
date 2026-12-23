"""Demonstration: one detector's life through drift, instability and interference.

Run: python -m mlops.run_demo
It writes results/catalog.json, results/ops_log.json and figures/ops-timeline.png.

Author: Rajib Dash
"""
import json
from datetime import datetime, timedelta, timezone

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

from . import ROOT
from .agent import SensingAgent
from .catalog import Catalog
from .model import l2, train_model, validate
from .service import Permission, SensingError, SensingService
import lab1_range_doppler as l1

# name, cycles, level [dB], spread [±dB], amplitude of an interfering tone
PHASES = [("Normal", 5, 0, 1, 0), ("Level +2 dB", 5, 2, 1, 0), ("Unstable level", 8, 2, 4, 0),
          ("Interference", 4, 2, 4, 1.0), ("Recovered", 6, 2, 4, 0)]


def site_captures(rng, n, level, spread, tone, busy):
    """Simulate captures of the radio site.

    Args:
        rng: Random generator.
        n: Number of captures.
        level: Receiver level compared with the calibrated state, in dB.
        spread: Level variation between captures, plus or minus dB.
        tone: Amplitude of a constant interfering tone. Zero means none.
        busy: Share of the captures that contain a signal, at -9 to 0 dB SNR.

    Returns:
        (samples, truth). Truth is only used to score the demo and is never shown to the agent.
    """
    k = int(round(n * busy))
    parts = [l2.capture(rng, n - k, None, 0)]
    if k:
        parts.append(l2.capture(rng, k, rng.uniform(-9, 0, k), 0))
    x = np.concatenate(parts)
    x = x + tone * np.exp(2j * np.pi * 5 / l2.N_FFT * np.arange(x.shape[1]))
    x = x * 10 ** ((level + rng.uniform(-spread, spread, (n, 1))) / 20)
    return x, np.arange(n) >= n - k


def release_first_model(catalog):
    """Show the release gates: reject an energy-only model, then release the first good one."""
    weak = train_model("v1", 1.0, seed=1, inputs=("energy",))
    print("v1 (energy only):", "passed" if validate(weak) else f"rejected, failed {weak.metrics['failed_gates']}")
    catalog.add(weak)
    good = train_model("v2", 1.0, seed=2)
    if not validate(good):
        raise RuntimeError("the first model did not pass validation")
    print("v2 (energy and prefix): passed")
    catalog.add(good)
    catalog.move("v2", "shadow")
    catalog.move("v2", "live")


def run_agent(catalog, seed=3):
    """Run all phases with the agent, next to the same first model without any supervision.

    Returns:
        (agent, rows). Each row holds the true false alarm and detection rates of one cycle.
    """
    rng, agent, frozen, rows = np.random.default_rng(seed), SensingAgent(catalog), catalog.live(), []
    for phase, cycles, *condition in PHASES:
        for _ in range(cycles):
            idle, _ = site_captures(rng, 200, *condition, busy=0)
            traffic, truth = site_captures(rng, 800, *condition, busy=0.5)
            flags = agent.step(idle, traffic)
            alone = frozen.flag(l2.features(traffic))
            row = {"phase": phase, "alone_false_alarm": float(alone[~truth].mean()),
                   "alone_detection": float(alone[truth].mean()), "agent_false_alarm": None, "agent_detection": None}
            if flags is not None:
                row.update(agent_false_alarm=float(flags[~truth].mean()), agent_detection=float(flags[truth].mean()))
            rows.append(row)
            e = agent.log[-1]
            if e["action"] != "none":
                print(f"  cycle {e['cycle']:>2} {phase:<15} {e['action']:<15} {e['reason']}" + (f" | {e['detail']}" if e["detail"] else ""))
    return agent, rows


def plot(rows, log):
    """Draw false alarms per cycle with and without the agent, and mark what the agent did."""
    fig, ax = plt.subplots(figsize=(8.4, 4.2), layout="constrained")
    x = np.arange(1, len(rows) + 1)
    with_agent = [np.nan if r["agent_false_alarm"] is None else 100 * r["agent_false_alarm"] for r in rows]
    ax.plot(x, [100 * r["alone_false_alarm"] for r in rows], color="#f47230", marker="s", markersize=5, linewidth=2, label="Same first model, unsupervised")
    ax.plot(x, with_agent, color="#257de0", marker="o", markersize=5, linewidth=2, label="With the agent")
    edge = 0.5
    for i, (name, cycles, *_) in enumerate(PHASES):
        ax.axvspan(edge, edge + cycles, color="#f3f3f3" if i % 2 else "white", zorder=0)
        ax.text(edge + cycles / 2, 113, name, ha="center", fontsize=9)
        edge += cycles
    marks = {"recalibrate": "recalibrate", "fall back": "fall back", "retrain": "retrain", "suspend": "suspend", "resume": "resume", "return to model": "return"}
    previous = None
    for e in log:
        label = "new model" if "promoted" in e["detail"] else marks.get(e["action"])
        if label and label != previous:
            y = 100 * (rows[e["cycle"] - 1]["agent_false_alarm"] or 0)
            ax.annotate(label, (e["cycle"], y), (e["cycle"], y + 9), rotation=90, ha="center", va="bottom", fontsize=8,
                        color="#191919", arrowprops=dict(arrowstyle="-", color="#999999", linewidth=0.8))
        previous = label
    ax.set(xlim=(0.5, edge), ylim=(-3, 120), xlabel="Cycle", ylabel="False alarms [%]", yticks=range(0, 101, 20))
    for side in ("top", "right"):
        ax.spines[side].set_visible(False)
    fig.legend(loc="outside lower center", ncol=2, frameon=False)
    (ROOT / "figures").mkdir(exist_ok=True)
    fig.savefig(ROOT / "figures" / "ops-timeline.png", dpi=200, facecolor="white", metadata={"Author": "Rajib Dash"})
    plt.close(fig)


def service_demo():
    """Subscribe a drone alert application, then show a refusal, an alert, a fault and a recovery."""
    t0 = datetime(2027, 1, 10, 9, 0, tzinfo=timezone.utc)
    rule = Permission({"OBJECT_DETECTION"}, 300, 700, t0, t0 + timedelta(hours=8))
    service, inbox = SensingService({"drone-alert-01": rule}), []
    request = {"afId": "drone-alert-01", "sensingType": "OBJECT_DETECTION", "targetArea": {"minM": 400, "maxM": 600},
               "timeWindow": {"start": t0.isoformat(), "end": (t0 + timedelta(hours=1)).isoformat()},
               "reporting": {"mode": "EVENT", "event": "OBJECT_ENTERS_AREA"}}
    try:
        service.subscribe({**request, "targetArea": {"minM": 0, "maxM": 600}}, inbox.append)
    except SensingError as error:
        print("  refused:", error)
    sub = service.subscribe(request, inbox.append)
    empty = l1.simulate(np.random.default_rng(1), [])
    drone = l1.simulate(np.random.default_rng(7))
    for i, h in enumerate((empty, drone, np.full_like(drone, np.nan), drone)):
        before = len(inbox)
        service.process(h, t0 + timedelta(seconds=i))
        print(f"  second {i}:", inbox[before:] or "no message")
    service.unsubscribe(sub)
    return inbox


def main():
    """Run the release, the agent and the service demo, and save the results."""
    path = ROOT / "results" / "catalog.json"
    path.unlink(missing_ok=True)                 # this demo always starts from an empty catalog
    catalog = Catalog(path)
    print("1. Release")
    release_first_model(catalog)
    print("2. Operation")
    agent, rows = run_agent(catalog)
    print("3. Mean false alarms and detections per phase (agent / unsupervised)")
    for name, *_ in PHASES:
        part = [r for r in rows if r["phase"] == name]
        active = [r for r in part if r["agent_false_alarm"] is not None]
        mean = lambda group, key: f"{np.mean([r[key] for r in group]):.0%}" if group else "paused"
        print(f"  {name:<15} false alarms {mean(active, 'agent_false_alarm'):>6} / {mean(part, 'alone_false_alarm'):<5}"
              f" detected {mean(active, 'agent_detection'):>6} / {mean(part, 'alone_detection')}")
    out = {"author": "Rajib Dash", "log": agent.log, "scores": rows}
    (ROOT / "results" / "ops_log.json").write_text(json.dumps(out, indent=1))
    plot(rows, agent.log)
    print("4. Sensing service")
    service_demo()


if __name__ == "__main__":
    main()
