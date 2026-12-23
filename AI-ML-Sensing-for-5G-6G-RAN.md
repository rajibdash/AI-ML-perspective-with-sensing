<h1 align="center" id="aiml-support-for-radio-sensing-in-5g6g-ran">AI/ML Support for Radio Sensing in 5G/6G RAN</h1>

<p align="center">
  <a href="https://doi.org/10.1109/COMST.2026.3668458"><img src="https://img.shields.io/badge/Paper-IEEE%20COMST%202026-00629B?style=flat-square&amp;logo=ieee&amp;logoColor=white" alt="Paper: IEEE COMST 2026"></a>
  <a href="#1-key-messages"><img src="https://img.shields.io/badge/Focus-5G%2F6G%20RAN-6A1B9A?style=flat-square" alt="Focus: 5G/6G RAN"></a>
  <a href="#2-master-list-of-aiml-supported-sensing-functions"><img src="https://img.shields.io/badge/Topic-AI%2FML%20%2B%20Sensing-00897B?style=flat-square" alt="Topic: AI/ML and sensing"></a>
  <a href="#13-official-3gpp-work-items-and-mapping"><img src="https://img.shields.io/badge/3GPP-Rel--18%20to%20Rel--20-E65100?style=flat-square" alt="3GPP: Rel-18 to Rel-20"></a>
  <a href="#146-where-each-figure-is-covered"><img src="https://img.shields.io/badge/Diagrams-Mermaid-FF3670?style=flat-square&amp;logo=mermaid&amp;logoColor=white" alt="Diagrams: Mermaid"></a>
  <a href="LICENSE"><img src="https://img.shields.io/badge/License-MIT-2E7D32?style=flat-square" alt="License: MIT"></a>
</p>

