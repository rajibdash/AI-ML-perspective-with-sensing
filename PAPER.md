<h1 align="center" id="paper">Calibration Before Capacity: A Reference Architecture and Reproducible Failure Study for AI-Assisted Sensing in 5G/6G Networks</h1>

<p align="center"><b>Rajib Dash</b><br>December 2026 • Preprint, not peer reviewed • <a href="PAPER.pdf">PDF version</a></p>

---

## Abstract

Mobile networks are gaining the ability to sense objects and radio emitters, and AI/ML is widely proposed to interpret what they sense. Our vision is a network that also knows **when its own senses cannot be trusted**. Software architects who must build such systems face two gaps. The standards define how sensing is requested but not where algorithms run, and published results rarely show how a pipeline fails when its calibration drifts. This paper addresses both. We synthesize 3GPP, ETSI and O-RAN research sources into a reference architecture that separates the sensing service, signal processing and model life cycle. We then study two pipelines on synthetic data: drone detection from OFDM echoes and spectrum sensing with a small learned detector. Removing static clutter raises detection of a weak drone from 51% to 100% of 200 scenes. A phase error of 2° then adds 15 false detections per map, and a one-step alignment removes them. In spectrum sensing, the learned detector finds the most signals, yet a 2 dB level drift raises its false alarms from 5% to 41%. Training on a wider range of noise levels limits this to 7%, and recalibration restores the 5% target. In these experiments, handling calibration changed reliability more than choosing a different detector did. We derive five architecture requirements from this result and demonstrate them with an operations agent. Across 10 simulated runs with drift and instability, it holds mean false alarms near 5%, while the same model without supervision reaches 41–48%. When no detector is reliable, the agent stops reporting. All code and data are released.

**Keywords:** integrated sensing and communication, 5G-Advanced, 6G, software architecture, systems engineering, MLOps, machine learning, O-RAN, drone detection, spectrum sensing, calibration drift

---

## 1. Introduction

A base station that transmits data also illuminates its surroundings. Its echoes carry the distance, speed and direction of nearby objects, including objects that never connect to the network. This is the basis of integrated sensing and communication (ISAC), a leading direction for 5G-Advanced and 6G [1], [2].

A recent survey organizes the role of AI/ML in this field into object sensing, which asks *what is there*, and spectrum and emitter sensing, which asks *who is transmitting* [1]. The survey is a strong basis for choosing algorithms. It does not aim to say how to assemble them into an operable system. Topics such as O-RAN integration and model life cycle management are outside its scope.

Standards fill part of the gap. 3GPP Release 20 specifies a Sensing Function (SenF) and a subscription-based sensing service [3]. The specification leaves the fusion of data from several base stations to the implementation. The Release 20 sensing documents we examined do not mention AI/ML (Section 3.1).

An architect therefore has to decide where processing runs, what crosses each interface and what must be monitored, often without evidence of how these pipelines fail. We ask three questions:

- **RQ1.** How can the standardized sensing service and proposed AI/ML hosting concepts be combined into one architecture?
- **RQ2.** How do calibration errors affect a classical and a learned sensing pipeline?
- **RQ3.** Which architecture requirements follow from those failures?

### 1.1 Vision: a network that knows when not to trust itself

Today, a sensing system reports what it sees. We argue that future networks should report **what they see and how far that result can be trusted**. A sense that is wrong without warning is worse than no sense at all, because people and machines act on it.

We call this *trust-aware sensing*. It rests on three principles:

1. **Sense yourself first.** The network measures its own condition, such as phase and level, with the same care as its surroundings.
2. **Say so when you are unsure.** A fault, a blind spot or a pause is a result that the client receives, not a hidden log entry.
3. **Recover within limits.** The network corrects small errors itself, falls back to simpler methods for larger ones, and stops when neither is reliable.

If this succeeds, a city, an airport or a rescue team could rely on the mobile network as a shared sense of its surroundings, without a separate sensor for each purpose. This paper takes a first, measurable step. It shows how sensing fails without self-awareness, and demonstrates a simple agent that applies the three principles in simulation. Section 11.1 describes the remaining path.

### 1.2 Contributions

1. A reference architecture that maps 3GPP sensing functions and O-RAN research proposals to clear responsibilities, and labels what is standardized and what is proposed (Section 5).
2. A reproducible failure study of two sensing pipelines, with confidence intervals or spread across repeats, and with low-cost corrections (Sections 6 and 7).
3. Systems engineering inputs for such a system, from stakeholder needs to a verification matrix, and five architecture requirements traced to results (Sections 4 and 8).
4. An open implementation of the model life cycle with an operations agent, tested in simulation (Section 8.3).

