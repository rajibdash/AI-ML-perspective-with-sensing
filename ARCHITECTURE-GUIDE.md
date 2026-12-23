<h1 align="center" id="architecture-guide">Architecture Guide: Designing a Network That Senses</h1>

<p align="center"><b>Author:</b> Rajib Dash</p>

<p align="center">
  <img src="https://img.shields.io/badge/For-Software%20Architects-6A1B9A?style=flat-square" alt="For software architects">
  <a href="#8-hands-on-labs"><img src="https://img.shields.io/badge/Labs-2%20runnable-2E7D32?style=flat-square&amp;logo=python&amp;logoColor=white" alt="Labs: 2 runnable"></a>
  <a href="#4-design-decisions"><img src="https://img.shields.io/badge/Decisions-6%20ADRs-E65100?style=flat-square" alt="Decisions: 6 ADRs"></a>
  <a href="#11-sources"><img src="https://img.shields.io/badge/Sources-3GPP%20%7C%20ETSI%20%7C%20arXiv-00629B?style=flat-square" alt="Sources: 3GPP, ETSI, arXiv"></a>
</p>

---

A drone with no radio link of its own crosses a restricted area. No camera sees it. But nearby 5G base stations are already sending radio waves, and some of those waves bounce back.

**Your task:** design the software that turns those echoes into an alert someone can trust. This guide follows that one system from requirement to running code. You do not need a radio background.

**How to read the evidence**

| Label | Meaning |
|---|---|
| **[Standard]** | Stated in a 3GPP specification |
| **[Research]** | Reported in a paper, often a preprint, and not part of any standard |
| **(Interpretation)** | This guide's own design advice |

## Contents