**Source:** V. Shatov, S. Schieler, C. Muth et al., "Integrated Radio Sensing Capabilities for 6G Networks: AI/ML Perspective," *IEEE Communications Surveys & Tutorials*, vol. 28, pp. 5081–5120, 2026. DOI: [10.1109/COMST.2026.3668458](https://doi.org/10.1109/COMST.2026.3668458). The PDF is not included in this repo; use the DOI link.

**How to read this file**

- The coverage section and sections 1–9, 14 and 15 summarize the paper. Section 12 records its ownership details. Section 13 comes from 3GPP documents, not from the paper. "§" is the paper's section number, and "[n]" is its reference number.
- Section 10 and anything marked **(Interpretation)** are not from the paper. They are suggestions built on it.
- Performance figures are the ones the paper reports from the cited works. They come from different setups and are not directly comparable.
- Diagrams are simplified redrawings or original overviews, not copies of the paper's figures. Section 14.6 lists where each figure is covered.

<h2 align="center" id="contents">Contents</h2>

- [Purpose and workflow of this repository](#purpose-and-workflow-of-this-repository)
  - [Vision](#vision)
  - [Objectives](#objectives)
  - [Workflow](#workflow)
- [Work items: covered and not covered](#work-items-covered-and-not-covered)

1. [Key messages](#1-key-messages)
2. [Master list of AI/ML-supported sensing functions](#2-master-list-of-aiml-supported-sensing-functions)
3. [Why AI/ML, and which method for what](#3-why-aiml-and-which-method-for-what)
4. [Object sensing (radar-like ISAC)](#4-object-sensing-radar-like-isac)
5. [Spectrum and emitter sensing](#5-spectrum-and-emitter-sensing)
6. [Combining the functions in the network](#6-combining-the-functions-in-the-network)
7. [Implementation: hardware, architecture, security, foundation models](#7-implementation)
8. [Metrics and datasets](#8-metrics-and-datasets)
9. [Open challenges and standardization](#9-open-challenges-and-standardization)
10. [Suggested next actions (interpretation)](#10-suggested-next-actions-interpretation)
11. [Glossary](#11-glossary)
12. [Ownership, copyright and funding](#12-ownership-copyright-and-funding)
13. [Official 3GPP work items and mapping](#13-official-3gpp-work-items-and-mapping)
14. [Additional details from the paper](#14-additional-details-from-the-paper)
15. [References cited](#15-references-cited)

---

<h2 align="center" id="purpose-and-workflow-of-this-repository">Purpose and workflow of this repository</h2>

**Purpose:** turn a long research survey into a clear starting point for deciding how AI/ML can support radio sensing in the 5G/6G RAN.

<h3 align="center" id="vision">Vision</h3>

A 5G/6G radio network that senses its surroundings as well as it communicates:
it knows what is physically there and who is transmitting, and uses AI/ML to
turn that awareness into better beams, spectrum use and security.

This repository supports that vision by linking research, standards and
practical next steps in one place.

<h3 align="center" id="objectives">Objectives</h3>

1. **Explain what AI/ML can do for sensing.** Describe 20 sensing functions with their methods, reported results and limits, so readers can judge which ones suit their network.
2. **Show the gaps.** Separate what the paper covers from what it leaves open, such as O-RAN integration and model life cycle management, so nothing is assumed to be solved.
3. **Connect research to standards.** Map each function to official 3GPP work items, their status and their sensing targets, so design choices can follow the standard where one exists.
4. **Support a decision.** Suggest priorities and steps for choosing, building and testing a first use case.

<h3 align="center" id="workflow">Workflow</h3>

**From source to decision:**

```mermaid
flowchart LR
    P["IEEE survey paper<br/>(via DOI)"] --> F["20 sensing functions<br/>sections 2 to 5"]
    G["3GPP work plan<br/>and specifications"] --> W["Work items, status<br/>and targets<br/>section 13"]
    F --> C["What is covered<br/>and what is missing<br/>coverage section"]
    W --> C
    C --> N["Next actions<br/>section 10"]
    N --> D(["Decision: which use case<br/>to prototype first"])
```

**How to use this file, by question:**

```mermaid
flowchart TD
    Q{"What do you need?"}
    Q -->|"The big picture"| A["Section 1: key messages<br/>Section 2: master list"]
    Q -->|"A method for one function"| B["Sections 3 to 5<br/>methods, evidence, limits"]
    Q -->|"To build a prototype"| C["Section 7: implementation<br/>Section 8: metrics and datasets"]
    Q -->|"To align with standards"| D["Section 13: 3GPP items<br/>and sensing targets"]
    Q -->|"Equations and paper details"| E["Section 14: details<br/>Section 15: references"]
    A --> Z["Section 10: next actions"]
    B --> Z
    C --> Z
    D --> Z
```

---

<h2 align="center" id="work-items-covered-and-not-covered">Work items: covered and not covered</h2>

The paper never uses the terms "work item" or "study item" and gives no 3GPP work item codes. Here, **"work item" means a RAN-relevant topic**. For official 3GPP work items and their codes, see [section 13](#13-official-3gpp-work-items-and-mapping). The status shows how far the PDF covers it, based on a read of the text and a keyword search of the body.

- ✅ **Covered:** has its own section or a detailed discussion with AI/ML methods.
- 🟡 **Partly covered:** mentioned or listed, but with little AI/ML detail.
- ❌ **Not covered:** not discussed in the body of the paper.

<h3 align="center" id="-covered">✅ Covered</h3>

| Work item | Paper | Details here |
|---|---|---|
| Communication–sensing resource and waveform trade-off | §III-A | A1 |
| Target detection | §III-B | A2 |
| Parameter estimation (angle, range, Doppler, 4D) | §III-C | A3–A6 |
| Target tracking and predictive beamforming | §III-A, D | A1, A7 |
| Target classification | §III-B, C2 | A8 |
| Gesture and posture recognition | §III-E | A9 |
| Environmental sensing (weather, rain fade, materials) | §III-F | A10 |
| Distributed sensing and data fusion | §III-G, V-B2 | A11, 7.2 |
| Spectrum sensing, single-node and cooperative | §IV-A | B1, B2 |
| Modulation and waveform/RAT classification | §IV-B | B3, B4, B6 |
| Jamming and anomaly detection | §IV-B4 | B5 |
| Transmitter positioning | §IV-C | B7 |
| Multi-task learning | §IV-D, V-A | B8, section 6 |
| Channel charting | §IV-E | B9 |
| Sensing metrics and datasets | §II-B, III-H, IV-B7 | Section 8 |
| Hardware, edge/cloud placement, FL and RL | §V-B1, V-B2 | 7.1, 7.2 |
| Adversarial robustness | §V-B3 | 7.3 |
| Foundation models for radio sensing | §V-B4 | 7.4 |

<h3 align="center" id="-partly-covered">🟡 Partly covered</h3>

| Work item | What the paper says | What is missing |
|---|---|---|
| 3GPP Release 18/19 AI/ML for the air interface | Short status summary (§I-A) | Specification details, procedures, signaling |
| Beam management | Named as a Release 19 focus; predictive beamforming is covered | The 3GPP beam management procedure |
| Object orientation and shape detection | Listed in the taxonomy (Fig. 1) | Dedicated sections and AI/ML methods |
| Channel estimation and channel sounding | Listed in Fig. 1; CSI is used as an input | Dedicated AI/ML methods |
| Data collection | Need, tools and datasets | RAN procedures for collecting training data |
| Digital twin | Role in the end-to-end vision (§V) | How to build and update one |
| Energy use | Complexity reduction, spiking NNs, compression | RAN energy-saving features |
| Privacy | Data and physical privacy, FL | Regulation and consent; detailed methods are left to [248], [249] |
| Synchronization and latency | Named as key challenges | Numeric budgets or a complete solution |

<h3 align="center" id="-not-covered">❌ Not covered</h3>

| Work item | Why it matters for RAN **(Interpretation)** |
|---|---|
| O-RAN architecture: RIC, xApps, rApps | Where a sensing model could be hosted (O-RAN appears only in reference titles) |
| 3GPP sensing architecture and core network functions | How sensing is requested, controlled and exposed |
| Functional split and fronthaul design | Where raw IQ data is available for sensing |
| Model life cycle management: monitoring, updating, fallback | Needed to run AI/ML safely in a live network |
| CSI feedback compression and CSI prediction | A common AI/ML air-interface use case |
| Handover optimization | A possible consumer of position and blockage information |
| Full-duplex operation and self-interference cancellation | Relevant when one site transmits and senses at the same time |
| Reconfigurable intelligent surfaces (RIS) | Could extend sensing coverage (the paper discusses metasurface *antennas* instead) |
| Numeric service requirements per sensing use case | Needed to set acceptance targets |

**What this means for next steps (Interpretation):** the paper is a strong basis for choosing algorithms, data and metrics. It is not enough for RAN integration. Fill the ❌ items from 3GPP and O-RAN specifications; [section 13](#13-official-3gpp-work-items-and-mapping) lists the 3GPP items that address them. The paper itself cites 3GPP TR 22.837 (ISAC feasibility study) [20], TR 37.817 (data collection) [10] and TR 38.901 (channel model) [61].

<h3 align="center" id="paper-content-left-out-of-this-file">Paper content left out of this file</h3>

- Step-by-step derivations. The key equations are in section 14.4.
- Measured plots and result curves (Figs. 6, 8, 9, 15 and 18), which are described in words only.
- The full comparison table of earlier surveys (Table I), which is summarized in section 14.3.
- References that this file does not cite. Section 15 lists the ones it does.

---

<h2 align="center" id="1-key-messages">1. Key messages</h2>

1. **Radio sensing answers two questions.** "What is physically there?" (object sensing, using a transmitted signal) and "Who is transmitting, and from where?" (spectrum and emitter sensing, which is passive). The paper argues that 6G needs both.
2. **AI/ML helps most where models break down:** hardware impairments, clutter, non-line-of-sight, unknown signals, and optimization problems too complex to solve classically.
3. **Hybrid beats pure black box in many cases.** Model-based learning keeps the classical algorithm and trains only parts of it. It needs less data and is easier to interpret.
4. **Expect many specialized models, not one unified model** (§III-I). Foundation models are a newer direction that could combine tasks (§V-B4).
5. **The main blockers are data, real-time compute, generalization, robustness and explainability.** Practical implementations are mostly still in their infancy (§I-A).

---

<h2 align="center" id="2-master-list-of-aiml-supported-sensing-functions">2. Master list of AI/ML-supported sensing functions</h2>

The "RAN use" column combines applications the paper names in Fig. 1 and the text.

**Overview of radio sensing** (based on Fig. 1; orientation, shape and channel measurement have little AI/ML detail in the paper):

```mermaid
flowchart LR
    R["Radio sensing"]
    R --> P["Physical perception<br/>(radar-like)"]
    R --> C["Channel<br/>measurements"]
    R --> E["Emitter analysis<br/>(mostly passive)"]
    P --> P1["Object detection"]
    P --> P2["Positioning, orientation,<br/>shape detection"]
    P --> P3["Object tracking"]
    P --> P4["Environmental sensing"]
    C --> C1["Channel estimation"]
    C --> C2["Channel sounding"]
    E --> E1["Spectrum usage"]
    E --> E2["Signal classification"]
    E --> E3["Emitter localization"]
```

<h3 align="center" id="a-object-sensing">A. Object sensing</h3>

| # | Function | What AI/ML does | Typical ML methods | RAN use | Paper |
|---|---|---|---|---|---|
| A1 | Communication–sensing trade-off | Shares power, bandwidth and beams between the two; shapes constellations | RL, end-to-end DNN, deep unfolding, transformer, GNN | Resource allocation, beamforming | §III-A |
| A2 | Target detection (range-Doppler) | Separates targets from clutter and noise | CNN, SVM, trainable detectors | Blocker and drone detection | §III-B |
| A3 | Angle-of-arrival estimation | Handles low SNR, few snapshots, impairments | CNN, MLP, autoencoder, augmented MUSIC | Beamforming, localization | §III-C1 |
| A4 | Range-Doppler estimation | Speeds up maximum-likelihood estimation | CNN, NN-initialized MLE | Target range and speed | §III-C2 |
| A5 | Angle-range estimation | Compensates for hardware impairments | Model-based learning, unsupervised learning | Target positioning | §III-C3 |
| A6 | Angle-range-Doppler (4D) estimation | Joint estimation; resists clutter and jamming | CNN + MLE | Automotive and UAV sensing | §III-C4 |
| A7 | Tracking | Associates measurements with trajectories; predicts motion | LSTM, transformer, NN-augmented Kalman and particle filters | Predictive beamforming | §III-D |
| A8 | Target classification | Recognizes the type of target | CNN / computer-vision models, SVM | Vehicle, pedestrian and bike recognition | §III-B, C2 |
| A9 | Gesture and posture recognition | Learns features and classes jointly | DL on range-Doppler or 4D radar data | mmWave access point services | §III-E |
| A10 | Environmental sensing | Estimates weather, rain fade, materials | NN, CNN | Digital twin, link prediction | §III-F |
| A11 | Distributed sensing | Fuses nodes, bands and sensor types | Multimodal fusion | Multi-node coverage | §III-G |

<h3 align="center" id="b-spectrum-and-emitter-sensing">B. Spectrum and emitter sensing</h3>

| # | Function | What AI/ML does | Typical ML methods | RAN use | Paper |
|---|---|---|---|---|---|
| B1 | Single-node spectrum sensing | Decides whether a band is free or occupied | CNN, transformer, GAN for data | Dynamic spectrum access | §IV-A1 |
| B2 | Cooperative spectrum sensing | Fuses observations from several nodes | CNN-LSTM, unsupervised PCA + GMM, RL | Hidden-node mitigation | §IV-A2 |
| B3 | Modulation classification (AMC) | Identifies the modulation scheme | DNN, CNN, LSTM, attention | Real-time receiver adaptation | §IV-B |
| B4 | Waveform / RAT recognition | Tells apart 4G, 5G, Wi-Fi, radar, ISAC | CNN, DNN on raw IQ, YOLO | Interference management | §IV-B |
| B5 | Jamming and anomaly detection | Flags unknown or unauthorized signals | Autoencoder, unsupervised learning, RL | Network security | §IV-B4 |
| B6 | Cooperative signal classification | Fuses decisions, features or signals | CNN, LSTM | Wider monitoring coverage | §IV-B5 |
| B7 | Transmitter positioning | Locates cooperative and non-cooperative emitters | Fully connected NN, CNN | Jammer localization | §IV-C |
| B8 | Multi-task spectrum analysis | One network classifies and locates | Multi-task DNN, deep clustering | Lower compute per function | §IV-D |
| B9 | Channel charting | Maps CSI to relative position without position labels | Triplet NN, Siamese NN | Pilot and resource allocation, tracking | §IV-E |

---

<h2 align="center" id="3-why-aiml-and-which-method-for-what">3. Why AI/ML, and which method for what</h2>

<h3 align="center" id="31-where-classical-methods-fall-short-i-a">3.1 Where classical methods fall short (§I-A)</h3>

| Classical limitation | What ML offers |
|---|---|
| Idealized assumptions (Gaussian noise, linearity) do not hold | Learns from real signals, including hardware effects |
| Poor scaling to raw IQ and multi-modal data | Learns directly from high-dimensional data |
| Static rules in changing environments | Can adapt or be retrained online |
| No reliable explicit model (e.g., anomalies) | Learns patterns from data |

<h3 align="center" id="32-learning-paradigms">3.2 Learning paradigms</h3>

| Paradigm | Data needed | Sensing use in the paper |
|---|---|---|
| Supervised | Labeled | Detection, estimation, classification |
| Unsupervised / self-supervised | Unlabeled | Channel charting, clustering, anomaly detection |
| Reinforcement learning (RL) | Interaction with an environment | Resource allocation, beamforming, sensor scheduling |
| Federated learning (FL) | Local data; only model parameters are shared | Privacy-preserving distributed sensing |
| Multi-task learning (MTL) | Labels per task when supervised | Joint classification and localization |

<h3 align="center" id="33-architectures">3.3 Architectures</h3>

| Architecture | Best suited to |
|---|---|
| CNN | Image-like inputs: spectrograms, range-Doppler maps, constellations |
| RNN / LSTM | Time sequences such as IQ samples; tracking |
| Transformer | Long sequences, wideband spectrum, multi-target tracking |
| GNN | Networks of nodes, interference, multi-device allocation |
| Autoencoder | Denoising, anomaly detection |
| GAN | Generating extra training data; attack detection |
| Spiking NN | Energy-efficient sensing on neuromorphic hardware |

<h3 align="center" id="34-input-data-richness-versus-cost">3.4 Input data: richness versus cost</h3>

| Input | Advantage | Drawback |
|---|---|---|
| Raw IQ samples | Richest practical representation; includes hardware effects | More compute and longer inference |
| CSI | Compact; independent of the transmit signal | Needs pilots or a known transmit signal |
| Range-Doppler matrix | Natural for detection and classification | Fewer features than camera images |
| Spectrogram | Allows image-recognition methods | Costly preprocessing; loses phase |
| Statistical features (moments, cumulants) | Lightweight; robust at low SNR | Limited when signals look alike |
| RSS | Simple, low-cost sensors | Discards much of the signal information |

<h3 align="center" id="35-reducing-complexity-ii-d">3.5 Reducing complexity (§II-D)</h3>

- **Model-based learning (MBL):** makes selected parameters of a classical algorithm trainable.
- **Deep unfolding:** turns each iteration of an iterative algorithm into a trainable layer.
- **Spiking NNs:** event-driven processing that promises lower power.
- Assess **training** and **inference** complexity separately. Inference runs repeatedly on constrained hardware.

---

<h2 align="center" id="4-object-sensing-radar-like-isac">4. Object sensing (radar-like ISAC)</h2>

**Setup** (based on Fig. 3). One transmission serves the user and senses the target at the same time:

```mermaid
flowchart LR
    TX["Base station<br/>transmitter"] -->|"communication"| UE["User device"]
    TX -->|"sensing signal"| T(("Target"))
    T -->|"reflection: delay, Doppler,<br/>angle of arrival"| RX["Sensing receiver<br/>(same site or another site)"]
```

**Processing chain, with the functions listed below:**

```mermaid
flowchart LR
    A["Received<br/>signal"] --> B["Channel<br/>estimate"]
    B --> C["Detection<br/>A2"]
    C --> D["Parameter estimation<br/>A3 to A6"]
    D --> E["Tracking<br/>A7"]
    E --> F["Predictive<br/>beamforming"]
    C --> G["Classification<br/>A8, A9"]
    D --> H["Fusion with<br/>other nodes<br/>A11"]
    H --> E
```

<h3 align="center" id="a1-communicationsensing-trade-off">A1. Communication–sensing trade-off</h3>

- **Problem:** there are two trade-offs.
  - *Deterministic (waveform):* communication prefers random, higher-order QAM. Sensing prefers equal-power symbols such as QPSK.
  - *Subspace (power):* both functions compete for power, bandwidth and beams.
- **AI/ML approach:**
  - RL for joint beamforming and power allocation [75], and for power, bandwidth and channel allocation [76].
  - End-to-end DNN beamforming with a weight that sets sensing importance [79]–[81].
  - Deep unfolding for hybrid beamforming [83]; transformers for predictive beamforming [84].
  - GNNs for allocation across interfering devices [86], [87].
  - Learned constellation shaping, moving between PSK-like (sensing) and QAM-like (communication) [79], [88].
- **Takeaway:** constellation kurtosis determines the achievable sensing performance in OFDM-ISAC, whatever the shaping method [89].

**How one weight sets the balance** (based on Fig. 4 and Eq. 10; the paper shows weights from 0.1 to 0.9):

```mermaid
flowchart LR
    W{"Sensing<br/>weight ws"}
    W -->|"low"| C["Communication first"]
    W -->|"high"| S["Sensing first"]
    C --> C1["Beam power toward<br/>the user"]
    C --> C2["Constellation close<br/>to 16-QAM"]
    S --> S1["Beam power toward<br/>the sensing area"]
    S --> S2["Constellation close<br/>to 16-PSK"]
```

<h3 align="center" id="a2-target-detection">A2. Target detection</h3>

- **Classical:** Neyman-Pearson detector, CFAR.
- **Limits:** needs a noise estimate; struggles with clutter, ghost targets, extended targets and closely spaced targets.
- **AI/ML approach:** treat each cell of a range-Doppler grid as a target / no-target classification.
- **Evidence:**
  - Learned waveform and detector were more robust in clutter and colored noise [90].
  - A CNN separated closely spaced targets of similar magnitude better than CFAR, and otherwise performed similarly [93].
  - Detection and classification can be solved jointly [91], [92].

**Detection versus estimation** (based on Figs. 5 and 7). The same kind of network can be trained for either task:

```mermaid
flowchart LR
    TX["Transmitter<br/>(can also be learned)"] --> ENV["Environment<br/>with targets"]
    ENV --> PRE["Preprocessing"]
    PRE --> NN["Neural network"]
    NN --> D["Classification per grid cell"]
    NN --> E["Regression"]
    D --> D1["Target or no target<br/>limited by grid spacing"]
    E --> E1["Continuous values,<br/>but the number of targets<br/>must also be found"]
```

<h3 align="center" id="a3-angle-of-arrival-aoa-estimation">A3. Angle-of-arrival (AoA) estimation</h3>

- **Classical:** maximum likelihood (MLE), subspace methods (MUSIC, ESPRIT), compressive sensing.
- **Limits:** performance drops when hardware impairments break the array model.
- **AI/ML approach:** classify over an angle grid, learn a better covariance matrix, or learn the calibration itself.

Issues each work addresses (Table III):

| Ref. | Method | Low SNR | Few snapshots | Complexity | Hardware impairments | Coherent sources | Broadband |
|---|---|:-:|:-:|:-:|:-:|:-:|:-:|
| [103] | CNN | ✓ | ✓ | | | | |
| [104] | CNN | | ✓ | | | | |
| [105] | CNN | | | ✓ | ✓ | | |
| [106] | Ensemble DL | | | ✓ | | | |
| [107] | Denoising autoencoder | | | | ✓ | | |
| [108] | CNN | ✓ | | | | | |
| [109] | Augmented root-MUSIC (MBL) | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ |
| [110] | Augmented MUSIC (MBL) | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ |
| [111] | Augmented MUSIC (MBL) | | | | ✓ | | |

**Takeaway:** the two works that cover every listed issue are both model-based learning.

<h3 align="center" id="a4a6-range-doppler-and-joint-estimation">A4–A6. Range, Doppler and joint estimation</h3>

| Function | AI/ML approach | Reported result |
|---|---|---|
| Range-Doppler | NN provides the starting point for gradient-based MLE [112], [113] | Shorter runtime with accuracy maintained |
| Range-Doppler | CNN trained on synthetic data, transferred to measurements [114] | Reduces the need for costly measurement campaigns |
| Angle-range | MBL learns true antenna positions [120] | Approaches the no-impairment baseline; beats model-based calibration |
| Angle-range | Unsupervised learning with pseudo-labels [121] | Compensates impairments without labeled data |
| 4D joint (delay, Doppler, azimuth, elevation) | CNN combined with MLE [124] | High accuracy with significant runtime advantage |
| Angle-range-Doppler | DL on mmWave radar [122]; ML against clutter and jamming [123] | Better accuracy and resilience |

<h3 align="center" id="a7-tracking">A7. Tracking</h3>

- **Classical:** Kalman and particle filters, multi-object trackers.
- **Limits:** data association is super-exponential in time steps; filters degrade if the motion model is wrong.
- **AI/ML approach:** LSTM for predictive beamforming [129], [130]; transformers for multi-target trajectories [132], [133]; NN-augmented Kalman filter [137]–[139] and particle filter [140].

<h3 align="center" id="a8a9-target-gesture-and-posture-classification">A8–A9. Target, gesture and posture classification</h3>

- Radar target classification has been shown with three [117], four [118] and six [119] classes.
- Radar is robust to lighting and needs no wearable sensor.
- Practical demonstrations: gesture recognition with mmWave access points [146] and posture classification with 4D imaging radar [147].

<h3 align="center" id="a10-environmental-sensing">A10. Environmental sensing</h3>

- Weather classification from fused radar images and wind forecasts [149].
- Rain-fade prediction for satellite links, using a CNN on satellite radar images [150].
- Material parameter sensing, including at THz [151], and learned reflectivity to improve digital twins through ray tracing [148].
- **Open point:** how much geometric and material detail a digital twin needs is still unclear.

<h3 align="center" id="a11-distributed-sensing">A11. Distributed sensing</h3>

- **Two problems:** share sensing data with little overhead, then fuse it across links, bands and sensor types.
- **Approach:** preprocess at each node (detect and estimate locally), then fuse.
- **Trade-off:** ML feature extraction with classical fusion [153] looks promising for signaling overhead. Full ML fusion [154] could perform better in hard scenarios.

---

<h2 align="center" id="5-spectrum-and-emitter-sensing">5. Spectrum and emitter sensing</h2>

<h3 align="center" id="b1b2-spectrum-sensing">B1–B2. Spectrum sensing</h3>

- **Problem:** for each sub-band, decide H0 (free) or H1 (occupied).
- **Classical:** energy detector, matched filter, cyclic feature detector. They work well only when channel and signal models are known.
- **Trade-off:** longer sensing improves reliability but cuts transmission time. Dedicated sensing nodes can reduce or remove this, at the cost of backhaul, power and delay.

**Cooperative sensing and classification** (based on Figs. 11 and 14). Both use the same structure and differ only in the output:

```mermaid
flowchart LR
    T1(("TX 1")) & T2(("TX 2")) & T3(("TX 3")) --> S1["Sensing unit 1<br/>preprocessing + local NN"] & S2["Sensing unit 2<br/>preprocessing + local NN"] & S3["Sensing unit n<br/>preprocessing + local NN"]
    S1 & S2 & S3 --> AG["Aggregation unit<br/>(cooperative NN)"]
    AG --> O1["Spectrum sensing<br/>each sub-band:<br/>free or occupied"]
    AG --> O2["Signal classification<br/>each sub-band:<br/>none or signal type"]
```

**Sensing time versus throughput** (based on Fig. 12). In each frame of length T, sensing takes τ and leaves T − τ for data:

```mermaid
flowchart LR
    subgraph F1["Frame 1"]
        direction LR
        A1["Sense<br/>τ"] --> B1["Transmit<br/>T − τ"]
    end
    subgraph F2["Frame 2"]
        direction LR
        A2["Sense<br/>τ"] --> B2["Transmit<br/>T − τ"]
    end
    F1 --> F2
```


| Ref. | Method | Cooperative | Reported strength | Limitation |
|---|---|:-:|---|---|
| [167] 2024 | CNN on IQ | | <1 ms inference, up to 98% accuracy | Narrowband only |
| [169] 2021 | CNN on IQ | | Over the air, 0.61 ms, 98% accuracy | Weaker and slower on a large dataset |
| [168] 2024 | Transformer on PSD | | Wideband, less complex, more accurate than [169] | Needs over-the-air validation |
| [170] 2018 | SVM / random forest + GAN data | | GAN augmentation helps with little data | Basic narrowband scenario |
| [174] 2023 | CNN-LSTM | ✓ | Robust under imperfect CSI; 1.3 ms on a GPU | High computational complexity |
| [175] 2022 | Unsupervised GMM + PCA | ✓ | Little labeled data needed; robust at low SNR | Noticeable gap to supervised learning (per Table IV) |
| [176] 2024 | CNN on PSD | ✓ | Works with partial observations | Inference too slow for real-time 6G |
| [206] 2024 | Attention-enhanced RL | ✓ | Reliable sensor scheduling, less overhead | Real-time capability unclear |

<h3 align="center" id="b3b4-b6-signal-classification">B3–B4, B6. Signal classification</h3>

- **AMC** identifies modulation. **Waveform/RAT recognition** is generally harder: 4G, 5G and Wi-Fi are all OFDM-based and look similar.
- **ISAC waveforms** closely resemble the radar and communication waveforms they derive from. The authors expect that only a relatively large DNN on raw IQ might reach acceptable accuracy.

| Ref. | Task | Input and method | Reported strength | Limitation |
|---|---|---|---|---|
| [181] 2016 | AMC | Statistical features, small DNN | High accuracy | Few, simple low-order modulations |
| [6] 2017 | AMC | Raw IQ, CNN | More accurate than feature-based | High complexity |
| [192] 2024 | AMC (OFDM) | IQ + amplitude-phase, attention CNN-LSTM | High accuracy on over-the-air data | OFDM only; inference >1 s |
| [196] 2022 | AMC | Spectrogram, CNN | Shows marginal dependency on STFT window size | No inference time given |
| [202] 2018 | Cooperative | Averaged FFT, LSTM | Low-cost sensors, proven experimentally | About 80% accuracy with few classes |
| [203] 2022 | Cooperative AMC | Raw IQ, CNN | Weighted averaging was the best fusion rule | Low-order modulations only |
| [205] 2024 | Cooperative AMC | Signal property vector, light CNN | Works with unbalanced SNR | 6 modulations; no real-world validation |
| [207] 2020 | RAT | IQ and FFT, CNN | Runs on low-cost SDR, sub-GHz | Ultra-narrowband only |
| [208] 2021 | Wideband detection | Spectrogram, YOLO | Detects and locates signals in time and frequency | Limited accuracy for some signals |
| [209] 2020 | Radar/comms waveforms | FSST, CNN | Covers radar–communication coexistence | Good only at high SNR |

**Takeaway:** check preprocessing time as well as inference time. Poorly designed multi-receiver fusion can be worse than a single receiver.

<h3 align="center" id="b5-jamming-and-anomaly-detection">B5. Jamming and anomaly detection</h3>

- Autoencoder-based detection and mitigation for automated vehicles in mmWave factories [198].
- Unsupervised detection that compares the expected radio map with distributed RSS measurements; it also gives a rough location [15].
- **Requirement:** real-time operation and adaptation to new attack types.

<h3 align="center" id="b7-transmitter-positioning">B7. Transmitter positioning</h3>

- **Blind (non-cooperative):** several sensing units report RSS or AoA to a central unit. RSS sensors are simpler and cheaper; AoA needs antenna arrays.
- A relatively small fully connected NN outperformed model-based positioning with RSS [222].
- **Coherent:** clock-synchronized units allow a richer input, the position information correlation matrix (PICM) [223].

<h3 align="center" id="b8-multi-task-learning">B8. Multi-task learning</h3>

- **Dual-task DNN:** classifies the waveform and locates the transmitter from the same IQ data, at low additional compute cost [226], [227]. Adding a "noise" class would add spectrum sensing as a third task.
- **Self-supervised clustering:** groups signals without labels, then assigns names such as 4G LTE, 5G NR, Wi-Fi or noise by hand. It beat autoencoder baselines with fewer parameters on three real-world datasets [225].

**Dual-task network** (based on Fig. 16):

```mermaid
flowchart LR
    IN["Input frame<br/>(raw IQ samples)"] --> SH["Shared layers"]
    SH --> O1["Output 1: transmitter<br/>coordinates x, y"]
    SH --> O2["Output 2: waveform class"]
    O1 --> L1["Loss 1: MSE"]
    O2 --> L2["Loss 2: cross-entropy<br/>× weight λ"]
    L1 --> LT["Total loss"]
    L2 --> LT
    LT -.->|"training update"| SH
```

<h3 align="center" id="b9-channel-charting">B9. Channel charting</h3>

- Compresses high-dimensional CSI into a low-dimensional map that preserves relative positions.
- **Main advantage:** no absolute position labels, unlike fingerprinting. It works in both LoS and NLoS.
- **Triplet NN** is more flexible. **Siamese NN** can perform better if the dissimilarity metric is well chosen [230].
- **Assumption:** the environment is sufficiently static.

**Training and use** (based on Fig. 17). Triplet and Siamese networks are alternatives:

```mermaid
flowchart TD
    CSI["CSI measurements"] --> DIS["Dissimilarity between<br/>channel measurements"]
    DIS -->|"option 1"| TR["Triplet NN<br/>similar points close,<br/>others pushed away"]
    DIS -->|"option 2"| SI["Siamese NN<br/>chart distance matches<br/>dissimilarity"]
    TR --> FCF["Trained charting function"]
    SI --> FCF
    FCF --> MAP["Channel chart:<br/>relative user positions"]
    MAP --> USE["Resource allocation,<br/>user tracking"]
```

---

<h2 align="center" id="6-combining-the-functions-in-the-network">6. Combining the functions in the network</h2>

The paper calls this **multi-modal multi-task learning (MM-MTL)** (§V-A).

| Benefit | How the functions work together |
|---|---|
| **Security** | Radar detects a drone → spectrum sensing checks for interference → classification identifies the signal → localization pinpoints it → network changes frequency or power |
| **Efficient signal representation** | AI picks the minimum IQ samples needed, or switches to statistical features at low SINR |
| **Self-sustaining network** | See below |

**Sensing input to network action:**

| Sensing input | Network action |
|---|---|
| Radar detects a blocker | Adapt beamforming |
| Spectrum sensing finds idle bands | Optimize channel assignment and transmit power |
| Signal classification identifies emitters | Manage interference |
| Emitter localization and channel charts | Improve positioning services and refine beams |

**Security example** (based on §V-A1):

```mermaid
sequenceDiagram
    participant D as Unknown drone
    participant R as Radar sensing
    participant S as Spectrum sensing
    participant C as Signal classification
    participant L as Emitter localization
    participant N as Network control
    D->>R: Reflects the sensing signal
    R->>N: Object detected
    D->>S: Transmits in the network's band
    S->>N: Interference found
    S->>C: Received signal
    C->>N: Interference type and source
    R->>L: Radar position supports localization
    L->>N: Drone pinpointed
    N->>N: Change frequency or transmit power
    N-->>D: Possible counter-measures
```

**End-to-end system** (based on Fig. 19):

```mermaid
flowchart TD
    ENV["Environment<br/>objects, emitters, obstacles"]
    ENV <--> F1["Front end FR1<br/>0.41 to 7.125 GHz"]
    ENV <--> F3["Front end FR3<br/>7.125 to 24.25 GHz"]
    ENV <--> F2["Front end FR2<br/>24.25 to 71 GHz"]
    ENV <--> F4["Front end<br/>(sub-)THz"]
    F1 & F3 & F2 & F4 <--> BB["Baseband: FPGA with DAC/ADC"]
    BB -->|"fiber or wireless backhaul"| AI["Edge or cloud:<br/>preprocessing and AI/ML"]
    OT["Other sensors<br/>(optional)"] -.-> AI
    AI --> O["Objects:<br/>position, velocity"]
    AI --> E["Emitters: type, position,<br/>legitimate or not"]
    AI --> H["Channels:<br/>estimates"]
    O & E & H --> DT["Digital twin of<br/>the environment"]
    DT --> ACT["Decision making and<br/>network adaptation"]
    ACT --> ENV
```

---

<h2 align="center" id="7-implementation">7. Implementation</h2>

<h3 align="center" id="71-hardware-v-b1">7.1 Hardware (§V-B1)</h3>

- Wideband ADCs, RF amplifiers and antenna arrays able to capture several bands at once.
- Reconfigurable antennas: dynamic metasurface antennas and holographic MIMO.
- GPUs or TPUs for real-time inference. The alternatives are lighter models or compressed inputs, usually with some performance loss.
- Example testbed: the Open6GHub broadband 6G MIMO testbed [12].

<h3 align="center" id="72-architecture-v-b2">7.2 Architecture (§V-B2)</h3>

The authors recommend **distributed, collaborative sensing** for accuracy, coverage, scalability and robustness. Node options are heterogeneous IoT devices, dedicated high-performance modules (possibly co-located with base stations), or a mix.

**Distributed sensing with federated learning** (original overview based on §V-B2). Raw sensing data stays on each node:

```mermaid
flowchart TD
    subgraph NODES["Sensing nodes"]
        direction LR
        N1["IoT device<br/>local data + local model"]
        N2["Dedicated sensor module<br/>local data + local model"]
        N3["Base station<br/>local data + local model"]
    end
    N1 & N2 & N3 -->|"model parameters only"| SCH["Device scheduling:<br/>choose useful contributors"]
    SCH --> AGG["Edge or cloud:<br/>aggregate the models"]
    AGG -.->|"updated global model"| NODES
```


| Choice | Edge | Cloud |
|---|---|---|
| Model size | Small, compressed inputs | Very large |
| Latency | Lower | Higher |
| Privacy exposure | Lower | Greater risk of RF data exposure |
| Main limit | Compute, memory, energy | Dependence on a reliable link |

- **Key difficulties:** latency, synchronization, signaling overhead.
- **FL** keeps raw data local and reduces link load. Which devices participate matters; more is not always better.
- **RL** adapts in real time, but random exploration can be slow, unsafe and harm user service.
- **Privacy has two sides.** *Data privacy* covers stored and transmitted data. *Physical privacy* covers what sensing reveals about people, and remains a risk even with on-device processing.

<h3 align="center" id="73-adversarial-robustness-v-b3">7.3 Adversarial robustness (§V-B3)</h3>

- **Threat:** small crafted disturbances to IQ samples, range-Doppler maps or CIRs can cause misclassification, false detections or false targets.
- **Defenses:** adversarial training, data augmentation, physical plausibility checks, and a GAN-based detector with adaptive transmission [265].
- **Status:** early stage for wireless sensing; the authors flag it as a key research direction.

<h3 align="center" id="74-foundation-models-v-b4">7.4 Foundation models (§V-B4)</h3>

- Large telecom models could learn several sensing tasks in one framework.
- Early examples: a self-supervised localization model [269], and a transformer for joint technology recognition and localization [270].
- **Open points:** size, interpretability, and adaptation to wireless constraints.

---

<h2 align="center" id="8-metrics-and-datasets">8. Metrics and datasets</h2>

<h3 align="center" id="81-metrics-ii-b">8.1 Metrics (§II-B)</h3>

| Metric | Measures | Use for |
|---|---|---|
| Detection probability | Target found when present | Objects, occupied bands |
| False alarm probability | Target reported when absent | Objects, occupied bands |
| MSE | Parameter estimation error | Angle, delay, position |
| GOSPA | Detection and position error combined | Multi-target or multi-source cases |
| Cramér-Rao bound (CRB) | Theoretical lower bound for unbiased estimators | Benchmarking; not a strict limit for ML, which is often biased |

<h3 align="center" id="82-datasets-table-v">8.2 Datasets (Table V)</h3>

| Dataset | Area | Data | Source | Note |
|---|---|---|---|---|
| RadioML 2018.01A [212] | AMC | IQ, 24 classes, 2M samples | Synthetic* | Most popular, but has known errors and is dated |
| RML22 [213] | AMC | IQ, 10 classes, 420,000 samples | Synthetic | Improved method; generation code available |
| Wideband signals [214] | Signal recognition | Spectrograms, 550,000 samples | Synthetic | Multiple overlapping signals |
| Wi-Fi/Bluetooth [215] | RF frame detection | Spectrograms, 20,000 samples | Synthetic | Few standards covered |
| CBRS radar + LTE [216] | Signal detection | 55.5 Gb, 3.5 GHz range | Over the air | Real signals, limited diversity |
| ISAC UAV [95] | Emitter and target localization | IQ, 3.75 GHz, 100 MHz | Over the air | Very specific scenario |
| DeepSense [157] | Multi-modal sensing | RF, vision, LiDAR, radar; >1M points | Over the air | Foundational, limited flexibility |
| DISC [158] | Human activity | CIR, 60 GHz | Over the air | Specific conditions |
| Sensiverse [159] | 3D reconstruction, moving targets | CIR, 15 TB | Synthetic | Very large scale |

\* Table V says synthetic; §IV-B7 says generated and recorded with software-defined radios.

**Data generation tools named:** Sionna / Sionna RT, Wireless InSite, QuaDRiGa, Altair WinProp, MATLAB. Geometry-based stochastic channel models suit sensing less well, because target locations must be deterministic. Ray tracing is good for fast prototyping; over-the-air data is needed to prove real-life applicability.

---

<h2 align="center" id="9-open-challenges-and-standardization">9. Open challenges and standardization</h2>

<h3 align="center" id="91-challenges">9.1 Challenges</h3>

| Challenge | Affects | Direction given in the paper |
|---|---|---|
| Little labeled over-the-air data | All | Self-supervised learning, GANs, synthetic-to-real transfer |
| No universal, up-to-date benchmark | All | New datasets, including ISAC and distributed scenarios |
| Generalization to new environments | All | Model-based learning, online adaptation |
| Limited explainability | Deep learning models | Combine raw data with expert features |
| Real-time compute | Raw IQ, wideband | Lightweight models, accelerators |
| Latency, synchronization, overhead | Distributed sensing | Compression, FL, load balancing |
| Security and privacy | All | Adversarial training, FL |

<h3 align="center" id="92-standardization-status-as-stated-in-the-paper-i-a">9.2 Standardization status, as stated in the paper (§I-A)</h3>

- **3GPP Release 18** (finalized 2024): first study of AI for the 5G air interface, plus enhanced data collection.
- **3GPP Release 19:** continues this, focused on beam management and positioning. The paper calls it "ongoing", with completion scheduled for the end of 2025, so it is out of date here: the Release 19 AI/ML core work is now complete (see [section 13](#13-official-3gpp-work-items-and-mapping)).
- **6G:** envisioned by 3GPP and ITU as the first generation to enable ISAC.
- **Gap:** spectrum sensing gets much less standards attention than radar-like sensing. IEEE 802.15.22.3 activity appears to be on hold.

---

<h2 align="center" id="10-suggested-next-actions-interpretation">10. Suggested next actions (interpretation)</h2>

> This section is not from the paper. It is a suggested starting point, and the readiness view is a judgment based on the evidence above.

<h3 align="center" id="101-suggested-priority">10.1 Suggested priority</h3>

| Priority | Function | Why |
|---|---|---|
| **1. Start now** | Spectrum sensing (B1), then RAT and jamming detection (B4, B5) | Passive, so no waveform change; sub-ms inference reported for narrowband |
| **1. Start now** | Channel charting (B9) | Uses CSI and needs no position labels; supports beam and resource decisions |
| **2. Prototype** | Detection and estimation with model-based learning (A2–A6) | Strong evidence, but needs a sensing-capable receiver and calibration |
| **2. Prototype** | Predictive beamforming with tracking (A7) | Direct RAN benefit; depends on reliable estimates |
| **3. Research** | Joint ISAC waveform and resource optimization (A1) | Changes the transmit side; standards dependent |
| **3. Research** | Distributed fusion, MM-MTL, foundation models (A11, §6, §7.4) | Highest potential, with open synchronization, data and compute issues |

<h3 align="center" id="102-steps">10.2 Steps</h3>

1. **Choose one use case** and define its RAN action, e.g., "detect a jammer, then change frequency."
2. **Set targets:** detection and false alarm probability, position error, and an end-to-end latency budget. Section 13.5 gives the official 3GPP values for object sensing.
3. **Choose the data:** a public dataset from section 8.2 or ray-traced data to start.
4. **Build a classical baseline** (energy detector, CFAR or MUSIC).
5. **Add ML**, trying a hybrid model before a large black-box one.
6. **Compare fairly:** accuracy, preprocessing plus inference time, and performance in an unseen environment.
7. **Validate over the air**, then test robustness against adversarial signals.
8. **Decide placement:** edge or cloud, single node or distributed.

```mermaid
flowchart TD
    A["Choose use case<br/>and RAN action"] --> B["Set targets"]
    B --> C["Choose data"]
    C --> D["Classical<br/>baseline"]
    D --> E["Hybrid<br/>AI/ML model"]
    E --> F{"Meets targets in an<br/>unseen environment?"}
    F -->|"no"| C
    F -->|"yes"| G["Over-the-air and<br/>robustness tests"]
    G --> H["Decide placement:<br/>edge or cloud"]
```

<h3 align="center" id="103-decisions-needed-first">10.3 Decisions needed first</h3>

- Is the goal object sensing, spectrum sensing, or both?
- Which bands and hardware are available (FR1, FR2, SDR)?
- Is over-the-air data collection possible, and are there privacy limits?
- Is this for a 5G-Advanced deployment or 6G research?

---

<h2 align="center" id="11-glossary">11. Glossary</h2>

| Term | Meaning |
|---|---|
| AMC | Automatic modulation classification |
| AoA / ToA / TDoA | Angle / time / time difference of arrival |
| CFAR | Constant false alarm rate |
| CIR / CSI | Channel impulse response / channel state information |
| FR1 / FR2 / FR3 | 0.41–7.125 / 24.25–52.6 / 7.125–24.25 GHz, as defined in the paper's text (Fig. 19 shows FR2 up to 71 GHz) |
| GMM / PCA | Gaussian mixture model / principal component analysis |
| ISAC | Integrated sensing and communication |
| LoS / NLoS | Line of sight / non-line of sight |
| MBL | Model-based learning |
| MLE | Maximum likelihood estimation |
| PSD | Power spectral density |
| RAN | Radio access network |
| RAT | Radio access technology |
| RSS | Received signal strength |
| SDR | Software-defined radio |
| SNR / SINR | Signal-to-noise ratio / signal-to-interference-and-noise ratio |
| STFT / FSST | Short-time Fourier transform / Fourier synchrosqueezing transform |

---

<h2 align="center" id="12-ownership-copyright-and-funding">12. Ownership, copyright and funding</h2>

The PDF contains no section marked proprietary or confidential. These are the ownership and rights details it states.

<h3 align="center" id="121-copyright-notice-pdf-page-1">12.1 Copyright notice (PDF page 1)</h3>

> © 2026 IEEE. Personal use of this material is permitted. Permission from IEEE must be obtained for all other uses, in any current or future media, including reprinting/republishing this material for advertising or promotional purposes, or reuse of any copyrighted component of this work in other works.

- **Required citation:** cite the original published paper (see the top of this file).
- **Copy used for this summary:** downloaded from <https://research.chalmers.se>, 2026-12-23 09:05 UTC.

<h3 align="center" id="122-authors-and-affiliations">12.2 Authors and affiliations</h3>

| Authors | Affiliation |
|---|---|
| Victor Shatov, Norman Franchi | Institute for Smart Electronics and Systems (LITES), Friedrich-Alexander-Universität Erlangen-Nürnberg, Germany |
| Steffen Schieler, Sebastian Semper, Reiner Thomä | Electronic Measurements and Signal Processing Group, Technische Universität Ilmenau, Germany |
| Charlotte Muth, Laurent Schmalen | Communications Engineering Lab (CEL), Karlsruhe Institute of Technology, Germany |
| José Miguel Mateos-Ramos, Christian Häger, Henk Wymeersch | Department of Electrical Engineering, Chalmers University of Technology, Sweden |
| Ivo Bizon, Gerhard Fettweis | Vodafone Chair Mobile Communications Systems, Technische Universität Dresden, Germany |
| Florian Euchner, Stephan ten Brink | Institute of Telecommunications, University of Stuttgart, Germany |

<h3 align="center" id="123-funding">12.3 Funding</h3>

| Funder | Project | Grant agreement |
|---|---|---|
| German Federal Ministry of Education and Research (BMBF) | Open6GHub | 16KISK005, 16KISK010 |
| German Federal Ministry of Education and Research (BMBF) | KOMSENS-6G | 16KISK123 |
| European Union, Horizon Europe | Hexa-X-II | 101095759 |

The work of Shatov and Franchi also contributes to the 6G-Valley innovation cluster.

<h3 align="center" id="124-third-party-material-credited-in-the-paper">12.4 Third-party material credited in the paper</h3>

| Item | Source | Rights stated |
|---|---|---|
| Fig. 9 (learned materials) | [148] | CC BY 4.0 |
| Fig. 15(a) (AMC feature histogram) | [181] | © 2016 IEEE |

<h3 align="center" id="125-reuse-notes-interpretation-not-legal-advice">12.5 Reuse notes (interpretation, not legal advice)</h3>

- This file paraphrases the paper and contains no copies of its figures. Several diagrams are simplified redrawings based on them, and tables are condensed or adapted.
- The repo's `LICENSE` file should not be read as covering the IEEE paper.
- Check IEEE's terms before sharing the PDF publicly or reusing its figures or tables.

---

<h2 align="center" id="13-official-3gpp-work-items-and-mapping">13. Official 3GPP work items and mapping</h2>

**Main source:** [3GPP Work Plan, version of 22 December 2026](https://www.3gpp.org/ftp/Information/WORK_PLAN/Work_plan_3gpp_2026_12_22.xlsx). Codes, status and percentages come from that file. Scopes come from the linked work item descriptions, except where a table says otherwise. This is an interim version: for RAN it updates completion percentages only, not new work items from the December 2026 plenary (RAN#114).

**The mapping to the paper's functions is an interpretation.** 3GPP does not reference this paper.

<h3 align="center" id="131-main-findings">13.1 Main findings</h3>

1. **AI/ML and sensing are separate tracks in 3GPP today.** The Release 20 NR sensing study description, study report (TR 38.765) and work item description, the stage 1 requirements (TS 22.137) and the stage 2 work item description contain no mention of AI/ML.
2. **Release 20 radio sensing is narrow:** one base station both transmits and receives, the only target type is UAVs, and there is no UE impact.
3. **6G is where the two could meet.** The 6G radio study covers both AI/ML and sensing, but lists them as separate objectives.
4. **No dedicated 3GPP item was found for most of the paper's spectrum and emitter functions**, such as spectrum sensing, signal classification and jammer detection.

**The two tracks at a glance** (status as of December 2026; dashed arrows are an interpretation):

```mermaid
flowchart LR
    subgraph SEN["Sensing track"]
        direction LR
        S1["Rel-19: channel model<br/>FS_Sensing_NR"] --> S2["Rel-20 study<br/>FS_Sensing_NR_bis"]
        S2 --> S3["Rel-20 work item<br/>NR_Sensing_bis, 75%"]
    end
    subgraph AIM["AI/ML track"]
        direction LR
        A1["Rel-18 study<br/>FS_NR_AIML_air"] --> A2["Rel-19 work item<br/>NR_AIML_air"]
        A2 --> A3["Rel-20 work item<br/>NR_AIML_air_Ph2, core 85%"]
    end
    S3 -.-> G["6G radio study<br/>FS_6G_Radio, 73%<br/>both topics, separate objectives"]
    A3 -.-> G
```

<h3 align="center" id="132-sensing-work-items">13.2 Sensing work items</h3>

| Unique ID | Acronym | Release | Lead | Scope | Status | Document |
|---|---|---|---|---|---|---|
| 950003 | FS_Sensing | 19 | SA1 | Use cases study | Complete | TR 22.837 |
| 1000026 | Sensing | 20* | SA1 | Service requirements (stage 1) | Complete | TS 22.137 |
| 1020086 | FS_Sensing_NR | 19 | RAN1 | Channel model for sensing: UAVs, humans, vehicles, AGVs, road/rail hazards; six sensing modes | Complete | TR 38.901 update, [RP-242348](https://www.3gpp.org/ftp/tsg_ran/TSG_RAN/TSGR_105/Docs/RP-242348.zip) |
| 1080070 | FS_Sensing_NR_bis | 20 | RAN1 | Study: gNB mono-static sensing of UAVs, FR1 prioritized | Complete | [TR 38.765](https://www.3gpp.org/ftp/Specs/archive/38_series/38.765/), [RP-253246](https://www.3gpp.org/ftp/tsg_ran/TSG_RAN/TSGR_110/Docs/RP-253246.zip) |
| **1120123 / 1121123 (core)** | **NR_Sensing_bis** | 20 | RAN3 | **Normative:** architecture, protocol and signaling between gNB and Sensing Function (SenF) | 75%, target March 2027 | [RP-261901](https://www.3gpp.org/ftp/tsg_ran/TSG_RAN/TSGR_113/Docs/RP-261901.zip) |
| 1070012 | FS_Sensing_ARC | 20 | SA2 | System architecture study | Complete | TR 23.700-14 |
| 1110021 | Sensing-ARC | 20 | SA2 | Architecture, authorization, SenF selection, data collection, result exposure | 99% | New TS 23.137; TS 23.501, 23.502 |
| 1090020 / 1130011 | FS_Sensing_SEC / Sensing-SEC | 20 | SA3 | Security and privacy: study / normative | Complete / 70% | TR 33.777 / TS 33.501 |
| 1100015 / 1140011 | FS_Sensing_OAM / Sensing-OAM | 20 | SA5 | Management: study / normative | Complete / 0% | TR 28.895 / TS 28.540, 28.541, 28.552, 28.554 |
| 1080028 / 1110051 | FS_Sensing_APP / Sensing-APP | 20 | SA6 | Use of sensing results by vertical applications | Complete / Complete | TR 23.700-15 / TS 23.255 and others |

\* Moved from Release 19 to Release 20; the Release 19 version of TS 22.137 was withdrawn in December 2026 (item 1140031).

<h3 align="center" id="133-aiml-work-items-for-ran">13.3 AI/ML work items for RAN</h3>

| Unique ID | Acronym | Release | Lead | Scope | Status | Document |
|---|---|---|---|---|---|---|
| 940084 | FS_NR_AIML_air | 18 | RAN1 | First AI/ML air-interface study | Complete | TR 38.843 |
| 1020093 / 1021093 (core) | NR_AIML_air | 19 | RAN1 | Life cycle management (LCM), beam prediction, positioning, CSI prediction | Core complete | [RP-252930](https://www.3gpp.org/ftp/tsg_ran/TSG_RAN/TSGR_109/Docs/RP-252930.zip) |
| 1080085 / 1081085 (core) | NR_AIML_air_Ph2 | 20 | RAN1 | Two-sided models for CSI compression, with LCM | Core 85%, target March 2027 | [RP-262948](https://www.3gpp.org/ftp/tsg_ran/TSG_RAN/TSGR_114/Docs/RP-262948.zip) |
| 1020084 | FS_NR_AIML_Mob | 19 | RAN2 | Study: measurement, event and handover failure prediction | Complete | TR 38.744 |
| 1080087 / 1081087 (core) | NR_AIML_Mob | 20 | RAN2 | Measurement and event prediction for mobility | Core 88%, target March 2027 | [RP-252899](https://www.3gpp.org/ftp/tsg_ran/TSG_RAN/TSGR_109/Docs/RP-252899.zip) |
| 1050124 / 1051124 (core) | NR_AIML_NGRAN_enh | 19 | RAN3 | Network slicing; coverage and capacity optimization | Complete | [RP-251245](https://www.3gpp.org/ftp/tsg_ran/TSG_RAN/TSGR_108/Docs/RP-251245.zip) |
| 1110099 / 1111099 (core) | NR_AIML_NGRAN_Ph3 | 20 | RAN3 | UE trajectory across gNBs; lower-layer triggered mobility | 85%, target March 2027 | [RP-260773](https://www.3gpp.org/ftp/tsg_ran/TSG_RAN/TSGR_111/Docs/RP-260773.zip) |
| 1120108 | AIML_MGT_Ph3-OAM | 20 | SA5 | AI/ML management, phase 3 | 85%, target March 2027 | TS 28.105 |

The Release 18 NG-RAN item (941010, NR_AIML_NGRAN) covered load balancing, energy saving and mobility optimization, according to [RP-260773](https://www.3gpp.org/ftp/tsg_ran/TSG_RAN/TSGR_111/Docs/RP-260773.zip).

<h3 align="center" id="134-mapping-to-the-papers-functions">13.4 Mapping to the paper's functions</h3>

- 🟢 **Direct:** the 3GPP item addresses the same function (not necessarily with AI/ML).
- 🟡 **Related:** the item supports or partly overlaps with the function.
- ⚪ **None found:** no dedicated item in the Release 18–21 entries of the work plan.

| # | Paper function | Match | 3GPP item | What is and is not covered |
|---|---|:-:|---|---|
| A1 | Communication–sensing trade-off | 🟡 | FS_6G_Radio (1080072) | 6G study includes waveform and integration with communication; Release 20 evaluated the existing NR downlink waveform as baseline |
| A2 | Target detection | 🟢 | NR_Sensing_bis | UAV only; no AI/ML |
| A3–A6 | Angle, range, Doppler estimation | 🟢 | NR_Sensing_bis | Reports per-path measurements (Level C); the estimation algorithm is not part of the objectives |
| A7 | Tracking and predictive beamforming | 🟡 | NR_AIML_air; Sensing (TS 22.137) | AI/ML beam prediction uses beam measurements, not radar tracks. Tracking has stage 1 requirements |
| A8 | Target classification | 🟡 | FS_Sensing_NR | The channel model lets objects be distinguished; no classification function |
| A9 | Gesture and posture recognition | 🟡 | Sensing (TS 22.137) | Service requirements only (categories 6 and 7); outside Release 20 radio scope |
| A10 | Environmental sensing | 🟡 | Sensing (TS 22.137) | Service requirements only (category 5, e.g., rainfall, flooding) |
| A11 | Distributed sensing and fusion | 🟡 | FS_Sensing_NR_bis; Sensing-ARC | Multi-TRP results were evaluated and data goes to the SenF, but inter-gNB coordination was excluded |
| B1–B2 | Spectrum sensing | ⚪ | – | No dedicated item found |
| B3 | Modulation classification | ⚪ | – | – |
| B4, B6 | Waveform / RAT recognition | ⚪ | – | – |
| B5 | Jamming and anomaly detection | ⚪ | – | – |
| B7 | Transmitter positioning | 🟡 | NR_AIML_air; NR_pos_enh2 (981038) | AI/ML positioning of cooperative UEs; not non-cooperative emitters |
| B8 | Multi-task learning | ⚪ | – | – |
| B9 | Channel charting | 🟡 | NR_AIML_air | AI/ML positioning is related; charting itself is not in scope |

**Topics the paper covers only partly or not at all:**

| Topic | 3GPP item |
|---|---|
| 3GPP sensing architecture, core functions | Sensing-ARC (1110021), NR_Sensing_bis (1120123) |
| Model life cycle management | NR_AIML_air (1020093), NR_AIML_air_Ph2 (1080085), AIML_MGT_Ph3-OAM (1120108) |
| CSI prediction / CSI compression | NR_AIML_air / NR_AIML_air_Ph2 |
| Beam management | NR_AIML_air |
| Handover optimization | NR_AIML_Mob (1080087), NR_AIML_NGRAN_Ph3 (1110099) |
| Full duplex | NR_duplex_evo (1020090): sub-band full duplex at the gNB, for communication |
| Data collection | NR_AIML_air; NR_SON_MDT_Ph5 (1080092) |
| Energy saving | Netw_Energy_NR_enh (1020095) |
| Privacy | FS_Sensing_SEC (1090020), Sensing-SEC (1130011) |
| Numeric sensing requirements | Sensing (1000026), TS 22.137: see 13.5 |
| O-RAN RIC, xApps, rApps | Not a 3GPP topic; see O-RAN ALLIANCE specifications |
| Reconfigurable intelligent surfaces | None found; network-controlled repeaters (970079, NR_netcon_repeater) are the nearest |

<h3 align="center" id="135-official-sensing-targets-ts-22137-v2000-table-62-1">13.5 Official sensing targets (TS 22.137 V20.0.0, Table 6.2-1)</h3>

These are 5G service requirements, condensed. Check the [original table](https://www.3gpp.org/ftp/Specs/archive/22_series/22.137/) and its notes before using them as acceptance criteria.

| Category | Example | Position accuracy, H / V [m] | Range resolution [m] | Max latency [ms] | Refresh [s] | Missed detection [%] | False alarm [%] |
|---|---|---|---|---|---|---|---|
| 1 Detection/tracking | Human, UAV | 10 / 10 | 10 | 1000 | 1 | 5 | 2 |
| 2 Detection/tracking | Human, UAV (outdoor) | 2 / 5 | 1 | 1000 | 0.2 | 0.1–5 | 5 |
| 3 Detection/tracking | Human, animal, UAV | 1 / 1 | 1 | 100 or 1000; 5000 on highways | 0.05–1 | 2 | 2 |
| 4 Detection/tracking | Human, animal, UAV, AGV, vehicle | 0.5 / 0.5 | 0.5 | 100–5000 | 0.1 | 1 | 3 |
| 5 Environment | Rainfall, flooding | 10 / 0.2 | N/A | 60000 | 60–600 | 0.1–5 | 3 |
| 6 Human motion | Motions, activities | N/A | N/A | 60000 | 60 | 5 | 5 |
| 7 Hand gestures | Gestures | 0.2 / 0.2 | 0.375 | 5–50 | 0.1 | 5 | 5 |

Confidence level is 95%, except category 4, which uses 99% for public safety. Velocity requirements are omitted here.

<h3 align="center" id="136-what-this-means-for-aiml-design-interpretation">13.6 What this means for AI/ML design (interpretation)</h3>

| 3GPP fact (TR 38.765) | Consequence |
|---|---|
| Raw per-symbol data (Level A) is not supported for reporting, because of its transport load | Models that need raw data would have to run **at or near the gNB** |
| Per-path measurements (Level C) are agreed for specification; object-level reports (Level D) depend on resolving security and privacy | Models at the SenF should be designed for **detected paths**: fusion, tracking, clutter rejection |
| With high transmit power, 9 of 10 sources met the performance objectives using multiple or all TRPs, versus 3 of 11 using a single TRP | Supports the paper's case for **distributed sensing**; multi-node fusion is a strong AI/ML opportunity |

**Recommended starting points:**

1. **Closest to the standard:** AI/ML for UAV detection, clutter rejection and tracking on Level C data (A2, A7, A11). Use TS 22.137 targets and the Release 19 sensing channel model.
2. **Reuse, do not invent:** take LCM and data collection concepts from NR_AIML_air.
3. **Vendor or research territory:** spectrum sensing, RAT recognition and jammer detection (B1–B6). With no dedicated item found, expect proprietary interfaces.
4. **Watch:** FS_6G_Radio (1080072, [RP-261559](https://www.3gpp.org/ftp/tsg_ran/TSG_RAN/TSGR_112/Docs/RP-261559.zip)), 73% complete with a June 2027 target.
5. **Refresh this section** after the next full 3GPP work plan and in March 2027, when several Release 20 core items are due.

---

<h2 align="center" id="14-additional-details-from-the-paper">14. Additional details from the paper</h2>

<h3 align="center" id="141-why-combine-object-and-spectrum-sensing-i-a">14.1 Why combine object and spectrum sensing (§I-A)</h3>

- **Shared physics:** both analyze how radio waves interact with the environment.
- **Shared hardware:** modern devices can support both with the same RF front ends, which reduces duplication.
- **Example, smart factory:** automated vehicles use radar to avoid obstacles while spectrum sensors watch for interference. Combining them can link a moving interferer to a specific object, then trigger a frequency change, power control or maintenance.

<h3 align="center" id="142-taxonomy-details-fig-1">14.2 Taxonomy details (Fig. 1)</h3>

| Capability | What it determines | Example applications |
|---|---|---|
| Object detection | Presence of objects in the field of view | Security, surveillance, autonomous systems |
| Object positioning | Coordinates of a detected object | Navigation, collision avoidance |
| Object orientation | Angle or tilt relative to the radar | Robotics, AGVs, UAVs |
| Shape detection | Shape and structure | Safety, smart surveillance |
| Object tracking | Movement over time | Trajectory optimization, better beamforming |
| Environmental sensing | Materials, particle distribution | Weather prediction, network optimization |
| Channel estimation | Current channel | Equalization, adaptive coding, beamforming and modulation |
| Channel sounding | Propagation environment | Network planning |
| Spectrum usage | Free and occupied bands | Dynamic allocation, opportunistic access |
| Signal classification | Waveform and modulation | Anomaly and jamming detection |
| Emitter localization | Position of cooperative or unknown transmitters | Beamforming, action against illegitimate transmitters |

<h3 align="center" id="143-how-this-paper-differs-from-earlier-surveys-table-i-i-b">14.3 How this paper differs from earlier surveys (Table I, §I-B)</h3>

- The authors compare their work with 19 earlier surveys and tutorials published from 2010 to 2025.
- Those works mostly focus on one side: spectrum sensing and cognitive radio (for example [32], [33], [38], [43]), or radar-like ISAC (for example [13], [35], [40]).
- The closest in scope is [48], a survey of ML-enhanced ISAC, which the authors describe as predominantly about radar.
- **Claimed contribution:** to their knowledge, no earlier review treats sensing of physical objects and of the electromagnetic environment together.

<h3 align="center" id="144-key-equations">14.4 Key equations</h3>

The numbers in brackets are the paper's equation numbers. Notation is lightly simplified.

**Received signal (1) and multipath channel (2).** Every sensing task starts from these. Each path has a gain, delay and Doppler shift.

```math
s_{Rx}(t) = \int s_{Tx}(\tau)\, h(t,\tau)\, d\tau + n(t)
\qquad
h(t,\tau) = \sum_{\ell=0}^{L-1} \alpha_\ell\, \delta(\tau-\tau_\ell)\, e^{-j 2\pi f_{D,\ell} t}
```

**Cramér-Rao bound (5).** The lowest variance an unbiased estimator can reach, where I is the Fisher information matrix.

```math
\mathrm{var}(\hat\theta_i) \ge \left[ I^{-1}(\theta) \right]_{ii}
```

**Training losses: MSE (7) for estimation, cross-entropy (8) for classification.**

```math
L_{MSE} = \frac{1}{|B|} \sum_{i=1}^{|B|} (x_i - \hat{x}_i)^2
\qquad
L_{CE} = -\frac{1}{|B|} \sum_{i=1}^{|B|} t_i^{\top} \log p_i
```

**Communication–sensing trade-off (10).** The weight w_s sets the importance of sensing.

```math
L = (1-w_s)\, L_{comm} + w_s\, (L_{detect} + L_{angle})
```

**Range-Doppler matrix for OFDM (11).** R and X are the received and transmitted symbols, divided element by element. The F matrices are discrete Fourier transforms.

```math
RDM = \left| F_K^{*}\, (R \oslash X)\, F_M^{\top} \right|^2
```

**Array model for angle of arrival (15).** A holds the steering vectors, S the target signals and N the noise.

```math
Y = A(\theta)\, S + N
```

**Spectrum sensing decision (20).** A sub-band is declared occupied when the detector output exceeds the threshold γ.

```math
f(S_{RX_n}) \;\underset{H_0}{\overset{H_1}{\gtrless}}\; \gamma
```

**Signal classification (21).** Choose the most likely signal type.

```math
\hat{H} = \arg\max_n f(H_n \mid x, \Theta)
```

**Received power for blind positioning (24).** Power falls with distance according to the exponent β, with random shadowing n_j.

```math
P_j = P_0 - 10\, \beta \log_{10}(d_j / d_0) + n_j
```

**Multi-task loss (25).** The weight λ balances localization and classification.

```math
L_{total} = L_{MSE} + \lambda\, L_{CrossEntropy}
```

<h3 align="center" id="145-further-findings-by-function">14.5 Further findings by function</h3>

**Object sensing**

| Function | Additional finding |
|---|---|
| A1 Trade-off | Beamforming can respect legal transmit limits and choose suitable base stations in UE-centric sensing [82]. Vehicles can share observations as RL agents for more efficient allocation [85] |
| A1 Trade-off | RL also covers UAV-assisted ISAC, where flight paths are planned together with resources [77], [78] |
| A2 Detection | Detectors trained on scenario-specific data can beat generally optimal classical detectors without raising the false alarm rate, in simulation [79], [81] |
| A2 Detection | Spiking networks have been shown for joint detection and demodulation, aimed at low power [72] |
| A4 Estimation | Deep unfolding tunes the parameters of a bistatic ISAC algorithm for range, velocity and demodulation [70] |
| A5 Angle-range | The study behind Fig. 8 used synthetic data: 64 antennas, 256 subcarriers, up to 5 targets [120] |
| A7 Tracking | Predictive beamforming can be trained without labels [129], and raw data can replace the two-step "locate, then steer" approach [130] |
| A11 Fusion | Camera and GPS data improved mmWave drone beam prediction and cut training overhead [235] |

**Spectrum and emitter sensing**

| Function | Additional finding |
|---|---|
| B1 Spectrum sensing | A CNN on the power spectrum adapted to different noise types and detected unseen signals, with the largest gains at low SNR [165] |
| B1 Spectrum sensing | GAN-generated training data improved generalization and robustness [171] |
| B3 AMC | Selecting features by Bhattacharyya distance limits complexity by dropping redundant ones [183] |
| B4 Waveforms | A dataset of 8 waveforms (4G, 5G, Wi-Fi, Bluetooth, two radar and two ISAC types) shows heavily overlapping statistical features, so features alone are not enough [188] |
| B4 Waveforms | A CNN separated in-network users, out-of-network users and jammers [190] |
| B4 Wideband | A two-step method finds signals with YOLO on a spectrogram, then refines the class with a CNN [195] |
| B3–B4 | Combining raw data with expert features is a step toward explainability [193] |
| B6 Cooperative | Centralized training performs slightly better than distributed, but takes longer and needs more edge compute [204] |
| B8 Multi-task | The dual-task network used frames of 256 I and Q samples, with 4 LSTM and 2 fully connected layers [227] |
| B9 Channel charting | The example chart used a 2 × 4 antenna array at 1.272 GHz with 50 MHz bandwidth, and recovered the L-shaped area even with much of it in NLoS [231], [232] |

**Implementation**

| Topic | Additional finding |
|---|---|
| Front end | A direct-sampling design captures all mobile bands below 6 GHz used in Germany at once [237] |
| Antennas | A dynamic metasurface antenna prototype exists at 60 GHz [239]. Alternatives are movable [241], 6D movable [242] and pinching antennas [243] |
| RL for access | A fully distributed multi-agent RL protocol reported better throughput than 5G NR-U [252] |
| FL | Device scheduling limits the loss from imperfect model aggregation [254]. FL and RL can be combined for privacy and real-time adaptation [255] |
| Unsynchronized nodes | Options are FL, correcting timestamps afterwards, or algorithms that need no synchronization [227], [256] |
| Network choice | GNNs handle changing node order and interference between nodes. Transformers exploit a history of measurements |

<h3 align="center" id="146-where-each-figure-is-covered">14.6 Where each figure is covered</h3>

| Figure | Content | In this file |
|---|---|---|
| 1 | Sensing taxonomy | Diagram in section 2, table 14.2 |
| 2 | Organization of the paper | Not redrawn; "§" references point to the sections |
| 3 | ISAC setup | Diagram in section 4 |
| 4 | Trade-off examples | Diagram in A1 |
| 5, 7 | Learning-based detection and estimation | Diagram in A2 |
| 6 | Measured range-Doppler map: clutter masks the UAV until the background is subtracted | Described here only |
| 8 | Position error versus false alarm rate: model-based learning approaches the no-impairment baseline | A4–A6 table, 14.5 |
| 9 | Learned wall, floor and ceiling reflectivity | A10 |
| 10, 13 | Sub-bands marked free/occupied, or by signal type | Outputs in the B1–B2 diagram |
| 11, 14 | Cooperative sensing and classification | Diagram in B1–B2 |
| 12 | Sensing–throughput frame | Diagram in B1–B2 |
| 15 | Feature histograms: some modulations separate easily, waveforms overlap | 14.5 |
| 16 | Dual-task network | Diagram in B8 |
| 17 | Triplet and Siamese networks | Diagram in B9 |
| 18 | Reference positions versus learned chart | 14.5 |
| 19 | End-to-end vision | Diagram in section 6 |

<h3 align="center" id="147-the-authors-outlook-iii-i-iv-f-vi">14.7 The authors' outlook (§III-I, §IV-F, §VI)</h3>

- **Fair comparison is hard** today, because works use different assumptions and there is no universal dataset.
- **Multi-task learning is likely** for related passive tasks, but needs large amounts of data and GPU-accelerated platforms for real-time use.
- **Lightweight, low-power models** and dedicated AI accelerators are both needed.
- **Success factors:** domain knowledge, robustness, and a balance between distributed and centralized processing.

---

<h2 align="center" id="15-references-cited">15. References cited</h2>

These are the 129 references from the paper that this file cites, with the paper's own numbering. Titles, years and DOIs come from Crossref and OpenAlex, except the three 3GPP reports. Crossref's list runs one number behind the paper's from around [97], which is corrected here. A dash means no value was available. Years can differ slightly from the paper, because some works appear online before their issue date.

| No. | Title | Year | DOI |
|---|---|---|---|
| [6] | An Introduction to Deep Learning for the Physical Layer | 2017 | [10.1109/tccn.2017.2758370](https://doi.org/10.1109/tccn.2017.2758370) |
| [10] | 3GPP TR 37.817, Study on enhancement for data collection for NR and EN-DC | 2022 | – |
| [12] | Flexible and scalable broadband massive MIMO testbed for joint communication and sensing applications | – | – |
| [13] | Joint Radar and Communications: Architectures, Use Cases, Aspects of Radio Access, Signal Processing, and Hardware | 2024 | [10.1109/access.2024.3383771](https://doi.org/10.1109/access.2024.3383771) |
| [15] | Advancing Spectrum Anomaly Detection through Digital Twins | 2024 | [10.1109/mcom.001.2400221](https://doi.org/10.1109/mcom.001.2400221) |
| [20] | 3GPP TR 22.837, Feasibility study on integrated sensing and communication | 2024 | – |
| [32] | A Survey of Artificial Intelligence for Cognitive Radios | 2010 | [10.1109/tvt.2010.2043968](https://doi.org/10.1109/tvt.2010.2043968) |
| [33] | A Survey on Machine-Learning Techniques in Cognitive Radios | 2012 | [10.1109/surv.2012.100412.00017](https://doi.org/10.1109/surv.2012.100412.00017) |
| [35] | Integrated Sensing and Communications: Toward Dual-Functional Wireless Networks for 6G and Beyond | 2022 | [10.1109/jsac.2022.3156632](https://doi.org/10.1109/jsac.2022.3156632) |
| [38] | Advances in Machine Learning-Driven Cognitive Radio for Wireless Networks: A Survey | 2023 | [10.1109/comst.2023.3345796](https://doi.org/10.1109/comst.2023.3345796) |
| [40] | The Integrated Sensing and Communication Revolution for 6G: Vision, Techniques, and Applications | 2024 | [10.1109/jproc.2024.3397609](https://doi.org/10.1109/jproc.2024.3397609) |
| [43] | Machine Learning for Spectrum Sharing: A Survey | 2024 | [10.1561/1300000073](https://doi.org/10.1561/1300000073) |
| [48] | Advanced Learning Algorithms for Integrated Sensing and Communication (ISAC) Systems in 6G and Beyond: A Comprehensive Survey | 2025 | [10.1109/comst.2025.3584333](https://doi.org/10.1109/comst.2025.3584333) |
| [61] | 3GPP TR 38.901, Study on channel model for frequencies from 0.5 to 100 GHz | 2020 | – |
| [70] | ISAC-NET: Model-Driven Deep Learning for Integrated Passive Sensing and Communication | 2024 | [10.1109/tcomm.2024.3375818](https://doi.org/10.1109/tcomm.2024.3375818) |
| [72] | Neuromorphic Integrated Sensing and Communications | 2022 | [10.1109/lwc.2022.3231388](https://doi.org/10.1109/lwc.2022.3231388) |
| [75] | Deep Reinforcement Learning-Based Resource Allocation for Integrated Sensing, Communication, and Computation in Vehicular Network | 2024 | [10.1109/twc.2024.3470873](https://doi.org/10.1109/twc.2024.3470873) |
| [76] | Optimal Resource Allocation for Integrated Sensing and Communications in Internet of Vehicles: A Deep Reinforcement Learning Approach | 2024 | [10.1109/tvt.2024.3480277](https://doi.org/10.1109/tvt.2024.3480277) |
| [77] | Deep Reinforcement Learning Based Resource Allocation and Trajectory Planning in Integrated Sensing and Communications UAV Network | 2023 | [10.1109/twc.2023.3260304](https://doi.org/10.1109/twc.2023.3260304) |
| [78] | Integrated Sensing and Communications for Low-Altitude Economy: A Deep Reinforcement Learning Approach | 2025 | [10.1109/twc.2025.3583950](https://doi.org/10.1109/twc.2025.3583950) |
| [79] | Loss Design for Single-carrier Joint Communication and Neural Network-based Sensing | 2024 | [10.1109/wsa61681.2024.10511513](https://doi.org/10.1109/wsa61681.2024.10511513) |
| [80] | End-to-End Learning for Integrated Sensing and Communication | 2022 | [10.1109/icc45855.2022.9838308](https://doi.org/10.1109/icc45855.2022.9838308) |
| [81] | Autoencoder-based joint communication and sensing of multiple targets | – | – |
| [82] | A Deep-NN Beamforming Approach for Dual Function Radar-Communication THz UAV | 2024 | [10.1109/tvt.2024.3453194](https://doi.org/10.1109/tvt.2024.3453194) |
| [83] | Joint Communications and Sensing Hybrid Beamforming Design via Deep Unfolding | 2024 | [10.1109/jstsp.2024.3463403](https://doi.org/10.1109/jstsp.2024.3463403) |
| [84] | Transformer-Based Predictive Beamforming for Integrated Sensing and Communication in Vehicular Networks | 2024 | [10.1109/jiot.2024.3372060](https://doi.org/10.1109/jiot.2024.3372060) |
| [85] | Intelligent Resource Allocation in Joint Radar-Communication With Graph Neural Networks | 2022 | [10.1109/tvt.2022.3187377](https://doi.org/10.1109/tvt.2022.3187377) |
| [86] | Graph Neural Networks for Joint Communication and Sensing Optimization in Vehicular Networks | 2023 | [10.1109/jsac.2023.3322761](https://doi.org/10.1109/jsac.2023.3322761) |
| [87] | Learning to Beamform for Integrated Sensing and Communication: A Graph Neural Network With Implicit Projection Approach | 2025 | [10.1109/twc.2025.3550315](https://doi.org/10.1109/twc.2025.3550315) |
| [88] | Constellation Design for Integrated Sensing and Communication With Random Waveforms | 2024 | [10.1109/twc.2024.3453407](https://doi.org/10.1109/twc.2024.3453407) |
| [89] | Joint Optimization of Geometric and Probabilistic Constellation Shaping for OFDM-ISAC Systems | 2025 | [10.1109/jcs64661.2025.10880638](https://doi.org/10.1109/jcs64661.2025.10880638) |
| [90] | End-to-end Learning of Waveform Generation and Detection for Radar Systems | 2019 | [10.1109/ieeeconf44664.2019.9049027](https://doi.org/10.1109/ieeeconf44664.2019.9049027) |
| [91] | Vehicle Detection With Automotive Radar Using Deep Learning on Range-Azimuth-Doppler Tensors | 2019 | [10.1109/iccvw.2019.00121](https://doi.org/10.1109/iccvw.2019.00121) |
| [92] | DebriSense: Terahertz-based integrated sensing and communications (ISAC) for debris detection and classification in the Internet of Space (IoS) | 2024 | – |
| [93] | Benchmarking CFAR and CNN-Based Peak Detection Algorithms in ISAC Under Hardware Impairments | 2025 | [10.1109/wsa65299.2025.11202822](https://doi.org/10.1109/wsa65299.2025.11202822) |
| [95] | Measurement Testbed for Radar and Emitter Localization of UAV at 3.75 GHz | 2023 | [10.23919/eucap57121.2023.10133118](https://doi.org/10.23919/eucap57121.2023.10133118) |
| [103] | Deep Learning-Based DOA Estimation | 2024 | [10.1109/tccn.2024.3360527](https://doi.org/10.1109/tccn.2024.3360527) |
| [104] | A Deep Learning Based Super Resolution DoA Estimator With Single Snapshot MIMO Radar Data | 2022 | [10.1109/tvt.2022.3151674](https://doi.org/10.1109/tvt.2022.3151674) |
| [105] | SDOA-Net: An Efficient Deep-Learning-Based DOA Estimation Network for Imperfect Array | 2024 | [10.1109/tim.2024.3391338](https://doi.org/10.1109/tim.2024.3391338) |
| [106] | Two-Dimensional DOA Estimation via Deep Ensemble Learning | 2020 | [10.1109/access.2020.3005221](https://doi.org/10.1109/access.2020.3005221) |
| [107] | Robust DoA Estimation Using Denoising Autoencoder and Deep Neural Networks | 2022 | [10.1109/access.2022.3164897](https://doi.org/10.1109/access.2022.3164897) |
| [108] | Deep Learning-Based Multipath DoAs Estimation Method for mmWave Massive MIMO Systems in Low SNR | 2023 | [10.1109/tvt.2023.3239402](https://doi.org/10.1109/tvt.2023.3239402) |
| [109] | SubspaceNet: Deep Learning-Aided Subspace Methods for DoA Estimation | 2024 | [10.1109/tvt.2024.3496119](https://doi.org/10.1109/tvt.2024.3496119) |
| [110] | DA-MUSIC: Data-Driven DoA Estimation via Deep Augmented MUSIC Algorithm | 2023 | [10.1109/tvt.2023.3320360](https://doi.org/10.1109/tvt.2023.3320360) |
| [111] | Physically Parameterized Differentiable MUSIC for DoA Estimation with Uncalibrated Arrays | 2025 | [10.1109/icc52391.2025.11161736](https://doi.org/10.1109/icc52391.2025.11161736) |
| [112] | A Machine Learning Approach to DoA Estimation and Model Order Selection for Antenna Arrays With Subarray Sampling | 2021 | [10.1109/tsp.2021.3081047](https://doi.org/10.1109/tsp.2021.3081047) |
| [113] | Grid-Free Harmonic Retrieval and Model Order Selection Using Convolutional Neural Networks | 2024 | [10.23919/eucap60739.2024.10501588](https://doi.org/10.23919/eucap60739.2024.10501588) |
| [114] | Measurement-Based Evaluation of CNN-Based Detection and Estimation for ISAC Systems | 2025 | [10.1109/radar52380.2025.11031730](https://doi.org/10.1109/radar52380.2025.11031730) |
| [117] | Target Classification by mmWave FMCW Radars Using Machine Learning on Range-Angle Images | 2021 | [10.1109/jsen.2021.3092583](https://doi.org/10.1109/jsen.2021.3092583) |
| [118] | DeepReflecs: Deep Learning for Automotive Object Classification with Radar Reflections | 2021 | [10.1109/radarconf2147009.2021.9455334](https://doi.org/10.1109/radarconf2147009.2021.9455334) |
| [119] | Deep Learning-based Object Classification on Automotive Radar Spectra | 2019 | [10.1109/radar.2019.8835775](https://doi.org/10.1109/radar.2019.8835775) |
| [120] | Model-Based End-to-End Learning for Multi-Target Integrated Sensing and Communication Under Hardware Impairments | 2025 | [10.1109/twc.2024.3522667](https://doi.org/10.1109/twc.2024.3522667) |
| [121] | Semi-Supervised End-to-End Learning for Integrated Sensing and Communications | 2024 | [10.1109/icmlcn59089.2024.10624785](https://doi.org/10.1109/icmlcn59089.2024.10624785) |
| [122] | RADNet: A Radar Detection Network for Target Detection Using 3D Range-Angle-Doppler Tensor | 2023 | [10.1109/case56687.2023.10260345](https://doi.org/10.1109/case56687.2023.10260345) |
| [123] | SqueezeNet-Based Range, Angle, and Doppler Estimation for Automotive MIMO Radar Systems | 2022 | [10.1109/iscv54655.2022.9806088](https://doi.org/10.1109/iscv54655.2022.9806088) |
| [124] | 4D joint harmonic retrieval and model order estimation with convolutional neural networks | – | – |
| [129] | Learning-Based Predictive Beamforming for Integrated Sensing and Communication in Vehicular Networks | 2022 | [10.1109/jsac.2022.3180803](https://doi.org/10.1109/jsac.2022.3180803) |
| [130] | Deep Learning for ISAC-Enabled End-to-End Predictive Beamforming in Vehicular Networks | 2023 | [10.1109/icc45041.2023.10279351](https://doi.org/10.1109/icc45041.2023.10279351) |
| [132] | Deep Learning for Model-Based Multiobject Tracking | 2023 | [10.1109/taes.2023.3289164](https://doi.org/10.1109/taes.2023.3289164) |
| [133] | Transformer-based multi-object smoothing with decoupled data association and smoothing | 2023 | – |
| [137] | KalmanNet: Neural Network Aided Kalman Filtering for Partially Known Dynamics | 2022 | [10.1109/tsp.2022.3158588](https://doi.org/10.1109/tsp.2022.3158588) |
| [138] | Adaptive Kalmannet: Data-Driven Kalman Filter with Fast Adaptation | 2024 | [10.1109/icassp48485.2024.10447012](https://doi.org/10.1109/icassp48485.2024.10447012) |
| [139] | Uncertainty Quantification in Deep Learning Based Kalman Filters | 2024 | [10.1109/icassp48485.2024.10447987](https://doi.org/10.1109/icassp48485.2024.10447987) |
| [140] | Learning flock: Enhancing sets of particles for multi sub-state particle filtering with neural augmentation | 2024 | – |
| [146] | Gesture Recognition with mmWave Wi-Fi Access Points: Lessons Learned | 2023 | [10.1109/wowmom57956.2023.00027](https://doi.org/10.1109/wowmom57956.2023.00027) |
| [147] | Angle-Insensitive Human Motion and Posture Recognition Based on 4D Imaging Radar and Deep Learning Classifiers | 2022 | [10.1109/jsen.2022.3175618](https://doi.org/10.1109/jsen.2022.3175618) |
| [148] | Learning Radio Environments by Differentiable Ray Tracing | 2024 | [10.1109/tmlcn.2024.3474639](https://doi.org/10.1109/tmlcn.2024.3474639) |
| [149] | Fusion of Rain Radar Images and Wind Forecasts in a Deep Learning Model Applied to Rain Nowcasting | 2021 | [10.3390/rs13020246](https://doi.org/10.3390/rs13020246) |
| [150] | Deep Learning for Rain Fade Prediction in Satellite Communications | 2021 | [10.1109/gcwkshps52748.2021.9682090](https://doi.org/10.1109/gcwkshps52748.2021.9682090) |
| [151] | Signal Processing and Machine Learning Techniques for Terahertz Sensing: An overview | 2022 | [10.1109/msp.2022.3183808](https://doi.org/10.1109/msp.2022.3183808) |
| [153] | Semantic-Aware Monostatic ISAC System with Dynamic Multimodal Fusion | 2025 | [10.1109/iccc65529.2025.11148970](https://doi.org/10.1109/iccc65529.2025.11148970) |
| [154] | Integrated Sensing-Communication-Computation for Over-the-Air Edge AI Inference | 2023 | [10.1109/twc.2023.3306465](https://doi.org/10.1109/twc.2023.3306465) |
| [157] | DeepSense 6G: A Large-Scale Real-World Multi-Modal Sensing and Communication Dataset | 2023 | [10.1109/mcom.006.2200730](https://doi.org/10.1109/mcom.006.2200730) |
| [158] | DISC: A Dataset for Integrated Sensing and Communications in mmWave Systems | 2025 | [10.1109/mcom.002.2400687](https://doi.org/10.1109/mcom.002.2400687) |
| [159] | Sensiverse: A dataset for isac study | 2023 | – |
| [165] | Spectrum sensing based on deep learning classification for cognitive radios | 2020 | [10.23919/jcc.2020.02.012](https://doi.org/10.23919/jcc.2020.02.012) |
| [167] | DeepSweep: Parallel and Scalable Spectrum Sensing via Convolutional Neural Networks | 2024 | [10.1109/icmlcn59089.2024.10624803](https://doi.org/10.1109/icmlcn59089.2024.10624803) |
| [168] | Spectrum Transformer: An Attention-Based Wideband Spectrum Detector | 2024 | [10.1109/twc.2024.3391515](https://doi.org/10.1109/twc.2024.3391515) |
| [169] | DeepSense: Fast Wideband Spectrum Sensing Through Real-Time In-the-Loop Deep Learning | 2021 | [10.1109/infocom42981.2021.9488764](https://doi.org/10.1109/infocom42981.2021.9488764) |
| [170] | Generative Adversarial Learning for Spectrum Sensing | 2018 | [10.1109/icc.2018.8422223](https://doi.org/10.1109/icc.2018.8422223) |
| [171] | Spectrum Sensing Based on Spectrogram-Aware CNN for Cognitive Radio Network | 2022 | [10.1109/lwc.2022.3194735](https://doi.org/10.1109/lwc.2022.3194735) |
| [174] | Hierarchical Cooperative LSTM-Based Spectrum Sensing | 2023 | [10.1109/lcomm.2023.3241664](https://doi.org/10.1109/lcomm.2023.3241664) |
| [175] | Intelligent Spectrum Sensing: An Unsupervised Learning Approach Based on Dimensionality Reduction | 2022 | [10.1109/icc45855.2022.9839170](https://doi.org/10.1109/icc45855.2022.9839170) |
| [176] | Collaborative Learning-Based Spectrum Sensing Under Partial Observations | 2024 | [10.1109/tccn.2024.3391320](https://doi.org/10.1109/tccn.2024.3391320) |
| [181] | Deep neural network-based automatic modulation classification technique | 2016 | [10.1109/ictc.2016.7763537](https://doi.org/10.1109/ictc.2016.7763537) |
| [183] | Novel Feature Selection Method Using Bhattacharyya Distance for Neural Networks Based Automatic Modulation Classification | 2019 | [10.1109/lsp.2019.2957924](https://doi.org/10.1109/lsp.2019.2957924) |
| [188] | Supervised Learning of Wireless Signal Waveforms in the Era of Radar-Communications Convergence | 2025 | [10.23919/wmnc67099.2025.11299273](https://doi.org/10.23919/wmnc67099.2025.11299273) |
| [190] | Deep Learning for RF Signal Classification in Unknown and Dynamic Spectrum Environments | 2019 | [10.1109/dyspan.2019.8935684](https://doi.org/10.1109/dyspan.2019.8935684) |
| [192] | Automatic Modulation Classification for OFDM Systems Using Bi-Stream and Attention-Based CNN-LSTM Model | 2024 | [10.1109/lcomm.2023.3348512](https://doi.org/10.1109/lcomm.2023.3348512) |
| [193] | Data and Knowledge Dual-Driven Automatic Modulation Classification for 6G Wireless Communications | 2023 | [10.1109/twc.2023.3316197](https://doi.org/10.1109/twc.2023.3316197) |
| [195] | An End-to-End Deep Learning Framework for Wideband Signal Recognition | 2023 | [10.1109/access.2023.3280454](https://doi.org/10.1109/access.2023.3280454) |
| [196] | Performance Analysis of Convolutional Neural Networks with Different Window Functions for Automatic Modulation Classification | 2022 | [10.1109/ictc55196.2022.9952750](https://doi.org/10.1109/ictc55196.2022.9952750) |
| [198] | A Defensive Strategy Against Beam Training Attack in 5G mmWave Networks for Manufacturing | 2023 | [10.1109/tifs.2023.3265341](https://doi.org/10.1109/tifs.2023.3265341) |
| [202] | Deep Learning Models for Wireless Signal Classification With Distributed Low-Cost Spectrum Sensors | 2018 | [10.1109/tccn.2018.2835460](https://doi.org/10.1109/tccn.2018.2835460) |
| [203] | Deep Learning-Based Cooperative Automatic Modulation Classification Method for MIMO Systems | 2020 | [10.1109/tvt.2020.2976942](https://doi.org/10.1109/tvt.2020.2976942) |
| [204] | Distributed Learning for Automatic Modulation Classification in Edge Devices | 2020 | [10.1109/lwc.2020.3016822](https://doi.org/10.1109/lwc.2020.3016822) |
| [205] | Toward Collaborative and Channel-Robust Automatic Modulation Classification for OFDM Signals | 2024 | [10.1109/lwc.2024.3457920](https://doi.org/10.1109/lwc.2024.3457920) |
| [206] | Attention Enhanced Multi-Agent Reinforcement Learning for Cooperative Spectrum Sensing in Cognitive Radio Networks | 2024 | [10.1109/tvt.2024.3384393](https://doi.org/10.1109/tvt.2024.3384393) |
| [207] | Multi-band sub-GHz technology recognition on NVIDIA’s Jetson Nano | 2020 | [10.1109/vtc2020-fall49728.2020.9348566](https://doi.org/10.1109/vtc2020-fall49728.2020.9348566) |
| [208] | Joint Detection and Classification of RF Signals Using Deep Learning | 2021 | [10.1109/vtc2021-spring51267.2021.9449073](https://doi.org/10.1109/vtc2021-spring51267.2021.9449073) |
| [209] | Waveform Classification in Radar-Communications Coexistence Scenarios | 2020 | [10.1109/globecom42002.2020.9322442](https://doi.org/10.1109/globecom42002.2020.9322442) |
| [212] | Over-the-Air Deep Learning Based Radio Signal Classification | 2018 | [10.1109/jstsp.2018.2797022](https://doi.org/10.1109/jstsp.2018.2797022) |
| [213] | RML22: Realistic Dataset Generation for Wireless Modulation Classification | 2023 | [10.1109/twc.2023.3254490](https://doi.org/10.1109/twc.2023.3254490) |
| [214] | A Wideband Signal Recognition Dataset | 2021 | [10.1109/spawc51858.2021.9593265](https://doi.org/10.1109/spawc51858.2021.9593265) |
| [215] | Spectrogram Data Set for Deep-Learning-Based RF Frame Detection | 2022 | [10.3390/data7120168](https://doi.org/10.3390/data7120168) |
| [216] | Detection of Co-Existing RF Signals in CBRS Using ML: Dataset and API-Based Collection Testbed | 2023 | [10.1109/mcom.002.2200682](https://doi.org/10.1109/mcom.002.2200682) |
| [222] | Experimental Performance of Blind Position Estimation Using Deep Learning | 2022 | [10.1109/globecom48099.2022.10001103](https://doi.org/10.1109/globecom48099.2022.10001103) |
| [223] | Indoor Positioning Using Correlation Based Signal Analysis and Convolutional Neural Networks | 2024 | [10.1109/iswcs61526.2024.10639139](https://doi.org/10.1109/iswcs61526.2024.10639139) |
| [225] | Spectrum Sensing With Deep Clustering: Label-Free Radio Access Technology Recognition | 2024 | [10.1109/ojcoms.2024.3436601](https://doi.org/10.1109/ojcoms.2024.3436601) |
| [226] | LSTM-DNN-Based Joint Wireless Signal Waveform Classification and Blind Transmitter Localization | 2024 | [10.1109/iswcs61526.2024.10639099](https://doi.org/10.1109/iswcs61526.2024.10639099) |
| [227] | Dual-Task Supervised Learning for Distributed Spectrum Monitoring Applications | 2025 | [10.1109/eucnc/6gsummit63408.2025.11037089](https://doi.org/10.1109/eucnc/6gsummit63408.2025.11037089) |
| [230] | Angle-Delay Profile-Based and Timestamp-Aided Dissimilarity Metrics for Channel Charting | 2024 | [10.1109/tcomm.2024.3386571](https://doi.org/10.1109/tcomm.2024.3386571) |
| [231] | Uncertainty-Aware Dimensionality Reduction for Channel Charting with Geodesic Loss | 2024 | [10.1109/ieeeconf60004.2024.10942819](https://doi.org/10.1109/ieeeconf60004.2024.10942819) |
| [232] | A distributed massive MIMO channel sounder for 'big CSI data'-driven machine learning | – | – |
| [235] | Towards Real-World 6G Drone Communication: Position and Camera Aided Beam Prediction | 2022 | [10.1109/globecom48099.2022.10000718](https://doi.org/10.1109/globecom48099.2022.10000718) |
| [237] | Hybrid Sensing and Communications Receiver Front-End for Mobile Communications Applications | 2023 | [10.1109/lamc59011.2023.10375541](https://doi.org/10.1109/lamc59011.2023.10375541) |
| [239] | 60 GHz Programmable Dynamic Metasurface Antenna (DMA) for Next-Generation Communication, Sensing, and Imaging Applications: From Concept to Prototype | 2024 | [10.1109/ojap.2024.3386452](https://doi.org/10.1109/ojap.2024.3386452) |
| [241] | A Tutorial on Movable Antennas for Wireless Networks | 2025 | [10.1109/comst.2025.3546373](https://doi.org/10.1109/comst.2025.3546373) |
| [242] | Exploiting Six-Dimensional Movable Antenna for Wireless Sensing | 2024 | [10.1109/lwc.2024.3487966](https://doi.org/10.1109/lwc.2024.3487966) |
| [243] | Pinching Antennas: Principles, Applications and Challenges | 2025 | [10.1109/mwc.2025.3607867](https://doi.org/10.1109/mwc.2025.3607867) |
| [248] | Privacy-Preserving Schemes for Safeguarding Heterogeneous Data Sources in Cyber-Physical Systems | 2021 | [10.1109/access.2021.3069737](https://doi.org/10.1109/access.2021.3069737) |
| [249] | A Survey on Security and Privacy Issues in Edge-Computing-Assisted Internet of Things | 2020 | [10.1109/jiot.2020.3015432](https://doi.org/10.1109/jiot.2020.3015432) |
| [252] | Wireless MAC Protocol Synthesis and Optimization With Multi-Agent Distributed Reinforcement Learning | 2024 | [10.1109/lnet.2024.3503289](https://doi.org/10.1109/lnet.2024.3503289) |
| [254] | Device Scheduling in Over-the-Air Federated Learning Via Matching Pursuit | 2023 | [10.1109/tsp.2023.3284376](https://doi.org/10.1109/tsp.2023.3284376) |
| [255] | Optimizing Federated Learning on Non-IID Data with Reinforcement Learning | 2020 | [10.1109/infocom41043.2020.9155494](https://doi.org/10.1109/infocom41043.2020.9155494) |
| [256] | Federated Learning for Internet of Things: A Comprehensive Survey | 2021 | [10.1109/comst.2021.3075439](https://doi.org/10.1109/comst.2021.3075439) |
| [265] | Generative AI-Empowered Resilient Adaptive ISAC Against Adversarial Machine Learning Attacks | 2025 | [10.1109/tvt.2025.3583924](https://doi.org/10.1109/tvt.2025.3583924) |
| [269] | Large wireless localization model (LWLM): A foundation model for positioning in 6G networks | 2025 | – |
| [270] | A Foundation Model for Wireless Technology Recognition and Localization Tasks | 2025 | [10.1109/ojcoms.2025.3636436](https://doi.org/10.1109/ojcoms.2025.3636436) |
