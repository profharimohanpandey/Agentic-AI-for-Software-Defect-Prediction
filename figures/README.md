# Figures

Selected figures from the survey *Agentic AI for Software Defect Prediction: A Critical Survey*, with descriptions for readers. Each figure is provided as a vector PDF and as a 150 DPI PNG preview for inline browsing.

| File | Paper figure | Topic |
|------|--------------|-------|
| [`Figure_01_Review_Roadmap.png`](Figure_01_Review_Roadmap.png) ([PDF](Figure_01_Review_Roadmap.pdf)) | Figure 1 | Review roadmap and paper organisation |
| [`Figure_02_Review_Axes.png`](Figure_02_Review_Axes.png) ([PDF](Figure_02_Review_Axes.pdf)) | Figure 2 | Three-axis review-design framework |
| [`Figure_03_Review_Flow.png`](Figure_03_Review_Flow.png) ([PDF](Figure_03_Review_Flow.pdf)) | Figure 3 | Review-selection flow |
| [`Figure_04_Literature_Taxonomy.png`](Figure_04_Literature_Taxonomy.png) ([PDF](Figure_04_Literature_Taxonomy.pdf)) | Figure 4 | Literature taxonomy: four themes and twelve categories |
| [`Figure_05_Reference_Distribution.png`](Figure_05_Reference_Distribution.png) ([PDF](Figure_05_Reference_Distribution.pdf)) | Figure 5 | Distribution of references across categories |

Figures 1-3 appear in the main manuscript; Figures 4-5 appear in the supplementary material. Figure numbers follow the compiled paper.

---

## Figure 1 - Review roadmap (`Figure_01_Review_Roadmap`)

**Review roadmap. Eight stages connect the sixteen main sections and their supporting appendices (A-U).** The sequence runs from the introduction and review method through foundations, adaptation and reasoning, paradigms and agents, safety and evaluation, and discussion and future work to the conclusion. Branches list the main topics and appendix groups attached to each stage.

*What to look for:* the figure doubles as a map of the paper. Sections 1-2 set out the scope and review protocol; Sections 3-4 cover background, risk models, and computational cost; Sections 5-6 cover post-training and reasoning; Sections 7-10 cover paradigm comparisons, architectures, tools, and multi-agent systems; Sections 11-13 cover safety, applications, and evaluation; Sections 14-15 synthesise gaps and priorities; Section 16 concludes. Appendices A-U supply the extended methodology, formal foundations, comparison matrices, and reporting controls.

## Figure 2 - Three-axis review framework (`Figure_02_Review_Axes`)

**Conceptual coordinate framework for agentic software defect prediction.** The capability (*x*), lifecycle (*y*), and assurance (*z*) axes meet at a shared origin representing the claim under review. The axes connect what a system does, how its behaviour is produced, and what evidence and controls support its findings. The shaded planes show relationships among qualitative dimensions.

*What to look for:* the framework is the analytical grid used throughout the review. It keeps the task, available information, baseline, oracle, and cost distinct, and prevents improvements in reasoning, localisation, or repair from being reported as prospective defect-prediction gains. It is paired with the eight research questions (RQ1-RQ8) in Table 4 of the supplement and discussed in Section 2.1.

## Figure 3 - Review-selection flow (`Figure_03_Review_Flow`)

**Review-selection flow.** The review moved through four stages: identification of 970 records; deduplication to 530 records (440 duplicates removed); title and abstract screening to 250 full-text assessments; and eligibility assessment retaining 192 subject and background references alongside 3 methodology sources, giving 195 references in twelve thematic categories. Subsequent literature updates added 9 references, extending the reviewed set to 204; three deferred publications bring the final bibliography to 207.

*What to look for:* the PRISMA-style account of how the bibliography was constructed. The paper reports a critical thematic review with a traceable reference inventory: complete historical exports and screening decisions are not available, and inter-reviewer agreement was not quantified. The full protocol is documented in [METHODOLOGY.md](../METHODOLOGY.md).

## Figure 4 - Literature taxonomy (`Figure_04_Literature_Taxonomy`)

**Hierarchical taxonomy of the agentic SDP literature, organising 207 bibliographic entries into four overarching research themes and twelve primary categories based on their principal contributions.** Each entry is assigned one primary category to avoid double counting.

- **Prediction and data (70 references):** 1. Metric prediction and optimisation (39); 2. Datasets, noise and labels (31)
- **Representations and adaptation (46 references):** 3. Neural, syntax and graphs (24); 4. Code-model foundations (13); 5. Post-training and prompting (9)
- **Reasoning and execution (37 references):** 6. Reasoning, planning and memory (16); 7. Repository tools and repair (12); 8. Multi-agent coordination (9)
- **Assurance and deployment (54 references):** 9. Evaluation and benchmarks (18); 10. Security and privacy (8); 11. Operational and domain workflows (15); 12. Explanation and governance (13)

*What to look for:* the imbalance between conventional prediction and data work (70 entries) and the smaller but fast-growing adaptation and reasoning categories. Category frequencies describe the composition of the reference inventory, not research quality or comparative effectiveness.

## Figure 5 - Distribution across categories (`Figure_05_Reference_Distribution`)

**Distribution of 207 bibliographic entries across the twelve primary research categories of the agentic SDP literature, classified according to their principal contributions.** Metric prediction and optimisation is the largest single category (39 entries), followed by datasets, noise and labels (31), neural, syntax and graphs (24), and evaluation and benchmarks (18).

*What to look for:* the concentration of the bibliography in prediction and data, and the comparatively small post-training and prompting category (9 entries). The classification is a descriptive breakdown of the cited evidence, not a measure of field activity.