The individual signal processing methods are established. The contribution lies in combining them into an architecture-level failure analysis.

---

## 2. Related Work

**Sensing with communication signals.** Sturm and Wiesbeck showed how OFDM communication waveforms can also serve as radar signals [4]. Liu et al. review ISAC from theory to network design [2]. Saur et al. report detecting a small drone at up to 500 m with unmodified commercial 5G hardware, with detection gaps partly caused by low radial speed [5].

**Learned sensing.** Shatov et al. survey AI/ML across both kinds of sensing. They identify scarce labelled data, generalization and robustness as major obstacles, and describe hybrid models as a promising option [1].

**Detection under uncertainty.** Constant false alarm rate (CFAR) detectors adapt their threshold to the local background, and Rohling analyzed their behavior in clutter and multi-target scenes [6]. Tandra and Sahai proved that noise uncertainty creates an SNR limit below which an energy detector cannot be reliable, however long it observes [7]. Chaudhari et al. used the repeated cyclic prefix of OFDM signals for detection [8]. Our second experiment builds on the last two ideas.

**Architecture.** Polese et al. propose real-time sensing applications (dApps) at the distributed unit, an E3 interface to raw samples, and an orchestrator for the model life cycle [9]. Baena et al. propose a sensing service model for the E2 interface and measure a median closed loop of 4.6 ms in a prototype [10]. ETSI analyzes security, privacy and sustainability issues of ISAC [11].

**Machine learning systems.** Sculley et al. argue that the model is a small part of a real machine learning system, and that surrounding data dependencies and configuration carry much of the maintenance cost [12]. Our results show a concrete case of this in radio sensing.

**The gap.** The architecture proposals focus on access, latency and life cycle. The detection literature studies uncertainty inside one algorithm. We connect the two by asking which *architecture* requirements follow from calibration failures.

### 2.1 Vendor activity

Vendors are turning sensing into products. The following statements are the vendors' own and were not independently verified.

- **Ericsson** announced a multi-static ISAC system in November 2026. It expects sensing-only pilots in 2027 and broader deployment from 2028 [13].
- **Nokia** received a US government contract to build an end-to-end sensing prototype [14]. Its research arm published the field test in [5].
- **Samsung** and Verizon reported a trial that identifies crowded areas, using a radio unit that listens to transmissions from a 5G device [15].
- **ZTE** and China Unicom reported a millimetre-wave sensing network at an airport, with a detection accuracy of up to 98% [16].
- **Qualcomm** describes research prototypes for 6G sensing, including drone and vehicle detection [17].
- **NVIDIA** offers a developer kit with sensing applications and recorded datasets [18].

