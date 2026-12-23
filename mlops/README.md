<h1 align="center" id="operations-guide">Operations Guide: Running a Sensing Model Safely</h1>

<p align="center"><b>Author:</b> Rajib Dash</p>

---

A trained model is the start of the work, not the end. This folder shows what happens next: how a model is released, watched, corrected and replaced. It implements [section 6 of the Architecture Guide](../ARCHITECTURE-GUIDE.md#6-running-the-ai-in-production) and is evaluated in [section 8.3 of the paper](../PAPER.md#83-demonstration-an-agent-that-applies-the-requirements).

## Run It

From the repository root, with Python 3.10 or newer:

```bash
python -m pip install -r requirements.txt
python -m mlops.run_demo     # one full story, with a plot
python -m mlops.evaluate     # ten random runs, for the paper
```

## What You Will See

![False alarms per cycle with and without the agent. With the agent they stay near 5 percent.](../figures/ops-timeline.png)

The same model runs twice: once alone, and once supervised by the agent. The receiver first shifts by 2 dB, then becomes unstable, and then suffers interference.

- **Alone**, it reports a signal on 40–50% of empty channels once drift begins, and on all of them during interference.
- **With the agent**, false alarms stay near 5%. During interference it stops reporting, because no detector can be trusted.

## The Life Cycle

```mermaid
flowchart LR
    T["Train"] --> V{"Validate"}
    V -->|"fail"| X["Rejected"]
    V -->|"pass"| S["Shadow mode"]
    S -->|"poor"| X
    S -->|"3 good cycles<br/>and approval"| L["Live"]
    L -->|"replaced"| R["Retired"]
```

| Step | Code | What it guarantees |
|---|---|---|
| **Train** | `train_model` in [model.py](model.py) | The same seed gives the same model |
| **Validate** | `validate` in [model.py](model.py) | Tested on new data, including a 2 dB drift |
| **Catalog** | `Catalog` in [catalog.py](catalog.py) | No skipped stages, one live model, and changes made outside the catalog are detected |
| **Operate** | `SensingAgent` in [agent.py](agent.py) | Every decision is logged with its reason |
| **Serve** | `SensingService` in [service.py](service.py) | Requests are authorized and faults are reported |

## The Agent

The agent repeats one loop: **observe, decide, act**. It uses explicit rules, not a language model. It runs offline, costs nothing per decision, and can be tested line by line.

```mermaid
flowchart TD
    O["Observe<br/>idle captures"] --> A{"Classical detector<br/>reliable?"}
    A -->|"no"| SU["Suspend"]
    A -->|"yes"| B{"Level moved, and a<br/>correction is enough?"}
    B -->|"yes"| RC["Recalibrate"]
    B -->|"no"| C{"Live model<br/>reliable?"}
    C -->|"yes"| N["Keep going"]
    C -->|"no"| F["Fall back to the<br/>classical detector"]
    F --> RT["Retrain, validate,<br/>shadow test, promote"]
```

The diagram is simplified. The exact order of the rules is in the description of `decide`.

**Safety limits**

- The agent never uses true labels, because a real system would not have them.
- It retrains at most three times, then waits for a person.
- Pass your own `approve` function to require a person's consent before any release.
- All limits are in the `Policy` class, separate from the logic.

```python
from mlops.agent import Policy, SensingAgent

def ask_operator(model):
    """Show the test results and wait for a decision."""
    print(model.version, model.metrics)
    return input("Release this model? [y/n] ") == "y"

agent = SensingAgent(catalog, Policy(max_false_alarm=0.10), approve=ask_operator)
flags = agent.step(idle_captures, traffic_captures)
```

Here, `catalog` already holds a live model, and both capture arrays come from your receiver.

## The Sensing Service

[service.py](service.py) imitates the subscribe and notify contract from [section 3 of the guide](../ARCHITECTURE-GUIDE.md#3-the-service-contract), using the drone detector from Lab 1. The demo shows four situations:

| Situation | What the client receives |
|---|---|
| The requested area is not permitted | A refusal with its cause |
| A drone enters the area | One alert |
| The sensor fails | A fault status, not silence |
| The sensor recovers and the drone is still there | A status update and a new alert |

It is a teaching model and simplifies the 3GPP contract: areas are distance intervals, and results hold distance and radial speed instead of coordinates.

## Files

| File | Purpose |
|---|---|
| [model.py](model.py) | Train, describe and validate a model |
| [catalog.py](catalog.py) | Store models and control their life cycle |
| [agent.py](agent.py) | Observe, decide and act |
| [service.py](service.py) | Permissions, subscriptions and notifications |
| [run_demo.py](run_demo.py) | The full demonstration |
| [evaluate.py](evaluate.py) | Ten repeated runs for the paper |
| [../results/catalog.json](../results/catalog.json) | The model catalog written by the demo |
| [../results/ops_log.json](../results/ops_log.json) | Each decision of the agent, with its reason |

## Limits

- The faults are simulated and were known when the rules were written.
- The agent needs regular idle periods to check itself.
- Its estimates are noisy. In one of ten runs it retrained a model that was still healthy.
- The agent supervises the spectrum detector. The drone service has its own simple health check.

---

**Disclaimer:** for education and research only, not for operational use. See the [full disclaimer](../README.md#disclaimer).
