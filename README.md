<h1 align="center" id="aiml-perspective-with-sensing-for-5g6g-ran">AI/ML Perspective with Sensing for 5G/6G RAN</h1>

<p align="center">
  <b>What if the mobile network could see a drone that never connects to it?</b><br>
  Learn how it works, design the system, and run the code. Made for software architects and designers.
</p>

<p align="center"><b>Author:</b> Rajib Dash</p>

<p align="center">
  <a href="https://doi.org/10.1109/COMST.2026.3668458"><img src="https://img.shields.io/badge/Paper-IEEE%20COMST%202026-00629B?style=flat-square&amp;logo=ieee&amp;logoColor=white" alt="Paper: IEEE COMST 2026"></a>
  <a href="AI-ML-Sensing-for-5G-6G-RAN.md#1-key-messages"><img src="https://img.shields.io/badge/Focus-5G%2F6G%20RAN-6A1B9A?style=flat-square" alt="Focus: 5G/6G RAN"></a>
  <a href="AI-ML-Sensing-for-5G-6G-RAN.md#2-master-list-of-aiml-supported-sensing-functions"><img src="https://img.shields.io/badge/Topic-AI%2FML%20%2B%20Sensing-00897B?style=flat-square" alt="Topic: AI/ML and sensing"></a>
  <a href="AI-ML-Sensing-for-5G-6G-RAN.md#13-official-3gpp-work-items-and-mapping"><img src="https://img.shields.io/badge/3GPP-Rel--18%20to%20Rel--20-E65100?style=flat-square" alt="3GPP: Rel-18 to Rel-20"></a>
  <a href="ARCHITECTURE-GUIDE.md#8-hands-on-labs"><img src="https://img.shields.io/badge/Labs-Python%20%2B%20NumPy-3776AB?style=flat-square&amp;logo=python&amp;logoColor=white" alt="Labs: Python and NumPy"></a>
  <a href="PAPER.md"><img src="https://img.shields.io/badge/Research-Preprint-B71C1C?style=flat-square" alt="Research preprint"></a>
  <a href="AI-ML-Sensing-for-5G-6G-RAN.md#146-where-each-figure-is-covered"><img src="https://img.shields.io/badge/Diagrams-Mermaid-FF3670?style=flat-square&amp;logo=mermaid&amp;logoColor=white" alt="Diagrams: Mermaid"></a>
  <a href="LICENSE"><img src="https://img.shields.io/badge/License-MIT-2E7D32?style=flat-square" alt="License: MIT"></a>
</p>

<p align="center">
  <a href="#try-it-in-two-minutes">Try it</a> •
  <a href="#why-this-repository">Why</a> •
  <a href="#the-big-picture">Big picture</a> •
  <a href="#walkthrough">Walkthrough</a> •
  <a href="#the-20-sensing-functions">Functions</a> •
  <a href="#key-findings">Findings</a> •
  <a href="#repository-structure">Files</a> •
  <a href="#topics">Topics</a> •
  <a href="#disclaimer">Disclaimer</a> •
  <a href="PAPER.md"><b>Research paper</b></a> •
  <a href="ARCHITECTURE-GUIDE.md"><b>Architecture guide</b></a> •
  <a href="AI-ML-Sensing-for-5G-6G-RAN.md"><b>Research summary</b></a>
</p>

---

## Try It in Two Minutes

A small drone flies 500 m away, beside a building whose echo has 2,500 times more power. Can you find it?

```bash
git clone https://github.com/rajibdash/AI-ML-perspective-with-sensing.git
cd AI-ML-perspective-with-sensing
python -m pip install numpy
python examples/lab1_range_doppler.py
```

```text
Clutter removal ON
  range  180.1 m   speed   20.1 m/s   29.2 dB above noise    <- a car
  range  500.6 m   speed  -12.1 m/s   19.5 dB above noise    <- the drone
```

![Range-Doppler maps before and after clutter removal. The drone is detected only after it.](figures/lab1-range-doppler.png)

