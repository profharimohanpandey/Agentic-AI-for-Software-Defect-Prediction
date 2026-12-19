<div align="center">

# Agentic AI for Software Defect Prediction: A Critical Survey

[![License: MIT](https://img.shields.io/badge/License-MIT-green.svg)](LICENSE)
[![References: 207](https://img.shields.io/badge/References-207-informational.svg)](#statistics)
[![Figures: 5](https://img.shields.io/badge/Figures-5-blue.svg)](#figures)
[![Maintained: yes](https://img.shields.io/badge/Maintained%3F-yes-green.svg)](#)
[![Contributions Welcome](https://img.shields.io/badge/Contributions-welcome-brightgreen.svg)](#contributing)

</div>

---

<p align="center">
  <img src="figures/Figure_05_Reference_Distribution.png" alt="Distribution of the 207 bibliographic entries across the twelve research categories" width="78%" />
</p>

*Distribution of the 207 bibliographic entries across the twelve research categories of the agentic software defect prediction literature, classified according to their principal contributions.*

---

Welcome to the **Agentic-AI-for-Software-Defect-Prediction** repository! It is the companion repository for the survey *Agentic AI for Software Defect Prediction: A Critical Survey*. It publishes selected survey figures with reader-oriented descriptions and indexes all **207 references** used in the paper with a direct link (DOI, arXiv, or publisher record).

The full search and screening protocol is documented in **[METHODOLOGY.md](METHODOLOGY.md)**, so the index can be reproduced or audited end to end.

## News

- **[December 2026]** Repository launched with selected survey figures, reader descriptions, and the complete reference index.

**Survey:** *Agentic AI for Software Defect Prediction: A Critical Survey* (2026).

#### Authors

[Hari Mohan Pandey](mailto:hpandey@bournemouth.ac.uk) - Department of Computing and Engineering, Bournemouth University, Poole, United Kingdom.
Marcello Trovati - School of Business, University of Lancashire, Preston, United Kingdom.
David Windridge - Computer Science Department, Middlesex University, London, United Kingdom.
Yan Gong - Department of Computing and Engineering, Bournemouth University, Poole, United Kingdom.

Feel free to star and fork this repository to keep up with new references and to propose corrections or additional studies.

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
| [Figures](#figures) | Review roadmap, Three-axis framework, Selection flow, Literature taxonomy, Reference distribution |
| [Reference index](#reference-index) | Link conventions, all 207 references with resolved links |
| [Statistics](#statistics) | Reference, figure, and link counts |
| [Methodology](#methodology) | Protocol, RQs, sources, eligibility, classification |
| [Contributing](#contributing) | Issues, pull requests, eligibility |
| [Citation](#citation) | BibTeX entry |
| [License](#license) | MIT |

> **Link conventions.** `DOI` links resolve through [doi.org](https://doi.org); `arXiv` links point to the abstract page on [arxiv.org](https://arxiv.org); `Paper` links point to the publisher, proceedings, or project record. Entries correspond one-to-one to the survey's bibliography.

---

## Reference index

All 207 references indexed in the survey, in bibliography order, with the first author, venue and year, and a direct link. The twelve-category classification is shown in Figure 4 and Figure 5 above.

| # | Key | Title | First author | Venue / Year | Link |
|---:|---|---|---|---|---|
| 1 | `palomba2019smell` | Toward a Smell-aware Bug Prediction Model | Palomba | IEEE Transactions on Software Engineering, 2019 | [DOI](https://doi.org/10.1109/TSE.2017.2770122) |
| 2 | `ali2024enhancing` | Enhancing software defect prediction: a framework with improved feature selection and ensemble machine learning | Ali | PeerJ Computer Science, 2024 | [DOI](https://doi.org/10.7717/peerj-cs.1860) |
| 3 | `pandey2021imbalance` | Class Imbalance Issue in Software Defect Prediction Models by various Machine Learning Techniques: An Empirical Study | Pandey | 2021 8th International Conference on Smart Computing and Communications (ICSCC), 2021 | [DOI](https://doi.org/10.1109/ICSCC51209.2021.9528170) |
| 4 | `haldar2024interpretable` | Interpretable Software Defect Prediction from Project Effort and Static Code Metrics | Haldar | Computers, 2024 | [DOI](https://doi.org/10.3390/computers13020052) |
| 5 | `khleel2024software` | Software defect prediction using a bidirectional LSTM network combined with oversampling techniques | Khleel | Cluster Computing, 2024 | [DOI](https://doi.org/10.1007/s10586-023-04170-z) |
| 6 | `zeng2021gcn2defect` | GCN2defect : Graph Convolutional Networks for SMOTETomek-based Software Defect Prediction | Zeng | 2021 IEEE 32nd International Symposium on Software Reliability Engineering (ISSRE), 2021 | [DOI](https://doi.org/10.1109/ISSRE52982.2021.00020) |
| 7 | `song2023clm` | Software Defect Prediction via Code Language Models | Song | 2023 3rd International Conference on Communication Technology and Information Technology (ICCTIT), 2023 | [DOI](https://doi.org/10.1109/ICCTIT60726.2023.10435711) |
| 8 | `yang2024sweagent` | SWE-agent: Agent-Computer Interfaces Enable Automated Software Engineering | Yang | NeurIPS, 2024 | [arXiv](https://arxiv.org/abs/2405.15793v3) |
| 9 | `wang2025openhands` | OpenHands: An Open Platform for AI Software Developers as Generalist Agents | Wang | International Conference on Learning Representations (ICLR), 2025 | [arXiv](https://arxiv.org/abs/2407.16741v3) |
| 10 | `feng2020codebert` | CodeBERT: A Pre-Trained Model for Programming and Natural Languages | Feng | Findings of EMNLP, 2020 | [arXiv](https://arxiv.org/abs/2002.08155v4) |
| 11 | `guo2021graphcodebert` | GraphCodeBERT: Pre-training Code Representations with Data Flow | Guo | ICLR, 2021 | [arXiv](https://arxiv.org/abs/2009.08366v4) |
| 12 | `wang2021codet5` | CodeT5: Identifier-aware Unified Pre-trained Encoder-Decoder Models for Code Understanding and Generation | Wang | EMNLP, 2021 | [arXiv](https://arxiv.org/abs/2109.00859v1) |
| 13 | `ouyang2022training` | Training language models to follow instructions with human feedback | Ouyang | NeurIPS, 2022 | [arXiv](https://arxiv.org/abs/2203.02155v1) |
| 14 | `rafailov2023dpo` | Direct Preference Optimization: Your Language Model is Secretly a Reward Model | Rafailov | NeurIPS, 2023 | [arXiv](https://arxiv.org/abs/2305.18290v3) |
| 15 | `moher2009prisma` | Preferred Reporting Items for Systematic Reviews and Meta-Analyses: The PRISMA Statement | Moher | PLoS Medicine, 2009 | [DOI](https://doi.org/10.1371/journal.pmed.1000097) |
| 16 | `page2021prisma` | The PRISMA 2020 statement: an updated guideline for reporting systematic reviews | Page | BMJ, 2021 | [DOI](https://doi.org/10.1136/bmj.n71) |
| 17 | `snyder2019litreview` | Literature review as a research methodology: An overview and guidelines | Snyder | Journal of Business Research, 2019 | [DOI](https://doi.org/10.1016/j.jbusres.2019.07.039) |
| 18 | `plaat2025agentic` | Agentic Large Language Models, a Survey | Plaat | Journal of Artificial Intelligence Research, 2025 | [DOI](https://doi.org/10.1613/jair.1.18675) |
| 19 | `vaswani2017attention` | Attention Is All You Need | Vaswani | NeurIPS, 2017 | [arXiv](https://arxiv.org/abs/1706.03762v7) |
| 20 | `ye2025software` | Software Defect Prediction Model based on AST and Deep Learning | Ye | Scalable Computing: Practice and Experience, 2025 | [DOI](https://doi.org/10.12694/scpe.v26i5.4910) |
| 21 | `shen2023edpbgcnn` | EDP-BGCNN: Effective Defect Prediction via BERT-based Graph Convolutional Neural Network | Shen | 2023 IEEE 47th Annual Computers, Software, and Applications Conference (COMPSAC), 2023 | [DOI](https://doi.org/10.1109/COMPSAC57700.2023.00114) |
| 22 | `huang2024softwaredefect` | Software Defect Prediction Model Based on Syntactic Semantics and Flow Information Features | Huang | 2024 11th International Conference on Dependable Systems and Their Applications (DSA), 2024 | [DOI](https://doi.org/10.1109/DSA63982.2024.00013) |
| 23 | `zhang2023detectingcondition` | Detecting Condition-Related Bugs with Control Flow Graph Neural Network | Zhang | Proceedings of the 32nd ACM SIGSOFT International Symposium on Software Testing and Analysis, 2023 | [DOI](https://doi.org/10.1145/3597926.3598142) |
| 24 | `mehrotra2023improvingcross` | Improving Cross-Language Code Clone Detection via Code Representation Learning and Graph Neural Networks | Mehrotra | IEEE Transactions on Software Engineering, 2023 | [DOI](https://doi.org/10.1109/TSE.2023.3311796) |
| 25 | `kumar2025posttraining` | LLM Post-Training: A Deep Dive into Reasoning Large Language Models | Kumar | arXiv, 2025 | [arXiv](https://arxiv.org/abs/2502.21321v2) |
| 26 | `hu2022lora` | LoRA: Low-Rank Adaptation of Large Language Models | Hu | ICLR, 2022 | [arXiv](https://arxiv.org/abs/2106.09685v2) |
| 27 | `wei2022chain` | Chain-of-Thought Prompting Elicits Reasoning in Large Language Models | Wei | NeurIPS, 2022 | [arXiv](https://arxiv.org/abs/2201.11903v6) |
| 28 | `wang2023selfconsistency` | Self-Consistency Improves Chain of Thought Reasoning in Language Models | Wang | ICLR, 2023 | [arXiv](https://arxiv.org/abs/2203.11171v4) |
| 29 | `yao2023react` | ReAct: Synergizing Reasoning and Acting in Language Models | Yao | ICLR, 2023 | [arXiv](https://arxiv.org/abs/2210.03629v3) |
| 30 | `wang2024agents` | A survey on large language model based autonomous agents | Wang | Frontiers of Computer Science, 2024 | [DOI](https://doi.org/10.1007/s11704-024-40231-1) |
| 31 | `acharya2025agentic` | Agentic AI: Autonomous Intelligence for Complex Goals—A Comprehensive Survey | Acharya | IEEE Access, 2025 | [DOI](https://doi.org/10.1109/ACCESS.2025.3532853) |
| 32 | `bandi2025rise` | The Rise of Agentic AI: A Review of Definitions, Frameworks, Architectures, Applications, Evaluation Metrics, and Challenges | Bandi | Future Internet, 2025 | [DOI](https://doi.org/10.3390/fi17090404) |
| 33 | `erukude2025rise` | AGENTIC AI - THE RISE OF AUTONOMOUS INTELLIGENT AGENTS IN THE ERA OF LLMS | Erukude | Indian Journal of Computer Science and Engineering, 2025 | [DOI](https://doi.org/10.21817/indjcse/2025/v16i1/251602024) |
| 34 | `deshmukh2025survey` | Agentic AI: A Survey of Autonomous Agents, Architectures, and Emerging Applications | Deshmukh | 2025 IEEE 5th International Conference on ICT in Business Industry &amp; Government (ICTBIG), 2025 | [DOI](https://doi.org/10.1109/ICTBIG68706.2025.11323264) |
| 35 | `thakur2026agents` | Artificial intelligence agents and agentic AI systems: Architectures, capabilities, applications, challenges, and future directions | Thakur | International Journal of Applied Resilience and Sustainability, 2026 | [DOI](https://doi.org/10.70593/10.70593/deepsci.0202030) |
| 36 | `pachouly2022slr` | A systematic literature review on software defect prediction using artificial intelligence: Datasets, Data Validation Methods, Approaches, and Tools | Pachouly | Engineering Applications of Artificial Intelligence, 2022 | [DOI](https://doi.org/10.1016/j.engappai.2022.104773) |
| 37 | `li2025learningreview` | A Systematic Review of Learning-Based Software Defect Prediction | Li | Journal of Internet Technology, 2025 | [DOI](https://doi.org/10.70003/160792642025072604009) |
| 38 | `isong2025ensemble` | Ensemble Learning for Software Defect Prediction: Performance, Practicality and Future Directions | Isong | Journal of Information Systems and Informatics, 2025 | [DOI](https://doi.org/10.51519/journalisi.v7i3.1171) |
| 39 | `mustaqeem2025bibliographic` | Comprehensive Bibliographic Survey and Forward-Looking Recommendations for Software Defect Prediction: Datasets, Validation Methodologies, Prediction Approaches, and Tools | Mustaqeem | IEEE Access, 2025 | [DOI](https://doi.org/10.1109/ACCESS.2024.3517419) |
| 40 | `abubakar2025softwaredefect` | SOFTWARE DEFECT PREDICTION MODELS FOR MITIGATING THE RISK OF BUG RECURRENCE IN LINES OF CODES: A SYSTEMATIC REVIEW | Abubakar | FUDMA JOURNAL OF SCIENCES, 2025 | [DOI](https://doi.org/10.33003/fjs-2025-0903-3085) |
| 41 | `he2024llmmas` | LLM-Based Multi-Agent Systems for Software Engineering: Literature Review, Vision, and the Road Ahead | He | ACM Transactions on Software Engineering and Methodology, 2025 | [DOI](https://doi.org/10.1145/3712003) |
| 42 | `li2024llmmas` | A survey on LLM-based multi-agent systems: workflow, infrastructure, and challenges | Li | Vicinagearth, 2024 | [DOI](https://doi.org/10.1007/s44336-024-00009-2) |
| 43 | `pivvadi2025coding` | Coding Agents: A Comprehensive Survey of Automated Bug Fixing Systems and Benchmarks | Puvvadi | 2025 IEEE 14th International Conference on Communication Systems and Network Technologies (CSNT), 2025 | [DOI](https://doi.org/10.1109/CSNT64827.2025.10968728) |
| 44 | `wang2025agenticprogramming` | AI Agentic Programming: A Survey of Techniques, Challenges, and Opportunities | Wang | arXiv, 2025 | [arXiv](https://arxiv.org/abs/2508.11126v2) |
| 45 | `roychoudhury2025agentic` | Agentic AI for Software: thoughts from Software Engineering community | Roychoudhury | arXiv, 2025 | [arXiv](https://arxiv.org/abs/2508.17343v4) |
| 46 | `roychoudhury2026trust` | Agentic AI Software Engineers: Programming with Trust | Roychoudhury | Communications of the ACM, 2026 | [DOI](https://doi.org/10.1145/3769314) |
| 47 | `kehkashan2026benchmarks` | From benchmarks to deployment: a comprehensive review of agentic AI evaluation | Kehkashan | Artificial Intelligence Review, 2026 | [DOI](https://doi.org/10.1007/s10462-026-11571-0) |
| 48 | `kodithuwakku2026sqa` | Agentic AI in Software Quality Assurance: A Systematic Review of Methods and Impacts | Kodithuwakku | 6th Student Symposium, Faculty of Computing, General Sir John Kotelawala Defence University, 2026 | [Paper](https://www.researchgate.net/publication/399796709) |
| 49 | `otoum2026agenticse` | Methods and Techniques of Agentic Software Engineering: A Systematic Literature Review | Otoum | IEEE Access, 2026 | [DOI](https://doi.org/10.1109/ACCESS.2026.3652325) |
| 50 | `pandey2021empiricalstudy` | An empirical study toward dealing with noise and class imbalance issues in software defect prediction | Pandey | Soft Computing, 2021 | [DOI](https://doi.org/10.1007/s00500-021-06096-3) |
| 51 | `goyal2025imbalance` | Current Trends in Class Imbalance Learning for Software Defect Prediction | Goyal | IEEE Access, 2025 | [DOI](https://doi.org/10.1109/ACCESS.2025.3532250) |
| 52 | `li2019improving` | Improving Bug Detection via Context-Based Code Representation Learning and Attention-Based Neural Networks | Li | Proceedings of the ACM on Programming Languages, 2019 | [DOI](https://doi.org/10.1145/3360588) |
| 53 | `tao2024tlstm` | Cross-Project Defect Prediction Using Transfer Learning with Long Short-Term Memory Networks | Tao | IET Software, 2024 | [DOI](https://doi.org/10.1049/2024/5550801) |
| 54 | `shehadeh2025gatxai` | Attention-Guided Graph Neural Networks with Adaptive Feature Selection for Explainable Software Defect Prediction | Shehadeh | Statistics, Optimization & Information Computing, 2025 | [DOI](https://doi.org/10.19139/soic-2310-5070-2906) |
| 55 | `busoniu2008marl` | A Comprehensive Survey of Multiagent Reinforcement Learning | Busoniu | IEEE Transactions on Systems, Man, and Cybernetics, Part C (Applications and Reviews), 2008 | [DOI](https://doi.org/10.1109/TSMCC.2007.913919) |
| 56 | `karuppiah2025rl` | Reinforcement Learning in Mathematical Decision-Making: Bridging Theory and Applications | Karuppiah | 2025 3rd International Conference on IoT, Communication and Automation Technology (ICICAT), 2025 | [DOI](https://doi.org/10.1109/ICICAT68430.2025.11414662) |
| 57 | `friston2009active` | Reinforcement Learning or Active Inference? | Friston | PLoS ONE, 2009 | [DOI](https://doi.org/10.1371/journal.pone.0006421) |
| 58 | `shinn2023reflexion` | Reflexion: Language Agents with Verbal Reinforcement Learning | Shinn | NeurIPS, 2023 | [arXiv](https://arxiv.org/abs/2303.11366v4) |
| 59 | `das2025hsomlsdp` | HSoMLSDP: A Hybrid Swarm-Optimized Machine Learning Framework for Software Defect Prediction | Das | IEEE Access, 2025 | [DOI](https://doi.org/10.1109/ACCESS.2025.3557532) |
| 60 | `basgalupp2024experimentalanalys` | An Experimental Analysis on Automated Machine Learning for Software Defect Prediction | Basgalupp | 2024 IEEE Congress on Evolutionary Computation (CEC), 2024 | [DOI](https://doi.org/10.1109/CEC60901.2024.10611946) |
| 61 | `rianto2025automlhyperparamet` | AutoML-Based Hyperparameter Optimization for Machine Learning Models in Software Defect Prediction | Rianto | 2025 IEEE International Conference on Advanced Information Scientific Development (ICAISD), 2025 | [DOI](https://doi.org/10.1109/ICAISD68166.2025.11385606) |
| 62 | `wang2023prompttuning` | Prompt Tuning in Code Intelligence: An Experimental Evaluation | Wang | IEEE Transactions on Software Engineering, 2023 | [DOI](https://doi.org/10.1109/TSE.2023.3313881) |
| 63 | `zhang2025promptkpt` | Research on High-Quality Prompt Engineering for Large Language Models in Software Defect Prediction | Zhang | 2025 International Joint Conference on Neural Networks (IJCNN), 2025 | [DOI](https://doi.org/10.1109/IJCNN64981.2025.11227566) |
| 64 | `grishina2023earlybird` | The EarlyBIRD Catches the Bug: On Exploiting Early Layers of Encoder Models for More Efficient Code Classification | Grishina | Proceedings of the 31st ACM Joint European Software Engineering Conference and Symposium on the Foundations of Software Engineering, 2023 | [DOI](https://doi.org/10.1145/3611643.3616304) |
| 65 | `bhutamapuram2025llmevolving` | LLMs for Defect Prediction in Evolving Datasets: Emerging Results and Future Directions | Bhutamapuram | Proceedings of the 33rd ACM International Conference on the Foundations of Software Engineering, 2025 | [DOI](https://doi.org/10.1145/3696630.3728491) |
| 66 | `wan2022structural` | What do they capture?: a structural analysis of pre-trained language models for source code | Wan | Proceedings of the 44th International Conference on Software Engineering, 2022 | [DOI](https://doi.org/10.1145/3510003.3510050) |
| 67 | `liu2024pdbart` | Pre-training by Predicting Program Dependencies for Vulnerability Analysis Tasks | Liu | Proceedings of the IEEE/ACM 46th International Conference on Software Engineering, 2024 | [DOI](https://doi.org/10.1145/3597503.3639142) |
| 68 | `yeo2026proper` | Project Evolution-aware Prompting of LLMs for Just-in-time Defect Prediction in Edge-cloud Systems | Yeo | Journal of Web Engineering, 2026 | [DOI](https://doi.org/10.13052/jwe1540-9589.2535) |
| 69 | `nam2025redef` | ReDef: Do Code Language Models Truly Understand Code Changes for Just-in-Time Software Defect Prediction? | Nam | Proceedings of the ACM on Software Engineering, 2026 | [DOI](https://doi.org/10.1145/3808179) |
| 70 | `mashhadi2023severity` | Method-Level Bug Severity Prediction using Source Code Metrics and LLMs | Mashhadi | 2023 IEEE 34th International Symposium on Software Reliability Engineering (ISSRE), 2023 | [DOI](https://doi.org/10.1109/ISSRE59848.2023.00055) |
| 71 | `alharbi2026severity` | Bug Severity Prediction: A Comprehensive Review and Preliminary Results Using Pre-Trained Transformers | Alharbi | 2026 5th International Conference on Communication, Computing and Electronics Systems (ICCCES), 2026 | [DOI](https://doi.org/10.1109/ICCCES62661.2026.11436686) |
| 72 | `dervisoglu2025privacy` | Privacy-Preserving Methods for Bug Severity Prediction | Dervisoglu | Proceedings of the 29th International Conference on Evaluation and Assessment in Software Engineering, 2025 | [DOI](https://doi.org/10.1145/3756681.3757011) |
| 73 | `jin2026hjb` | Hamilton–Jacobi–Bellman Equations and Reinforcement Learning: A Theoretical Framework and Empirical Study for Dynamic Credit Decision-Making | Jin | Mathematics, 2026 | [DOI](https://doi.org/10.3390/math14112004) |
| 74 | `elhadi2025bdi` | Integrating BDI Cognitive Intelligence in IIoT: A Framework for Advanced Decision-Making in Manufacturing and Policy Development | Elhadi | International Journal of Advanced Computer Science and Applications, 2025 | [DOI](https://doi.org/10.14569/ijacsa.2025.0160397) |
| 75 | `qin2024agentfl` | AgentFL: Scaling LLM-based Fault Localization to Project-Level Context | Qin | arXiv, 2024 | [arXiv](https://arxiv.org/abs/2403.16362v2) |
| 76 | `sepidband2026rgfl` | RGFL: Reasoning Guided Fault Localization for Automated Program Repair Using Large Language Models | Sepidband | arXiv, 2026 | [arXiv](https://arxiv.org/abs/2601.18044v1) |
| 77 | `guo2024outsidecomfort` | Outside the Comfort Zone: Analysing LLM Capabilities in Software Vulnerability Detection | Guo | Lecture Notes in Computer Science, 2024 | [DOI](https://doi.org/10.1007/978-3-031-70879-4_14) |
| 78 | `wang2025llmsecurityreview` | Enhancing Software Vulnerability Analysis via Large Language Models: A Systematic Review | Wang | 2025 IEEE 10th International Conference on Data Science in Cyberspace (DSC), 2025 | [DOI](https://doi.org/10.1109/DSC67331.2025.00092) |
| 79 | `yao2023tree` | Tree of Thoughts: Deliberate Problem Solving with Large Language Models | Yao | NeurIPS, 2023 | [arXiv](https://arxiv.org/abs/2305.10601v2) |
| 80 | `dai2025feedbackeval` | FeedbackEval: A Benchmark for Evaluating Large Language Models in Feedback-Driven Code Repair Tasks | Dai | arXiv, 2025 | [arXiv](https://arxiv.org/abs/2504.06939v2) |
| 81 | `shah2026faults` | Characterizing Faults in Agentic AI: A Taxonomy of Types, Symptoms, and Root Causes | Shah | arXiv, 2026 | [arXiv](https://arxiv.org/abs/2603.06847v2) |
| 82 | `hesamolhokama2025illusion` | From Illusion to Insight: Change-Aware File-Level Software Defect Prediction Using Agentic AI | Hesamolhokama | arXiv, 2025 | [arXiv](https://arxiv.org/abs/2512.23875v1) |
| 83 | `mehmood2023novel` | A Novel Approach to Improve Software Defect Prediction Accuracy Using Machine Learning | Mehmood | IEEE Access, 2023 | [DOI](https://doi.org/10.1109/ACCESS.2023.3287326) |
| 84 | `mustaqeem2024enhancing` | Enhancing Software Defect Prediction Through Advanced Machine Learning: Investigating Solutions to Key Limitations of Traditional Techniques | Mustaqeem | 2024 International Conference on Intelligent Systems for Cybersecurity (ISCS), 2024 | [DOI](https://doi.org/10.1109/ISCS61804.2024.10581071) |
| 85 | `kabir2025software` | Software Defect Prediction Using Traditional Machine Learning and Ensemble Learning Algorithms | Kabir | Smart Wearable Technology, 2025 | [DOI](https://doi.org/10.47852/bonviewSWT52025645) |
| 86 | `aliIntelligent2024` | Software Defect Prediction Using an Intelligent Ensemble-Based Model | Ali | IEEE Access, 2024 | [DOI](https://doi.org/10.1109/ACCESS.2024.3358201) |
| 87 | `zhou2024deep` | Deep learning or classical machine learning? An empirical study on line-level software defect prediction | Zhou | Journal of Software: Evolution and Process, 2024 | [DOI](https://doi.org/10.1002/smr.2696) |
| 88 | `albattah2024empirical` | Software Defect Prediction Based on Machine Learning and Deep Learning Techniques: An Empirical Approach | Albattah | AI, 2024 | [DOI](https://doi.org/10.3390/ai5040086) |
| 89 | `chen2024desdp` | Software Defect Prediction Approach Based on a Diversity Ensemble Combined With Neural Network | Chen | IEEE Transactions on Reliability, 2024 | [DOI](https://doi.org/10.1109/TR.2024.3356515) |
| 90 | `andrade2025improvingsoftware` | Improving Software Defect Detection With LSTM-Based Semantic Modeling and Class Imbalance Handling | Andrade | IEEE Open Journal of the Computer Society, 2025 | [DOI](https://doi.org/10.1109/OJCS.2025.3613134) |
| 91 | `balogun2019performanceanalysi` | Performance Analysis of Feature Selection Methods in Software Defect Prediction: A Search Method Approach | Balogun | Applied Sciences, 2019 | [DOI](https://doi.org/10.3390/APP9132764) |
| 92 | `sharma2024empiricalanalysis` | An empirical analysis of feature selection techniques for Software Defect Prediction | Sharma | Journal of Autonomous Intelligence, 2024 | [DOI](https://doi.org/10.32629/jai.v7i3.1097) |
| 93 | `zhu2024micvifautomatic` | MICVIF: an automatic unsupervised feature selection method for software defect prediction | Zhu | 2024 IEEE International Symposium on Parallel and Distributed Processing with Applications (ISPA), 2024 | [DOI](https://doi.org/10.1109/ISPA63168.2024.00198) |
| 94 | `lamba2017optimalmetrics` | Optimal Metrics Selection for Software Defect Prediction | Lamba | International Journal of Data Mining And Emerging Technologies, 2017 | [DOI](https://doi.org/10.5958/2249-3220.2017.00011.8) |
| 95 | `nugroho2020metricsfeature` | Metrics Based Feature Selection for Software Defect Prediction | Nugroho | jurnal komputasi, 2020 | [DOI](https://doi.org/10.23960/KOMPUTASI.V8I2.2670) |
| 96 | `abubakar2022comparisonsfilter` | Comparisons of Filter, Wrapper and Embedded-Based Feature Selection Techniques for Consistency of Software Metrics Analysis | Abubakar | SLU Journal of Science and Technology, 2022 | [DOI](https://doi.org/10.56471/slujst.v4i.238) |
| 97 | `madeyski2015whichprocess` | Which process metrics can significantly improve defect prediction models? An empirical study | Madeyski | Software Quality Journal, 2015 | [DOI](https://doi.org/10.1007/s11219-014-9241-7) |
| 98 | `jain2025robustvoting` | A Robust Voting-Based Ensemble Model for Early Software Defect Prediction and Quality Assurance | Ashima Jain | Communications on Applied Nonlinear Analysis, 2025 | [DOI](https://doi.org/10.52783/cana.v32.7193) |
| 99 | `chen2025mblcpdp` | MBL-CPDP: A Multi-Objective Bilevel Method for Cross-Project Defect Prediction | Chen | IEEE Transactions on Software Engineering, 2025 | [DOI](https://doi.org/10.1109/TSE.2025.3577808) |
| 100 | `medhunhashini2026greywolf` | Grey Wolf Optimization Enhanced Random Forest Framework for LLM Software Defect Prediction | Medhunhashini | 2026 International Conference on Current Trends in Advanced Computing (ICCTAC), 2026 | [DOI](https://doi.org/10.1109/ICCTAC68277.2026.11524570) |
| 101 | `huda2018ensembleoversampli` | An Ensemble Oversampling Model for Class Imbalance Problem in Software Defect Prediction | Huda | IEEE Access, 2018 | [DOI](https://doi.org/10.1109/ACCESS.2018.2817572) |
| 102 | `gong2019tacklingclass` | Tackling Class Imbalance Problem in Software Defect Prediction Through Cluster-Based Over-Sampling With Filtering | Gong | IEEE Access, 2019 | [DOI](https://doi.org/10.1109/ACCESS.2019.2945858) |
| 103 | `malhotra2021supportvector` | Support Vector based Oversampling Technique for Handling Class Imbalance in Software Defect Prediction | Malhotra | 2021 11th International Conference on Cloud Computing, Data Science & Engineering (Confluence), 2021 | [DOI](https://doi.org/10.1109/confluence51648.2021.9377068) |
| 104 | `chinnathambi2021geneticalgorithm` | Genetic algorithm-based oversampling approach to prune the class imbalance issue in software defect prediction | Arun | Soft Computing, 2022 | [DOI](https://doi.org/10.1007/s00500-021-06112-6) |
| 105 | `taskeen2024adaptivesynthetic` | An adaptive synthetic sampling and batch generation-oriented hybrid approach for addressing class imbalance problem in software defect prediction | Taskeen | Soft Computing, 2024 | [DOI](https://doi.org/10.1007/s00500-024-10378-x) |
| 106 | `bashir2025ablsmote` | ABL-SMOTE: A Novel Resampling Method by Handling Noisy and Borderline Challenge for Imbalanced Dataset for Software Defect Prediction | Bashir | IEEE Access, 2025 | [DOI](https://doi.org/10.1109/ACCESS.2025.3564183) |
| 107 | `suryadi2019integrationfeature` | Integration of Feature Selection with Data Level Approach for Software Defect Prediction | Suryadi | SinkrOn, 2019 | [DOI](https://doi.org/10.33395/sinkron.v4i1.10137) |
| 108 | `bashir2020novelfeature` | A Novel Feature Selection Method Based on Maximum Likelihood Logistic Regression for Imbalanced Learning in Software Defect Prediction | Bashir | The International Arab Journal of Information Technology, 2020 | [DOI](https://doi.org/10.34028/iajit/17/5/5) |
| 109 | `pribadi2024threestep` | A three-step combination strategy for addressing outliers and class imbalance in software defect prediction | Rizky Pribadi | IAES International Journal of Artificial Intelligence (IJ-AI), 2024 | [DOI](https://doi.org/10.11591/ijai.v13.i3.pp2987-2998) |
| 110 | `febrian2025hybridfeature` | Hybrid Feature Selection and Balancing Data Approach for Improved Software Defect Prediction | Febrian | Indonesian Journal of Electronics, Electromedical Engineering, and Medical Informatics, 2025 | [DOI](https://doi.org/10.35882/ijeeemi.v7i2.67) |
| 111 | `yusuf2025integratingadaptiv` | Integrating Adaptive Sampling with Ensembles Model for Software Defect Prediction | Yusuf | Kinetik: Game Technology, Information System, Computer Network, Computing, Electronics, and Control, 2025 | [DOI](https://doi.org/10.22219/kinetik.v10i2.2191) |
| 112 | `yan2026scarcmb` | SCAR-CMB: A Class-Reweighted and Interaction-Aware Feature Selection Method for Imbalanced Software Defect Prediction | Yan | Information, 2026 | [DOI](https://doi.org/10.3390/info17070658) |
| 113 | `nasiri2024surveyhandling` | A Survey on Handling Imbalance Data on Software Defect Prediction | Nasiri | 2024 8th International Conference on Information Technology, Information Systems and Electrical Engineering (ICITISEE), 2024 | [DOI](https://doi.org/10.1109/ICITISEE63424.2024.10730271) |
| 114 | `abdulhamid2024reviewcluster` | A Review Of Cluster Under-Sampling In Unbalanced Dataset As A Methods For Improving Software Defect Prediction | Sani | Journal of Applied Sciences, Information and Computing, 2023 | [DOI](https://doi.org/10.59568/JASIC-2023-4-2-03) |
| 115 | `alamri2026evaluatingsmote` | Evaluating SMOTE-based Class Imbalance Handling in Software Defect Prediction | Alamri | Journal of Advances in Mathematics and Computer Science, 2026 | [DOI](https://doi.org/10.9734/jamcs/2026/v41i62161) |
| 116 | `iqbal2019performanceanalysi` | Performance Analysis of Resampling Techniques on Class Imbalance Issue in Software Defect Prediction | Iqbal | International Journal of Information Technology and Computer Science, 2019 | [DOI](https://doi.org/10.5815/ijitcs.2019.11.05) |
| 117 | `frieyadie2023surveyfeature` | A Survey on Feature Selection in Imbalanced Data for Software Defect Prediction | Frieyadie | 2023 Eighth International Conference on Informatics and Computing (ICIC), 2023 | [DOI](https://doi.org/10.1109/ICIC60109.2023.10382016) |
| 118 | `frieyadie2024improvingsoftware` | Improving Software Defect Prediction Performance through Effective Forward Selection Method with Linear Regression for Handling Class Imbalance | Frieyadie | 2024 International Conference on Information Technology Research and Innovation (ICITRI), 2024 | [DOI](https://doi.org/10.1109/ICITRI62858.2024.10699214) |
| 119 | `jadhav2025autoint` | Enhancing the Software Defect Prediction using AutoInt | Jadhav | 2025 IEEE International Conference on Big Data and Smart Computing (BigComp), 2025 | [DOI](https://doi.org/10.1109/BigComp64353.2025.00029) |
| 120 | `sahatiya2025transformer` | Transformer-Based Framework for Enhancing Software Defect Prediction: Integration with LSTM and Hybrid Learning | Sahatiya | Journal of Information Systems Engineering and Management, 2025 | [DOI](https://doi.org/10.52783/jisem.v10i38s.6837) |
| 121 | `guo2025gcbast` | GCB-AST: A Software Defect Prediction Method Based on GraphCodeBert Feature Extraction | Guo | 2025 IEEE 6th International Seminar on Artificial Intelligence, Networking and Information Technology (AINIT), 2025 | [DOI](https://doi.org/10.1109/AINIT65432.2025.11035199) |
| 122 | `uranakar2025towardsreliable` | Towards Reliable Software: Effective Defect Prediction Using Graph-Based and Neural Network Approaches | Uranakar | 2025 2nd International Conference on Intelligent Algorithms for Computational Intelligence Systems (IACIS), 2025 | [DOI](https://doi.org/10.1109/IACIS65746.2025.11211174) |
| 123 | `ps2025hybriddeep` | Hybrid deep learning approach for software defect prediction: Diffusion kernel attention and gudermannian networks | P.S | Information Development, 2025 | [DOI](https://doi.org/10.1177/02666669251342553) |
| 124 | `massoudi2021softwaredefect` | Software Defect Prediction using Dimensionality Reduction and Deep Learning | Massoudi | 2021 Third International Conference on Intelligent Communication Technologies and Virtual Mobile Networks (ICICV), 2021 | [DOI](https://doi.org/10.1109/ICICV50876.2021.9388622) |
| 125 | `barma2025softwaredefect` | Software Defect Prediction Using Adaptive Differential Evolution-based Quantum Variational Autoencoder-Transformer (ADE-QVAET) Model | Barma | 2025 IEEE International Conference on Data and Software Engineering (ICoDSE), 2025 | [DOI](https://doi.org/10.1109/ICoDSE68111.2025.11351761) |
| 126 | `nadim2024quantumvs` | Quantum Vs. Classical Machine Learning Algorithms for Software Defect Prediction: Challenges and Opportunities | Nadim | 2025 IEEE/ACM International Workshop on Quantum Software Engineering (Q-SE), 2025 | [DOI](https://doi.org/10.1109/Q-SE66736.2025.00012) |
| 127 | `uddin2026softwaredefect` | Software Defect Prediction With Quantum-Inspired Feature Selection | Uddin | Applied Computational Intelligence and Soft Computing, 2026 | [DOI](https://doi.org/10.1155/acis/8864479) |
| 128 | `aamina2025bug` | Evaluating Multi-Agent AI Systems for Automated Bug Detection and Code Refactoring | Aamina | International Journal for Research in Applied Science and Engineering Technology, 2025 | [DOI](https://doi.org/10.22214/ijraset.2025.74423) |
| 129 | `joshi2025testing` | Architecting Agentic AI for Modern Software Testing: Capabilities, Foundations, and a Proposed Scalable Multi-Agent System for Automated Test Generation | Joshi | Journal of Information Systems Engineering and Management, 2025 | [DOI](https://doi.org/10.52783/jisem.v10i52s.10768) |
| 130 | `grishina2025seid` | Fully Autonomous Programming Using Iterative Multi-Agent Debugging with Large Language Models | Grishina | ACM Transactions on Evolutionary Learning and Optimization, 2025 | [DOI](https://doi.org/10.1145/3719351) |
| 131 | `sree2026autonomous` | Development of an Autonomous Agent for Iterative Code Generation and Automated Debugging | Sree | International Journal for Research in Applied Science and Engineering Technology, 2026 | [DOI](https://doi.org/10.22214/ijraset.2026.79218) |
| 132 | `imran2026empiricalinvestiga` | An Empirical Investigation on the Use of Large Language Models for Performance Bug Detection | Imran | 2026 IEEE International Conference on Software Analysis, Evolution and Reengineering (SANER), 2026 | [DOI](https://doi.org/10.1109/SANER67736.2026.00044) |
| 133 | `schapire1998boosting` | Boosting the Margin: A New Explanation for the Effectiveness of Voting Methods | Schapire | The Annals of Statistics, 1998 | [DOI](https://doi.org/10.1214/aos/1024691352) |
| 134 | `emmert2020introductory` | An Introductory Review of Deep Learning for Prediction Models With Big Data | Emmert-Streib | Frontiers in Artificial Intelligence, 2020 | [DOI](https://doi.org/10.3389/frai.2020.00004) |
| 135 | `suham2025qlearning` | Q-Learning-Based Feature Selection for Software Defect Prediction | Ibrahim | Al-Iraqia Journal for Scientific Engineering Research, 2025 | [DOI](https://doi.org/10.58564/ijser.4.3.2025.320) |
| 136 | `singh2026featureselection` | Feature Selection and Dimensionality Reduction for Software Defect Prediction Using Hybrid Ensemble Learning | Singh | 2026 World Conference on Computational Science and Technology (WcCST), 2026 | [DOI](https://doi.org/10.1109/WcCST67302.2026.11496268) |
| 137 | `kamil2025dynamicdecay` | Dynamic Decay Adjustment in Radial Basis Function Networks: Does It Improve Software Defect Prediction? | Kamil | International Journal of Electronics and Communications Systems, 2025 | [DOI](https://doi.org/10.24042/ijecs.v5i2.29288) |
| 138 | `wang2025csHLQ` | Cost-Sensitive Hypergraph Learning With Structure Quality Preservation for IoT Software Defect Prediction | Wang | IEEE Open Journal of the Communications Society, 2025 | [DOI](https://doi.org/10.1109/OJCOMS.2024.3514774) |
| 139 | `tunkel2021cost` | Exploring the relationship between performance metrics and cost saving potential of defect prediction models | Tunkel | Empirical Software Engineering, 2022 | [DOI](https://doi.org/10.1007/s10664-022-10224-4) |
| 140 | `anitha2026iasp` | Intelligent Language Systems in Autonomous Software Engineering Pipelines | Raja | Journal of Information Systems Engineering and Management, 2026 | [DOI](https://doi.org/10.52783/jisem.v11i1s.14140) |
| 141 | `aluri2025enterprise` | Agentic AI Frameworks for Autonomous Enterprise Software Development Workflows | Aluri | International Journal of AI, BigData, Computational and Management Studies, 2025 | [DOI](https://doi.org/10.63282/3050-9416.ijaibdcms-v6i1p122) |
| 142 | `li2025swe` | SWE-Debate: Competitive Multi-Agent Debate for Software Issue Resolution | Li | arXiv, 2025 | [arXiv](https://arxiv.org/abs/2507.23348v1) |
| 143 | `schick2023toolformer` | Toolformer: Language Models Can Teach Themselves to Use Tools | Schick | NeurIPS, 2023 | [arXiv](https://arxiv.org/abs/2302.04761v1) |
| 144 | `qin2025code` | Let the Code Speak: Incorporating Program Dynamic State for Better Method-Level Fault Localization | Qin | 2025 40th IEEE/ACM International Conference on Automated Software Engineering (ASE), 2025 | [DOI](https://doi.org/10.1109/ASE63991.2025.00072) |
| 145 | `debenedetti2024agentdojo` | AgentDojo: A Dynamic Environment to Evaluate Prompt Injection Attacks and Defenses for LLM Agents | Debenedetti | NeurIPS, 2024 | [arXiv](https://arxiv.org/abs/2406.13352v3) |
| 146 | `velumani2025cloudnative` | Cloud-Native Software Defect Prediction: Leveraging Machine Learning Models in Scalable CI/CD Pipelines | Velumani | 2025 6th International Conference on Electronics and Sustainable Communication Systems (ICESC), 2025 | [DOI](https://doi.org/10.1109/ICESC65114.2025.11212348) |
| 147 | `subramanian2024observability` | Integrating Observability, Defect Prediction, and Decision Intelligence for Reliable AI-Driven Software Systems | Subramanian | American International Journal of Computer Science and Technology, 2024 | [DOI](https://doi.org/10.63282/3117-5481/aijcst-v6i6p108) |
| 148 | `mittamidi2024observability` | An Automated AI-Driven Monitoring and Observability Framework for Cloud-Based Data Pipelines by Software Defect Prediction Research | Mittamidi | International Journal of Multidisciplinary Evolutionary Research, 2024 | [DOI](https://doi.org/10.54660/ijmer.2024.5.1.109-112) |
| 149 | `perla2025cicd` | An AI-Augmented Framework for Continuous Quality in CI/CD Pipelines | Perla | Journal of Computer Science and Technology Studies, 2025 | [DOI](https://doi.org/10.32996/jcsts.2025.7.10.47) |
| 150 | `cemri2025mast` | Why Do Multi-Agent LLM Systems Fail? | Cemri | arXiv, 2025 | [arXiv](https://arxiv.org/abs/2503.13657v3) |
| 151 | `pati2025survey` | Agentic AI: A Comprehensive Survey of Technologies, Applications, and Societal Implications | Pati | IEEE Access, 2025 | [DOI](https://doi.org/10.1109/ACCESS.2025.3585609) |
| 152 | `prasad2025trustworthy` | Architecting Agentic AI Systems: Product and System Design Patterns for Trustworthy Autonomous Decision-Making | Prasad | International Journal of Computational and Experimental Science and Engineering, 2025 | [DOI](https://doi.org/10.22399/ijcesen.5064) |
| 153 | `wang2025mi9` | MI9: An Integrated Runtime Governance Framework for Agentic AI | Wang | arXiv, 2025 | [arXiv](https://arxiv.org/abs/2508.03858v4) |
| 154 | `zhang2026sgagent` | SGAgent: Suggestion-Guided LLM-Based Multi-Agent Framework for Repository-Level Software Repair | Zhang | ACM Transactions on Software Engineering and Methodology; arXiv:2602.23647v2, 2026 | [arXiv](https://arxiv.org/abs/2602.23647v2) |
| 155 | `meng2024empirical` | An Empirical Study on LLM-based Agents for Automated Bug Fixing | Meng | arXiv, 2024 | [arXiv](https://arxiv.org/abs/2411.10213v2) |
| 156 | `pan2025review` | Review of Large Language Model-Based Software Fault Localization Techniques | Pan | 2025 12th International Conference on Dependable Systems and Their Applications (DSA), 2025 | [DOI](https://doi.org/10.1109/DSA66321.2025.00021) |
| 157 | `taheri2025domaintailored` | Domain Tailored Large Language Models for Log Mask Prediction in Cellular Network Diagnostics | Taheri | IEEE Transactions on Network and Service Management, 2025 | [DOI](https://doi.org/10.1109/TNSM.2025.3541384) |
| 158 | `nithin2023continuous` | Enhancing the Automotive Software Test Environment Using Continuous Integration and Validation Pipeline | Nithin | 2023 Innovations in Power and Advanced Computing Technologies (i-PACT), 2023 | [DOI](https://doi.org/10.1109/i-PACT58649.2023.10434454) |
| 159 | `althiban2025automatedmodels` | Automated Models for Predicting Software Defects in Hybrid Message Passing Interface (MPI) and Open Multi-Processing (OpenMP) Parallel Programs Using Deep Learning | Saad Althiban | IEEE Access, 2025 | [DOI](https://doi.org/10.1109/ACCESS.2025.3559807) |
| 160 | `gunda2025banking` | Predictive Validation of Banking APIs and Transaction Workflows Using Machine Learning-Based Defect Detection Model | Gunda | International Journal of Artificial Intelligence, Data Science, and Machine Learning, 2025 | [DOI](https://doi.org/10.63282/3050-9262.ijaidsml-v6i1p133) |
| 161 | `rama2026agenticaiops` | Agentic AIOps for Cloud-Native Enterprise Systems: A Governance-Centered Framework for Software Reliability, Security, and Deployment Optimization | Rama | International Journal of AI, BigData, Computational and Management Studies, 2026 | [DOI](https://doi.org/10.63282/3050-9416.ijaibdcms-v7i1p147) |
| 162 | `brahmandam2025aiaugmented` | AI-Augmented DevOps: Autonomous Software Delivery with Large Language Models | Brahmandam | International Journal of Innovative Research in Engineering & Multidisciplinary Physical Sciences, 2025 | [DOI](https://doi.org/10.37082/ijirmps.v13.i3.232448) |
| 163 | `akter2025aitesting` | An Intelligent Framework for Automated Software Testing Using Artificial Intelligence Techniques | Akter | International Journal of Multidisciplinary Futuristic Development, 2025 | [DOI](https://doi.org/10.54660/ijmfd.2025.6.1.98-104) |
| 164 | `hassan2025aidriven` | AI driven defect prediction and automated refactoring framework for large scale software systems | Hassan | International Journal of Science and Research Archive, 2025 | [DOI](https://doi.org/10.30574/ijsra.2025.17.2.3098) |
| 165 | `ganesan2025advanceddeep` | Advanced Deep Learning Models for Cloud-Based Bug Tracking and Software Defect Prediction: Integrating Transformer | Ganesan | International Journal of Multidisciplinary and Current Research, 2025 | [DOI](https://doi.org/10.14741/ijmcr/v.12.6.4) |
| 166 | `wicaksono2025agile` | Enhancing Agile Defect Prediction with Optimized Machine Learning and Feature Selection | Wicaksono | Jurnal RESTI (Rekayasa Sistem dan Teknologi Informasi), 2025 | [DOI](https://doi.org/10.29207/resti.v9i4.6713) |
| 167 | `wang2022bugpre` | BugPre: an intelligent software version-to-version bug prediction system using graph convolutional neural networks | Wang | Complex & Intelligent Systems, 2023 | [DOI](https://doi.org/10.1007/s40747-022-00848-w) |
| 168 | `stradowski2024costsbenefits` | Costs and Benefits of Machine Learning Software Defect Prediction: Industrial Case Study | Stradowski | Companion Proceedings of the 32nd ACM International Conference on the Foundations of Software Engineering, 2024 | [DOI](https://doi.org/10.1145/3663529.3663831) |
| 169 | `iqbal2019nasa` | Performance Analysis of Machine Learning Techniques on Software Defect Prediction using NASA Datasets | Iqbal | International Journal of Advanced Computer Science and Applications, 2019 | [DOI](https://doi.org/10.14569/ijacsa.2019.0100538) |
| 170 | `zhang2025issues` | Investigation and Research on Several Key Issues of Software Defect Prediction | Zhang | IET Software, 2025 | [DOI](https://doi.org/10.1049/sfw2/6615496) |
| 171 | `jimenez2024swebench` | SWE-bench: Can Language Models Resolve Real-World GitHub Issues? | Jimenez | ICLR, 2024 | [arXiv](https://arxiv.org/abs/2310.06770v3) |
| 172 | `nadim2022utilizingsource` | Utilizing source code syntax patterns to detect bug inducing commits using machine learning models | Nadim | Software Quality Journal, 2023 | [DOI](https://doi.org/10.1007/s11219-022-09611-3) |
| 173 | `shi2023noisy` | Improving Software Defect Prediction in Noisy Imbalanced Datasets | Shi | Applied Sciences, 2023 | [DOI](https://doi.org/10.3390/app131810466) |
| 174 | `bommi2023standardbaseline` | A Standard Baseline for Software Defect Prediction: Using Machine Learning and Explainable AI | Bommi | 2023 IEEE 47th Annual Computers, Software, and Applications Conference (COMPSAC), 2023 | [DOI](https://doi.org/10.1109/COMPSAC57700.2023.00278) |
| 175 | `chen2025empiricalcompariso` | An empirical comparison of data transformation techniques for clustering-based unsupervised software defect prediction | Chen | 2025 32nd Asia-Pacific Software Engineering Conference (APSEC), 2025 | [DOI](https://doi.org/10.1109/APSEC66846.2025.00050) |
| 176 | `mohandas2024leveragingmachine` | Leveraging Machine Learning for Enhanced Software Defect Prediction and Quality Assurance: A Comparative Analysis | Mohandas | 2024 International Conference on Computing and Intelligent Reality Technologies (ICCIRT), 2024 | [DOI](https://doi.org/10.1109/ICCIRT59484.2024.10921974) |
| 177 | `choudhury2024frameworkdevelopin` | A Framework for Developing Correct Software Programs through Software Defect Prediction and Elimination using Machine Learning Models | Choudhury | International Journal for Research in Applied Science and Engineering Technology, 2024 | [DOI](https://doi.org/10.22214/ijraset.2024.64162) |
| 178 | `parashar2025optimumaccuracy` | Optimum Accuracy of Software Defect Prediction using Machine Learning Technique | Parashar | 2025 International Conference on Emerging Systems and Intelligent Computing (ESIC), 2025 | [DOI](https://doi.org/10.1109/ESIC64052.2025.10962634) |
| 179 | `harsh2025comparativestudy` | Comparative Study of Machine Learning Based Defect Prediction Models for Python Software | Harsh | 2025 6th International Conference on Inventive Research in Computing Applications (ICIRCA), 2025 | [DOI](https://doi.org/10.1109/ICIRCA65293.2025.11089647) |
| 180 | `sharma2025realtime` | Real-Time Cross-Project Software Fault Prediction using Transfer Learning, Online Learning and Auto ML | Sharma | 2025 Modern Electronics Devices and Intelligent Communication Systems (MEDCOM), 2025 | [DOI](https://doi.org/10.1109/medcom67532.2025.11405416) |
| 181 | `zhou2024softwaredefect` | A Software Defect Prediction Approach based on Machine Learning | Zhou | 2024 IEEE 7th Advanced Information Technology, Electronic and Automation Control Conference (IAEAC), 2024 | [DOI](https://doi.org/10.1109/IAEAC59436.2024.10503608) |
| 182 | `lavazza2026effortroc` | Effort-aware ROC Curves: a Comprehensive Approach to the Evaluation of Software Defect Prediction Models | Lavazza | ACM Transactions on Software Engineering and Methodology, 2026 | [DOI](https://doi.org/10.1145/3821214) |
| 183 | `adejumo2025explainingcode` | Explaining Code Risk in OSS: Towards LLM-Generated Fault Prediction Interpretations | Adejumo | 2025 40th IEEE/ACM International Conference on Automated Software Engineering Workshops (ASEW), 2025 | [DOI](https://doi.org/10.1109/ASEW67777.2025.00046) |
| 184 | `gezici2025explainable` | Explainable AI Framework for Software Defect Prediction | Gezici Gecer | Journal of Software: Evolution and Process, 2025 | [DOI](https://doi.org/10.1002/smr.70018) |
| 185 | `asal2024shaplime` | Enhancing Software Defect Prediction through Explainable AI: Integrating SHAP and LIME in a Voting Classifier Framework | Asal | 2024 8th International Artificial Intelligence and Data Processing Symposium (IDAP), 2024 | [DOI](https://doi.org/10.1109/IDAP64064.2024.10710700) |
| 186 | `gezici2022gbxai` | Explainable AI for Software Defect Prediction with Gradient Boosting Classifier | Gezici | 2022 7th International Conference on Computer Science and Engineering (UBMK), 2022 | [DOI](https://doi.org/10.1109/UBMK55850.2022.9919490) |
| 187 | `mustaqeem2024spamxai` | A trustworthy hybrid model for transparent software defect prediction: SPAM-XAI | Mustaqeem | PLOS ONE, 2024 | [DOI](https://doi.org/10.1371/journal.pone.0307112) |
| 188 | `kartika2026borutashap` | Comparative Performance Evaluation of Linear, Bagging, and Boosting Models Using BorutaSHAP for Software Defect Prediction on NASA MDP Datasets | Kartika | Jurnal Teknik Informatika (Jutif), 2026 | [DOI](https://doi.org/10.52436/1.jutif.2025.6.6.5393) |
| 189 | `kamei2013jit` | A large-scale empirical study of just-in-time quality assurance | Kamei | IEEE Transactions on Software Engineering, 2013 | [DOI](https://doi.org/10.1109/TSE.2012.70) |
| 190 | `shepperd2013dataquality` | Data Quality: Some Comments on the NASA Software Defect Datasets | Shepperd | IEEE Transactions on Software Engineering, 2013 | [DOI](https://doi.org/10.1109/TSE.2013.11) |
| 191 | `mcintosh2018moving` | Are Fix-Inducing Changes a Moving Target? A Longitudinal Case Study of Just-In-Time Defect Prediction | McIntosh | IEEE Transactions on Software Engineering, 2018 | [DOI](https://doi.org/10.1109/TSE.2017.2693980) |
| 192 | `xia2025agentless` | Agentless: Demystifying LLM-based Software Engineering Agents | Xia | arXiv, 2024 | [arXiv](https://arxiv.org/abs/2407.01489v2) |
| 193 | `yang2025swesmith` | SWE-smith: Scaling Data for Software Engineering Agents | Yang | arXiv, 2025 | [arXiv](https://arxiv.org/abs/2504.21798v2) |
| 194 | `deng2025swebenchpro` | SWE-Bench Pro: Can AI Agents Solve Long-Horizon Software Engineering Tasks? | Deng | arXiv, 2025 | [arXiv](https://arxiv.org/abs/2509.16941v2) |
| 195 | `zheng2026swebenchproverified` | SWE-Bench Pro Verified: A Reliable Benchmark for Software Engineering Agents | Zheng | arXiv, 2026 | [arXiv](https://arxiv.org/abs/2609.08149v3) |
| 196 | `alhumam2026agentic` | Agentic AI for Early Bug Detection and Software Quality Assurance: A Multi-Agent Collaborative Framework | Alhumam | Journal article, 2026 | [DOI](https://doi.org/10.1007/s44196-026-01540-4) |
| 197 | `alzahrani2026coverage` | Do Pre-Trained Code Models Add Value Beyond Software Metrics in Class-Level Defect Prediction? An Empirical Study of Input Coverage, Long-Code Aggregation, and Cross-Version Generalization | Alzahrani | Journal article, 2026 | [DOI](https://doi.org/10.3390/electronics15163544) |
| 198 | `kgcommit2026` | KG-Commit: A Dynamic Knowledge Graph for Online Just-in-Time Software Defect Prediction | Hesamolhokama | arXiv, 2026 | [arXiv](https://arxiv.org/abs/2609.06272) |
| 199 | `testexplora2026` | TestExplora: Benchmarking LLMs for Proactive Bug Discovery via Repository-Level Test Generation | Liu | Online, 2026 | [Paper](https://proceedings.mlr.press/v306/liu26ct.html) |
| 200 | `liu2025human` | Human-in-the-loop online just-in-time software defect prediction: What have we achieved and what do we still miss? | Liu | Journal article, 2025 | [DOI](https://doi.org/10.1016/j.scico.2025.103296) |
| 201 | `wang2026coding` | From Code Completion to Agentic Development: A Survey of AI Coding Agents, Ecosystems, and Evolving Software Engineering Practice | Wang | Journal article, 2026 | [DOI](https://doi.org/10.1007/s41019-026-00371-9) |
| 202 | `yang2026review` | Can Agentic Code Review Catch Vulnerabilities Before They Are Merged? | Yang | arXiv, 2026 | [arXiv](https://arxiv.org/abs/2610.33509v2) |
| 203 | `yin2026framework` | Evaluating agent frameworks for code-centric software engineering: A comprehensive empirical study | Yin | Journal article, 2026 | [DOI](https://doi.org/10.1016/j.jss.2026.113203) |
| 204 | `ouaarous2026sqa` | Software quality assurance in the era of Agentic AI: a systematic mapping study | Ouaarous | Frontiers in Computer Science, 2026 | [DOI](https://doi.org/10.3389/fcomp.2026.1936730) |
| 205 | `zhou2026progress` | Has cross-project defect prediction truly progressed? A five-year field diagnosis challenging the state-of-the-art | Zhou | Science of Computer Programming, 2026 | [DOI](https://doi.org/10.1016/j.scico.2026.103449) |
| 206 | `liang2026fusion` | Revisiting pre-trained models and feature fusion strategies for just-in-time defect prediction | Liang | Information and Software Technology, 2026 | [DOI](https://doi.org/10.1016/j.infsof.2026.108170) |
| 207 | `bludau2026bias` | Quantifying SZZ-induced evaluation bias in just-in-time defect prediction | Bludau | Software Quality Journal, 2026 | [DOI](https://doi.org/10.1007/s11219-026-09796-x) |

---

## Statistics

| Metric | Count |
|--------|-------|
| Categories | 12 |
| References indexed | 207 |
| With DOI links | 169 |
| With arXiv links | 36 |
| Other publisher links | 2 |
| Figures | 5 |
| Themes | 4 |
| Search window | 2017-2026 |

---

## Methodology

The review is a critical thematic synthesis covering 2017-2026, with earlier foundational works retained where relevant. It combines database searches with backward and forward citation tracing, distinguishes direct SDP evidence from adjacent localisation and repair evidence, and interprets claims within their task definitions, information boundaries, and validation conditions.

- **Selection flow:** 970 identified -> 530 after deduplication -> 250 full-text assessments -> 195 initially retained -> 204 after literature updates -> 207 final bibliography.
- **Classification:** 4 themes and 12 categories; Prediction and data 70, Representations and adaptation 46, Reasoning and execution 37, Assurance and deployment 54.
- **Protocol:** the eight research questions, information sources, search window, concept blocks, query templates, inclusion and exclusion criteria, and limitations are documented in [METHODOLOGY.md](METHODOLOGY.md).

---

## Contributing

Corrections to links, venue metadata, figure descriptions, or the methodology are welcome. Please open an issue or submit a pull request. Proposed additional studies are assessed against the eligibility criteria in [METHODOLOGY.md](METHODOLOGY.md), and should be submitted with a full citation, a stable DOI or arXiv link, and a short note on which research question and category the work informs.

---

## Citation

If you find this resource useful, please cite the survey:

```bibtex
@article{pandey2026agenticsdp,
  title   = {Agentic AI for Software Defect Prediction: A Critical Survey},
  author  = {Pandey, Hari Mohan and Trovati, Marcello and Windridge, David and Gong, Yan},
  year    = {2026},
  note    = {Companion repository: figures, methodology, and reference index}
}
```

---

## License

Released under the [MIT License](LICENSE). Venue names, titles, and author lists belong to their respective publishers; links point to the canonical public records.

---

Looking forward to your feedback, contributions, and stars! Please raise any issues or questions [here](https://github.com/profharimohanpandey/Agentic-AI-for-Software-Defect-Prediction/issues).
