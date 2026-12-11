---
title: "PerturbNMF: Scalable inference, analysis, and annotation of gene programs from Perturb-seq experiments"
title_zh: PerturbNMF：从 Perturb-seq 实验中可扩展地推断、分析和注释基因程序
authors: "Mo, Y. A., Pushkarev, O., Fan, X., Nguyen, T. C., Gupta, R., Zeng, T., Guckelberger, P., Kang, H. Y., Klie, A., Everitt, A., He, S., Schnitzler, G. R., McGinnis, C. S., Amgalan, D., Brand, K., Sheth, M. U., Gschwind, A. R., Matthys Rubio, O., Red-Horse, K., Satpathy, A. T., Carter, H., Rodriques, S. G., Gupta, R. M., Engreitz, J. M."
date: 2026-12-10
pdf: "https://www.biorxiv.org/content/10.64898/2026.12.09.772704v1.full.pdf"
tags: ["query:virtual-cell"]
score: 6.0
evidence: 从Perturb-seq扰动数据中可扩展地推断基因程序
tldr: Perturb-seq可系统扰动疾病基因并识别下游基因程序，但缺少一致可扩展的推断、评估与注释流程。PerturbNMF以GPU加速的共识非负矩阵分解推断基因程序，结合统计与生物学一致性评估、调控基因检验及富集和AI工具解释。它在数天内复现冠状动脉疾病数据集原发现，并联合AI共同科学家将NFIB列为内皮细胞胞外基质基因的新候选调控因子。该工作为大规模Perturb-seq基因程序分析提供可扩展工作流，已用于IGVF和MorPhiC联盟。
source: biorxiv
selection_source: fresh_fetch
figures_json: "[{\"url\": \"assets/figures/biorxiv/biorxiv-10-64898-2026-12-09-772704-v1/fig-001.webp\", \"caption\": \"\", \"page\": 44, \"index\": 1, \"width\": 660, \"height\": 549}, {\"url\": \"assets/figures/biorxiv/biorxiv-10-64898-2026-12-09-772704-v1/fig-002.webp\", \"caption\": \"\", \"page\": 44, \"index\": 2, \"width\": 831, \"height\": 543}, {\"url\": \"assets/figures/biorxiv/biorxiv-10-64898-2026-12-09-772704-v1/fig-003.webp\", \"caption\": \"\", \"page\": 46, \"index\": 3, \"width\": 1215, \"height\": 1130}]"
motivation: Perturb-seq能揭示扰动下游基因程序，但缺少一致、可扩展的计算流程来推断、评估和注释这些程序。
method: PerturbNMF输入Perturb-seq表达数据，采用GPU加速共识非负矩阵分解推断程序，并用统计与生物学一致性选参和检验调控基因。
result: 数天内复现冠状动脉疾病数据集原发现；联合AI共同科学家将NFIB优先为内皮细胞胞外基质基因的新候选调控因子。
conclusion: PerturbNMF提供可扩展的基因程序推断与解释工作流，已用于IGVF和MorPhiC联盟，加速Perturb-seq生物学发现。
---

## 摘要
近年来，基于 CRISPR 的方法（如 Perturb-seq）的进展使得系统性地扰动候选疾病基因并识别基因程序成为可能——基因程序是扰动下游的转录特征，有助于揭示生物学通路、注释研究不足的基因并发现疾病机制。然而，我们仍缺乏一致且可扩展的计算方法来推断基因程序、识别其调控因子并注释其功能。为应对这些挑战，我们提出 PerturbNMF，一种可扩展的工作流程，用于从 Perturb-seq 数据中推断、评估和解释基因程序。为推断基因程序，PerturbNMF 以 Perturb-seq 表达数据为输入，并应用 GPU 加速的共识非负矩阵分解（cNMF）。为评估基因程序，PerturbNMF 评估统计一致性和生物学一致性以选择超参数，并实施一套严格的统计检验来识别调控每个基因程序的扰动基因。为解释基因程序，PerturbNMF 实现富集检验和智能体 AI 工具，将基因程序基因及其调控因子映射到已知生物学通路，并对新发现进行优先级排序。使用 PerturbNMF，我们在数天而非数月内重现了冠状动脉疾病数据集的原始发现，并与 AI 联合科学家一起，将 NFIB 优先列为内皮细胞中细胞外基质基因的新型候选调控因子。PerturbNMF 已在基因组变异对功能的影响（IGVF）和细胞中无效等位基因的分子表型（MorPhiC）联盟中使用，在这些联盟中，它将可扩展的计算推断与领域知识相结合，以加速从 Perturb-seq 数据中实现生物学发现。

## Abstract
Recent advances in CRISPR-based approaches such as Perturb-seq have made it possible to systematically perturb candidate disease genes and identify gene programs -- transcriptional signatures downstream of perturbations that can help to reveal biological pathways, annotate understudied genes, and discover disease mechanisms. However, we still lack consistent and scalable computational approaches to infer gene programs, identify their regulators, and annotate their functions. To address these challenges, we present PerturbNMF, a scalable workflow to infer, evaluate, and interpret gene programs from Perturb-seq data. To infer gene programs, PerturbNMF takes Perturb-seq expression data as input and applies GPU-accelerated consensus non-negative matrix factorization (cNMF). To evaluate gene programs, PerturbNMF assesses both statistical and biological coherence to select hyperparameters and implements a suite of rigorous statistical tests to identify perturbed genes that regulate each program. To interpret gene programs, PerturbNMF implements enrichment tests and agentic AI tools to map program genes and their regulators onto known biological pathways and prioritize novel findings. Using PerturbNMF, we reproduced the original findings from a coronary artery disease dataset in days rather than months and, together with an AI co-scientist, prioritized NFIB as a novel candidate regulator of extracellular matrix genes in endothelial cells. PerturbNMF is already in use in the Impact of Genomic Variation on Function (IGVF) and Molecular Phenotypes of Null Alleles in Cells (MorPhiC) consortia, where it pairs scalable computational inference with domain knowledge to accelerate biological discovery from Perturb-seq data.