None of the announcements in [13]–[17] states a false alarm rate. Section 7 shows that detection figures alone can hide a failing system, so this omission matters to buyers. The companion guide compares [vendors and questions to ask them](ARCHITECTURE-GUIDE.md#10-vendor-landscape).

---

## 3. Method

### 3.1 Source synthesis

The architecture draws on four groups of sources: the survey [1], 3GPP specifications and work plan data, one ETSI group report [11] and two O-RAN research preprints [9], [10]. Vendor announcements were read for context only (Section 2.1). This was a purposive selection, not a systematic review.

To check the link between the two topics in 3GPP, we searched five Release 20 sensing documents for AI/ML terms: TR 38.765, RP-261901, RP-253246, TS 22.137 and SP-260297. None contained a mention. The accompanying [research summary](AI-ML-Sensing-for-5G-6G-RAN.md#13-official-3gpp-work-items-and-mapping) lists the work items and their status.

### 3.2 Experiments

We used synthetic data so that the ground truth is exact and each error source can be changed alone. Two pipelines were chosen to represent the survey's two kinds of sensing. For each, we introduced one calibration error, measured the damage, and tested a low-cost correction.

All experiments use Python and NumPy with fixed random seeds. Section 6 gives the setup, and the appendix explains how to reproduce it.

---

## 4. Systems Engineering Inputs

This section states what the system is for, what it must achieve and how it can fail. These inputs drive the architecture in Section 5. Items marked *derived* are our engineering judgment, not requirements from a standard.

### 4.1 Mission and stakeholders

**Mission:** detect small aerial objects in a defined area, using an existing mobile network, and alert an authorized application in time to act.

**Table 1.** Stakeholders and their needs.

| Stakeholder | Need |
|---|---|
| Client, such as an airport | Timely alerts, few false alarms, and a clear signal when sensing is unavailable |
| Network operator | No harm to communication service, controlled cost, simple operation |
| Public | No unauthorized observation |
| Regulator | Traceable permissions and decisions |
| AI/ML and radio engineers | Repeatable tests, and safe release and rollback of models |

**Operating concept:** the client subscribes for an area and time window. The network checks permission, senses, and reports events. If its condition worsens, it corrects itself, falls back or pauses, and tells the client.

### 4.2 Constraints and assumptions

- The radio and spectrum are shared with communication, which has priority.
- Release 20 supports gNB-based sensing of aerial objects only [3].
- Raw samples are too large and too sensitive to leave the site (*derived*).
- Fixed reflectors are present, and idle periods occur regularly (*assumed*). Sections 7 and 8 depend on this.

### 4.3 System requirements and verification

The performance values are those of TS 22.137, category 1, as condensed in the [research summary](AI-ML-Sensing-for-5G-6G-RAN.md#135-official-sensing-targets-ts-22137-v2000-table-62-1).

**Table 2.** System requirements and the state of their verification in this work.

| ID | The system shall... | Source | Evidence here | Status |
|:-:|---|---|---|---|
| **S1** | locate objects within 10 m horizontally and vertically | TS 22.137 | Simulated detections lie within about 3 m in range; angle was not simulated | Partly shown |
| **S2** | miss at most 5% of objects | TS 22.137 | 0.5% missed at −34 dB, but 41.5% at −37 dB (7.1) | Shown for strong enough echoes |
| **S3** | keep false alarms within 2% | TS 22.137 | At most about 0.01 false detections per map with alignment (7.2); the standard's own measure was not evaluated | Partly shown |
| **S4** | deliver results within 1000 ms, every 1 s | TS 22.137 | [Example budget](ARCHITECTURE-GUIDE.md#51-an-example-latency-budget-interpretation) of 500 ms | Not verified |
| **S5** | authorize each request by application, type, area and time | TS 23.137 | Automated tests of a mock service | Shown in the mock |
| **S6** | keep raw samples at the site | *Derived* | Architecture only | Not verified |
| **S7** | report faults and never fail silently | *Derived* | Automated tests of a mock service | Shown in the mock |
| **S8** | release a model only after validation and a shadow test | *Derived* | Automated tests of the catalog and agent | Shown in simulation |
| **S9** | keep false alarms under control when the receiver drifts | *Derived* | 10 simulated runs (8.3) | Shown in simulation |

### 4.4 Interfaces

**Table 3.** Interfaces that the design must manage.

| Interface | Between | Carries | Maturity |
|---|---|---|---|
| **N33, SEN1, SEN3** | Application, NEF and SenF | Subscriptions, results, status | Specified at stage 2 [3] |
| **SEN2** | SenF and gNB | Sensing parameters and data | Specified, with open editor's notes [3] |
| **E3** | gNB and dApp | Raw samples | Research proposal [9] |
| **E2 for sensing** | dApp and xApp | Detections, configuration | Research proposal [10] |
| **A1, O1, O2** | SMO, RIC and site | Policy, models, management | Existing O-RAN interfaces; use for sensing is proposed [9] |

### 4.5 Failure modes and responses

**Table 4.** Failure modes and effects analysis. The first six modes are examined in this paper.

| Failure mode | Effect | How it is noticed | Response |
|---|---|---|---|
| Oscillator phase error | False moving objects | Common phase rotation of fixed reflectors | Align phase before clutter removal |
| Receiver level drift | False alarms | Energy of idle captures | Recalibrate |
| Unstable receiver level | False alarms that recalibration cannot fix | False alarm rate on idle captures | Fall back, retrain, test in shadow mode |
| Interference in idle periods | No detector is reliable | The classical detector fails as well | Suspend and report |
| Object with no radial speed | Missed object | Cannot be noticed by this pipeline | Tell the client; use another sensor or angle |
| Strong reflector near the object | Missed object | Known map of fixed reflectors | Remove clutter first |
| Loss of the echo path | Missed objects that look like an empty area | Fixed reflectors disappear | Report a sensor fault |

---

## 5. Reference Architecture (RQ1)

### 5.1 Structure

```mermaid
flowchart TB
    AF["Application (AF)"]
    subgraph CORE["Service plane: 3GPP specification"]
        NEF["NEF<br/>exposure and authorization"]
        SENF["SenF<br/>select, process, expose"]
    end
    subgraph LIFE["Life cycle plane: research proposal"]
        SMO["SMO and rApps<br/>train, deploy, monitor"]
        RIC["Near-RT RIC xApps<br/>multi-site fusion"]
    end
    subgraph SITE["Signal plane: radio site"]
        GNB["gNB<br/>sensing entity"]
        DAPP["Sensing dApp<br/>signal processing"]
        CAL["Calibration monitor<br/>added by this paper"]
    end
    AF -->|"N33"| NEF
    NEF -->|"SEN1"| SENF
    SENF <-->|"SEN2"| GNB
    GNB -->|"E3"| DAPP
    GNB --> CAL
    CAL -->|"corrections"| DAPP
    CAL -->|"health"| SMO
    DAPP <-->|"E2"| RIC
    SMO -->|"A1"| RIC
```

**Fig. 1.** Reference architecture in three planes. The service plane follows TS 23.137 [3]. The E3 interface, sensing dApps and life cycle functions follow research proposals [9], [10]. The calibration monitor is our addition.

- **Service plane.** An application subscribes to sensing for an area and time window. The NEF authorizes outside applications, and the SenF authorizes the individual request, selects base stations and returns results.
- **Signal plane.** Raw samples are processed next to the radio. Only detections leave the site.
- **Life cycle plane.** Models are trained, cataloged, deployed and monitored. Detections from several sites can be fused here.

### 5.2 Data reduction as the organizing principle

Table 5 shows why the planes separate where they do. It assumes a 100 MHz carrier with 3,276 subcarriers and 28,000 symbols per second.

**Table 5.** Calculated data rate after each stage, for one antenna stream.

| Stage | Assumption | Data rate |
|---|---|--:|
| Raw samples | 32 bits per sample | 2.9 Gbps |
| Range-Doppler map | 524 × 64 cells of 32 bits, every 32 ms | 34 Mbps |
| Detections | 50 of 32 bytes, every 32 ms | 400 kbps |
| Tracks | 10 of 100 bytes, five times a second | 40 kbps |

Most of the reduction happens in the first step. This agrees with Polese et al., who estimate that accurate monostatic sensing needs up to gigabits per second of sample transfer and conclude that it cannot be moved off site [9].

This placement has a cost. Once samples are discarded, a calibration error can no longer be corrected centrally. **The component that sees raw samples must therefore also detect calibration errors.** Sections 6 and 7 test how much this matters.

---

## 6. Experimental Setup

### 6.1 Pipeline A: drone detection

The simulated channel estimate at subcarrier $n$ and symbol $m$ is

```math
h[n,m] = e^{j\theta_m} \sum_{p} a_p\, e^{j\phi_p}\, e^{-j 2\pi n \Delta f \frac{2R_p}{c}}\, e^{j 2\pi m T \frac{2 v_p f_c}{c}} + w[n,m]
```

where path $p$ has range $R_p$, radial speed $v_p$, amplitude $a_p$ and random phase $\phi_p$. The noise $w$ has unit power, and $\theta_m$ is a phase error shared by all subcarriers of one symbol.

Each scene has one drone at a random range of 100 to 700 m and ten static reflectors at random ranges of 50 to 750 m. The reflectors have amplitudes from 0.32 to 3.2 times the noise amplitude.

The pipeline has four steps:

1. **Clutter removal:** subtract the mean over symbols, which cancels anything static.
2. **Range-Doppler map:** apply Hann windows and Fourier transforms.
3. **CFAR detection:** compare each cell with the average of $N$ surrounding cells, using the threshold factor $N(P_{fa}^{-1/N} - 1)$ with $P_{fa} = 10^{-7}$ per cell.
4. **Peak selection:** keep local maxima.

The drone counts as detected if a peak lies within two range cells and 1.5 speed cells of the truth. Any other peak counts as a false detection. Without clutter removal, this includes the static reflectors.

**Calibration error:** $\theta_m$ is drawn independently per symbol from a normal distribution.

**Correction (phase alignment):** the static reflectors serve as a reference. With $\bar{h}[n]$ as the mean over symbols, each symbol is rotated by

```math
\hat{\theta}_m = \arg \sum_{n} h[n,m]\, \bar{h}^{*}[n]
```

### 6.2 Pipeline B: spectrum sensing

A receiver decides whether a capture of 20 OFDM symbols contains a signal or only noise. Its noise level varies by ±1 dB between captures. We compare five detectors:

| Detector | Basis |
|---|---|
| **Energy** | Average power of the capture |
| **Prefix** | Correlation between each symbol's cyclic prefix and its end, divided by power |
| **Learned** | Logistic regression on energy and prefix, trained with ±1 dB noise variation |
| **Learned, wide training** | The same model, trained with ±3 dB variation |
| **Learned, recalibrated** | The first learned model, with its energy input corrected from 20 idle captures |

Each threshold is set for 5% false alarms on noise-only captures.

**Calibration error:** after the thresholds are set, the receiver level drifts by −2 to +3 dB.

### 6.3 Parameters and statistics

**Table 6.** Main parameters.

| Parameter | Pipeline A | Pipeline B |
|---|---|---|
| Carrier / subcarrier spacing | 3.5 GHz / 30 kHz | Baseband only |
| Size | 3,276 subcarriers, 32 to 128 symbols | 64 subcarriers, prefix of 16 samples |
| Observation | One symbol per 0.5 ms slot | 20 symbols |
| Resolution | 1.53 m; 1.34 m/s at 64 symbols | Not applicable |
| Repeats | 200 random scenes per point | 10 seeds, 2,000 signal captures per SNR and 10,000 noise captures each |
| Uncertainty | 95% Wilson interval | Standard deviation across seeds |

---

## 7. Results (RQ2)

### 7.1 Clutter removal and observation time

![Two line charts. With clutter removal, detection reaches about 100 percent at minus 34 dB; without it, detection levels off near 51 percent. Longer observation detects slower drones.](figures/fig2-detection.png)

**Fig. 2.** Drone detection (a) by echo strength at 12 m/s, observed for 32 ms, and (b) by radial speed at −31 dB. Bands show 95% confidence intervals.

At −31 dB per sample, the drone is found in **200 of 200** scenes with clutter removal (95% interval 98–100%) and in **102 of 200** without it (44–58%). Without it, a stronger echo does not help: detection levels off near 51%.

The reason is masking. The CFAR background window spans about ±20 m, so a strong reflector inside it raises the threshold. A separate check of 300 scenes without clutter removal confirmed this. The drone was found in **0 of 138** scenes with a reflector within 20 m, and in **155 of 162** scenes without one.

Clutter removal has its own blind spot. A drone with **zero radial speed was never detected** at any observation time, because it is removed together with the buildings. Longer observation narrows the blind spot. At 0.5 m/s, detection rises from 0% at 16 ms to 13% at 32 ms and 100% at 64 ms. The field results in [5] show the same type of weakness at low radial speed.

### 7.2 Phase error

![Two line charts. Without alignment, false detections rise from near zero to about 50 per map as phase error grows to 8 degrees. With alignment they stay near zero.](figures/fig3-phase.png)

**Fig. 3.** Effect of phase error on (a) drone detection and (b) false detections, at −31 dB and 12 m/s.

**Table 7.** Effect of phase error, with and without alignment.

| Phase error (standard deviation) | Detected, without | Detected, aligned | False per map, without | False per map, aligned |
|:-:|--:|--:|--:|--:|
| 0° | 100% | 100% | 0.01 | 0.01 |
| 1° | 100% | 100% | 2.4 | 0.00 |
| 2° | 99.5% | 100% | 15.3 | 0.00 |
| 4° | 89% | 100% | 32.0 | 0.01 |
| 8° | 79% | 100% | 49.6 | 0.01 |

The failure is misleading. At 2° the drone is still found in 199 of 200 scenes, so a test that measures **only detection would pass**. Meanwhile, the map fills with false objects, because the phase error makes static buildings appear to move.

Alignment removes the problem at every tested level. It uses the reflectors that clutter removal would otherwise discard, so it must run **before** that step.

### 7.3 Spectrum sensing under drift

![Two line charts. The learned detector finds slightly more signals than the prefix detector. Under upward drift, false alarms of the energy and learned detectors climb steeply while the others stay near 5 percent.](figures/fig4-spectrum.png)

**Fig. 4.** (a) Detection without drift and (b) false alarms under drift. Bars show the standard deviation across 10 seeds.

**Table 8.** Spectrum sensing results in percent (mean ± standard deviation).

| Detector | Detected at −12 dB | Detected at −9 dB | False alarms, no drift | False alarms, +2 dB | False alarms, +3 dB |
|---|--:|--:|--:|--:|--:|
| Energy | 17.8 ± 0.8 | 30.9 ± 0.7 | 5.0 ± 0.3 | 99.4 ± 0.1 | 100.0 ± 0.0 |
| Prefix | 25.2 ± 1.0 | 72.3 ± 1.2 | 5.0 ± 0.4 | 5.0 ± 0.4 | 5.0 ± 0.4 |
| Learned | **28.6 ± 1.2** | **77.1 ± 0.9** | 5.1 ± 0.3 | 41.3 ± 4.4 | 71.9 ± 6.2 |
| Learned, wide training | 25.9 ± 1.0 | 73.2 ± 1.2 | 5.0 ± 0.4 | 7.1 ± 1.0 | 8.5 ± 1.5 |
| Learned, recalibrated | 26.9 ± 2.7 | 75.8 ± 2.7 | 4.6 ± 0.9 | 4.6 ± 0.9 | 4.6 ± 0.9 |

Without drift, the learned detector is the best at low SNR. It gains 4.8 percentage points over the prefix detector at −9 dB. With 2 dB of drift, its false alarms rise eightfold.

The cause is the energy input. It adds information while the receiver level is stable and misleads the model when it is not. The energy detector alone fails even more severely, in line with the known effect of noise uncertainty [7]. The prefix measure is divided by power, so a level change cannot affect it.

The two corrections behave differently:

- **Wide training** gives up most of the learned model's advantage in return for robustness. At −9 dB, 0.9 of the 4.8 points remain.
- **Recalibration** keeps more of the advantage (3.5 points) and holds the false alarm target. However, it needs idle periods, and estimating the level from 20 captures makes results vary more between repeats.

### 7.4 Answer to RQ2

Both pipelines worked well under the conditions they were set up for. Both failed after a small change in the radio, and in both cases the failure appeared mainly as **false alarms, not missed detections**. In both, a correction costing a few lines of code restored performance.

---

## 8. Architecture Requirements (RQ3)

**Table 9.** Requirements derived from the results.

| ID | Requirement | Evidence | Where it applies |
|:-:|---|---|---|
| **R1** | Process raw samples and correct calibration in the same place | Table 5; alignment needs data that is later discarded (7.2) | dApp at the site |
| **R2** | Make the calibration monitor a component with its own output, not a hidden step | 2° or 2 dB is enough to break a pipeline (7.2, 7.3) | Signal plane to SMO |
| **R3** | Monitor false alarms as closely as detections | Detection stayed at 99.5% while false objects rose to 15 per map (7.2) | Life cycle plane |
| **R4** | Expose the minimum detectable speed and observation time to clients | Objects with zero radial speed were never detected (7.1) | Service contract |
| **R5** | Test every model under drift before release, and keep a detector that does not depend on level as a fallback | The best detector without drift was second worst with it (7.3) | Model catalog |

### 8.1 Effect on the service contract

R4 and part of R2 reach the client. TS 23.137 lets a client request position accuracy, velocity accuracy, missed detection probability and false alarm probability [3]. **Minimum detectable speed is not in that list.** A client could therefore receive a valid "no object detected" result while a drone hovers in the area.

Until this is addressed in a standard, we suggest that operators document the limit in the service description. A client can then combine sensing with another source, such as a camera.

### 8.2 Practical guidance

The companion [Architecture Guide](ARCHITECTURE-GUIDE.md) expands these requirements into decision records, an example contract, a latency budget and a review checklist.

### 8.3 Demonstration: an agent that applies the requirements

To test whether the requirements can work together, we implemented the life cycle for pipeline B in [mlops/](mlops/README.md). It contains training, validation, a model catalog and an operations agent. The agent uses explicit rules, not a language model, so each decision can be explained and tested.

In every cycle the agent receives 200 idle captures and 800 traffic captures, half of which contain a signal at −9 to 0 dB. It never sees the true labels. It chooses among recalibrating, falling back to the prefix detector, retraining, testing a new model in shadow mode, and suspending. Each run has 28 cycles in five phases.

![Line chart of false alarms per cycle. The unsupervised model rises to about 40 to 50 percent under drift and 100 percent under interference. With the agent, false alarms stay near 5 percent, and reporting pauses during interference.](figures/ops-timeline.png)

**Fig. 5.** One example run. Labels show the agent's actions. The gap marks the cycles in which it suspended reporting.

**Table 10.** False alarms and detections in percent, over 10 runs (mean ± standard deviation).

| Phase | False alarms, unsupervised | False alarms, agent | Detected, unsupervised | Detected, agent |
|---|--:|--:|--:|--:|
| Normal | 5.2 ± 0.5 | 5.2 ± 0.5 | 97.8 ± 0.3 | 97.8 ± 0.3 |
| Level +2 dB | 40.8 ± 0.8 | 4.7 ± 0.6 | 99.9 ± 0.1 | 97.9 ± 0.5 |
| Unstable level | 48.2 ± 1.2 | 5.1 ± 0.3 | 98.4 ± 0.1 | 96.9 ± 0.3 |
| Interference | 100.0 ± 0.0 | Suspended | 100.0 ± 0.0 | Suspended |
| Recovered | 48.2 ± 1.1 | 5.4 ± 0.5 | 98.4 ± 0.3 | 97.1 ± 0.3 |

The agent holds the false alarm target in every phase in which it reports, at a cost of one to two percentage points of detection. During interference, the unsupervised model labels **every** capture as a signal, so its 100% detection has no value.

The agent is not perfect. In one of the 10 runs it retrained a healthy model after the interference ended, because its estimate from 200 idle captures was too noisy. The new model still passed its shadow test, but the work was unnecessary. We also designed both the faults and the rules, so this shows that the approach is feasible, not that it handles unknown faults.

---

## 9. Discussion

**What the results support.** In these two pipelines, changing how calibration was handled had a larger effect on false alarms than the step from the prefix detector to the learned detector had on detection. For an architect, this suggests funding monitoring and calibration before larger models.

**What they do not support.** They do not show that learned models are inferior. Our learned detector is deliberately small, and larger models may behave differently. Nor do they show that calibration dominates in every sensing task.

**A link between both failures.** Each pipeline depended on a quantity assumed to be constant: the oscillator phase in one, the receiver level in the other. Listing such assumptions for each component, and assigning a monitor to each one, is a simple design exercise that needs no radio expertise.

---

## 10. Threats to Validity

- **Synthetic data.** Real channels include multipath, moving clutter such as trees and cars, interference and hardware effects. The absolute numbers should not be used for planning.
- **Simplified errors.** Phase error is independent per symbol, and drift scales the whole capture. Real oscillators and receivers have more complex behavior.
- **Favorable correction.** Phase alignment relies on strong static reflectors. It may work poorly in open areas.
- **One antenna, one target.** Angle estimation, multi-site fusion and tracking were not tested. A tracker could remove some of the false detections.
- **Small learned model.** Logistic regression with two inputs does not represent deep networks.
- **Architecture only partly implemented.** The life cycle and a mock service run in simulation. The radio interfaces, the RIC and the core network functions were not deployed, and parts of the design rely on preprints that may change.
- **Known faults.** The agent was tested on faults we chose, and it relies on idle periods that a busy channel may not offer.
- **Vendor claims.** Section 2.1 relies on announcements that we could not verify.
- **Moving standards.** Statements about 3GPP reflect documents available in December 2026.

---

## 11. Conclusion and Future Work

We combined the standardized 5G sensing service with proposed AI/ML hosting concepts in one reference architecture, and examined how two sensing pipelines fail. Small calibration errors caused large increases in false alarms, even while detection looked healthy. Simple corrections worked, provided they ran where raw samples were still available.

The main lesson for architects is to treat calibration as a visible, monitored part of the system. Model capacity comes second.

### 11.1 The path to trust-aware sensing

**Table 11.** Steps toward the vision, each with a test that would show progress.

| Step | What the network can do | Evidence needed |
|---|---|---|
| **1. Self-checking** (this paper) | Notice known faults, correct them or stop | Simulation with chosen faults |
| **2. Proven on radio** | Do the same on recorded and live signals | False alarms on target for a full day on a 5G testbed |
| **3. Honest to clients** | Attach trust information to every result | A client makes better decisions with it than without it |
| **4. Shared trust** | Sites check each other and discount a faulty neighbour | Fusion stays accurate with one faulty site |
| **5. A dependable public sense** | Serve many users under clear privacy rules | Independent audit of accuracy and access |

Steps 2 to 5 are goals, not results.

### 11.2 Next steps

We plan to repeat the study on ray-traced and recorded radio data, to test deeper models under the same drift, to add tracking and multi-site fusion, and to measure the cost of the calibration monitor in a live radio stack.

---

## Data and Code Availability

All code, results and figures are in [this repository](https://github.com/rajibdash/AI-ML-perspective-with-sensing). No personal or measured radio data was used.

## Use of AI Tools

An AI assistant (Claude, Anthropic) was used to gather sources, write and run the experiment code, and draft the text.

---

## References

1. V. Shatov et al., "Integrated Radio Sensing Capabilities for 6G Networks: AI/ML Perspective," *IEEE Communications Surveys & Tutorials*, vol. 28, pp. 5081–5120, 2026. [doi:10.1109/COMST.2026.3668458](https://doi.org/10.1109/COMST.2026.3668458)
2. F. Liu et al., "Integrated Sensing and Communications: Toward Dual-Functional Wireless Networks for 6G and Beyond," *IEEE Journal on Selected Areas in Communications*, vol. 40, no. 6, pp. 1728–1767, 2022. [doi:10.1109/JSAC.2022.3156632](https://doi.org/10.1109/JSAC.2022.3156632)
3. 3GPP, "Integrated Sensing and Communication; Stage 2," TS 23.137 V20.0.0, Release 20, 2026. [PDF](https://www.3gpp.org/ftp/specs/PDF/2026-09/Rel-20/23_series/23137-k00.pdf)
4. C. Sturm and W. Wiesbeck, "Waveform Design and Signal Processing Aspects for Fusion of Wireless Communications and Radar Sensing," *Proceedings of the IEEE*, vol. 99, no. 7, pp. 1236–1259, 2011. [doi:10.1109/JPROC.2011.2131110](https://doi.org/10.1109/JPROC.2011.2131110)
5. S. Saur et al., "Reliable UAV Detection with ISAC," preprint, 2026. [arXiv:2605.23561](https://arxiv.org/abs/2605.23561)
6. H. Rohling, "Radar CFAR Thresholding in Clutter and Multiple Target Situations," *IEEE Transactions on Aerospace and Electronic Systems*, vol. AES-19, no. 4, pp. 608–621, 1983. [doi:10.1109/TAES.1983.309350](https://doi.org/10.1109/TAES.1983.309350)
7. R. Tandra and A. Sahai, "SNR Walls for Signal Detection," *IEEE Journal of Selected Topics in Signal Processing*, vol. 2, no. 1, pp. 4–17, 2008. [doi:10.1109/JSTSP.2007.914879](https://doi.org/10.1109/JSTSP.2007.914879)
8. S. Chaudhari, V. Koivunen and H. V. Poor, "Autocorrelation-Based Decentralized Sequential Detection of OFDM Signals in Cognitive Radios," *IEEE Transactions on Signal Processing*, vol. 57, no. 7, pp. 2690–2700, 2009. [doi:10.1109/TSP.2009.2019176](https://doi.org/10.1109/TSP.2009.2019176)
9. M. Polese, R. Gangula and T. Melodia, "Enabling Programmable Inference and ISAC at the 6GR Edge with dApps," preprint, 2026. [arXiv:2603.29146](https://arxiv.org/abs/2603.29146)
10. E. Baena et al., "Toward Native ISAC Support in O-RAN Architectures for 6G," preprint, 2026. [arXiv:2603.03607](https://arxiv.org/abs/2603.03607)
11. ETSI, "GR ISC 004 V1.1.1," Industry Specification Group ISAC, Feb. 2026. [ETSI deliverables](https://www.etsi.org/deliver/etsi_gr/ISC/001_099/004/)
12. D. Sculley et al., "Hidden Technical Debt in Machine Learning Systems," *Advances in Neural Information Processing Systems*, vol. 28, 2015. [Abstract](https://papers.nips.cc/paper_files/paper/2015/hash/86df7dcfd896fcaf2674f757a2463eba-Abstract.html)
13. Ericsson, "Ericsson Brings Drone Detection Capabilities to Mobile Networks," press release, Nov. 2026, via TelecomTV. [Link](https://www.telecomtv.com/content/5g/ericsson-brings-drone-detection-capabilities-to-mobile-networks-56572/)
14. Nokia, "Nokia Federal Solutions Awarded Department of War RAPID Contract," press release, Nov. 2026, via TelecomTV. [Link](https://www.telecomtv.com/content/5g/nokia-federal-solutions-awarded-department-of-war-rapid-contract-56684/)
15. Samsung Electronics, "Samsung and Verizon Complete Successful ISAC Trial Over Virtualized Network at Global Sports Event," press release, Sept. 2026. [Link](https://news.samsung.com/global/samsung-and-verizon-complete-successful-isac-trial-over-virtualized-network-at-global-sports-event)
16. ZTE, "5G-A ISAC Network Boosts Low-Altitude & Airport Safety," partner content in The Register, Nov. 2025. [Link](https://www.theregister.com/2025/11/25/zte-launches-5g-a-isac-network/)
17. Qualcomm, "Integrated Sensing and Communication (ISAC) in 6G," web page, accessed Dec. 2026. [Link](https://www.qualcomm.com/research/6g/isac)
18. NVIDIA, "Aerial ISAC SDK v1.1.0," documentation. [Link](https://nvidia.github.io/aerial-isac-sdk/v1.1.0/README.html)

---

## Appendix: Reproducing the Results

```bash
python -m pip install -r requirements.txt
python examples/paper_experiments.py   # about 3 minutes on 4 cores
python examples/paper_figures.py       # redraws Figs. 2 to 4
python -m unittest discover -s tests   # checks code and quoted numbers
```

The agent demonstration of Section 8.3 has its own commands:

```bash
python -m mlops.run_demo     # one run, redraws Fig. 5
python -m mlops.evaluate     # 10 runs, for Table 10
```

| File | Content |
|---|---|
| [examples/paper_experiments.py](examples/paper_experiments.py) | All experiments, with every parameter listed at the top |
| [examples/lab1_range_doppler.py](examples/lab1_range_doppler.py) | Range-Doppler map and CFAR detector used by pipeline A |
| [examples/lab2_spectrum_sensing.py](examples/lab2_spectrum_sensing.py) | Signal generator and features used by pipeline B |
| [mlops/](mlops/README.md) | Model life cycle, operations agent and mock sensing service |
| [results/ops_summary.json](results/ops_summary.json) | Results of the 10 agent runs |
| [tests/test_all.py](tests/test_all.py) | Tests, including a comparison of Tables 7, 8 and 10 with the stored results |
| [results/results.json](results/results.json) | Raw results behind every figure and table in Section 7 |
