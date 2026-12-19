<div align="center">

# Agentic AI for Software Defect Prediction: A Critical Survey

[![License: MIT](https://img.shields.io/badge/License-MIT-green.svg)](LICENSE)
[![References: 207](https://img.shields.io/badge/References-207-informational.svg)](#-statistics)
[![Maintained: yes](https://img.shields.io/badge/Maintained%3F-yes-green.svg)](#)
[![Contributions Welcome](https://img.shields.io/badge/Contributions-welcome-brightgreen.svg)](#-contributing)

</div>

---

<p align="center">
  <img src="figures/Figure_05_Reference_Distribution.png" alt="Distribution of references across the twelve thematic categories" width="78%" />
</p>

*Distribution of the 207 references across the twelve thematic categories. The concentration in prediction and data, representations, and assurance reflects the survey's scope across conventional, neural, and agentic defect prediction.*

---

Welcome to the **Agentic-AI-for-Software-Defect-Prediction** repository! It is the companion repository for the survey *Agentic AI for Software Defect Prediction: A Critical Survey* and classifies **every citation used in the paper** into twelve thematic categories with a direct link (DOI, arXiv, or publisher record).

The full search and screening protocol is documented in **[METHODOLOGY.md](METHODOLOGY.md)**, so the index can be reproduced or audited end to end.

## News

- **[December 2026]** Repository launched with selected survey figures, reader descriptions, and the twelve-category classified bibliography.

**Survey:** *Agentic AI for Software Defect Prediction: A Critical Survey* (2026).

#### Authors
[Hari Mohan Pandey](mailto:hpandey@bournemouth.ac.uk) - Department of Computing and Engineering, Bournemouth University, Poole, United Kingdom.
Marcello Trovati - School of Business, University of Lancashire, Preston, United Kingdom.
David Windridge - Computer Science Department, Middlesex University, London, United Kingdom.
Yan Gong - Department of Computing and Engineering, Bournemouth University, Poole, United Kingdom.

Feel free to star and fork this repository to keep up with new references and to contribute to the community.

---

## Figures

Selected figures from the survey paper are presented with descriptions for readers. Paper figure numbers follow the compiled manuscript; descriptions of every included figure are also in [`figures/README.md`](figures/README.md).

| File | Paper figure | Topic |
|------|--------------|-------|
| [`Figure_01_Review_Roadmap.png`](figures/Figure_01_Review_Roadmap.png) | Figure 1 | Review roadmap and paper organisation |
| [`Figure_02_Review_Axes.png`](figures/Figure_02_Review_Axes.png) | Figure 2 | Three-axis review-design framework |
| [`Figure_03_Review_Flow.png`](figures/Figure_03_Review_Flow.png) | Figure 3 | Review-selection flow |
| [`Figure_04_Literature_Taxonomy.png`](figures/Figure_04_Literature_Taxonomy.png) | Figure 4 | Literature taxonomy: four themes and twelve categories |
| [`Figure_05_Reference_Distribution.png`](figures/Figure_05_Reference_Distribution.png) | Figure 5 | Distribution of references across categories |

Each figure is also available as a vector PDF in [`figures/`](figures/).

### Review roadmap

<p align="center">
  <img src="figures/Figure_01_Review_Roadmap.png" alt="Review roadmap: eight stages connecting the sixteen main sections and appendices A-U" width="95%" />
</p>

**Review roadmap. Eight stages connect the sixteen main sections and their supporting appendices (A-U).** The sequence moves from the introduction and review method through foundations, adaptation and reasoning, paradigms and agents, safety and evaluation, and discussion and future work to the conclusion. Branches list the main topics and appendix groups attached to each stage.

*What to look for:* the figure doubles as a map of the paper. Sections 1-2 set out the scope and review protocol; Sections 3-4 cover background, risk models, and computational cost; Sections 5-6 cover post-training and reasoning; Sections 7-10 cover paradigm comparisons, architectures, tools, and multi-agent systems; Sections 11-13 cover safety, applications, and evaluation; Sections 14-15 synthesise gaps and priorities; Section 16 concludes.

### Three-axis review framework

<p align="center">
  <img src="figures/Figure_02_Review_Axes.png" alt="Three-axis framework: capability, lifecycle, and assurance axes around the claim under review" width="72%" />
</p>

**Conceptual coordinate framework for agentic software defect prediction.** The *capability* axis describes what a system does (reasoning, acting, interacting); the *lifecycle* axis locates model adaptation and inference-time control (pretraining, post-training, runtime control); and the *assurance* axis organises evaluation, safety and security, and governance. The axes meet at a shared origin representing the claim under review.

*What to look for:* the three axes form the analytical grid used throughout the survey and help distinguish an architectural change from changes in model adaptation, evidence, or compute. The framework is paired with the eight research questions (RQ1-RQ8) in Table 4 of the supplement.

### Review-selection flow

<p align="center">
  <img src="figures/Figure_03_Review_Flow.png" alt="Review-selection flow from 970 identified records to 207 final references" width="68%" />
</p>

**Review-selection flow.** Identification of 970 records; deduplication to 530 records (440 duplicates removed); title and abstract screening to 250 full-text assessments; eligibility assessment retaining 192 subject and background references alongside 3 methodology sources (195 references across twelve categories). Subsequent literature updates added 9 references for 204 reviewed references, and three deferred publications bring the final bibliography to 207.

*What to look for:* a PRISMA-style account of how the bibliography was constructed. The paper reports a critical thematic review with a traceable reference inventory rather than an exhaustive systematic search; complete historical exports and screening decisions are not available, and inter-reviewer agreement was not quantified. The protocol is documented in [METHODOLOGY.md](METHODOLOGY.md).

### Classification of the reference set

<p align="center">
  <img src="figures/Figure_04_Literature_Taxonomy.png" alt="Hierarchical taxonomy of 207 bibliographic entries into four themes and twelve categories" width="92%" />
</p>

**Hierarchical taxonomy of the agentic SDP literature, organising 207 bibliographic entries into four overarching research themes and twelve primary categories based on their principal contributions.** Each entry is assigned one primary category to avoid double counting.

- **Prediction and data** - 70 references: metric prediction and optimisation (39); datasets, noise and labels (31)
- **Representations and adaptation** - 46 references: neural, syntax and graphs (24); code-model foundations (13); post-training and prompting (9)
- **Reasoning and execution** - 37 references: reasoning, planning and memory (16); repository tools and repair (12); multi-agent coordination (9)
- **Assurance and deployment** - 54 references: evaluation and benchmarks (18); security and privacy (8); operational and domain workflows (15); explanation and governance (13)

*What to look for:* the concentration of the bibliography in prediction and data (70 entries) and the comparatively small post-training and prompting category (9 entries). Category frequencies describe the composition of the reference inventory rather than research quality or comparative effectiveness.

### Distribution across categories

<p align="center">
  <img src="figures/Figure_05_Reference_Distribution.png" alt="Bar chart of the distribution of 207 reference entries across the twelve research categories" width="85%" />
</p>

**Distribution of the 207 bibliographic entries across the twelve primary research categories, classified according to their principal contributions.** Metric prediction and optimisation is the largest single category (39 entries), followed by datasets, noise and labels (31), neural, syntax and graphs (24), and evaluation and benchmarks (18).

*What to look for:* the distribution reflects the survey's scope, which spans conventional and neural defect prediction as well as agentic systems. The classification is a descriptive breakdown of cited evidence, not a measure of field activity.

---

## Contents

| Section | Subsections |
| ------- | ----------- |
| 📖 [1. Metric Prediction and Optimisation](#1-metric-prediction-and-optimisation) | Metric, Feature selection, Ensemble, Cross-project |
| 🎛 [2. Datasets, Noise and Labels](#2-datasets-noise-and-labels) | Dataset, Imbalance, Resampling, Noise, Labels |
| 🏆 [3. Neural, Syntax and Graphs](#3-neural-syntax-and-graphs) | Deep learning, GNN, AST, Transformer |
| 🧠 [4. Code-Model Foundations](#4-code-model-foundations) | CodeBERT, GraphCodeBERT, CodeT5, Pre-training |
| 🤖 [5. Post-Training and Prompting](#5-post-training-and-prompting) | Instruction tuning, RLHF, LoRA, Prompting |
| 🛠 [6. Reasoning, Planning and Memory](#6-reasoning-planning-and-memory) | Chain-of-thought, Agents, Planning, RL |
| 🏗 [7. Repository Tools and Repair](#7-repository-tools-and-repair) | Fault localisation, Repair, SWE agents, Tools |
| 🤝 [8. Multi-Agent Coordination](#8-multi-agent-coordination) | Multi-agent, Debate, Collaboration |
| 🛡 [9. Evaluation and Benchmarks](#9-evaluation-and-benchmarks) | Survey, Benchmark, Validation, Cost |
| 📊 [10. Security and Privacy](#10-security-and-privacy) | Vulnerability, Prompt injection, Trust, Governance |
| 🚀 [11. Operational and Domain Workflows](#11-operational-and-domain-workflows) | CI/CD, AIOps, Cloud, Domain workflows |
| ⚙ [12. Explanation and Governance](#12-explanation-and-governance) | Explainability, SHAP, Trust, Assurance |
| [Figures](#figures) | Review roadmap, Three-axis framework, Selection flow, Literature taxonomy, Distribution |

> **Link conventions.** `DOI` links resolve through [doi.org](https://doi.org); `arXiv` links point to the abstract page on [arxiv.org](https://arxiv.org); `Paper` links point to the publisher, proceedings, or project record. Titles correspond one-to-one to the entries in the survey's bibliography.

---

## 1. Metric Prediction and Optimisation

***Link to the survey: Sections 3, 7, and 13.*** This group covers conventional metric-based prediction, feature selection, ensembles, optimisation, AutoML, cross-project prediction, and cost-sensitive learning. These methods provide economical baselines and explicit decision variables for agentic comparisons.

- Toward a Smell-aware Bug Prediction Model [[Paper]](https://doi.org/10.1109/TSE.2017.2770122) ![](https://img.shields.io/badge/IEEE_Transactions_on_Software_Engineering-2019-blue)
- Enhancing software defect prediction: a framework with improved feature selection and ensemble machine learning [[Paper]](https://doi.org/10.7717/peerj-cs.1860) ![](https://img.shields.io/badge/PeerJ_Computer_Science-2024-blue)
- HSoMLSDP: A Hybrid Swarm-Optimized Machine Learning Framework for Software Defect Prediction [[Paper]](https://doi.org/10.1109/ACCESS.2025.3557532) ![](https://img.shields.io/badge/IEEE_Access-2025-blue)
- An Experimental Analysis on Automated Machine Learning for Software Defect Prediction [[Paper]](https://doi.org/10.1109/CEC60901.2024.10611946) ![](https://img.shields.io/badge/2024_IEEE_Congress_on_Evolutionary_Computation_(CEC)-2024-blue)
- AutoML-Based Hyperparameter Optimization for Machine Learning Models in Software Defect Prediction [[Paper]](https://doi.org/10.1109/ICAISD68166.2025.11385606) ![](https://img.shields.io/badge/2025_IEEE_International_Conference_on_Advanced_Information_Scientific_Development_(ICAISD)-2025-blue)
- A Novel Approach to Improve Software Defect Prediction Accuracy Using Machine Learning [[Paper]](https://doi.org/10.1109/ACCESS.2023.3287326) ![](https://img.shields.io/badge/IEEE_Access-2023-blue)
- Enhancing Software Defect Prediction Through Advanced Machine Learning: Investigating Solutions to Key Limitations of Traditional Techniques [[Paper]](https://doi.org/10.1109/ISCS61804.2024.10581071) ![](https://img.shields.io/badge/2024_International_Conference_on_Intelligent_Systems_for_Cybersecurity_(ISCS)-2024-blue)
- Software Defect Prediction Using Traditional Machine Learning and Ensemble Learning Algorithms [[Paper]](https://doi.org/10.47852/bonviewSWT52025645) ![](https://img.shields.io/badge/Smart_Wearable_Technology-2025-blue)
- Software Defect Prediction Using an Intelligent Ensemble-Based Model [[Paper]](https://doi.org/10.1109/ACCESS.2024.3358201) ![](https://img.shields.io/badge/IEEE_Access-2024-blue)
- Deep learning or classical machine learning? An empirical study on line-level software defect prediction [[Paper]](https://doi.org/10.1002/smr.2696) ![](https://img.shields.io/badge/Journal_of_Software:_Evolution_and_Process-2024-blue)
- Software Defect Prediction Based on Machine Learning and Deep Learning Techniques: An Empirical Approach [[Paper]](https://doi.org/10.3390/ai5040086) ![](https://img.shields.io/badge/AI-2024-blue)
- Software Defect Prediction Approach Based on a Diversity Ensemble Combined With Neural Network [[Paper]](https://doi.org/10.1109/TR.2024.3356515) ![](https://img.shields.io/badge/IEEE_Transactions_on_Reliability-2024-blue)
- Performance Analysis of Feature Selection Methods in Software Defect Prediction: A Search Method Approach [[Paper]](https://doi.org/10.3390/APP9132764) ![](https://img.shields.io/badge/Applied_Sciences-2019-blue)
- An empirical analysis of feature selection techniques for Software Defect Prediction [[Paper]](https://doi.org/10.32629/jai.v7i3.1097) ![](https://img.shields.io/badge/Journal_of_Autonomous_Intelligence-2024-blue)
- MICVIF: an automatic unsupervised feature selection method for software defect prediction [[Paper]](https://doi.org/10.1109/ISPA63168.2024.00198) ![](https://img.shields.io/badge/2024_IEEE_International_Symposium_on_Parallel_and_Distributed_Processing_with_Applications_(ISPA)-2024-blue)
- Optimal Metrics Selection for Software Defect Prediction [[Paper]](https://doi.org/10.5958/2249-3220.2017.00011.8) ![](https://img.shields.io/badge/International_Journal_of_Data_Mining_And_Emerging_Technologies-2017-blue)
- Metrics Based Feature Selection for Software Defect Prediction [[Paper]](https://doi.org/10.23960/KOMPUTASI.V8I2.2670) ![](https://img.shields.io/badge/jurnal_komputasi-2020-blue)
- Comparisons of Filter, Wrapper and Embedded-Based Feature Selection Techniques for Consistency of Software Metrics Analysis [[Paper]](https://doi.org/10.56471/slujst.v4i.238) ![](https://img.shields.io/badge/SLU_Journal_of_Science_and_Technology-2022-blue)
- Which process metrics can significantly improve defect prediction models? An empirical study [[Paper]](https://doi.org/10.1007/s11219-014-9241-7) ![](https://img.shields.io/badge/Software_Quality_Journal-2015-blue)
- A Robust Voting-Based Ensemble Model for Early Software Defect Prediction and Quality Assurance [[Paper]](https://doi.org/10.52783/cana.v32.7193) ![](https://img.shields.io/badge/Communications_on_Applied_Nonlinear_Analysis-2025-blue)
- MBL-CPDP: A Multi-Objective Bilevel Method for Cross-Project Defect Prediction [[Paper]](https://doi.org/10.1109/TSE.2025.3577808) ![](https://img.shields.io/badge/IEEE_Transactions_on_Software_Engineering-2025-blue)
- Grey Wolf Optimization Enhanced Random Forest Framework for LLM Software Defect Prediction [[Paper]](https://doi.org/10.1109/ICCTAC68277.2026.11524570) ![](https://img.shields.io/badge/2026_International_Conference_on_Current_Trends_in_Advanced_Computing_(ICCTAC)-2026-blue)
- Quantum Vs. Classical Machine Learning Algorithms for Software Defect Prediction: Challenges and Opportunities [[Paper]](https://doi.org/10.1109/Q-SE66736.2025.00012) ![](https://img.shields.io/badge/2025_IEEE%2FACM_International_Workshop_on_Quantum_Software_Engineering_(Q--SE)-2025-blue)
- Software Defect Prediction With Quantum-Inspired Feature Selection [[Paper]](https://doi.org/10.1155/acis/8864479) ![](https://img.shields.io/badge/Applied_Computational_Intelligence_and_Soft_Computing-2026-blue)
- Boosting the Margin: A New Explanation for the Effectiveness of Voting Methods [[Paper]](https://doi.org/10.1214/aos/1024691352) ![](https://img.shields.io/badge/The_Annals_of_Statistics-1998-blue)
- Q-Learning-Based Feature Selection for Software Defect Prediction [[Paper]](https://doi.org/10.58564/ijser.4.3.2025.320) ![](https://img.shields.io/badge/Al--Iraqia_Journal_for_Scientific_Engineering_Research-2025-blue)
- Feature Selection and Dimensionality Reduction for Software Defect Prediction Using Hybrid Ensemble Learning [[Paper]](https://doi.org/10.1109/WcCST67302.2026.11496268) ![](https://img.shields.io/badge/2026_World_Conference_on_Computational_Science_and_Technology_(WcCST)-2026-blue)
- Cost-Sensitive Hypergraph Learning With Structure Quality Preservation for IoT Software Defect Prediction [[Paper]](https://doi.org/10.1109/OJCOMS.2024.3514774) ![](https://img.shields.io/badge/IEEE_Open_Journal_of_the_Communications_Society-2025-blue)
- Leveraging Machine Learning for Enhanced Software Defect Prediction and Quality Assurance: A Comparative Analysis [[Paper]](https://doi.org/10.1109/ICCIRT59484.2024.10921974) ![](https://img.shields.io/badge/2024_International_Conference_on_Computing_and_Intelligent_Reality_Technologies_(ICCIRT)-2024-blue)
- A Framework for Developing Correct Software Programs through Software Defect Prediction and Elimination using Machine Learning Models [[Paper]](https://doi.org/10.22214/ijraset.2024.64162) ![](https://img.shields.io/badge/International_Journal_for_Research_in_Applied_Science_and_Engineering_Technology-2024-blue)
- Optimum Accuracy of Software Defect Prediction using Machine Learning Technique [[Paper]](https://doi.org/10.1109/ESIC64052.2025.10962634) ![](https://img.shields.io/badge/2025_International_Conference_on_Emerging_Systems_and_Intelligent_Computing_(ESIC)-2025-blue)
- Comparative Study of Machine Learning Based Defect Prediction Models for Python Software [[Paper]](https://doi.org/10.1109/ICIRCA65293.2025.11089647) ![](https://img.shields.io/badge/2025_6th_International_Conference_on_Inventive_Research_in_Computing_Applications_(ICIRCA)-2025-blue)
- Real-Time Cross-Project Software Fault Prediction using Transfer Learning, Online Learning and Auto ML [[Paper]](https://doi.org/10.1109/medcom67532.2025.11405416) ![](https://img.shields.io/badge/2025_Modern_Electronics_Devices_and_Intelligent_Communication_Systems_(MEDCOM)-2025-blue)
- A Software Defect Prediction Approach based on Machine Learning [[Paper]](https://doi.org/10.1109/IAEAC59436.2024.10503608) ![](https://img.shields.io/badge/2024_IEEE_7th_Advanced_Information_Technology,_Electronic_and_Automation_Control_Conference_(IAEAC)-2024-blue)
- A large-scale empirical study of just-in-time quality assurance [[Paper]](https://doi.org/10.1109/TSE.2012.70) ![](https://img.shields.io/badge/IEEE_Transactions_on_Software_Engineering-2013-blue)
- KG-Commit: A Dynamic Knowledge Graph for Online Just-in-Time Software Defect Prediction [[Paper]](https://arxiv.org/abs/2609.06272) ![](https://img.shields.io/badge/arXiv-2026-red)
- Has cross-project defect prediction truly progressed? A five-year field diagnosis challenging the state-of-the-art [[Paper]](https://doi.org/10.1016/j.scico.2026.103449) ![](https://img.shields.io/badge/Science_of_Computer_Programming-2026-blue)
- Investigation and Research on Several Key Issues of Software Defect Prediction [[Paper]](https://doi.org/10.1049/sfw2/6615496) ![](https://img.shields.io/badge/IET_Software-2025-blue)
- Ensemble Learning for Software Defect Prediction: Performance, Practicality and Future Directions [[Paper]](https://doi.org/10.51519/journalisi.v7i3.1171) ![](https://img.shields.io/badge/Journal_of_Information_Systems_and_Informatics-2025-blue)

---

## 2. Datasets, Noise and Labels

***Link to the survey: Sections 3 and 13.*** This group collects studies of datasets (NASA, PROMISE, JIT), noise and label quality, class imbalance, resampling, and validation. Dataset construction and label provenance determine whether reported gains are meaningful.

- Class Imbalance Issue in Software Defect Prediction Models by various Machine Learning Techniques: An Empirical Study [[Paper]](https://doi.org/10.1109/ICSCC51209.2021.9528170) ![](https://img.shields.io/badge/2021_8th_International_Conference_on_Smart_Computing_and_Communications_(ICSCC)-2021-blue)
- An empirical study toward dealing with noise and class imbalance issues in software defect prediction [[Paper]](https://doi.org/10.1007/s00500-021-06096-3) ![](https://img.shields.io/badge/Soft_Computing-2021-blue)
- Current Trends in Class Imbalance Learning for Software Defect Prediction [[Paper]](https://doi.org/10.1109/ACCESS.2025.3532250) ![](https://img.shields.io/badge/IEEE_Access-2025-blue)
- An Ensemble Oversampling Model for Class Imbalance Problem in Software Defect Prediction [[Paper]](https://doi.org/10.1109/ACCESS.2018.2817572) ![](https://img.shields.io/badge/IEEE_Access-2018-blue)
- Tackling Class Imbalance Problem in Software Defect Prediction Through Cluster-Based Over-Sampling With Filtering [[Paper]](https://doi.org/10.1109/ACCESS.2019.2945858) ![](https://img.shields.io/badge/IEEE_Access-2019-blue)
- Support Vector based Oversampling Technique for Handling Class Imbalance in Software Defect Prediction [[Paper]](https://doi.org/10.1109/confluence51648.2021.9377068) ![](https://img.shields.io/badge/2021_11th_International_Conference_on_Cloud_Computing,_Data_Science_&_Engineering_(Confluence)-2021-blue)
- Genetic algorithm-based oversampling approach to prune the class imbalance issue in software defect prediction [[Paper]](https://doi.org/10.1007/s00500-021-06112-6) ![](https://img.shields.io/badge/Soft_Computing-2022-blue)
- An adaptive synthetic sampling and batch generation-oriented hybrid approach for addressing class imbalance problem in software defect prediction [[Paper]](https://doi.org/10.1007/s00500-024-10378-x) ![](https://img.shields.io/badge/Soft_Computing-2024-blue)
- ABL-SMOTE: A Novel Resampling Method by Handling Noisy and Borderline Challenge for Imbalanced Dataset for Software Defect Prediction [[Paper]](https://doi.org/10.1109/ACCESS.2025.3564183) ![](https://img.shields.io/badge/IEEE_Access-2025-blue)
- Integration of Feature Selection with Data Level Approach for Software Defect Prediction [[Paper]](https://doi.org/10.33395/sinkron.v4i1.10137) ![](https://img.shields.io/badge/SinkrOn-2019-blue)
- A Novel Feature Selection Method Based on Maximum Likelihood Logistic Regression for Imbalanced Learning in Software Defect Prediction [[Paper]](https://doi.org/10.34028/iajit/17/5/5) ![](https://img.shields.io/badge/The_International_Arab_Journal_of_Information_Technology-2020-blue)
- A three-step combination strategy for addressing outliers and class imbalance in software defect prediction [[Paper]](https://doi.org/10.11591/ijai.v13.i3.pp2987-2998) ![](https://img.shields.io/badge/IAES_International_Journal_of_Artificial_Intelligence_(IJ--AI)-2024-blue)
- Hybrid Feature Selection and Balancing Data Approach for Improved Software Defect Prediction [[Paper]](https://doi.org/10.35882/ijeeemi.v7i2.67) ![](https://img.shields.io/badge/Indonesian_Journal_of_Electronics,_Electromedical_Engineering,_and_Medical_Informatics-2025-blue)
- Integrating Adaptive Sampling with Ensembles Model for Software Defect Prediction [[Paper]](https://doi.org/10.22219/kinetik.v10i2.2191) ![](https://img.shields.io/badge/Kinetik:_Game_Technology,_Information_System,_Computer_Network,_Computing,_Electronics,_and_Control-2025-blue)
- SCAR-CMB: A Class-Reweighted and Interaction-Aware Feature Selection Method for Imbalanced Software Defect Prediction [[Paper]](https://doi.org/10.3390/info17070658) ![](https://img.shields.io/badge/Information-2026-blue)
- A Survey on Handling Imbalance Data on Software Defect Prediction [[Paper]](https://doi.org/10.1109/ICITISEE63424.2024.10730271) ![](https://img.shields.io/badge/2024_8th_International_Conference_on_Information_Technology,_Information_Systems_and_Electrical_Engineering_(ICITISEE)-2024-blue)
- A Review Of Cluster Under-Sampling In Unbalanced Dataset As A Methods For Improving Software Defect Prediction [[Paper]](https://doi.org/10.59568/JASIC-2023-4-2-03) ![](https://img.shields.io/badge/Journal_of_Applied_Sciences,_Information_and_Computing-2023-blue)
- Evaluating SMOTE-based Class Imbalance Handling in Software Defect Prediction [[Paper]](https://doi.org/10.9734/jamcs/2026/v41i62161) ![](https://img.shields.io/badge/Journal_of_Advances_in_Mathematics_and_Computer_Science-2026-blue)
- Performance Analysis of Resampling Techniques on Class Imbalance Issue in Software Defect Prediction [[Paper]](https://doi.org/10.5815/ijitcs.2019.11.05) ![](https://img.shields.io/badge/International_Journal_of_Information_Technology_and_Computer_Science-2019-blue)
- A Survey on Feature Selection in Imbalanced Data for Software Defect Prediction [[Paper]](https://doi.org/10.1109/ICIC60109.2023.10382016) ![](https://img.shields.io/badge/2023_Eighth_International_Conference_on_Informatics_and_Computing_(ICIC)-2023-blue)
- Improving Software Defect Prediction Performance through Effective Forward Selection Method with Linear Regression for Handling Class Imbalance [[Paper]](https://doi.org/10.1109/ICITRI62858.2024.10699214) ![](https://img.shields.io/badge/2024_International_Conference_on_Information_Technology_Research_and_Innovation_(ICITRI)-2024-blue)
- Improving Software Defect Prediction in Noisy Imbalanced Datasets [[Paper]](https://doi.org/10.3390/app131810466) ![](https://img.shields.io/badge/Applied_Sciences-2023-blue)
- Performance Analysis of Machine Learning Techniques on Software Defect Prediction using NASA Datasets [[Paper]](https://doi.org/10.14569/ijacsa.2019.0100538) ![](https://img.shields.io/badge/International_Journal_of_Advanced_Computer_Science_and_Applications-2019-blue)
- An empirical comparison of data transformation techniques for clustering-based unsupervised software defect prediction [[Paper]](https://doi.org/10.1109/APSEC66846.2025.00050) ![](https://img.shields.io/badge/2025_32nd_Asia--Pacific_Software_Engineering_Conference_(APSEC)-2025-blue)
- Data Quality: Some Comments on the NASA Software Defect Datasets [[Paper]](https://doi.org/10.1109/TSE.2013.11) ![](https://img.shields.io/badge/IEEE_Transactions_on_Software_Engineering-2013-blue)
- Are Fix-Inducing Changes a Moving Target? A Longitudinal Case Study of Just-In-Time Defect Prediction [[Paper]](https://doi.org/10.1109/TSE.2017.2693980) ![](https://img.shields.io/badge/IEEE_Transactions_on_Software_Engineering-2018-blue)
- Quantifying SZZ-induced evaluation bias in just-in-time defect prediction [[Paper]](https://doi.org/10.1007/s11219-026-09796-x) ![](https://img.shields.io/badge/Software_Quality_Journal-2026-blue)
- A systematic literature review on software defect prediction using artificial intelligence: Datasets, Data Validation Methods, Approaches, and Tools [[Paper]](https://doi.org/10.1016/j.engappai.2022.104773) ![](https://img.shields.io/badge/Engineering_Applications_of_Artificial_Intelligence-2022-blue)
- Comprehensive Bibliographic Survey and Forward-Looking Recommendations for Software Defect Prediction: Datasets, Validation Methodologies, Prediction Approaches, and Tools [[Paper]](https://doi.org/10.1109/ACCESS.2024.3517419) ![](https://img.shields.io/badge/IEEE_Access-2025-blue)
- SOFTWARE DEFECT PREDICTION MODELS FOR MITIGATING THE RISK OF BUG RECURRENCE IN LINES OF CODES: A SYSTEMATIC REVIEW [[Paper]](https://doi.org/10.33003/fjs-2025-0903-3085) ![](https://img.shields.io/badge/FUDMA_JOURNAL_OF_SCIENCES-2025-blue)
- Human-in-the-loop online just-in-time software defect prediction: What have we achieved and what do we still miss? [[Paper]](https://doi.org/10.1016/j.scico.2025.103296) ![](https://img.shields.io/badge/Journal-2025-blue)

---

## 3. Neural, Syntax and Graphs

***Link to the survey: Sections 3, 5-7.*** This group covers deep learning, AST and graph representations, BERT and Transformer encoders, and hybrid neural models for defect prediction. It distinguishes representation choices from runtime orchestration.

- Software defect prediction using a bidirectional LSTM network combined with oversampling techniques [[Paper]](https://doi.org/10.1007/s10586-023-04170-z) ![](https://img.shields.io/badge/Cluster_Computing-2024-blue)
- GCN2defect : Graph Convolutional Networks for SMOTETomek-based Software Defect Prediction [[Paper]](https://doi.org/10.1109/ISSRE52982.2021.00020) ![](https://img.shields.io/badge/2021_IEEE_32nd_International_Symposium_on_Software_Reliability_Engineering_(ISSRE)-2021-blue)
- Software Defect Prediction Model based on AST and Deep Learning [[Paper]](https://doi.org/10.12694/scpe.v26i5.4910) ![](https://img.shields.io/badge/Scalable_Computing:_Practice_and_Experience-2025-blue)
- EDP-BGCNN: Effective Defect Prediction via BERT-based Graph Convolutional Neural Network [[Paper]](https://doi.org/10.1109/COMPSAC57700.2023.00114) ![](https://img.shields.io/badge/2023_IEEE_47th_Annual_Computers,_Software,_and_Applications_Conference_(COMPSAC)-2023-blue)
- Software Defect Prediction Model Based on Syntactic Semantics and Flow Information Features [[Paper]](https://doi.org/10.1109/DSA63982.2024.00013) ![](https://img.shields.io/badge/2024_11th_International_Conference_on_Dependable_Systems_and_Their_Applications_(DSA)-2024-blue)
- Detecting Condition-Related Bugs with Control Flow Graph Neural Network [[Paper]](https://doi.org/10.1145/3597926.3598142) ![](https://img.shields.io/badge/Proceedings_of_the_32nd_ACM_SIGSOFT_International_Symposium_on_Software_Testing_and_Analysis-2023-blue)
- Cross-Project Defect Prediction Using Transfer Learning with Long Short-Term Memory Networks [[Paper]](https://doi.org/10.1049/2024/5550801) ![](https://img.shields.io/badge/IET_Software-2024-blue)
- Improving Software Defect Detection With LSTM-Based Semantic Modeling and Class Imbalance Handling [[Paper]](https://doi.org/10.1109/OJCS.2025.3613134) ![](https://img.shields.io/badge/IEEE_Open_Journal_of_the_Computer_Society-2025-blue)
- Enhancing the Software Defect Prediction using AutoInt [[Paper]](https://doi.org/10.1109/BigComp64353.2025.00029) ![](https://img.shields.io/badge/2025_IEEE_International_Conference_on_Big_Data_and_Smart_Computing_(BigComp)-2025-blue)
- Transformer-Based Framework for Enhancing Software Defect Prediction: Integration with LSTM and Hybrid Learning [[Paper]](https://doi.org/10.52783/jisem.v10i38s.6837) ![](https://img.shields.io/badge/Journal_of_Information_Systems_Engineering_and_Management-2025-blue)
- GCB-AST: A Software Defect Prediction Method Based on GraphCodeBert Feature Extraction [[Paper]](https://doi.org/10.1109/AINIT65432.2025.11035199) ![](https://img.shields.io/badge/2025_IEEE_6th_International_Seminar_on_Artificial_Intelligence,_Networking_and_Information_Technology_(AINIT)-2025-blue)
- Towards Reliable Software: Effective Defect Prediction Using Graph-Based and Neural Network Approaches [[Paper]](https://doi.org/10.1109/IACIS65746.2025.11211174) ![](https://img.shields.io/badge/2025_2nd_International_Conference_on_Intelligent_Algorithms_for_Computational_Intelligence_Systems_(IACIS)-2025-blue)
- Hybrid deep learning approach for software defect prediction: Diffusion kernel attention and gudermannian networks [[Paper]](https://doi.org/10.1177/02666669251342553) ![](https://img.shields.io/badge/Information_Development-2025-blue)
- Software Defect Prediction using Dimensionality Reduction and Deep Learning [[Paper]](https://doi.org/10.1109/ICICV50876.2021.9388622) ![](https://img.shields.io/badge/2021_Third_International_Conference_on_Intelligent_Communication_Technologies_and_Virtual_Mobile_Networks_(ICICV)-2021-blue)
- Software Defect Prediction Using Adaptive Differential Evolution-based Quantum Variational Autoencoder-Transformer (ADE-QVAET) Model [[Paper]](https://doi.org/10.1109/ICoDSE68111.2025.11351761) ![](https://img.shields.io/badge/2025_IEEE_International_Conference_on_Data_and_Software_Engineering_(ICoDSE)-2025-blue)
- Bug Severity Prediction: A Comprehensive Review and Preliminary Results Using Pre-Trained Transformers [[Paper]](https://doi.org/10.1109/ICCCES62661.2026.11436686) ![](https://img.shields.io/badge/2026_5th_International_Conference_on_Communication,_Computing_and_Electronics_Systems_(ICCCES)-2026-blue)
- An Introductory Review of Deep Learning for Prediction Models With Big Data [[Paper]](https://doi.org/10.3389/frai.2020.00004) ![](https://img.shields.io/badge/Frontiers_in_Artificial_Intelligence-2020-blue)
- Dynamic Decay Adjustment in Radial Basis Function Networks: Does It Improve Software Defect Prediction? [[Paper]](https://doi.org/10.24042/ijecs.v5i2.29288) ![](https://img.shields.io/badge/International_Journal_of_Electronics_and_Communications_Systems-2025-blue)
- BugPre: an intelligent software version-to-version bug prediction system using graph convolutional neural networks [[Paper]](https://doi.org/10.1007/s40747-022-00848-w) ![](https://img.shields.io/badge/Complex_&_Intelligent_Systems-2023-blue)
- An Empirical Investigation on the Use of Large Language Models for Performance Bug Detection [[Paper]](https://doi.org/10.1109/SANER67736.2026.00044) ![](https://img.shields.io/badge/2026_IEEE_International_Conference_on_Software_Analysis,_Evolution_and_Reengineering_(SANER)-2026-blue)
- Advanced Deep Learning Models for Cloud-Based Bug Tracking and Software Defect Prediction: Integrating Transformer [[Paper]](https://doi.org/10.14741/ijmcr/v.12.6.4) ![](https://img.shields.io/badge/International_Journal_of_Multidisciplinary_and_Current_Research-2025-blue)
- Automated Models for Predicting Software Defects in Hybrid Message Passing Interface (MPI) and Open Multi-Processing (OpenMP) Parallel Programs Using Deep Learning [[Paper]](https://doi.org/10.1109/ACCESS.2025.3559807) ![](https://img.shields.io/badge/IEEE_Access-2025-blue)
- Method-Level Bug Severity Prediction using Source Code Metrics and LLMs [[Paper]](https://doi.org/10.1109/ISSRE59848.2023.00055) ![](https://img.shields.io/badge/2023_IEEE_34th_International_Symposium_on_Software_Reliability_Engineering_(ISSRE)-2023-blue)
- Utilizing source code syntax patterns to detect bug inducing commits using machine learning models [[Paper]](https://doi.org/10.1007/s11219-022-09611-3) ![](https://img.shields.io/badge/Software_Quality_Journal-2023-blue)

---

## 4. Code-Model Foundations

***Link to the survey: Sections 3 and 5.*** This group covers pre-trained code models (CodeBERT, GraphCodeBERT, CodeT5), structural analyses of code language models, and their application to defect-related tasks.

- Software Defect Prediction via Code Language Models [[Paper]](https://doi.org/10.1109/ICCTIT60726.2023.10435711) ![](https://img.shields.io/badge/2023_3rd_International_Conference_on_Communication_Technology_and_Information_Technology_(ICCTIT)-2023-blue)
- CodeBERT: A Pre-Trained Model for Programming and Natural Languages [[Paper]](https://arxiv.org/abs/2002.08155v4) ![](https://img.shields.io/badge/arXiv-2020-red)
- GraphCodeBERT: Pre-training Code Representations with Data Flow [[Paper]](https://arxiv.org/abs/2009.08366v4) ![](https://img.shields.io/badge/arXiv-2021-red)
- CodeT5: Identifier-aware Unified Pre-trained Encoder-Decoder Models for Code Understanding and Generation [[Paper]](https://arxiv.org/abs/2109.00859v1) ![](https://img.shields.io/badge/arXiv-2021-red)
- Attention Is All You Need [[Paper]](https://arxiv.org/abs/1706.03762v7) ![](https://img.shields.io/badge/arXiv-2017-red)
- The EarlyBIRD Catches the Bug: On Exploiting Early Layers of Encoder Models for More Efficient Code Classification [[Paper]](https://doi.org/10.1145/3611643.3616304) ![](https://img.shields.io/badge/Proceedings_of_the_31st_ACM_Joint_European_Software_Engineering_Conference_and_Symposium_on_the_Foundations_of_Software_Engineering-2023-blue)
- What do they capture?: a structural analysis of pre-trained language models for source code [[Paper]](https://doi.org/10.1145/3510003.3510050) ![](https://img.shields.io/badge/Proceedings_of_the_44th_International_Conference_on_Software_Engineering-2022-blue)
- Pre-training by Predicting Program Dependencies for Vulnerability Analysis Tasks [[Paper]](https://doi.org/10.1145/3597503.3639142) ![](https://img.shields.io/badge/Proceedings_of_the_IEEE%2FACM_46th_International_Conference_on_Software_Engineering-2024-blue)
- Improving Bug Detection via Context-Based Code Representation Learning and Attention-Based Neural Networks [[Paper]](https://doi.org/10.1145/3360588) ![](https://img.shields.io/badge/Proceedings_of_the_ACM_on_Programming_Languages-2019-blue)
- Improving Cross-Language Code Clone Detection via Code Representation Learning and Graph Neural Networks [[Paper]](https://doi.org/10.1109/TSE.2023.3311796) ![](https://img.shields.io/badge/IEEE_Transactions_on_Software_Engineering-2023-blue)
- ReDef: Do Code Language Models Truly Understand Code Changes for Just-in-Time Software Defect Prediction? [[Paper]](https://doi.org/10.1145/3808179) ![](https://img.shields.io/badge/Proceedings_of_the_ACM_on_Software_Engineering-2026-blue)
- Do Pre-Trained Code Models Add Value Beyond Software Metrics in Class-Level Defect Prediction? An Empirical Study of Input Coverage, Long-Code Aggregation, and Cross-Version Generalization [[Paper]](https://doi.org/10.3390/electronics15163544) ![](https://img.shields.io/badge/Journal-2026-blue)
- Revisiting pre-trained models and feature fusion strategies for just-in-time defect prediction [[Paper]](https://doi.org/10.1016/j.infsof.2026.108170) ![](https://img.shields.io/badge/Information_and_Software_Technology-2026-blue)

---

## 5. Post-Training and Prompting

***Link to the survey: Sections 5 and 8.*** This group covers instruction tuning, preference optimisation, parameter-efficient adaptation, prompt tuning, and domain-tailored adaptation. Adaptation effects must be separated from stronger base models and added context.

- Training language models to follow instructions with human feedback [[Paper]](https://arxiv.org/abs/2203.02155v1) ![](https://img.shields.io/badge/arXiv-2022-red)
- Direct Preference Optimization: Your Language Model is Secretly a Reward Model [[Paper]](https://arxiv.org/abs/2305.18290v3) ![](https://img.shields.io/badge/arXiv-2023-red)
- LLM Post-Training: A Deep Dive into Reasoning Large Language Models [[Paper]](https://arxiv.org/abs/2502.21321v2) ![](https://img.shields.io/badge/arXiv-2025-red)
- LoRA: Low-Rank Adaptation of Large Language Models [[Paper]](https://arxiv.org/abs/2106.09685v2) ![](https://img.shields.io/badge/arXiv-2022-red)
- Prompt Tuning in Code Intelligence: An Experimental Evaluation [[Paper]](https://doi.org/10.1109/TSE.2023.3313881) ![](https://img.shields.io/badge/IEEE_Transactions_on_Software_Engineering-2023-blue)
- Research on High-Quality Prompt Engineering for Large Language Models in Software Defect Prediction [[Paper]](https://doi.org/10.1109/IJCNN64981.2025.11227566) ![](https://img.shields.io/badge/2025_International_Joint_Conference_on_Neural_Networks_(IJCNN)-2025-blue)
- Project Evolution-aware Prompting of LLMs for Just-in-time Defect Prediction in Edge-cloud Systems [[Paper]](https://doi.org/10.13052/jwe1540-9589.2535) ![](https://img.shields.io/badge/Journal_of_Web_Engineering-2026-blue)
- Domain Tailored Large Language Models for Log Mask Prediction in Cellular Network Diagnostics [[Paper]](https://doi.org/10.1109/TNSM.2025.3541384) ![](https://img.shields.io/badge/IEEE_Transactions_on_Network_and_Service_Management-2025-blue)
- LLMs for Defect Prediction in Evolving Datasets: Emerging Results and Future Directions [[Paper]](https://doi.org/10.1145/3696630.3728491) ![](https://img.shields.io/badge/Proceedings_of_the_33rd_ACM_International_Conference_on_the_Foundations_of_Software_Engineering-2025-blue)

---

## 6. Reasoning, Planning and Memory

***Link to the survey: Sections 4, 6, and 8.*** This group collects broad agentic surveys and the reasoning, planning, reinforcement-learning, and memory foundations that underpin agentic defect investigation.

- Agentic Large Language Models, a Survey [[Paper]](https://doi.org/10.1613/jair.1.18675) ![](https://img.shields.io/badge/Journal_of_Artificial_Intelligence_Research-2025-blue)
- A survey on large language model based autonomous agents [[Paper]](https://doi.org/10.1007/s11704-024-40231-1) ![](https://img.shields.io/badge/Frontiers_of_Computer_Science-2024-blue)
- Agentic AI: Autonomous Intelligence for Complex Goals—A Comprehensive Survey [[Paper]](https://doi.org/10.1109/ACCESS.2025.3532853) ![](https://img.shields.io/badge/IEEE_Access-2025-blue)
- The Rise of Agentic AI: A Review of Definitions, Frameworks, Architectures, Applications, Evaluation Metrics, and Challenges [[Paper]](https://doi.org/10.3390/fi17090404) ![](https://img.shields.io/badge/Future_Internet-2025-blue)
- AGENTIC AI - THE RISE OF AUTONOMOUS INTELLIGENT AGENTS IN THE ERA OF LLMS [[Paper]](https://doi.org/10.21817/indjcse/2025/v16i1/251602024) ![](https://img.shields.io/badge/Indian_Journal_of_Computer_Science_and_Engineering-2025-blue)
- Agentic AI: A Survey of Autonomous Agents, Architectures, and Emerging Applications [[Paper]](https://doi.org/10.1109/ICTBIG68706.2025.11323264) ![](https://img.shields.io/badge/2025_IEEE_5th_International_Conference_on_ICT_in_Business_Industry_&_Government_(ICTBIG)-2025-blue)
- Artificial intelligence agents and agentic AI systems: Architectures, capabilities, applications, challenges, and future directions [[Paper]](https://doi.org/10.70593/10.70593/deepsci.0202030) ![](https://img.shields.io/badge/International_Journal_of_Applied_Resilience_and_Sustainability-2026-blue)
- Chain-of-Thought Prompting Elicits Reasoning in Large Language Models [[Paper]](https://arxiv.org/abs/2201.11903v6) ![](https://img.shields.io/badge/arXiv-2022-red)
- Self-Consistency Improves Chain of Thought Reasoning in Language Models [[Paper]](https://arxiv.org/abs/2203.11171v4) ![](https://img.shields.io/badge/arXiv-2023-red)
- ReAct: Synergizing Reasoning and Acting in Language Models [[Paper]](https://arxiv.org/abs/2210.03629v3) ![](https://img.shields.io/badge/arXiv-2023-red)
- A Comprehensive Survey of Multiagent Reinforcement Learning [[Paper]](https://doi.org/10.1109/TSMCC.2007.913919) ![](https://img.shields.io/badge/IEEE_Transactions_on_Systems,_Man,_and_Cybernetics,_Part_C_(Applications_and_Reviews)-2008-blue)
- Reinforcement Learning in Mathematical Decision-Making: Bridging Theory and Applications [[Paper]](https://doi.org/10.1109/ICICAT68430.2025.11414662) ![](https://img.shields.io/badge/2025_3rd_International_Conference_on_IoT,_Communication_and_Automation_Technology_(ICICAT)-2025-blue)
- Reinforcement Learning or Active Inference? [[Paper]](https://doi.org/10.1371/journal.pone.0006421) ![](https://img.shields.io/badge/PLoS_ONE-2009-blue)
- Reflexion: Language Agents with Verbal Reinforcement Learning [[Paper]](https://arxiv.org/abs/2303.11366v4) ![](https://img.shields.io/badge/arXiv-2023-red)
- Hamilton–Jacobi–Bellman Equations and Reinforcement Learning: A Theoretical Framework and Empirical Study for Dynamic Credit Decision-Making [[Paper]](https://doi.org/10.3390/math14112004) ![](https://img.shields.io/badge/Mathematics-2026-blue)
- Tree of Thoughts: Deliberate Problem Solving with Large Language Models [[Paper]](https://arxiv.org/abs/2305.10601v2) ![](https://img.shields.io/badge/arXiv-2023-red)

---

## 7. Repository Tools and Repair

***Link to the survey: Sections 9 and 12.*** This group covers repository agents, tool use, fault localisation, program repair, debugging, and agentic defect investigation. Tool permissions and independent verification remain distinct requirements.

- SWE-agent: Agent-Computer Interfaces Enable Automated Software Engineering [[Paper]](https://arxiv.org/abs/2405.15793v3) ![](https://img.shields.io/badge/arXiv-2024-red)
- OpenHands: An Open Platform for AI Software Developers as Generalist Agents [[Paper]](https://arxiv.org/abs/2407.16741v3) ![](https://img.shields.io/badge/arXiv-2025-red)
- AgentFL: Scaling LLM-based Fault Localization to Project-Level Context [[Paper]](https://arxiv.org/abs/2403.16362v2) ![](https://img.shields.io/badge/arXiv-2024-red)
- RGFL: Reasoning Guided Fault Localization for Automated Program Repair Using Large Language Models [[Paper]](https://arxiv.org/abs/2601.18044v1) ![](https://img.shields.io/badge/arXiv-2026-red)
- FeedbackEval: A Benchmark for Evaluating Large Language Models in Feedback-Driven Code Repair Tasks [[Paper]](https://arxiv.org/abs/2504.06939v2) ![](https://img.shields.io/badge/arXiv-2025-red)
- Development of an Autonomous Agent for Iterative Code Generation and Automated Debugging [[Paper]](https://doi.org/10.22214/ijraset.2026.79218) ![](https://img.shields.io/badge/International_Journal_for_Research_in_Applied_Science_and_Engineering_Technology-2026-blue)
- Toolformer: Language Models Can Teach Themselves to Use Tools [[Paper]](https://arxiv.org/abs/2302.04761v1) ![](https://img.shields.io/badge/arXiv-2023-red)
- Let the Code Speak: Incorporating Program Dynamic State for Better Method-Level Fault Localization [[Paper]](https://doi.org/10.1109/ASE63991.2025.00072) ![](https://img.shields.io/badge/2025_40th_IEEE%2FACM_International_Conference_on_Automated_Software_Engineering_(ASE)-2025-blue)
- An Empirical Study on LLM-based Agents for Automated Bug Fixing [[Paper]](https://arxiv.org/abs/2411.10213v2) ![](https://img.shields.io/badge/arXiv-2024-red)
- Review of Large Language Model-Based Software Fault Localization Techniques [[Paper]](https://doi.org/10.1109/DSA66321.2025.00021) ![](https://img.shields.io/badge/2025_12th_International_Conference_on_Dependable_Systems_and_Their_Applications_(DSA)-2025-blue)
- Agentless: Demystifying LLM-based Software Engineering Agents [[Paper]](https://arxiv.org/abs/2407.01489v2) ![](https://img.shields.io/badge/arXiv-2024-red)
- From Illusion to Insight: Change-Aware File-Level Software Defect Prediction Using Agentic AI [[Paper]](https://arxiv.org/abs/2512.23875v1) ![](https://img.shields.io/badge/arXiv-2025-red)

---

## 8. Multi-Agent Coordination

***Link to the survey: Section 10.*** This group covers multi-agent coordination patterns, surveys, debate, failure modes, and collaborative repair. Claims of benefit should be compared with resource-matched single controllers.

- LLM-Based Multi-Agent Systems for Software Engineering: Literature Review, Vision, and the Road Ahead [[Paper]](https://doi.org/10.1145/3712003) ![](https://img.shields.io/badge/ACM_Transactions_on_Software_Engineering_and_Methodology-2025-blue)
- A survey on LLM-based multi-agent systems: workflow, infrastructure, and challenges [[Paper]](https://doi.org/10.1007/s44336-024-00009-2) ![](https://img.shields.io/badge/Vicinagearth-2024-blue)
- AI Agentic Programming: A Survey of Techniques, Challenges, and Opportunities [[Paper]](https://arxiv.org/abs/2508.11126v2) ![](https://img.shields.io/badge/arXiv-2025-red)
- Evaluating Multi-Agent AI Systems for Automated Bug Detection and Code Refactoring [[Paper]](https://doi.org/10.22214/ijraset.2025.74423) ![](https://img.shields.io/badge/International_Journal_for_Research_in_Applied_Science_and_Engineering_Technology-2025-blue)
- Fully Autonomous Programming Using Iterative Multi-Agent Debugging with Large Language Models [[Paper]](https://doi.org/10.1145/3719351) ![](https://img.shields.io/badge/ACM_Transactions_on_Evolutionary_Learning_and_Optimization-2025-blue)
- SWE-Debate: Competitive Multi-Agent Debate for Software Issue Resolution [[Paper]](https://arxiv.org/abs/2507.23348v1) ![](https://img.shields.io/badge/arXiv-2025-red)
- Why Do Multi-Agent LLM Systems Fail? [[Paper]](https://arxiv.org/abs/2503.13657v3) ![](https://img.shields.io/badge/arXiv-2025-red)
- SGAgent: Suggestion-Guided LLM-Based Multi-Agent Framework for Repository-Level Software Repair [[Paper]](https://arxiv.org/abs/2602.23647v2) ![](https://img.shields.io/badge/arXiv-2026-red)
- Agentic AI for Early Bug Detection and Software Quality Assurance: A Multi-Agent Collaborative Framework [[Paper]](https://doi.org/10.1007/s44196-026-01540-4) ![](https://img.shields.io/badge/Journal-2026-blue)

---

## 9. Evaluation and Benchmarks

***Link to the survey: Sections 2 and 13.*** This group covers review methodology, benchmarking, validation design, evaluation metrics, cost-benefit assessment, and agentic evaluation surveys. These works define what reported results do and do not establish.

- Preferred Reporting Items for Systematic Reviews and Meta-Analyses: The PRISMA Statement [[Paper]](https://doi.org/10.1371/journal.pmed.1000097) ![](https://img.shields.io/badge/PLoS_Medicine-2009-blue)
- The PRISMA 2020 statement: an updated guideline for reporting systematic reviews [[Paper]](https://doi.org/10.1136/bmj.n71) ![](https://img.shields.io/badge/BMJ-2021-blue)
- Literature review as a research methodology: An overview and guidelines [[Paper]](https://doi.org/10.1016/j.jbusres.2019.07.039) ![](https://img.shields.io/badge/Journal_of_Business_Research-2019-blue)
- A Systematic Review of Learning-Based Software Defect Prediction [[Paper]](https://doi.org/10.70003/160792642025072604009) ![](https://img.shields.io/badge/Journal_of_Internet_Technology-2025-blue)
- From benchmarks to deployment: a comprehensive review of agentic AI evaluation [[Paper]](https://doi.org/10.1007/s10462-026-11571-0) ![](https://img.shields.io/badge/Artificial_Intelligence_Review-2026-blue)
- Methods and Techniques of Agentic Software Engineering: A Systematic Literature Review [[Paper]](https://doi.org/10.1109/ACCESS.2026.3652325) ![](https://img.shields.io/badge/IEEE_Access-2026-blue)
- Exploring the relationship between performance metrics and cost saving potential of defect prediction models [[Paper]](https://doi.org/10.1007/s10664-022-10224-4) ![](https://img.shields.io/badge/Empirical_Software_Engineering-2022-blue)
- Costs and Benefits of Machine Learning Software Defect Prediction: Industrial Case Study [[Paper]](https://doi.org/10.1145/3663529.3663831) ![](https://img.shields.io/badge/Companion_Proceedings_of_the_32nd_ACM_International_Conference_on_the_Foundations_of_Software_Engineering-2024-blue)
- SWE-bench: Can Language Models Resolve Real-World GitHub Issues? [[Paper]](https://arxiv.org/abs/2310.06770v3) ![](https://img.shields.io/badge/arXiv-2024-red)
- SWE-smith: Scaling Data for Software Engineering Agents [[Paper]](https://arxiv.org/abs/2504.21798v2) ![](https://img.shields.io/badge/arXiv-2025-red)
- SWE-Bench Pro: Can AI Agents Solve Long-Horizon Software Engineering Tasks? [[Paper]](https://arxiv.org/abs/2509.16941v2) ![](https://img.shields.io/badge/arXiv-2025-red)
- SWE-Bench Pro Verified: A Reliable Benchmark for Software Engineering Agents [[Paper]](https://arxiv.org/abs/2609.08149v3) ![](https://img.shields.io/badge/arXiv-2026-red)
- TestExplora: Benchmarking LLMs for Proactive Bug Discovery via Repository-Level Test Generation [[Paper]](https://proceedings.mlr.press/v306/liu26ct.html) ![](https://img.shields.io/badge/PMLR-2026-blue)
- Evaluating agent frameworks for code-centric software engineering: A comprehensive empirical study [[Paper]](https://doi.org/10.1016/j.jss.2026.113203) ![](https://img.shields.io/badge/Journal-2026-blue)
- Software quality assurance in the era of Agentic AI: a systematic mapping study [[Paper]](https://doi.org/10.3389/fcomp.2026.1936730) ![](https://img.shields.io/badge/Frontiers_in_Computer_Science-2026-blue)
- Effort-aware ROC Curves: a Comprehensive Approach to the Evaluation of Software Defect Prediction Models [[Paper]](https://doi.org/10.1145/3821214) ![](https://img.shields.io/badge/ACM_Transactions_on_Software_Engineering_and_Methodology-2026-blue)
- Coding Agents: A Comprehensive Survey of Automated Bug Fixing Systems and Benchmarks [[Paper]](https://doi.org/10.1109/CSNT64827.2025.10968728) ![](https://img.shields.io/badge/2025_IEEE_14th_International_Conference_on_Communication_Systems_and_Network_Technologies_(CSNT)-2025-blue)
- From Code Completion to Agentic Development: A Survey of AI Coding Agents, Ecosystems, and Evolving Software Engineering Practice [[Paper]](https://doi.org/10.1007/s41019-026-00371-9) ![](https://img.shields.io/badge/Journal-2026-blue)

---

## 10. Security and Privacy

***Link to the survey: Section 11.*** This group covers vulnerability analysis, privacy-preserving prediction, prompt injection, runtime governance, and agentic code review. Security controls must be evaluated alongside benign-task completion.

- Privacy-Preserving Methods for Bug Severity Prediction [[Paper]](https://doi.org/10.1145/3756681.3757011) ![](https://img.shields.io/badge/Proceedings_of_the_29th_International_Conference_on_Evaluation_and_Assessment_in_Software_Engineering-2025-blue)
- Outside the Comfort Zone: Analysing LLM Capabilities in Software Vulnerability Detection [[Paper]](https://doi.org/10.1007/978-3-031-70879-4_14) ![](https://img.shields.io/badge/Lecture_Notes_in_Computer_Science-2024-blue)
- Enhancing Software Vulnerability Analysis via Large Language Models: A Systematic Review [[Paper]](https://doi.org/10.1109/DSC67331.2025.00092) ![](https://img.shields.io/badge/2025_IEEE_10th_International_Conference_on_Data_Science_in_Cyberspace_(DSC)-2025-blue)
- AgentDojo: A Dynamic Environment to Evaluate Prompt Injection Attacks and Defenses for LLM Agents [[Paper]](https://arxiv.org/abs/2406.13352v3) ![](https://img.shields.io/badge/arXiv-2024-red)
- Can Agentic Code Review Catch Vulnerabilities Before They Are Merged? [[Paper]](https://arxiv.org/abs/2610.33509v2) ![](https://img.shields.io/badge/arXiv-2026-red)
- MI9: An Integrated Runtime Governance Framework for Agentic AI [[Paper]](https://arxiv.org/abs/2508.03858v4) ![](https://img.shields.io/badge/arXiv-2025-red)
- Architecting Agentic AI Systems: Product and System Design Patterns for Trustworthy Autonomous Decision-Making [[Paper]](https://doi.org/10.22399/ijcesen.5064) ![](https://img.shields.io/badge/International_Journal_of_Computational_and_Experimental_Science_and_Engineering-2025-blue)
- Agentic AIOps for Cloud-Native Enterprise Systems: A Governance-Centered Framework for Software Reliability, Security, and Deployment Optimization [[Paper]](https://doi.org/10.63282/3050-9416.ijaibdcms-v7i1p147) ![](https://img.shields.io/badge/International_Journal_of_AI,_BigData,_Computational_and_Management_Studies-2026-blue)

---

## 11. Operational and Domain Workflows

***Link to the survey: Section 12.*** This group covers CI/CD, AIOps, observability, cloud-native deployment, domain applications, and autonomous software delivery. Operational evidence addresses deployment rather than prospective prediction alone.

- Agentic AI in Software Quality Assurance: A Systematic Review of Methods and Impacts [[Paper]](https://www.researchgate.net/publication/399796709) ![](https://img.shields.io/badge/6th_Student_Symposium,_Faculty_of_Computing,_General_Sir_John_Kotelawala_Defence_University-2026-blue)
- Intelligent Language Systems in Autonomous Software Engineering Pipelines [[Paper]](https://doi.org/10.52783/jisem.v11i1s.14140) ![](https://img.shields.io/badge/Journal_of_Information_Systems_Engineering_and_Management-2026-blue)
- Agentic AI Frameworks for Autonomous Enterprise Software Development Workflows [[Paper]](https://doi.org/10.63282/3050-9416.ijaibdcms-v6i1p122) ![](https://img.shields.io/badge/International_Journal_of_AI,_BigData,_Computational_and_Management_Studies-2025-blue)
- Cloud-Native Software Defect Prediction: Leveraging Machine Learning Models in Scalable CI/CD Pipelines [[Paper]](https://doi.org/10.1109/ICESC65114.2025.11212348) ![](https://img.shields.io/badge/2025_6th_International_Conference_on_Electronics_and_Sustainable_Communication_Systems_(ICESC)-2025-blue)
- Integrating Observability, Defect Prediction, and Decision Intelligence for Reliable AI-Driven Software Systems [[Paper]](https://doi.org/10.63282/3117-5481/aijcst-v6i6p108) ![](https://img.shields.io/badge/American_International_Journal_of_Computer_Science_and_Technology-2024-blue)
- An Automated AI-Driven Monitoring and Observability Framework for Cloud-Based Data Pipelines by Software Defect Prediction Research [[Paper]](https://doi.org/10.54660/ijmer.2024.5.1.109-112) ![](https://img.shields.io/badge/International_Journal_of_Multidisciplinary_Evolutionary_Research-2024-blue)
- An AI-Augmented Framework for Continuous Quality in CI/CD Pipelines [[Paper]](https://doi.org/10.32996/jcsts.2025.7.10.47) ![](https://img.shields.io/badge/Journal_of_Computer_Science_and_Technology_Studies-2025-blue)
- Enhancing the Automotive Software Test Environment Using Continuous Integration and Validation Pipeline [[Paper]](https://doi.org/10.1109/i-PACT58649.2023.10434454) ![](https://img.shields.io/badge/2023_Innovations_in_Power_and_Advanced_Computing_Technologies_(i--PACT)-2023-blue)
- Predictive Validation of Banking APIs and Transaction Workflows Using Machine Learning-Based Defect Detection Model [[Paper]](https://doi.org/10.63282/3050-9262.ijaidsml-v6i1p133) ![](https://img.shields.io/badge/International_Journal_of_Artificial_Intelligence,_Data_Science,_and_Machine_Learning-2025-blue)
- AI-Augmented DevOps: Autonomous Software Delivery with Large Language Models [[Paper]](https://doi.org/10.37082/ijirmps.v13.i3.232448) ![](https://img.shields.io/badge/International_Journal_of_Innovative_Research_in_Engineering_&_Multidisciplinary_Physical_Sciences-2025-blue)
- An Intelligent Framework for Automated Software Testing Using Artificial Intelligence Techniques [[Paper]](https://doi.org/10.54660/ijmfd.2025.6.1.98-104) ![](https://img.shields.io/badge/International_Journal_of_Multidisciplinary_Futuristic_Development-2025-blue)
- AI driven defect prediction and automated refactoring framework for large scale software systems [[Paper]](https://doi.org/10.30574/ijsra.2025.17.2.3098) ![](https://img.shields.io/badge/International_Journal_of_Science_and_Research_Archive-2025-blue)
- Enhancing Agile Defect Prediction with Optimized Machine Learning and Feature Selection [[Paper]](https://doi.org/10.29207/resti.v9i4.6713) ![](https://img.shields.io/badge/Jurnal_RESTI_(Rekayasa_Sistem_dan_Teknologi_Informasi)-2025-blue)
- Architecting Agentic AI for Modern Software Testing: Capabilities, Foundations, and a Proposed Scalable Multi-Agent System for Automated Test Generation [[Paper]](https://doi.org/10.52783/jisem.v10i52s.10768) ![](https://img.shields.io/badge/Journal_of_Information_Systems_Engineering_and_Management-2025-blue)
- Integrating BDI Cognitive Intelligence in IIoT: A Framework for Advanced Decision-Making in Manufacturing and Policy Development [[Paper]](https://doi.org/10.14569/ijacsa.2025.0160397) ![](https://img.shields.io/badge/International_Journal_of_Advanced_Computer_Science_and_Applications-2025-blue)

---

## 12. Explanation and Governance

***Link to the survey: Sections 11, 13, and 14.*** This group covers explainable AI (SHAP, LIME, BorutaSHAP), interpretability, trust, assurance, and governance. Explanations and governance mechanisms are assessed for whether they support reliable decisions.

- Interpretable Software Defect Prediction from Project Effort and Static Code Metrics [[Paper]](https://doi.org/10.3390/computers13020052) ![](https://img.shields.io/badge/Computers-2024-blue)
- Agentic AI for Software: thoughts from Software Engineering community [[Paper]](https://arxiv.org/abs/2508.17343v4) ![](https://img.shields.io/badge/arXiv-2025-red)
- Agentic AI Software Engineers: Programming with Trust [[Paper]](https://doi.org/10.1145/3769314) ![](https://img.shields.io/badge/Communications_of_the_ACM-2026-blue)
- Attention-Guided Graph Neural Networks with Adaptive Feature Selection for Explainable Software Defect Prediction [[Paper]](https://doi.org/10.19139/soic-2310-5070-2906) ![](https://img.shields.io/badge/Statistics,_Optimization_&_Information_Computing-2025-blue)
- Characterizing Faults in Agentic AI: A Taxonomy of Types, Symptoms, and Root Causes [[Paper]](https://arxiv.org/abs/2603.06847v2) ![](https://img.shields.io/badge/arXiv-2026-red)
- A Standard Baseline for Software Defect Prediction: Using Machine Learning and Explainable AI [[Paper]](https://doi.org/10.1109/COMPSAC57700.2023.00278) ![](https://img.shields.io/badge/2023_IEEE_47th_Annual_Computers,_Software,_and_Applications_Conference_(COMPSAC)-2023-blue)
- Explaining Code Risk in OSS: Towards LLM-Generated Fault Prediction Interpretations [[Paper]](https://doi.org/10.1109/ASEW67777.2025.00046) ![](https://img.shields.io/badge/2025_40th_IEEE%2FACM_International_Conference_on_Automated_Software_Engineering_Workshops_(ASEW)-2025-blue)
- Explainable AI Framework for Software Defect Prediction [[Paper]](https://doi.org/10.1002/smr.70018) ![](https://img.shields.io/badge/Journal_of_Software:_Evolution_and_Process-2025-blue)
- Enhancing Software Defect Prediction through Explainable AI: Integrating SHAP and LIME in a Voting Classifier Framework [[Paper]](https://doi.org/10.1109/IDAP64064.2024.10710700) ![](https://img.shields.io/badge/2024_8th_International_Artificial_Intelligence_and_Data_Processing_Symposium_(IDAP)-2024-blue)
- Explainable AI for Software Defect Prediction with Gradient Boosting Classifier [[Paper]](https://doi.org/10.1109/UBMK55850.2022.9919490) ![](https://img.shields.io/badge/2022_7th_International_Conference_on_Computer_Science_and_Engineering_(UBMK)-2022-blue)
- A trustworthy hybrid model for transparent software defect prediction: SPAM-XAI [[Paper]](https://doi.org/10.1371/journal.pone.0307112) ![](https://img.shields.io/badge/PLOS_ONE-2024-blue)
- Comparative Performance Evaluation of Linear, Bagging, and Boosting Models Using BorutaSHAP for Software Defect Prediction on NASA MDP Datasets [[Paper]](https://doi.org/10.52436/1.jutif.2025.6.6.5393) ![](https://img.shields.io/badge/Jurnal_Teknik_Informatika_(Jutif)-2026-blue)
- Agentic AI: A Comprehensive Survey of Technologies, Applications, and Societal Implications [[Paper]](https://doi.org/10.1109/ACCESS.2025.3585609) ![](https://img.shields.io/badge/IEEE_Access-2025-blue)

---

## 📊 Statistics

| Metric | Count |
|--------|-------|
| Categories | 12 |
| References indexed | 207 |
| With arXiv links | 36 |
| With DOI links | 169 |
| Code / report links | 0 |

---

## 🤖 Contributing

Corrections to links, venue metadata, or categorisation are welcome. Please open an issue or submit a pull request. Proposed additional studies are assessed against the eligibility criteria in [METHODOLOGY.md](METHODOLOGY.md), and should be submitted with a full citation, a stable DOI or arXiv link, and a short note on which category the work informs.

---

## 📖 Citation

If you find this resource useful, please cite the survey:

```bibtex
@article{pandey2026agenticsdp,
  title   = {Agentic AI for Software Defect Prediction: A Critical Survey},
  author  = {Pandey, Hari Mohan and Trovati, Marcello and Windridge, David and Gong, Yan},
  year    = {2026},
  note    = {Companion repository: figures, methodology, and classified reference index}
}
```

---

## ⚙ License

Released under the [MIT License](LICENSE). Venue names, titles, and author lists belong to their respective publishers; links point to the canonical public records.

---

## ⭐ Star History

[![Star History Chart](https://api.star-history.com/svg?repos=profharimohanpandey/Agentic-AI-for-Software-Defect-Prediction&type=Date)](https://star-history.com/#profharimohanpandey/Agentic-AI-for-Software-Defect-Prediction&Date)

---

Looking forward to your feedback, contributions, and stars!
Please raise any issues or questions [here](https://github.com/profharimohanpandey/Agentic-AI-for-Software-Defect-Prediction/issues).
