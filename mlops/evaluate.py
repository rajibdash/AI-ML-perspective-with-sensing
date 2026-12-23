"""Repeat the agent demonstration with ten random seeds and summarize it for the paper.

Run: python -m mlops.evaluate
It writes results/ops_summary.json.

Author: Rajib Dash
"""
import contextlib
import io
import json
import tempfile
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path

import numpy as np

from . import ROOT
from .catalog import Catalog
from .run_demo import PHASES, release_first_model, run_agent

SEEDS = range(10, 20)


def one_seed(seed):
    """Run the whole demonstration once.

    Returns:
        For each phase, the mean rates of its cycles and the number of cycles with decisions.
        Also returns the list of actions the agent took.
    """
    with tempfile.TemporaryDirectory() as folder, contextlib.redirect_stdout(io.StringIO()):
        catalog = Catalog(Path(folder) / "catalog.json")
        release_first_model(catalog)
        agent, rows = run_agent(catalog, seed)
    out = {}
    for name, *_ in PHASES:
        part = [r for r in rows if r["phase"] == name]
        active = [r for r in part if r["agent_false_alarm"] is not None]
        out[name] = {"active_cycles": len(active), "cycles": len(part)}
        for key in ("agent_false_alarm", "agent_detection"):
            out[name][key] = float(np.mean([r[key] for r in active])) if active else None
        for key in ("alone_false_alarm", "alone_detection"):
            out[name][key] = float(np.mean([r[key] for r in part]))
    return {"seed": seed, "phases": out, "actions": [e["action"] for e in agent.log]}


def main():
    """Run all seeds in parallel, print mean and standard deviation, and save the results."""
    with ProcessPoolExecutor(4) as pool:
        runs = list(pool.map(one_seed, SEEDS))
    (ROOT / "results" / "ops_summary.json").write_text(json.dumps({"author": "Rajib Dash", "runs": runs}, indent=1))
    for name, *_ in PHASES:
        text = f"{name:<15}"
        for key in ("alone_false_alarm", "agent_false_alarm", "alone_detection", "agent_detection"):
            v = [100 * r["phases"][name][key] for r in runs if r["phases"][name][key] is not None]
            text += f"  {key} {np.mean(v):.1f} ± {np.std(v, ddof=1):.1f}" if len(v) > 1 else f"  {key} paused"
        print(text, " active", sum(r["phases"][name]["active_cycles"] for r in runs))
    for r in runs:
        print(r["seed"], [a for a in r["actions"] if a != "none"])


if __name__ == "__main__":
    main()
