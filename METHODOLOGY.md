# Search Methodology & Reproducibility

This document records how the classified bibliography in **[README.md](README.md)** and the thematic classification in the survey *Agentic AI for Software Defect Prediction: A Critical Survey* were assembled, so the index can be audited and partially reproduced. It is the companion methodology for the survey. The extended protocol is Appendix A of the paper.

---

The review brings together software defect prediction (SDP), code representation learning, and agentic software engineering. These areas use different tasks, observations, and definitions of success, so a shared search vocabulary alone cannot make their findings comparable. The method combines a thematic synthesis with explicit distinctions between direct SDP evidence, adjacent localisation and repair evidence, and analytical or assurance foundations. PRISMA reporting guidance informs the description of selection and record availability, while Snyder's account of review methodologies supports synthesis across a heterogeneous field.

## 1. Method in brief

The protocol has four review stages, followed by classification and indexing:

1. **Identification.** Retrieve candidate records from the source families listed in Section 3 using the research questions and concept blocks in Sections 2, 5, and 6.
2. **Deduplication.** Consolidate multiple publication versions and link related reports of the same work.
3. **Title and abstract screening.** Assess relevance to the research questions and apply the inclusion and exclusion criteria.
4. **Full-text assessment.** Examine technical contributions, empirical evidence, methodological rigour, and claim boundaries.
5. **Classification.** Assign each retained reference to one primary category in a twelve-category taxonomy under four themes (Section 9).
6. **Indexing.** Record each entry under its primary category in [README.md](README.md) with a resolved DOI, arXiv, or publisher link.

Backward and forward citation tracing complemented the database searches. The synthesis is qualitative and thematic: the heterogeneity of tasks, datasets, and experimental settings does not support pooled performance estimates.

## 2. Review design and research questions

Three complementary axes organise the synthesis:

- **Capability:** reasoning, acting, and interacting, following the broad organisation of agentic LLM research.
- **Lifecycle:** pretrained representations, task-specific adaptation, and inference-time control.
- **Assurance:** evaluation, safety, security, and governance.

Considering the axes together makes it possible to ask whether an observed gain comes from a representation, additional supervision, richer evidence, a different controller, or a larger computational budget. The primary-category inventory is a separate classification and does not constitute complete coding across all three dimensions.

The unit of interpretation is a *claim* supported by a stated task and evidence source. A defect-risk score, a correctly localised method, a test-passing patch, and an accepted engineering recommendation are different outcomes. Background studies can explain a mechanism without being counted as direct demonstrations of SDP effectiveness.

| ID | Research question | Section(s) |
|----|-------------------|------------|
| RQ1 | How do pretraining, post-training, and runtime orchestration contribute to agentic SDP, and how can their effects be distinguished? | Sections 3, 5 |
| RQ2 | Which formal models describe defect-risk estimation, evidence acquisition, memory, and constrained actions? | Section 4 |
| RQ3 | How do reasoning and planning paradigms compare in evidence faithfulness, error behaviour, localisation, and computational cost? | Sections 6, 7 |
| RQ4 | How do architectures, retrieval mechanisms, and tools connect defect-risk predictions to verifiable repository evidence? | Sections 8, 9 |
| RQ5 | Under what conditions does multi-agent coordination outperform a resource-matched single controller? | Section 10 |
| RQ6 | What security, privacy, and governance challenges arise when agents interact with untrusted repository content? | Section 11 |
| RQ7 | Which datasets, metrics, validation protocols, and reporting controls support reliable and reproducible evaluation? | Section 13 |
| RQ8 | Which software-engineering workflows benefit from agentic defect analysis, and under what verification and human-oversight requirements? | Sections 12, 14 |

## 3. Information sources

The review draws on software-engineering and AI journals, conference proceedings, preprints, scholarly indexes, and technical documentation. Publisher records establish bibliographic provenance, while citation indexes support literature discovery and version identification. Technical reports and repositories provide implementation evidence but do not constitute independent performance validation.