1. [The idea in five minutes](#1-the-idea-in-five-minutes)
2. [Reference architecture](#2-reference-architecture)
3. [The service contract](#3-the-service-contract)
4. [Design decisions](#4-design-decisions)
5. [Quality targets](#5-quality-targets)
6. [Running the AI in production](#6-running-the-ai-in-production)
7. [Security and privacy](#7-security-and-privacy)
8. [Hands-on labs](#8-hands-on-labs)
9. [From lab to real radio](#9-from-lab-to-real-radio)
10. [Vendor landscape](#10-vendor-landscape)
11. [Sources](#11-sources)

---

## 1. The idea in five minutes

An echo carries three facts. Most of the system exists to extract them, clean them up and deliver them.

| What you measure | What it tells you | Familiar comparison |
|---|---|---|
| **Delay** of the echo | Distance | Counting seconds between lightning and thunder |
| **Frequency shift** (Doppler) | Speed toward or away from you | A siren changing pitch as it passes |
| **Angle** of arrival | Direction | Turning your head toward a sound |

The hard part is not hearing the echo. Buildings reflect far more strongly than a drone does. The job is a **data reduction pipeline**: each stage discards data and adds meaning.

```mermaid
flowchart LR
    A["Raw samples<br/>Gbps"] --> B["Range-Doppler<br/>map"]
    B --> C["Detections"]
    C --> D["Tracks"]
    D --> E["Alert<br/>a few kbps"]
```

**Why this matters to an architect (Interpretation):** a 100 MHz carrier with 3,276 subcarriers, 28,000 symbols per second and 32 bits per sample produces about **2.9 Gbps per antenna stream**. Ten tracked objects at 100 bytes each, five times a second, need **40 kbps**. Where you place each stage therefore decides your network cost, your latency and your privacy exposure.

---

## 2. Reference architecture

Two bodies of work fit together. 3GPP defines **how a customer asks for sensing**. O-RAN research proposes **where the algorithms run**.

```mermaid
flowchart TB
    AF["Application (AF)<br/>drone alert service"]
    subgraph CORE["5G core: standardized by 3GPP"]
        NEF["NEF<br/>gateway for outside apps"]
        SENF["SenF<br/>authorize, select, process, expose"]
        NRF["NRF<br/>service registry"]
    end
    subgraph CTRL["Control and life cycle: research proposal"]
        SMO["SMO and rApps<br/>train, catalog, deploy, monitor"]
        RIC["Near-RT RIC xApps<br/>combine several sites"]
    end
    subgraph SITE["Radio site"]
        GNB["gNB<br/>sensing entity"]
        DAPP["Sensing dApp<br/>real-time signal processing"]
    end
    AF -->|"N33"| NEF
    NEF -->|"SEN1"| SENF
    NEF -.->|"find SenF"| NRF
    SENF <-->|"SEN2"| GNB
    GNB -->|"E3: raw samples"| DAPP
    DAPP <-->|"E2: detections"| RIC
    SMO -->|"A1: policy"| RIC
    SMO -->|"O1, O2: models"| SITE
```

A trusted application inside the operator's network skips the NEF and calls the SenF directly over **SEN3**.

### 2.1 Who does what

| Component | Responsibility | Think of it as | Evidence |
|---|---|---|---|
| **AF** | Requests sensing and consumes results | The client | [Standard] |
| **NEF** | Authorizes outside applications and finds a SenF | API gateway | [Standard] |
| **SenF** | Authorizes the request, selects base stations, processes data, exposes results | Domain service | [Standard] |
| **gNB** | Senses and sends sensing data to the SenF | Sensor | [Standard] |
| **dApp** | Processes raw samples next to the radio | Edge function | [Research] |
| **xApp** | Combines detections from several sites | Stream processor | [Research] |
| **SMO / rApp** | Trains, catalogs, deploys and monitors models | MLOps platform | [Research] |

### 2.2 What the standard does not settle

TS 23.137 V20.0.0 leaves real design freedom, and some risk:

- It covers **only aerial objects** and **only gNB-based sensing**.
- There is **no standard interface** between the control part (SenF-C) and processing part (SenF-P) of the SenF.
- How to combine data from several gNBs is **up to the implementation**.
- Details of SEN2 still carry editor's notes awaiting the RAN groups. **Put an adapter in front of it** (Interpretation).

---

## 3. The service contract

Sensing is a **subscription**, not a request that returns an answer. You subscribe, and notifications arrive until you stop.

```mermaid
sequenceDiagram
    participant AF as Drone alert app
    participant NEF
    participant SenF
    participant gNB as gNB(s)
    AF->>NEF: Subscribe (area, time, event)
    NEF->>NEF: Authorize the application
    NEF->>SenF: Subscribe
    SenF->>SenF: Authorize this request
    SenF-->>NEF: Accepted
    NEF-->>AF: Accepted
    SenF->>SenF: Select gNB(s)
    SenF->>gNB: Sensing parameters
    gNB-->>SenF: Sensing data
    SenF->>SenF: Generate the result
    SenF-->>NEF: Notify
    NEF-->>AF: Notify
```

There are **two authorization checks**: may this application use sensing at all, and may it sense *this area at this time*? Keep both.

### 3.1 Request and result

The fields follow Tables 5.4.2-1 and 5.4.3-1 of the standard. The JSON names are **illustrative**, because the stage 2 specification does not define the wire format.

```json
{
  "afId": "drone-alert-01",
  "sensingType": "OBJECT_DETECTION",
  "targetArea": { "shape": "polygon", "altitudeMinM": 0, "altitudeMaxM": 120 },
  "timeWindow": { "start": "2027-01-10T08:00:00Z", "end": "2027-01-10T18:00:00Z" },
  "reporting": { "mode": "EVENT", "event": "OBJECT_ENTERS_AREA" },
  "performance": { "positionAccuracyM": 10, "missedDetection": 0.05, "falseAlarm": 0.02 }
}
```

```json
{
  "reportId": "r-1042",
  "objects": [
    {
      "objectId": "obj-7",
      "location": { "lat": 0.0, "lon": 0.0, "altitudeM": 85 },
      "detectedAt": "2027-01-10T09:14:03.200Z",
      "velocity": { "speedMps": 12.0, "headingDeg": 240, "verticalMps": -0.5 },
      "event": "OBJECT_ENTERS_AREA"
    }
  ]
}
```

### 3.2 Contract details that are easy to miss

- **"Nothing detected" is a valid result.** Do not treat it as an error.
- **Silence is ambiguous.** With event reporting, no message can mean "no drone" or "broken sensor". Status also arrives through notifications, so handle it, and add your own health check (Interpretation).
- **Object IDs belong to one sensing service.** Do not use them as global identities.
- **Performance targets are optional.** If you leave them out, the operator's configuration decides.
- **Acceptance can come before base station selection.** An accepted subscription can still fail later.

---

## 4. Design decisions

Six decisions shape most of the system. Each is written as a short architecture decision record (ADR). The recommendations are **interpretations**; copy them and change them to fit your case.

| ADR | Question | Default |
|:-:|---|---|
| [1](#adr-1-where-does-raw-data-stop) | Where does raw data stop? | At the radio site |
| [2](#adr-2-classical-learned-or-hybrid) | Classical, learned or hybrid? | Hybrid |
| [3](#adr-3-one-site-or-several) | One site or several? | Start with one, design for several |
| [4](#adr-4-where-does-each-model-run) | Where does each model run? | Decide by deadline |
| [5](#adr-5-central-or-federated-training) | Central or federated training? | Central, then adapt locally |
| [6](#adr-6-who-wins-when-resources-run-short) | Who wins when resources run short? | Communication |

### ADR 1: Where does raw data stop?

- **Context:** raw samples need gigabits per second. One study estimates a range error of about 3.6 m at 300 Mbps and below 0.2 m at 3 Gbps for a small drone at 500 m. These are theoretical bounds, not measurements [Research: [S2](#11-sources)].
- **Decision:** process raw samples at the radio site and send only detected paths or objects onward.
- **Consequence:** you need computing power at each site, and discarded data cannot be reprocessed. Keep short, access-controlled captures for debugging.
- **Revisit if:** several sites must be combined at signal level.

### ADR 2: Classical, learned or hybrid?

- **Context:** classical methods are explainable but rely on assumptions. Learned ones adapt but can fail quietly when conditions change. [Lab 2](#lab-2-is-the-channel-free) shows both.
- **Decision:** build the classical baseline first, then use AI/ML where it measurably wins.
- **Consequence:** two code paths to maintain, but you gain a fallback and a yardstick.
- **Revisit if:** the learned model beats the baseline at sites it has never seen.

### ADR 3: One site or several?

- **Context:** in the 3GPP study, 9 of 10 sources met the objectives using multiple or all transmission points, versus 3 of 11 using one ([details](AI-ML-Sensing-for-5G-6G-RAN.md#136-what-this-means-for-aiml-design-interpretation)).
- **Decision:** deliver one site first, but put time, position and uncertainty in every detection from day one.
- **Consequence:** fusion can be added without changing the message format. Clock synchronization becomes a system requirement.
- **Revisit if:** one site already meets your targets.

### ADR 4: Where does each model run?

- **Context:** each location has its own time scale.

| Runs in | Time scale | Good fit |
|---|---|---|
| **dApp** at the site | Below 10 ms | Range-Doppler map, detection |
| **xApp** in the Near-RT RIC | 10 ms to 1 s | Multi-site fusion, tracking, beam coordination |
| **rApp** in the Non-RT RIC | Above 1 s | Policy, training, planning |

- **Decision:** place each function at the slowest level that still meets its deadline.
- **Consequence:** scarce site hardware is saved for work that needs it.
- **Evidence:** one prototype measured a median closed loop of 4.6 ms between dApp and xApp. Its telemetry latency was 10.2 ms at the 95th percentile, so **design for the tail, not the median** [Research: [S3](#11-sources)].

### ADR 5: Central or federated training?

- **Context:** sites differ, labelled data is scarce, and raw captures are sensitive.
- **Decision:** train centrally on simulated and approved data, then adapt per site.
- **Consequence:** a model version is not enough. Record the **site, radio configuration and data version** as well.
- **Revisit if:** data is not allowed to leave the site. Then use federated learning, and plan for poisoned updates.

### ADR 6: Who wins when resources run short?

- **Context:** sensing and communication share spectrum, power and accelerators.
- **Decision:** communication has priority. Sensing degrades in defined steps: lower refresh rate, then smaller area, then stop and notify.
- **Consequence:** customers see a reported degradation instead of a silent gap.
- **Revisit if:** sensing is the primary safety service.

---

## 5. Quality targets

These drone-related figures come from TS 22.137. The [full table](AI-ML-Sensing-for-5G-6G-RAN.md#135-official-sensing-targets-ts-22137-v2000-table-62-1) has all categories and notes.

| Quality | Category 1 | Category 2 (outdoor) | What it drives |
|---|:-:|:-:|---|
| Position accuracy, horizontal / vertical | 10 / 10 m | 2 / 5 m | Bandwidth, antennas, number of sites |
| Maximum latency | 1000 ms | 1000 ms | Placement and queues |
| Refresh | 1 s | 0.2 s | Computing power, radio overhead |
| Missed detection | 5% | 0.1–5% | Thresholds, coverage |
| False alarm | 2% | 5% | Thresholds, tracking |

### 5.1 An example latency budget (Interpretation)

A starting point to replace with your own measurements. The total leaves half of the 1000 ms as margin.

| Stage | Budget |
|---|--:|
| Collect echoes | 50 ms |
| Range-Doppler map and detection | 20 ms |
| Transport to the SenF | 30 ms |
| Fusion and tracking (needs several updates) | 300 ms |
| Notification through SenF and NEF | 100 ms |
| **Total** | **500 ms** |

**The surprise:** computing is not the biggest item. Waiting for enough evidence is.

### 5.2 Why false alarms decide whether people trust you

If each report were an independent trial, five reports a second at a 5% false alarm rate would give **900 false alarms an hour**. This is why a tracker that asks for several consistent detections comes before any alert.

---

## 6. Running the AI in production

A sensing model that works at one site can fail at the next, because the buildings are different. Treat every new site as a possible change in the data.

```mermaid
flowchart LR
    SIM["Simulate"] --> TR["Train"]
    TR --> VAL["Validate on<br/>unseen sites"]
    VAL --> CAT["Model<br/>catalog"]
    CAT --> SH["Shadow mode"]
    SH --> LIVE["Live"]
    LIVE --> MON["Monitor"]
    MON -->|"drift"| TR
    MON -->|"failure"| FB["Fall back to<br/>classical detector"]
```

| Monitor | Why | Action (Interpretation) |
|---|---|---|
| Oscillator phase | A 2° error created 15 false objects per map in [our study](PAPER.md#72-phase-error) | Align the phase before removing clutter |
| Noise level | A small shift can break a fixed threshold ([Lab 2](#lab-2-is-the-channel-free)) | Recalibrate |
| Detections per hour | A sudden jump suggests drift or interference | Compare with the classical baseline |
| Known reflectors | A fixed building should always be visible before clutter removal | Raise a sensor fault if it disappears |
| Test drone flights | The only direct check of missed detections | Schedule them |
| Latency at the 99th percentile | Averages hide missed deadlines | Move or shrink the model |

### 6.1 See it run

The [mlops](mlops/README.md) folder implements this life cycle, with a model catalog and an agent that recalibrates, falls back, retrains or suspends. In 10 simulated runs it held mean false alarms near 5%, while the same model without supervision reached 41–48% under drift ([paper, section 8.3](PAPER.md#83-demonstration-an-agent-that-applies-the-requirements)).

---

## 7. Security and privacy

Sensing observes people who never agreed to it and may not own a phone. ETSI's ISAC group lists 15 security and privacy issues in GR ISC 004 [S4]. These six affect software design most; the design responses are **interpretations**.

| ETSI key issue | Design response |
|---|---|
| Unauthorized sensing (#1) | Authorize by application, area and time; log every request |
| Manipulated radio signals (#3) | Cross-check between sites; treat radio input as untrusted |
| Secure handling of sensing data (#4) | Encrypt, set short retention, keep raw samples at the site |
| People not connected to the network (#8) | Report only the object classes the use case needs |
| AI-based processing (#14) | Limit what the model may infer; review each new output |
| Attacks in cooperative sensing (#15) | Weight sites by trust; detect outliers |

**A useful test:** if a log of all sensing results leaked, what could someone learn about one person? Design until the answer is "nothing".

---

## 8. Hands-on labs

Both labs use synthetic data and need only Python and NumPy. Each finishes in seconds. The [Code Guide](examples/README.md) explains every function and plot.

```bash
git clone https://github.com/rajibdash/AI-ML-perspective-with-sensing.git
cd AI-ML-perspective-with-sensing
python -m pip install numpy
python examples/lab1_range_doppler.py
python examples/lab2_spectrum_sensing.py
```

### Lab 1: Find the drone

[examples/lab1_range_doppler.py](examples/lab1_range_doppler.py) hides a weak drone at 500 m, next to a building at 495 m whose echo has 2,500 times more power.

```text
Clutter removal OFF
  range   59.5 m   speed    0.0 m/s   58.4 dB above noise
  range  180.1 m   speed   20.1 m/s   29.2 dB above noise
  range  184.7 m   speed    0.0 m/s   55.1 dB above noise
  range  494.5 m   speed    0.0 m/s   50.9 dB above noise

Clutter removal ON
  range  180.1 m   speed   20.1 m/s   29.2 dB above noise
  range  500.6 m   speed  -12.1 m/s   19.5 dB above noise
```

![Range-Doppler maps before and after clutter removal. The drone is detected only after it.](figures/lab1-range-doppler.png)

**What happened:** without clutter removal, the drone is missing from the list. Subtracting everything that does not move takes one line of code and makes it appear.

**The lesson:** the order of the pipeline can matter more than the size of the model.

**Try this**

1. Set the drone's speed to 0. Why does it vanish? What does that mean for a *hovering* drone?
2. Reduce `N_SC` to 819, about a quarter of the bandwidth. What happens to range resolution?
3. Lower the drone's amplitude until it disappears. You have found your coverage limit.

### Lab 2: Is the channel free?

[examples/lab2_spectrum_sensing.py](examples/lab2_spectrum_sensing.py) compares three detectors: signal **energy**, the repeated **prefix** in OFDM signals, and a small **learned** model that uses both.

| Test | Energy | Prefix | Learned |
|---|--:|--:|--:|
| Detected at −12 dB SNR | 18% | 26% | **28%** |
| Detected at −9 dB SNR | 30% | 72% | **77%** |
| Detected at −6 dB SNR | 53% | **100%** | **100%** |
| False alarms in normal conditions | 5% | 5% | 5% |
| False alarms after a 2 dB noise drift | 99% | **5%** | 38% |

![Noise and signal captures with the learned decision line. After a 2 dB drift, part of the noise crosses it.](figures/lab2-features.png)

**What happened:** the learned model wins on detection. Then the receiver's noise rises by 2 dB, and its false alarms jump from 5% to 38%. The prefix detector does not notice, because its measure does not depend on the noise level.

**The lesson:** the best model on the test set was not the safest one in the field. Test for drift before you choose.

**Try this**

1. Remove the energy feature from the learned model. How much detection do you lose, and how much robustness do you gain?
2. Train with `uncertainty_db=3.0`. Does the model learn to rely less on energy?
3. Add a monitor that recalibrates the threshold when noise drifts.

> These are teaching models. They leave out antennas, multipath and hardware faults, so do not use their numbers for planning.

---

## 9. From lab to real radio

### 9.1 A path to build it

| Stage | Build | Done when |
|:-:|---|---|
| **1. Learn** | Run both labs and do the exercises | You can explain why the drone appears |
| **2. Simulate** | Replace the synthetic echoes with ray-traced ones | Detection works in a scene you did not tune for |
| **3. Replay** | Process recorded radio data | Results match the ground truth within your target |
| **4. Integrate** | Add the service contract, starting from the [mock service](mlops/service.py) | A client can subscribe, get an alert and cancel |
| **5. Go on air** | Use a software radio or 5G testbed, with a spectrum licence | Latency and false alarms hold for a full day |

### 9.2 Tools

| Tool | Use it for | Stage |
|---|---|:-:|
| [Sionna](https://nvlabs.github.io/sionna/) | Simulation, including ray-traced radio channels | 2 |
| [NVIDIA Aerial ISAC SDK](https://github.com/NVIDIA/aerial-isac-sdk) | Notebooks, recorded datasets with ground truth, and real-time sensing dApps; validated on specific NVIDIA hardware | 2–5 |
| [OpenISAC](https://github.com/zhouzhiwen2000/OpenISAC) | Real-time OFDM sensing on USRP software radios | 5 |
| [OpenAirInterface](https://openairinterface.org/) | Open 5G stack for an end-to-end testbed | 5 |

### 9.3 Does it work outside the lab?

Nokia Bell Labs reports detecting a small drone at up to **500 m**, the end of the flight route, using **unmodified commercial 5G hardware** amid strong clutter. The median range difference from the satellite navigation reference was **23 cm** in that test.

The same paper reports **gaps in detection**, partly when the drone's speed toward or away from the radio fell below 5 m/s [Research: [S5](#11-sources)]. That is the weakness you can reproduce in Lab 1.

### 9.4 Architecture review checklist

- [ ] The use case names a decision someone will take, not just "detect objects".
- [ ] Accuracy, latency, missed detection and false alarm targets are written down.
- [ ] We know where raw data stops and who can read it.
- [ ] A classical baseline exists, and we know by how much the model beats it.
- [ ] The model was tested at a site and noise level it never saw in training.
- [ ] Clients can tell "nothing there" from "sensor down".
- [ ] Sensing has defined steps for degrading when resources run short.
- [ ] SEN2 and other unsettled interfaces sit behind an adapter.
- [ ] Hovering and slow objects have an explicit answer.

---

## 10. Vendor landscape

Sensing is moving from research to products, so an architect will soon compare vendors. This chapter shows who is doing what, as of December 2026, and what to ask them.

> **Read with care.** Most entries come from the vendors' own announcements and were not independently verified. The order is alphabetical and is not a ranking. Listing a vendor is not a recommendation.

### 10.1 Network and chip vendors

| Vendor | What it reports | Sensing setup | Stage |
|---|---|---|---|
| **Ericsson** | [ISAC System](https://www.telecomtv.com/content/5g/ericsson-brings-drone-detection-capabilities-to-mobile-networks-56572/) that tracks drones and other moving objects; trials with AT&T in Texas and Erillisverkot in Helsinki | Multi-static: sites at different places send and receive | Announced Nov 2026; sensing-only pilots from 2027, wider rollout from 2028 |
| **Huawei** | [Publishes an article](https://www.huawei.com/en/huaweitech/publication/202601/ai-powered-low-altitude-networking) on China Mobile's low-altitude network, which combines 5G-A sensing, AI and other sensors | Base station sensing combined with radar and cameras | Operator deployments described; no Huawei product details in the article |
| **Nokia** | [US government contract](https://www.telecomtv.com/content/5g/nokia-federal-solutions-awarded-department-of-war-rapid-contract-56684/) for an end-to-end prototype on its AI-RAN platform; Bell Labs [field test](https://arxiv.org/abs/2605.23561) up to 500 m | Bell Labs test: one site sends and receives | Prototype and research |
| **NVIDIA** | [Aerial ISAC SDK](https://github.com/NVIDIA/aerial-isac-sdk) with sensing dApps, datasets and simulation | Uses uplink signals from phones (SRS) | Developer kit |
| **Qualcomm** | [6G sensing research](https://www.qualcomm.com/research/6g/isac) and prototypes for detecting drones and vehicles | Base station and device-assisted modes | Research |
| **Samsung** | [Trial with Verizon](https://news.samsung.com/global/samsung-and-verizon-complete-successful-isac-trial-over-virtualized-network-at-global-sports-event) that finds crowded areas at an event in Dallas | A radio unit listens to signals from a 5G phone; software runs on one server | Field trial, 2026 |
| **ZTE** | [Airport network with China Unicom](https://www.theregister.com/2025/11/25/zte-launches-5g-a-isac-network/) in Dalian; claims up to 98% detection accuracy | Millimetre-wave base stations, combined with video and edge AI | Reported in operation since 2025 |

### 10.2 Test equipment vendors

| Vendor | Offering | Useful for |
|---|---|---|
| **Keysight** | [S8808A ISAC Channel Emulation Toolset](https://www.keysight.com/au/en/product/S8808A/isac-channel-emulation-toolset.html) *(seen in search results only; the page could not be opened for this review)* | Emulating targets and radio channels in the lab |
| **Rohde & Schwarz** | [ISAC laboratory test platform](https://www.rohde-schwarz.com/6G-ISAC) | Repeatable sensing tests before field trials |

### 10.3 What the announcements leave out

We read the linked pages of Ericsson, Huawei, Nokia (contract), Qualcomm, Samsung and ZTE. **None of them states a false alarm rate.** Our [paper](PAPER.md#72-phase-error) shows why this matters: a system can find nearly every drone and still fill the map with false objects.

Reported accuracy figures also cannot be compared directly. They come from different places, targets, frequencies and definitions.

### 10.4 Questions to ask any vendor (Interpretation)

| Question | Why it matters |
|---|---|
| What is the **false alarm rate**, and how is it defined? | Detection figures alone can hide a failing system |
| What is the **slowest object** you detect, and how long must you observe it? | Hovering drones are a known blind spot |
| How do you detect **calibration drift**, and what happens then? | Small errors can cause many false alarms |
| Does the client learn when sensing is **paused or degraded**? | Silence must not be mistaken for safety |
| Can the AI model be **replaced, tested and rolled back** separately? | Avoids being tied to one supplier's model |
| Which interfaces are **standard**, and which are proprietary? | SEN2 is still open in places, and E3 is a proposal |
| Where do **raw samples** go, and who can read them? | Privacy and data volume |
| How much **communication capacity** does sensing use? | Both share the same radio |

### 10.5 Staying vendor-neutral (Interpretation)

1. **Own the contract.** Define requests, results and status messages yourself, based on the [service contract](#3-the-service-contract).
2. **Use one adapter per vendor.** Convert every feed into the same detection format, with time, position and uncertainty.
3. **Own the acceptance test.** Give all vendors the same scenes, including drift, interference and a hovering drone.
4. **Keep your evidence.** Store test results and model versions in your own catalog, as [mlops](mlops/README.md) does.

---

## 11. Sources

| ID | Source | Status |
|:-:|---|---|
| **S1** | 3GPP [TS 23.137 V20.0.0](https://www.3gpp.org/ftp/specs/PDF/2026-09/Rel-20/23_series/23137-k00.pdf), sensing architecture (sections 2 and 3) | Specification |
| **S2** | Polese, Gangula, Melodia, [arXiv 2603.29146](https://arxiv.org/abs/2603.29146): dApps, E3 and model life cycle | Preprint |
| **S3** | Baena et al., [arXiv 2603.03607](https://arxiv.org/abs/2603.03607): sensing service model for E2, measured latency | Preprint |
| **S4** | ETSI GR ISC 004 V1.1.1: security, privacy and sustainability ([ETSI deliverables](https://www.etsi.org/deliver/etsi_gr/ISC/001_099/004/)) | Group report |
| **S5** | Saur et al., Nokia Bell Labs, [arXiv 2605.23561](https://arxiv.org/abs/2605.23561): drone detection field test | Preprint |
| **S6** | Zhou et al., [arXiv 2601.03535](https://arxiv.org/abs/2601.03535): OpenISAC | Preprint |
| **S7** | NVIDIA, [Aerial ISAC SDK v1.1.0](https://nvidia.github.io/aerial-isac-sdk/v1.1.0/README.html) | Vendor documentation |
| **S8** | Vendor pages linked in [section 10](#10-vendor-landscape), read in December 2026 | Vendor announcements, not verified |

The E3 interface, sensing dApps and the life cycle design in S2 and S3 are proposals, not approved O-RAN or 3GPP specifications. For the experiments behind the calibration advice, see the [research paper](PAPER.md). For the science behind the methods, see the [full research summary](AI-ML-Sensing-for-5G-6G-RAN.md).

---

**Disclaimer:** for education and research only, not for operational use. See the [full disclaimer](README.md#disclaimer).
