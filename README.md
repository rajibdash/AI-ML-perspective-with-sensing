<h1 align="center" id="aiml-perspective-with-sensing-for-5g6g-ran">AI/ML Perspective with Sensing for 5G/6G RAN</h1>

<p align="center">
  <b>How can a mobile network use AI/ML to sense the world around it?</b><br>
  A guided summary of the research, its gaps, and the 3GPP standards work behind it.
</p>

<p align="center">
  <a href="https://doi.org/10.1109/COMST.2026.3668458"><img src="https://img.shields.io/badge/Paper-IEEE%20COMST%202026-00629B?style=flat-square&amp;logo=ieee&amp;logoColor=white" alt="Paper: IEEE COMST 2026"></a>
  <a href="AI-ML-Sensing-for-5G-6G-RAN.md#1-key-messages"><img src="https://img.shields.io/badge/Focus-5G%2F6G%20RAN-6A1B9A?style=flat-square" alt="Focus: 5G/6G RAN"></a>
  <a href="AI-ML-Sensing-for-5G-6G-RAN.md#2-master-list-of-aiml-supported-sensing-functions"><img src="https://img.shields.io/badge/Topic-AI%2FML%20%2B%20Sensing-00897B?style=flat-square" alt="Topic: AI/ML and sensing"></a>
  <a href="AI-ML-Sensing-for-5G-6G-RAN.md#13-official-3gpp-work-items-and-mapping"><img src="https://img.shields.io/badge/3GPP-Rel--18%20to%20Rel--20-E65100?style=flat-square" alt="3GPP: Rel-18 to Rel-20"></a>
  <a href="AI-ML-Sensing-for-5G-6G-RAN.md#146-where-each-figure-is-covered"><img src="https://img.shields.io/badge/Diagrams-Mermaid-FF3670?style=flat-square&amp;logo=mermaid&amp;logoColor=white" alt="Diagrams: Mermaid"></a>
  <a href="LICENSE"><img src="https://img.shields.io/badge/License-MIT-2E7D32?style=flat-square" alt="License: MIT"></a>
</p>

<p align="center">
  <a href="#why-this-repository">Why</a> •
  <a href="#the-big-picture">Big picture</a> •
  <a href="#walkthrough">Walkthrough</a> •
  <a href="#the-20-sensing-functions">Functions</a> •
  <a href="#key-findings">Findings</a> •
  <a href="#topics">Topics</a> •
  <a href="AI-ML-Sensing-for-5G-6G-RAN.md"><b>Full summary</b></a>
</p>

---

## Why This Repository

Radio signals do more than carry data. Their reflections reveal objects, and their presence reveals who is transmitting. The research on using AI/ML for this is large and hard to navigate, so this repository turns one 40-page IEEE survey into a clear path from **idea** to **first use case**.

**Vision:** a 5G/6G radio network that senses its surroundings as well as it communicates, and uses AI/ML to turn that awareness into better beams, spectrum use and security.

| Objective | What you get |
|---|---|
| **Explain** | 20 sensing functions, each with its AI/ML role, methods and limits |
| **Show the gaps** | What the paper covers, partly covers and leaves open |
| **Connect to standards** | Each function checked against official 3GPP work items, with status where one exists |
| **Support a decision** | Priorities and steps for a first use case |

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

Follow the steps in order for the full story, or jump to the one you need.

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
| **Manager or strategist** | 1 → 6 → 8 | [Open challenges](AI-ML-Sensing-for-5G-6G-RAN.md#9-open-challenges-and-standardization) |
| **RAN or standards engineer** | 2 → 5 → 7 | [Official sensing targets](AI-ML-Sensing-for-5G-6G-RAN.md#135-official-sensing-targets-ts-22137-v2000-table-62-1) |
| **AI/ML engineer** | 3 → 4 → 8 | [Metrics and datasets](AI-ML-Sensing-for-5G-6G-RAN.md#8-metrics-and-datasets) |
| **Researcher or student** | All (1 to 8) | [Equations and details](AI-ML-Sensing-for-5G-6G-RAN.md#14-additional-details-from-the-paper), [references](AI-ML-Sensing-for-5G-6G-RAN.md#15-references-cited) |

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

- **Two kinds of awareness are needed.** The paper argues that 6G must sense both physical objects and radio emitters.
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
```

Suggestions that go beyond the paper are marked as *interpretation* in the full summary.

| File | Purpose |
|---|---|
| [README.md](README.md) | This guided overview |
| [AI-ML-Sensing-for-5G-6G-RAN.md](AI-ML-Sensing-for-5G-6G-RAN.md) | The full summary, with diagrams, tables and references |
| [LICENSE](LICENSE) | MIT License |

## Topics

<p>
  <a href="https://github.com/topics/5g"><code>5g</code></a>
  <a href="https://github.com/topics/6g"><code>6g</code></a>
  <a href="https://github.com/topics/ran"><code>ran</code></a>
  <a href="https://github.com/topics/3gpp"><code>3gpp</code></a>
  <a href="https://github.com/topics/telecommunications"><code>telecommunications</code></a>
  <a href="https://github.com/topics/wireless-communication"><code>wireless-communication</code></a>
  <a href="https://github.com/topics/isac"><code>isac</code></a>
  <a href="https://github.com/topics/integrated-sensing-and-communication"><code>integrated-sensing-and-communication</code></a>
  <a href="https://github.com/topics/wireless-sensing"><code>wireless-sensing</code></a>
  <a href="https://github.com/topics/spectrum-sensing"><code>spectrum-sensing</code></a>
  <a href="https://github.com/topics/radar"><code>radar</code></a>
  <a href="https://github.com/topics/machine-learning"><code>machine-learning</code></a>
  <a href="https://github.com/topics/deep-learning"><code>deep-learning</code></a>
  <a href="https://github.com/topics/artificial-intelligence"><code>artificial-intelligence</code></a>
  <a href="https://github.com/topics/signal-processing"><code>signal-processing</code></a>
  <a href="https://github.com/topics/beamforming"><code>beamforming</code></a>
</p>

## Source and License

**Paper:** V. Shatov et al., "Integrated Radio Sensing Capabilities for 6G Networks: AI/ML Perspective," *IEEE Communications Surveys & Tutorials*, vol. 28, pp. 5081–5120, 2026. DOI: [10.1109/COMST.2026.3668458](https://doi.org/10.1109/COMST.2026.3668458). The PDF is not included here; use the DOI link.

**License:** the [MIT License](LICENSE) covers the original content of this repository. It does not cover the IEEE paper, which is © 2026 IEEE.
