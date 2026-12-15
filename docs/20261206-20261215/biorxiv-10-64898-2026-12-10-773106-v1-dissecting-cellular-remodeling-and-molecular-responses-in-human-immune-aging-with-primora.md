---
title: Dissecting cellular remodeling and molecular responses in human immune aging with PRIMORA
title_zh: 利用 PRIMORA 解析人类免疫衰老中的细胞重塑与分子应答
authors: "Xu, W., Zhang, Z., Wu, J., Zhuang, Y., Zhang, Y., Gao, Y., Gu, W., Ye, X., Yang, Y., Nakai, K."
date: 2026-12-14
pdf: "https://www.biorxiv.org/content/10.64898/2026.12.10.773106v1.full.pdf"
tags: ["query:virtual-cell"]
score: 7.0
evidence: 可编辑基础模型图谱，支持基因扰动生成可解释分子响应
tldr: 单细胞图谱难以直接注释新数据、区分细胞比例变化与类型内连续漂移，也难以把基因变化连到衰老状态。PRIMORA 是在3080万人类血细胞上预训练的基础模型图谱，将基因表达与自然语言对齐并保持可编辑。它无需重新整合即可注释新数据，分离组成变化与状态漂移，并通过基因扰动给出可解释的分子响应。应用揭示初始CD4 T细胞数量稳定却整体向记忆状态漂移，并关联TSHZ2、AFF3等连续变化基因，为跨队列免疫评估和候选衰老基因排序提供框架。
source: biorxiv
selection_source: fresh_fetch
motivation: 现有单细胞图谱仅观察和标注细胞，难以直接注释新数据、拆分比例变化与类型内连续变化，并连接基因变化与衰老状态。
method: PRIMORA在3080万人类血细胞上预训练，将基因表达与自然语言对齐且可编辑，支持免重整合注释、组成与漂移分解及基因扰动。
result: 跨寿命分析显示初始CD4 T细胞丰度稳定但整体向记忆状态漂移，关联TSHZ2、AFF3等连续基因；效应T细胞变化集中于细胞毒程序。
conclusion: 该框架支持跨队列与干预的免疫评估，并可优先排序候选衰老基因，为人类免疫衰老提供可解释、可编辑的参考表示。
---

## 摘要
单细胞图谱是人类免疫衰老的常用参考，但直接注释新数据、将比例变化与类型内连续变化区分开来，以及将基因变化与衰老状态联系起来仍然困难。这些局限有一个共同原因：图谱细胞是被观察和标记的，而非置于统一、可解释且可编辑的表征中。为解决这一问题，我们提出 PRIMORA，一个在 3080 万个人类血细胞上预训练的基础模型图谱，它将基因表达与自然语言对齐，同时保持可编辑性。利用这一表征，PRIMORA 无需重新整合即可注释新数据，区分组成性变化与连续状态漂移，并扰动基因以产生可解释的分子应答。将该框架应用于人类全生命周期后发现，初始 CD4 T 细胞丰度保持稳定，但作为一个群体向记忆状态漂移。此外，模块交换将该漂移与包括 TSHZ2 和 AFF3 在内的连续谱基因联系起来，而效应 T 细胞的变化则以细胞毒性程序为中心。PRIMORA 能够实现跨队列和干预的免疫评估，并优先筛选候选衰老基因。

## Abstract
Single-cell atlases are a common reference for human immune aging, yet annotating new data directly, separating proportion shifts from continuous within-type changes, and linking gene changes to aging states remain difficult. These limitations share one cause: atlas cells are observed and labeled rather than placed in a unified, interpretable, and editable representation. To address this, we present PRIMORA, a foundation model atlas pretrained on 30.8 million human blood cells that aligns gene expression with natural language while keeping it editable. Using this representation, PRIMORA annotates new data without reintegration, separates compositional shifts from continuous state drift, and perturbs genes to yield interpretable molecular responses. Applying this framework across the human lifespan reveals that naive CD4 T cells remain stable in abundance yet drift as one population toward memory states. Furthermore, module exchange links this drift to continuum genes including TSHZ2 and AFF3, whereas effector T-cell shifts center on cytotoxic programs. PRIMORA enables immune assessment across cohorts and interventions and prioritizes candidate aging genes.