| Source | Coverage and purpose |
|--------|----------------------|
| IEEE Xplore | Software engineering, reliability, defect prediction, testing, and computing research |
| ACM Digital Library | Software engineering, programming languages, software agents, benchmarks, and tools |
| ScienceDirect | SDP, applied AI, software quality, and review methodology |
| Springer Nature Link | Software quality, neural methods, transfer learning, and agentic AI surveys |
| arXiv | Emerging research on code models, reasoning, agents, machine learning, and security |
| ACL Anthology, OpenReview, and proceedings sites | Language models, code representations, adaptation, reasoning, and agent architectures |
| Google Scholar and Semantic Scholar | Literature discovery, related studies, and citation tracing |
| DBLP and DOI records | Bibliographic verification, publication identification, and version disambiguation |
| GitHub, project sites, and technical reports | Implementation details, configurations, and system documentation |

## 4. Search window

The contemporary literature covers **2017-2026**, beginning with the introduction of the Transformer architecture (Vaswani et al., 2017). Earlier studies on statistical learning, software metrics, decision theory, and review methodology are retained where they establish relevant foundations. The temporal boundary therefore applies to contemporary technology developments rather than classical SDP research. Related preprints and published versions are linked to avoid treating overlapping reports as independent evidence.

## 5. Search keys and fields

The search specification prioritises titles, abstracts, and author keywords, supplemented by citation records and technical documentation. Query construction follows six principles:

- **Exact phrases:** expressions such as `"software defect prediction"`, `"just-in-time defect prediction"`, and `"prompt injection"` improve conceptual specificity.
- **Terminology variants:** alternative terms and spelling variants capture relevant research across software engineering and AI; vulnerability studies are considered where their relevance to SDP is explicit.
- **Boolean operators:** synonyms are combined using `OR`, complementary concepts are linked using `AND`, and exclusion operators are applied cautiously.
- **Field restrictions:** title, abstract, keyword, subject, and venue filters refine retrieval where supported.
- **Truncation and proximity:** wildcards and proximity operators are adapted to platform capabilities.
- **Citation and version tracing:** publication identifiers, author details, and repository links support source identification and version disambiguation.

These principles define the search specification rather than an identical executable query across all platforms.

## 6. Concept groups and query construction

The search specification follows a population-intervention-outcome structure. The population block *P* identifies software artefacts, the outcome block *O* captures defect-related tasks, and intervention blocks *I1-I5* represent prediction, adaptation, reasoning, execution, and system controls.

```
Q_SDP = P AND O AND (I1 OR I2 OR I3 OR I4 OR I5)
```

Intervention blocks are selected according to the research question. Classical SDP studies do not require LLM-related terms, while foundational AI research follows a separate background route where software-specific terminology is absent.

| Block | Representative search terms |
|-------|-----------------------------|
| P (Population) | `software OR "source code" OR repository OR commit OR "pull request"` |
| I1 (Prediction) | `"software metric" OR "feature selection" OR ensemble OR "class imbalance" OR "cross-project"` |
| I2 (Representation and adaptation) | `"deep learning" OR transformer OR "code language model" OR "prompt tuning" OR "post-training"` |
| I3 (Reasoning) | `reasoning OR planning OR reflection OR memory OR "chain-of-thought"` |
| I4 (Execution) | `"tool use" OR retrieval OR "test generation" OR debugging OR "program repair"` |
| I5 (Systems and controls) | `agent OR agentic OR "multi-agent" OR privacy OR security OR governance` |
| O (Outcome) | `defect OR bug OR fault OR "defect prediction" OR "fault localisation" OR "fault localization" OR "issue resolution"` |

The population, intervention, and outcome blocks are combined with `AND`; terms within a block are alternatives combined with `OR`.

## 7. Query templates by category

Representative templates for the twelve literature categories are shown below. Retrieved records are assessed against task relevance, available evidence, and methodological quality rather than keyword matches alone.

