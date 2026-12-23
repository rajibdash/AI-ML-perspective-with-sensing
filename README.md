<h1 align="center" id="aiml-perspective-with-sensing-for-5g6g-ran">AI/ML Perspective with Sensing for 5G/6G RAN</h1>

<p align="center">
  <a href="https://doi.org/10.1109/COMST.2026.3668458"><img src="https://img.shields.io/badge/Paper-IEEE%20COMST%202026-00629B?style=flat-square&amp;logo=ieee&amp;logoColor=white" alt="Paper: IEEE COMST 2026"></a>
  <a href="AI-ML-Sensing-for-5G-6G-RAN.md#1-key-messages"><img src="https://img.shields.io/badge/Focus-5G%2F6G%20RAN-6A1B9A?style=flat-square" alt="Focus: 5G/6G RAN"></a>
  <a href="AI-ML-Sensing-for-5G-6G-RAN.md#2-master-list-of-aiml-supported-sensing-functions"><img src="https://img.shields.io/badge/Topic-AI%2FML%20%2B%20Sensing-00897B?style=flat-square" alt="Topic: AI/ML and sensing"></a>
  <a href="AI-ML-Sensing-for-5G-6G-RAN.md#13-official-3gpp-work-items-and-mapping"><img src="https://img.shields.io/badge/3GPP-Rel--18%20to%20Rel--20-E65100?style=flat-square" alt="3GPP: Rel-18 to Rel-20"></a>
  <a href="AI-ML-Sensing-for-5G-6G-RAN.md#146-where-each-figure-is-covered"><img src="https://img.shields.io/badge/Diagrams-Mermaid-FF3670?style=flat-square&amp;logo=mermaid&amp;logoColor=white" alt="Diagrams: Mermaid"></a>
  <a href="LICENSE"><img src="https://img.shields.io/badge/License-MIT-2E7D32?style=flat-square" alt="License: MIT"></a>
</p>

A structured summary of how AI/ML supports radio sensing in 5G/6G networks,
mapped to official 3GPP work items.

**Start here:** [AI/ML Support for Radio Sensing in 5G/6G RAN](AI-ML-Sensing-for-5G-6G-RAN.md)

<h2 align="center" id="purpose">Purpose</h2>

Turn a long research survey into a clear starting point for deciding how AI/ML
can support radio sensing in the 5G/6G radio access network (RAN).

<h2 align="center" id="vision">Vision</h2>

A 5G/6G radio network that senses its surroundings as well as it communicates:
it knows what is physically there and who is transmitting, and uses AI/ML to
turn that awareness into better beams, spectrum use and security.

This repository supports that vision by linking research, standards and
practical next steps in one place.

<h2 align="center" id="objectives">Objectives</h2>

1. **Explain what AI/ML can do for sensing.** Describe 20 sensing functions with their methods, reported results and limits, so readers can judge which ones suit their network.
2. **Show the gaps.** Separate what the paper covers from what it leaves open, such as O-RAN integration and model life cycle management, so nothing is assumed to be solved.
3. **Connect research to standards.** Map each function to official 3GPP work items, their status and their sensing targets, so design choices can follow the standard where one exists.
4. **Support a decision.** Suggest priorities and steps for choosing, building and testing a first use case.

<h2 align="center" id="workflow">Workflow</h2>

```mermaid
flowchart LR
    P["IEEE survey paper<br/>(via DOI)"] --> F["20 sensing functions<br/>methods, evidence, limits"]
    G["3GPP work plan<br/>and specifications"] --> W["Work items, status<br/>and targets"]
    F --> C["What is covered<br/>and what is missing"]
    W --> C
    C --> N["Next actions"]
    N --> D(["Decision: which use case<br/>to prototype first"])
```

<h2 align="center" id="radio-sensing-in-one-picture">Radio Sensing in One Picture</h2>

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

<h2 align="center" id="what-you-will-find">What You Will Find</h2>

| Topic | Section |
|---|---|
| Purpose, workflow, covered and missing work items | Top of the file |
| 20 AI/ML-supported sensing functions | 2 |
| Methods, evidence and limitations | 3–5 |
| Combining functions in the network | 6 |
| Implementation, metrics and datasets | 7–8 |
| Suggested next actions | 10 |
| Official 3GPP work items, status and sensing targets | 13 |
| Equations, further findings and figure index | 14 |
| References with DOI links | 15 |

<h2 align="center" id="key-takeaways">Key Takeaways</h2>

- Radio sensing covers physical objects and radio emitters; the paper argues 6G needs both.
- Hybrid (model-based) AI/ML is a strong option when data is limited.
- In 3GPP Release 20, sensing and AI/ML are separate tracks (as of December 2026).

<h2 align="center" id="source">Source</h2>

V. Shatov et al., "Integrated Radio Sensing Capabilities for 6G Networks:
AI/ML Perspective," IEEE Communications Surveys & Tutorials, vol. 28,
pp. 5081–5120, 2026. [doi.org/10.1109/COMST.2026.3668458](https://doi.org/10.1109/COMST.2026.3668458)

The paper's PDF is not included in this repository; use the DOI link to access it.

<h2 align="center" id="license">License</h2>

The MIT License covers the original content of this repository. It does not
cover the IEEE paper, which is © 2026 IEEE.
