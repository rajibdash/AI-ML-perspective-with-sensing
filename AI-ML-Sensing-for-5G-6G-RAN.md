# AI/ML Support for Radio Sensing in 5G/6G RAN

**Source:** V. Shatov, S. Schieler, C. Muth et al., "Integrated Radio Sensing Capabilities for 6G Networks: AI/ML Perspective," *IEEE Communications Surveys & Tutorials*, vol. 28, pp. 5081–5120, 2026. DOI: [10.1109/COMST.2026.3668458](http://dx.doi.org/10.1109/COMST.2026.3668458). PDF in this repo: `AI:ML Perspective Of Sensing for Radios.pdf`.

**How to read this file**

- The coverage section and sections 1–9 summarize the paper. Section 12 records its ownership details. Section 13 comes from 3GPP documents, not from the paper. "§" is the paper's section number, and "[n]" is its reference number.
- Section 10 and anything marked **(Interpretation)** are not from the paper. They are suggestions built on it.
- Performance figures are the ones the paper reports from the cited works. They come from different setups and are not directly comparable.

## Contents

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

---

## Work items: covered and not covered

The paper never uses the terms "work item" or "study item" and gives no 3GPP work item codes. Here, **"work item" means a RAN-relevant topic**. For official 3GPP work items and their codes, see [section 13](#13-official-3gpp-work-items-and-mapping). The status shows how far the PDF covers it, based on a read of the text and a keyword search of the body.

- ✅ **Covered:** has its own section or a detailed discussion with AI/ML methods.
- 🟡 **Partly covered:** mentioned or listed, but with little AI/ML detail.
- ❌ **Not covered:** not discussed in the body of the paper.

### ✅ Covered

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

### 🟡 Partly covered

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

### ❌ Not covered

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

### PDF content left out of this file

- Equations and mathematical derivations (§II–IV).
- All figures; Figs. 1 and 19 are only paraphrased.
- Table I (comparison with earlier surveys), Table II (notation) and the related-work review (§I-B).
- The full list of 270 references. Reference numbers here point to the list in the PDF.

---

## 1. Key messages

1. **Radio sensing answers two questions.** "What is physically there?" (object sensing, using a transmitted signal) and "Who is transmitting, and from where?" (spectrum and emitter sensing, which is passive). The paper argues that 6G needs both.
2. **AI/ML helps most where models break down:** hardware impairments, clutter, non-line-of-sight, unknown signals, and optimization problems too complex to solve classically.
3. **Hybrid beats pure black box in many cases.** Model-based learning keeps the classical algorithm and trains only parts of it. It needs less data and is easier to interpret.
4. **Expect many specialized models, not one unified model** (§III-I). Foundation models are a newer direction that could combine tasks (§V-B4).
5. **The main blockers are data, real-time compute, generalization, robustness and explainability.** Practical implementations are mostly still in their infancy (§I-A).

---

## 2. Master list of AI/ML-supported sensing functions

The "RAN use" column combines applications the paper names in Fig. 1 and the text.

### A. Object sensing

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

### B. Spectrum and emitter sensing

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

## 3. Why AI/ML, and which method for what

### 3.1 Where classical methods fall short (§I-A)

| Classical limitation | What ML offers |
|---|---|
| Idealized assumptions (Gaussian noise, linearity) do not hold | Learns from real signals, including hardware effects |
| Poor scaling to raw IQ and multi-modal data | Learns directly from high-dimensional data |
| Static rules in changing environments | Can adapt or be retrained online |
| No reliable explicit model (e.g., anomalies) | Learns patterns from data |

### 3.2 Learning paradigms

| Paradigm | Data needed | Sensing use in the paper |
|---|---|---|
| Supervised | Labeled | Detection, estimation, classification |
| Unsupervised / self-supervised | Unlabeled | Channel charting, clustering, anomaly detection |
| Reinforcement learning (RL) | Interaction with an environment | Resource allocation, beamforming, sensor scheduling |
| Federated learning (FL) | Local data; only model parameters are shared | Privacy-preserving distributed sensing |
| Multi-task learning (MTL) | Labels per task when supervised | Joint classification and localization |

### 3.3 Architectures

| Architecture | Best suited to |
|---|---|
| CNN | Image-like inputs: spectrograms, range-Doppler maps, constellations |
| RNN / LSTM | Time sequences such as IQ samples; tracking |
| Transformer | Long sequences, wideband spectrum, multi-target tracking |
| GNN | Networks of nodes, interference, multi-device allocation |
| Autoencoder | Denoising, anomaly detection |
| GAN | Generating extra training data; attack detection |
| Spiking NN | Energy-efficient sensing on neuromorphic hardware |

### 3.4 Input data: richness versus cost

| Input | Advantage | Drawback |
|---|---|---|
| Raw IQ samples | Richest practical representation; includes hardware effects | More compute and longer inference |
| CSI | Compact; independent of the transmit signal | Needs pilots or a known transmit signal |
| Range-Doppler matrix | Natural for detection and classification | Fewer features than camera images |
| Spectrogram | Allows image-recognition methods | Costly preprocessing; loses phase |
| Statistical features (moments, cumulants) | Lightweight; robust at low SNR | Limited when signals look alike |
| RSS | Simple, low-cost sensors | Discards much of the signal information |

### 3.5 Reducing complexity (§II-D)

- **Model-based learning (MBL):** makes selected parameters of a classical algorithm trainable.
- **Deep unfolding:** turns each iteration of an iterative algorithm into a trainable layer.
- **Spiking NNs:** event-driven processing that promises lower power.
- Assess **training** and **inference** complexity separately. Inference runs repeatedly on constrained hardware.

---

## 4. Object sensing (radar-like ISAC)

**Basic flow:** transmit signal → reflection from target → channel estimate at one or more receivers → detection → parameter estimation → tracking or classification.

### A1. Communication–sensing trade-off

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

### A2. Target detection

- **Classical:** Neyman-Pearson detector, CFAR.
- **Limits:** needs a noise estimate; struggles with clutter, ghost targets, extended targets and closely spaced targets.
- **AI/ML approach:** treat each cell of a range-Doppler grid as a target / no-target classification.
- **Evidence:**
  - Learned waveform and detector were more robust in clutter and colored noise [90].
  - A CNN separated closely spaced targets of similar magnitude better than CFAR, and otherwise performed similarly [93].
  - Detection and classification can be solved jointly [91], [92].

### A3. Angle-of-arrival (AoA) estimation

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

### A4–A6. Range, Doppler and joint estimation

| Function | AI/ML approach | Reported result |
|---|---|---|
| Range-Doppler | NN provides the starting point for gradient-based MLE [112], [113] | Shorter runtime with accuracy maintained |
| Range-Doppler | CNN trained on synthetic data, transferred to measurements [114] | Reduces the need for costly measurement campaigns |
| Angle-range | MBL learns true antenna positions [120] | Approaches the no-impairment baseline; beats model-based calibration |
| Angle-range | Unsupervised learning with pseudo-labels [121] | Compensates impairments without labeled data |
| 4D joint (delay, Doppler, azimuth, elevation) | CNN combined with MLE [124] | High accuracy with significant runtime advantage |
| Angle-range-Doppler | DL on mmWave radar [122]; ML against clutter and jamming [123] | Better accuracy and resilience |

### A7. Tracking

- **Classical:** Kalman and particle filters, multi-object trackers.
- **Limits:** data association is super-exponential in time steps; filters degrade if the motion model is wrong.
- **AI/ML approach:** LSTM for predictive beamforming [129], [130]; transformers for multi-target trajectories [132], [133]; NN-augmented Kalman filter [137]–[139] and particle filter [140].

### A8–A9. Target, gesture and posture classification

- Radar target classification has been shown with three [117], four [118] and six [119] classes.
- Radar is robust to lighting and needs no wearable sensor.
- Practical demonstrations: gesture recognition with mmWave access points [146] and posture classification with 4D imaging radar [147].

### A10. Environmental sensing

- Weather classification from fused radar images and wind forecasts [149].
- Rain-fade prediction for satellite links, using a CNN on satellite radar images [150].
- Material parameter sensing, including at THz [151], and learned reflectivity to improve digital twins through ray tracing [148].
- **Open point:** how much geometric and material detail a digital twin needs is still unclear.

### A11. Distributed sensing

- **Two problems:** share sensing data with little overhead, then fuse it across links, bands and sensor types.
- **Approach:** preprocess at each node (detect and estimate locally), then fuse.
- **Trade-off:** ML feature extraction with classical fusion [153] looks promising for signaling overhead. Full ML fusion [154] could perform better in hard scenarios.

---

## 5. Spectrum and emitter sensing

### B1–B2. Spectrum sensing

- **Problem:** for each sub-band, decide H0 (free) or H1 (occupied).
- **Classical:** energy detector, matched filter, cyclic feature detector. They work well only when channel and signal models are known.
- **Trade-off:** longer sensing improves reliability but cuts transmission time. Dedicated sensing nodes can reduce or remove this, at the cost of backhaul, power and delay.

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

### B3–B4, B6. Signal classification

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

### B5. Jamming and anomaly detection

- Autoencoder-based detection and mitigation for automated vehicles in mmWave factories [198].
- Unsupervised detection that compares the expected radio map with distributed RSS measurements; it also gives a rough location [15].
- **Requirement:** real-time operation and adaptation to new attack types.

### B7. Transmitter positioning

- **Blind (non-cooperative):** several sensing units report RSS or AoA to a central unit. RSS sensors are simpler and cheaper; AoA needs antenna arrays.
- A relatively small fully connected NN outperformed model-based positioning with RSS [222].
- **Coherent:** clock-synchronized units allow a richer input, the position information correlation matrix (PICM) [223].

### B8. Multi-task learning

- **Dual-task DNN:** classifies the waveform and locates the transmitter from the same IQ data, at low additional compute cost [226], [227]. Adding a "noise" class would add spectrum sensing as a third task.
- **Self-supervised clustering:** groups signals without labels, then assigns names such as 4G LTE, 5G NR, Wi-Fi or noise by hand. It beat autoencoder baselines with fewer parameters on three real-world datasets [225].

### B9. Channel charting

- Compresses high-dimensional CSI into a low-dimensional map that preserves relative positions.
- **Main advantage:** no absolute position labels, unlike fingerprinting. It works in both LoS and NLoS.
- **Triplet NN** is more flexible. **Siamese NN** can perform better if the dissimilarity metric is well chosen [230].
- **Assumption:** the environment is sufficiently static.

---

## 6. Combining the functions in the network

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

**End-to-end chain (Fig. 19):**

```text
Environment (objects, emitters, channels)
  → RF front ends (FR1, FR3, FR2, sub-THz)
  → Baseband (FPGA, ADC/DAC)
  → Fiber or wireless backhaul
  → Edge/cloud: preprocessing + AI/ML
  → Digital twin of the environment
  → Decision making and network adaptation
```

---

## 7. Implementation

### 7.1 Hardware (§V-B1)

- Wideband ADCs, RF amplifiers and antenna arrays able to capture several bands at once.
- Reconfigurable antennas: dynamic metasurface antennas and holographic MIMO.
- GPUs or TPUs for real-time inference. The alternatives are lighter models or compressed inputs, usually with some performance loss.
- Example testbed: the Open6GHub broadband 6G MIMO testbed [12].

### 7.2 Architecture (§V-B2)

The authors recommend **distributed, collaborative sensing** for accuracy, coverage, scalability and robustness. Node options are heterogeneous IoT devices, dedicated high-performance modules (possibly co-located with base stations), or a mix.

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

### 7.3 Adversarial robustness (§V-B3)

- **Threat:** small crafted disturbances to IQ samples, range-Doppler maps or CIRs can cause misclassification, false detections or false targets.
- **Defenses:** adversarial training, data augmentation, physical plausibility checks, and a GAN-based detector with adaptive transmission [265].
- **Status:** early stage for wireless sensing; the authors flag it as a key research direction.

### 7.4 Foundation models (§V-B4)

- Large telecom models could learn several sensing tasks in one framework.
- Early examples: a self-supervised localization model [269], and a transformer for joint technology recognition and localization [270].
- **Open points:** size, interpretability, and adaptation to wireless constraints.

---

## 8. Metrics and datasets

### 8.1 Metrics (§II-B)

| Metric | Measures | Use for |
|---|---|---|
| Detection probability | Target found when present | Objects, occupied bands |
| False alarm probability | Target reported when absent | Objects, occupied bands |
| MSE | Parameter estimation error | Angle, delay, position |
| GOSPA | Detection and position error combined | Multi-target or multi-source cases |
| Cramér-Rao bound (CRB) | Theoretical lower bound for unbiased estimators | Benchmarking; not a strict limit for ML, which is often biased |

### 8.2 Datasets (Table V)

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

## 9. Open challenges and standardization

### 9.1 Challenges

| Challenge | Affects | Direction given in the paper |
|---|---|---|
| Little labeled over-the-air data | All | Self-supervised learning, GANs, synthetic-to-real transfer |
| No universal, up-to-date benchmark | All | New datasets, including ISAC and distributed scenarios |
| Generalization to new environments | All | Model-based learning, online adaptation |
| Limited explainability | Deep learning models | Combine raw data with expert features |
| Real-time compute | Raw IQ, wideband | Lightweight models, accelerators |
| Latency, synchronization, overhead | Distributed sensing | Compression, FL, load balancing |
| Security and privacy | All | Adversarial training, FL |

### 9.2 Standardization status, as stated in the paper (§I-A)

- **3GPP Release 18** (finalized 2024): first study of AI for the 5G air interface, plus enhanced data collection.
- **3GPP Release 19:** continues this, focused on beam management and positioning. The paper calls it "ongoing", with completion scheduled for the end of 2025, so it is out of date here: the Release 19 AI/ML core work is now complete (see [section 13](#13-official-3gpp-work-items-and-mapping)).
- **6G:** envisioned by 3GPP and ITU as the first generation to enable ISAC.
- **Gap:** spectrum sensing gets much less standards attention than radar-like sensing. IEEE 802.15.22.3 activity appears to be on hold.

---

## 10. Suggested next actions (interpretation)

> This section is not from the paper. It is a suggested starting point, and the readiness view is a judgment based on the evidence above.

### 10.1 Suggested priority

| Priority | Function | Why |
|---|---|---|
| **1. Start now** | Spectrum sensing (B1), then RAT and jamming detection (B4, B5) | Passive, so no waveform change; sub-ms inference reported for narrowband |
| **1. Start now** | Channel charting (B9) | Uses CSI and needs no position labels; supports beam and resource decisions |
| **2. Prototype** | Detection and estimation with model-based learning (A2–A6) | Strong evidence, but needs a sensing-capable receiver and calibration |
| **2. Prototype** | Predictive beamforming with tracking (A7) | Direct RAN benefit; depends on reliable estimates |
| **3. Research** | Joint ISAC waveform and resource optimization (A1) | Changes the transmit side; standards dependent |
| **3. Research** | Distributed fusion, MM-MTL, foundation models (A11, §6, §7.4) | Highest potential, with open synchronization, data and compute issues |

### 10.2 Steps

1. **Choose one use case** and define its RAN action, e.g., "detect a jammer, then change frequency."
2. **Set targets:** detection and false alarm probability, position error, and an end-to-end latency budget. Section 13.5 gives the official 3GPP values for object sensing.
3. **Choose the data:** a public dataset from section 8.2 or ray-traced data to start.
4. **Build a classical baseline** (energy detector, CFAR or MUSIC).
5. **Add ML**, trying a hybrid model before a large black-box one.
6. **Compare fairly:** accuracy, preprocessing plus inference time, and performance in an unseen environment.
7. **Validate over the air**, then test robustness against adversarial signals.
8. **Decide placement:** edge or cloud, single node or distributed.

### 10.3 Decisions needed first

- Is the goal object sensing, spectrum sensing, or both?
- Which bands and hardware are available (FR1, FR2, SDR)?
- Is over-the-air data collection possible, and are there privacy limits?
- Is this for a 5G-Advanced deployment or 6G research?

---

## 11. Glossary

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

## 12. Ownership, copyright and funding

The PDF contains no section marked proprietary or confidential. These are the ownership and rights details it states.

### 12.1 Copyright notice (PDF page 1)

> © 2026 IEEE. Personal use of this material is permitted. Permission from IEEE must be obtained for all other uses, in any current or future media, including reprinting/republishing this material for advertising or promotional purposes, or reuse of any copyrighted component of this work in other works.

- **Required citation:** cite the original published paper (see the top of this file).
- **Copy in this repo:** downloaded from <https://research.chalmers.se>, 2026-12-23 09:05 UTC.

### 12.2 Authors and affiliations

| Authors | Affiliation |
|---|---|
| Victor Shatov, Norman Franchi | Institute for Smart Electronics and Systems (LITES), Friedrich-Alexander-Universität Erlangen-Nürnberg, Germany |
| Steffen Schieler, Sebastian Semper, Reiner Thomä | Electronic Measurements and Signal Processing Group, Technische Universität Ilmenau, Germany |
| Charlotte Muth, Laurent Schmalen | Communications Engineering Lab (CEL), Karlsruhe Institute of Technology, Germany |
| José Miguel Mateos-Ramos, Christian Häger, Henk Wymeersch | Department of Electrical Engineering, Chalmers University of Technology, Sweden |
| Ivo Bizon, Gerhard Fettweis | Vodafone Chair Mobile Communications Systems, Technische Universität Dresden, Germany |
| Florian Euchner, Stephan ten Brink | Institute of Telecommunications, University of Stuttgart, Germany |

### 12.3 Funding

| Funder | Project | Grant agreement |
|---|---|---|
| German Federal Ministry of Education and Research (BMBF) | Open6GHub | 16KISK005, 16KISK010 |
| German Federal Ministry of Education and Research (BMBF) | KOMSENS-6G | 16KISK123 |
| European Union, Horizon Europe | Hexa-X-II | 101095759 |

The work of Shatov and Franchi also contributes to the 6G-Valley innovation cluster.

### 12.4 Third-party material credited in the paper

| Item | Source | Rights stated |
|---|---|---|
| Fig. 9 (learned materials) | [148] | CC BY 4.0 |
| Fig. 15(a) (AMC feature histogram) | [181] | © 2016 IEEE |

### 12.5 Reuse notes (interpretation, not legal advice)

- This file paraphrases the paper and reproduces none of its figures. Tables here are condensed or adapted from it.
- The repo's `LICENSE` file should not be read as covering the IEEE paper.
- Check IEEE's terms before sharing the PDF publicly or reusing its figures or tables.

---

## 13. Official 3GPP work items and mapping

**Main source:** [3GPP Work Plan, version of 22 December 2026](https://www.3gpp.org/ftp/Information/WORK_PLAN/Work_plan_3gpp_2026_12_22.xlsx). Codes, status and percentages come from that file. Scopes come from the linked work item descriptions, except where a table says otherwise. This is an interim version: for RAN it updates completion percentages only, not new work items from the December 2026 plenary (RAN#114).

**The mapping to the paper's functions is an interpretation.** 3GPP does not reference this paper.

### 13.1 Main findings

1. **AI/ML and sensing are separate tracks in 3GPP today.** The Release 20 NR sensing study description, study report (TR 38.765) and work item description, the stage 1 requirements (TS 22.137) and the stage 2 work item description contain no mention of AI/ML.
2. **Release 20 radio sensing is narrow:** one base station both transmits and receives, the only target type is UAVs, and there is no UE impact.
3. **6G is where the two could meet.** The 6G radio study covers both AI/ML and sensing, but lists them as separate objectives.
4. **No dedicated 3GPP item was found for most of the paper's spectrum and emitter functions**, such as spectrum sensing, signal classification and jammer detection.

### 13.2 Sensing work items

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

### 13.3 AI/ML work items for RAN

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

### 13.4 Mapping to the paper's functions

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

### 13.5 Official sensing targets (TS 22.137 V20.0.0, Table 6.2-1)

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

### 13.6 What this means for AI/ML design (interpretation)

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