One line of signal processing makes it visible. The [Code Guide](examples/README.md) explains every step and plot. The [second lab](ARCHITECTURE-GUIDE.md#lab-2-is-the-channel-free) then shows a learned model that wins on detection, until the noise shifts by 2 dB and its false alarms jump from 5% to 38%.

**Next:** the [Architecture Guide](ARCHITECTURE-GUIDE.md) turns this into a system design.

| Design question | Where it is answered |
|---|---|
| Which components do I need, and who owns what? | [Reference architecture](ARCHITECTURE-GUIDE.md#2-reference-architecture) |
| What does the API look like? | [The service contract](ARCHITECTURE-GUIDE.md#3-the-service-contract) |
| Which choices are hard to reverse? | [Six design decisions](ARCHITECTURE-GUIDE.md#4-design-decisions) |
| How good is good enough? | [Quality targets](ARCHITECTURE-GUIDE.md#5-quality-targets) |
| How do I keep the AI reliable? | [Running the AI in production](ARCHITECTURE-GUIDE.md#6-running-the-ai-in-production) and the [operations agent](mlops/README.md) |
| What could go wrong with privacy? | [Security and privacy](ARCHITECTURE-GUIDE.md#7-security-and-privacy) |
| Which vendors offer this, and what should I ask them? | [Vendor landscape](ARCHITECTURE-GUIDE.md#10-vendor-landscape) |
| How do I get to real hardware? | [From lab to real radio](ARCHITECTURE-GUIDE.md#9-from-lab-to-real-radio) |

## The Research Paper

**[Calibration Before Capacity](PAPER.md)** ([PDF](PAPER.pdf)) sets out a vision: a network that knows **when its own senses cannot be trusted**. It shows what breaks when sensing drifts out of calibration, and what an architect should do about it. It is a preprint based on synthetic data and has not been peer reviewed.

[![Without phase alignment, false detections rise to about 50 per map. With alignment they stay near zero.](figures/fig3-phase.png)](PAPER.md#72-phase-error)

- **The system can look healthy while it fails.** With a 2° phase error the drone is still found in 99.5% of scenes, but 15 false objects appear per map.
- **The best model is not always the safest.** A 2 dB level drift raises the learned detector's false alarms from 5% to 41%.
- **Simple fixes work, in the right place.** Aligning the phase next to the radio removes the false objects at every level tested.
- **An agent can keep watch.** In simulation, the [operations agent](mlops/README.md) holds false alarms near 5% under drift. The same model alone reaches 41–48%.

## Why This Repository

Radio signals do more than carry data. Their reflections reveal objects, and their presence reveals who is transmitting. The research on using AI/ML for this is large and hard to navigate, so this repository turns one 40-page IEEE survey, 3GPP specifications and recent system research into a clear path from **idea** to **working design**.

**Vision:** a 5G/6G radio network that senses its surroundings as well as it communicates, and uses AI/ML to turn that awareness into better beams, spectrum use and security. It also knows when its own senses cannot be trusted, and says so.

| Objective | What you get |
|---|---|
| **Explain** | 20 sensing functions, each with its AI/ML role, methods and limits |
| **Show the gaps** | What the IEEE survey covers, partly covers and leaves open |
| **Connect to standards** | Each function checked against official 3GPP work items, with status where one exists |
| **Support a decision** | Priorities and steps for a first use case |
| **Add new evidence** | A reproducible study of how sensing pipelines fail |
| **Help you build** | A reference architecture, an API contract, design decisions, runnable labs and a model operations agent |

## The Big Picture

The network senses, AI/ML interprets, and the network adapts. Then the loop repeats.

```mermaid
flowchart LR
    ENV["Environment<br/>objects and emitters"] --> O["Object sensing<br/>What is there?"]
    ENV --> E["Spectrum and emitter sensing<br/>Who is transmitting?"]
    O --> AI["AI/ML<br/>detect, estimate, classify, fuse"]
    E --> AI
    AI --> DT["Digital twin of<br/>the environment"]
    DT --> ACT["Network action<br/>beams, spectrum, security"]
    ACT --> ENV
```

**Example:** radar sensing spots an unknown drone, spectrum sensing finds that it interferes, signal classification identifies the signal, and the network changes frequency.

## Walkthrough

These steps lead through the research summary. Follow them in order for the full story, or jump to the one you need.

| Step | Question it answers | Go to |
|:-:|---|---|
| **1** | What are the main messages? | [Key messages](AI-ML-Sensing-for-5G-6G-RAN.md#1-key-messages) |
| **2** | What can AI/ML sense? | [Master list of 20 functions](AI-ML-Sensing-for-5G-6G-RAN.md#2-master-list-of-aiml-supported-sensing-functions) |
| **3** | Which AI/ML method fits which problem? | [Methods and inputs](AI-ML-Sensing-for-5G-6G-RAN.md#3-why-aiml-and-which-method-for-what) |
| **4** | How well does it work, and where does it fail? | [Object sensing](AI-ML-Sensing-for-5G-6G-RAN.md#4-object-sensing-radar-like-isac) and [spectrum sensing](AI-ML-Sensing-for-5G-6G-RAN.md#5-spectrum-and-emitter-sensing) |
| **5** | How does it fit into a real network? | [Combined system](AI-ML-Sensing-for-5G-6G-RAN.md#6-combining-the-functions-in-the-network) and [implementation](AI-ML-Sensing-for-5G-6G-RAN.md#7-implementation) |
| **6** | What is still missing? | [Covered and not covered](AI-ML-Sensing-for-5G-6G-RAN.md#work-items-covered-and-not-covered) |
| **7** | What is 3GPP doing about it? | [3GPP work items and targets](AI-ML-Sensing-for-5G-6G-RAN.md#13-official-3gpp-work-items-and-mapping) |
| **8** | What should I do next? | [Suggested next actions](AI-ML-Sensing-for-5G-6G-RAN.md#10-suggested-next-actions-interpretation) |

**Short on time?** Pick the path that matches your role:

| You are a... | Read steps | Also useful |
|---|:-:|---|
| **Software architect or designer** | 1 → 5 → 7 | [Architecture Guide](ARCHITECTURE-GUIDE.md), best read first |
| **Manager or strategist** | 1 → 6 → 8 | [Open challenges](AI-ML-Sensing-for-5G-6G-RAN.md#9-open-challenges-and-standardization) |
| **RAN or standards engineer** | 2 → 5 → 7 | [Official sensing targets](AI-ML-Sensing-for-5G-6G-RAN.md#135-official-sensing-targets-ts-22137-v2000-table-62-1) |
| **AI/ML engineer** | 3 → 4 → 8 | [Metrics and datasets](AI-ML-Sensing-for-5G-6G-RAN.md#8-metrics-and-datasets) |
| **Researcher or student** | All (1 to 8) | [Research paper](PAPER.md), [Equations and details](AI-ML-Sensing-for-5G-6G-RAN.md#14-additional-details-from-the-paper), [references](AI-ML-Sensing-for-5G-6G-RAN.md#15-references-cited) |

## The 20 Sensing Functions

| Object sensing: *what is there?* | Spectrum and emitter sensing: *who is transmitting?* |
|---|---|
| A1 Communication–sensing trade-off | B1 Single-node spectrum sensing |
| A2 Target detection | B2 Cooperative spectrum sensing |
| A3 Angle-of-arrival estimation | B3 Modulation classification |
| A4 Range-Doppler estimation | B4 Waveform and RAT recognition |
| A5 Angle-range estimation | B5 Jamming and anomaly detection |
| A6 Joint 4D estimation | B6 Cooperative signal classification |
| A7 Tracking | B7 Transmitter positioning |
| A8 Target classification | B8 Multi-task spectrum analysis |
| A9 Gesture and posture recognition | B9 Channel charting |
| A10 Environmental sensing | |
| A11 Distributed sensing | |

## Key Findings

- **Two kinds of awareness are needed.** The IEEE survey argues that 6G must sense both physical objects and radio emitters.
- **Hybrid models are a strong option.** Combining classical algorithms with AI/ML needs less training data and is easier to interpret.
- **Data is a main bottleneck.** Labelled over-the-air data is scarce, and there is no universal benchmark.
- **Standards have not joined the two topics yet.** In 3GPP Release 20, sensing and AI/ML are separate tracks (as of December 2026).

## How It Was Built

```mermaid
flowchart LR
    P["IEEE survey paper<br/>(via DOI)"] --> F["20 sensing functions<br/>methods, evidence, limits"]
    G["3GPP work plan<br/>and specifications"] --> W["Work items, status<br/>and targets"]
    F --> C["What is covered<br/>and what is missing"]
    W --> C
    C --> N["Next actions"]
    N --> D(["Decision: which use case<br/>to prototype first"])
    W --> AG["Architecture guide<br/>and labs"]
    F --> AG
    R["System research<br/>and open tools"] --> AG
    AG --> PP["Research paper<br/>with experiments"]
```

Suggestions that go beyond the sources are marked as *interpretation*. Preprints and vendor documentation are labelled in the guide's source list.

## Repository Structure

```text
AI-ML-perspective-with-sensing/
├── README.md                          Start here
├── PAPER.md, PAPER.pdf                Research paper
├── ARCHITECTURE-GUIDE.md              System design for software architects
├── AI-ML-Sensing-for-5G-6G-RAN.md     Research and standards summary
├── examples/
│   ├── README.md                      Code guide: functions and plots explained
│   ├── lab1_range_doppler.py          Lab 1: find a drone
│   ├── lab2_spectrum_sensing.py       Lab 2: detect a signal
│   ├── lab_plots.py                   Plots for both labs
│   ├── paper_experiments.py           Experiments of the paper
│   └── paper_figures.py               Figures 2 to 4 of the paper
├── mlops/
│   ├── README.md                      Operations guide
│   ├── model.py                       Train and validate models
│   ├── catalog.py                     Model catalog and release stages
│   ├── agent.py                       Agent: observe, decide, act
│   ├── service.py                     Mock sensing service
│   ├── run_demo.py                    Full demonstration
│   └── evaluate.py                    Ten repeated runs for the paper
├── tests/
│   ├── test_all.py                    Labs, experiments, paper numbers
│   └── test_mlops.py                  Models, catalog, agent, service
├── tools/
│   └── build_pdf.py                   Builds PAPER.pdf from PAPER.md
├── figures/                           All plots
├── results/                           Stored results behind the plots
├── requirements.txt                   NumPy and Matplotlib
└── LICENSE                            MIT License
```

| I want to... | Open |
|---|---|
| Read the research | [PAPER.md](PAPER.md) or [PAPER.pdf](PAPER.pdf) |
| Design a system | [ARCHITECTURE-GUIDE.md](ARCHITECTURE-GUIDE.md) |
| Understand the code and plots | [examples/README.md](examples/README.md) |
| Run and supervise a model | [mlops/README.md](mlops/README.md) |
| Look up a function or work item | [AI-ML-Sensing-for-5G-6G-RAN.md](AI-ML-Sensing-for-5G-6G-RAN.md) |

**Run everything**

```bash
python -m pip install -r requirements.txt
python -m unittest discover -s tests
python examples/lab_plots.py
python -m mlops.run_demo
```

## Topics

Topics are GitHub labels that group projects on the same subject. Use this section in two ways:

- **Explore other projects:** a link in the first column opens GitHub's list of public repositories with that label.
- **Find it here:** a link in the last column opens the part of this repository that covers the subject.

### Mobile networks

| Topic on GitHub | What it means | In this repository |
|---|---|---|
| [`5g`](https://github.com/topics/5g) | Fifth-generation mobile networks | [3GPP work items](AI-ML-Sensing-for-5G-6G-RAN.md#13-official-3gpp-work-items-and-mapping) |
| [`6g`](https://github.com/topics/6g) | The next generation, now being studied | [Open challenges](AI-ML-Sensing-for-5G-6G-RAN.md#9-open-challenges-and-standardization) |
| [`ran`](https://github.com/topics/ran) | Radio access network: base stations and their software | [Combined system](AI-ML-Sensing-for-5G-6G-RAN.md#6-combining-the-functions-in-the-network) |
| [`o-ran`](https://github.com/topics/o-ran) | Open RAN, with programmable network applications | [Where each model runs](ARCHITECTURE-GUIDE.md#adr-4-where-does-each-model-run) |
| [`3gpp`](https://github.com/topics/3gpp) | The body that writes mobile network standards | [Service contract](ARCHITECTURE-GUIDE.md#3-the-service-contract) |
| [`telecommunications`](https://github.com/topics/telecommunications) | The wider industry | [Key messages](AI-ML-Sensing-for-5G-6G-RAN.md#1-key-messages) |
| [`wireless-communication`](https://github.com/topics/wireless-communication) | Sending data by radio | [Implementation](AI-ML-Sensing-for-5G-6G-RAN.md#7-implementation) |

### Sensing and signals

| Topic on GitHub | What it means | In this repository |
|---|---|---|
| [`isac`](https://github.com/topics/isac) | Integrated sensing and communication, the core subject here | [The idea in five minutes](ARCHITECTURE-GUIDE.md#1-the-idea-in-five-minutes) |
| [`integrated-sensing-and-communication`](https://github.com/topics/integrated-sensing-and-communication) | The same subject under its full name | [Research paper](PAPER.md) |
| [`wireless-sensing`](https://github.com/topics/wireless-sensing) | Using radio waves to observe surroundings | [Object sensing](AI-ML-Sensing-for-5G-6G-RAN.md#4-object-sensing-radar-like-isac) |
| [`spectrum-sensing`](https://github.com/topics/spectrum-sensing) | Finding out whether a channel is in use | [Lab 2](ARCHITECTURE-GUIDE.md#lab-2-is-the-channel-free) |
| [`radar`](https://github.com/topics/radar) | Measuring distance and speed from echoes | [Lab 1](ARCHITECTURE-GUIDE.md#lab-1-find-the-drone) |
| [`drone-detection`](https://github.com/topics/drone-detection) | The main use case in this repository | [Systems engineering inputs](PAPER.md#4-systems-engineering-inputs) |
| [`ofdm`](https://github.com/topics/ofdm) | The signal type used in 5G and in both labs | [Code Guide](examples/README.md) |
| [`beamforming`](https://github.com/topics/beamforming) | Steering radio energy in a chosen direction | [Functions A1 and A7](AI-ML-Sensing-for-5G-6G-RAN.md#2-master-list-of-aiml-supported-sensing-functions) |
| [`signal-processing`](https://github.com/topics/signal-processing) | Turning raw samples into information | [Experimental setup](PAPER.md#6-experimental-setup) |

### AI and software

| Topic on GitHub | What it means | In this repository |
|---|---|---|
| [`machine-learning`](https://github.com/topics/machine-learning) | Models that learn from data | [Methods and inputs](AI-ML-Sensing-for-5G-6G-RAN.md#3-why-aiml-and-which-method-for-what) |
| [`deep-learning`](https://github.com/topics/deep-learning) | Neural networks, covered in the research summary only | [Model architectures](AI-ML-Sensing-for-5G-6G-RAN.md#33-architectures) |
| [`mlops`](https://github.com/topics/mlops) | Releasing, monitoring and replacing models | [Operations Guide](mlops/README.md) |
| [`software-architecture`](https://github.com/topics/software-architecture) | Structuring a system and its decisions | [Design decisions](ARCHITECTURE-GUIDE.md#4-design-decisions) |

## Disclaimer

This repository is for **education and research**. Please read these points before you rely on it.

- **Not for operational use.** The code is a teaching model. Do not use it for air traffic, security, emergency or other safety-critical decisions.
- **Simulated results.** All experiments use synthetic data. Real networks will give different numbers.
- **Not peer reviewed.** The [paper](PAPER.md) is a preprint. Items marked *interpretation* are opinions, not established facts.
- **Not an official source.** This is an independent work. It is not published or endorsed by 3GPP, ETSI, IEEE, the O-RAN ALLIANCE or any company named here. Always check the original documents.
- **Information can become outdated.** Standards and work item status reflect December 2026.
- **Laws apply to you.** Transmitting radio signals may need a licence, and sensing people or property may be restricted by privacy law. Nothing here is legal advice.
- **AI assistance.** An AI assistant (Claude, Anthropic) helped with sources, code and text. Errors are possible; please report them as a [GitHub issue](https://github.com/rajibdash/AI-ML-perspective-with-sensing/issues).
- **No warranty.** The content is provided "as is" under the [MIT License](LICENSE). Product names and trademarks belong to their owners.

## Source and License

**IEEE survey summarized here:** V. Shatov et al., "Integrated Radio Sensing Capabilities for 6G Networks: AI/ML Perspective," *IEEE Communications Surveys & Tutorials*, vol. 28, pp. 5081–5120, 2026. DOI: [10.1109/COMST.2026.3668458](https://doi.org/10.1109/COMST.2026.3668458). The PDF is not included here; use the DOI link.

**License:** the [MIT License](LICENSE) covers the original content of this repository. It does not cover the IEEE paper, which is © 2026 IEEE.