| Category | Boolean query template | Sources |
|----------|------------------------|---------|
| Metric prediction (1) | `("software metric" OR "feature selection" OR ensemble) AND (prediction OR "cross-project")` | IEEE, ACM, journals |
| Data and labels (2) | `(NASA OR PROMISE OR dataset) AND (imbalance OR noise OR label OR validation)` | IEEE, ScienceDirect, Springer |
| Neural representations (3) | `("deep learning" OR LSTM OR GNN OR AST) AND (code OR change)` | IEEE, ACM, journals |
| Code models (4) | `(CodeBERT OR GraphCodeBERT OR CodeT5 OR "code language model") AND (representation OR prediction)` | ACL, OpenReview, arXiv |
| Adaptation (5) | `(LLM OR "code model") AND ("prompt tuning" OR "fine-tuning" OR "post-training" OR DPO)` | ACL, proceedings, arXiv |
| Reasoning and memory (6) | `(agent OR LLM) AND (reasoning OR planning OR reflection OR memory)` | arXiv, proceedings |
| Tools and repair (7) | `(agent OR LLM) AND ("fault localisation" OR "fault localization" OR debugging OR "program repair" OR "tool use")` | ACM, IEEE, arXiv |
| Coordination (8) | `(LLM OR "language model") AND ("multi-agent" OR debate OR collaboration)` | ACM, ACL, arXiv |
| Evaluation (9) | `(prediction OR agent OR repair) AND (benchmark OR reproducibility OR calibration OR "effort-aware")` | ACM, IEEE, journals |
| Security and privacy (10) | `(agent OR repository) AND ("prompt injection" OR privacy OR sandbox OR security)` | Security venues, arXiv |
| Operational workflows (11) | `(prediction OR agent) AND ("CI/CD" OR AIOps OR observability OR deployment)` | IEEE, ACM, project records |
| Explanation and governance (12) | `(defect OR agent) AND (explainability OR SHAP OR trust OR governance)` | Journals, publisher records |

## 8. Inclusion and exclusion criteria

Eligibility is determined by thematic relevance and the adequacy of evidence supporting the cited contribution. Studies are considered through three relevance routes: direct SDP research, adjacent software-engineering research, and foundational methodological or assurance contributions.

| Inclusion criteria | Exclusion criteria |
|--------------------|--------------------|
| **IC1: Thematic relevance.** Direct SDP research, adjacent testing, localisation, or repair studies, and relevant foundational contributions. | **EC1: Irrelevance.** Studies without an identifiable connection to defect analysis or its methodological foundations. |
| **IC2: Identifiable contribution.** Studies presenting a method, model, dataset, benchmark, tool, formal analysis, review, or documented system. | **EC2: Unsupported contribution.** Promotional or opinion-based material presented as evidence of empirical effectiveness. |
| **IC3: Evidence adequacy.** Sufficient methodological information to assess the task, evidence, publication type, and scope of the contribution. | **EC3: Insufficient evidence.** Inaccessible studies or inadequate methodological detail to support the attributed claims. |
| **IC4: Temporal and language scope.** English-language contemporary research and relevant earlier foundational studies. | **EC4: Scope mismatch.** Studies outside the defined thematic, temporal, or language scope without a justified foundational contribution. |
| **IC5: Publication integrity.** The most complete applicable publication version, with related reports appropriately linked. | **EC5: Duplicate evidence.** Duplicate, superseded, or overlapping publications treated as independent contributions. |

Eligibility does not imply equivalent evidential strength. Direct SDP studies inform predictive effectiveness, adjacent research informs transferable mechanisms, and foundational studies establish analytical or assurance requirements. Claims are interpreted within their respective task definitions, information boundaries, and validation conditions.

Independent inter-reviewer agreement was not quantified; thematic classification and borderline eligibility decisions should therefore be interpreted within this methodological limitation.

## 9. Classification and distribution

The literature taxonomy organises the 207-entry reference inventory into four overarching themes and twelve primary categories. Each bibliography entry is assigned one primary category to avoid double counting, although cross-cutting studies may inform multiple sections. Category frequencies describe the composition of the reference inventory rather than research quality, publication trends, or comparative effectiveness. See Figure 4 and Figure 5 in [figures/README.md](figures/README.md).

| Theme | Category | References |
|-------|----------|-----------:|
| Prediction and data (70) | 1. Metric prediction and optimisation | 39 |
| | 2. Datasets, noise and labels | 31 |
| Representations and adaptation (46) | 3. Neural, syntax and graphs | 24 |
| | 4. Code-model foundations | 13 |
| | 5. Post-training and prompting | 9 |
| Reasoning and execution (37) | 6. Reasoning, planning and memory | 16 |
| | 7. Repository tools and repair | 12 |
| | 8. Multi-agent coordination | 9 |
| Assurance and deployment (54) | 9. Evaluation and benchmarks | 18 |
| | 10. Security and privacy | 8 |
| | 11. Operational and domain workflows | 15 |
| | 12. Explanation and governance | 13 |

## 10. Selection flow and record availability

| Stage | Records |
|-------|--------:|
| Records identified | 970 |
| Records after deduplication | 530 |
| Full-text assessments | 250 |
| Initially retained (192 subject/background + 3 methodology) | 195 |
| Reviewed after literature updates (+9) | 204 |
| Final bibliography (204 reviewed + 3 deferred) | 207 |

The 440 duplicates removed at the deduplication stage are the difference between the 970 identified and 530 retained records; 280 records were excluded during title and abstract screening. Of the 250 full-text assessments, 55 did not proceed to the initial inventory (195 retained). Subsequent literature updates contributed nine references, extending the reviewed set to 204; three deferred publications bring the final bibliography to 207.

Complete historical exports and screening decisions are not available in reproducible form. The paper therefore reports a **critical thematic review with a traceable reference inventory**, rather than an exhaustive or fully reproducible systematic search.

## 11. How to reproduce this index

The classified bibliography in [README.md](README.md) is a deterministic transform of the survey's bibliography:

1. **Extract.** Parse every bibliography entry and its author, title, venue, year, and identifier fields.
2. **Normalise.** Derive a clean title, first author surname, venue, and year; strip protective braces and line breaks.
3. **Resolve links.** Emit `https://doi.org/<doi>` when a DOI is present; otherwise use the publisher or arXiv URL; otherwise derive an arXiv link from the identifier note.
4. **Emit.** Render each entry under its twelve-category heading as an Awesome-list bullet with a resolved link and venue badge.
5. **Verify.** Run `python scripts/build_readme.py`. It rebuilds every entry's link and venue badge from its canonical parts, regenerates the Contents table with correct GitHub anchors, and refreshes all counts: the header badge, the teaser caption, and the Statistics table. The transformation is idempotent: running it on its own output is a no-op.

```bash
python scripts/build_readme.py
```

The script uses only the Python standard library. The script does not require the survey manuscript or a LaTeX installation.

## 12. Reporting standards

The review protocol follows established guidance for systematic and structured literature reviews. These works are cited in the survey's methodology section and recorded here for completeness.

| Title | Venue / Year | Type | Link |
|-------|--------------|------|------|
| Preferred Reporting Items for Systematic Reviews and Meta-Analyses: The PRISMA Statement | PLoS Medicine, 2009 | Methodology | [DOI](https://doi.org/10.1371/journal.pmed.1000097) |
| The PRISMA 2020 Statement: An Updated Guideline for Reporting Systematic Reviews | BMJ, 2021 | Methodology | [DOI](https://doi.org/10.1136/bmj.n71) |
| Literature Review as a Research Methodology: An Overview and Guidelines | Journal of Business Research, 2019 | Methodology | [DOI](https://doi.org/10.1016/j.jbusres.2019.07.039) |

## 13. Limitations

The inventory inherits the limitations of a fast-moving, preprint-heavy field. Complete historical search exports, screening decisions, and reason-specific exclusion counts are not available; inter-reviewer agreement was not quantified; some entries are preprints that have not completed peer review; venue metadata can change between preprint and camera-ready versions; and links can rot over time. Coverage is English-language and reflects the 2017-2026 search window and eligibility criteria above. Earlier foundational work is included only where it establishes a relevant mechanism, model, or methodological standard. The inventory is a curated snapshot of the works cited in the survey, not an exhaustive map of the field.

---
