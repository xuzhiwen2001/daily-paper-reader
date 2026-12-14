---
title: Perturbation-specific gene prioritization improves effect detection and representation learning for heterogeneous CRISPR screens
title_zh: 扰动特异性基因优先排序改善异质性CRISPR筛选的效应检测与表征学习
authors: "Hugi, F., von Kügelgen, J., Collenberg, Y., Argante, A., Platt, R. J., Rätsch, G., Tanna, T."
date: 2026-12-11
pdf: "https://www.biorxiv.org/content/10.64898/2026.12.09.772780v1.full.pdf"
tags: ["query:virtual-cell"]
score: 7.0
evidence: 在单细胞CRISPR筛选中检测扰动效应并学习扰动特异性表征
tldr: "单细胞CRISPR筛选中的扰动效应异质性强，既有广泛转录变化，也有仅涉及少数基因的变化。作者提出pertscan，在每个扰动最具判别性的基因空间中做统计检测，并构建按响应基因加权的gpAE保留扰动特异信号。在13个体内外筛选中，pertscan在5% FDR下不劣于共享空间检验，大筛选中检出效应最高增至2.2倍，gpAE对弱/中等效应的区分更优。该工作提升了异质CRISPR筛选的效应发现与表征学习。"
source: biorxiv
selection_source: fresh_fetch
motivation: 单细胞CRISPR筛选的扰动效应从广泛转录变化到仅少数基因变化不等，共享特征空间易稀释扰动特异信号，影响效应检测与表征。
method: 提出pertscan，在各扰动最具判别性的基因空间中检验转录组效应；并设计基因优先自编码器gpAE，按响应基因保留共享潜表征中的扰动特异信号。
result: "13个体内外筛选中，pertscan在5% FDR下匹配或超过共享空间检验，大筛检出效应最高达2.2倍；gpAE对弱/中等效应的区分优于无基因优先及现有嵌入方法。"
conclusion: 扰动特异基因优先策略能提升异质CRISPR筛选的效应发现与潜表征质量，尤其利于弱、中等效应，并可推广至体内外筛选分析。
paper_media_checked: true
reading_section: quick
---

## 摘要
在单细胞CRISPR筛选中，扰动效应从广泛的转录变化到局限于少数基因的变化不等。我们开发了pertscan，一种统计方法，通过在每次扰动最具判别性的基因空间中操作，而非共享特征空间，来检测具有转录组效应的扰动。在13个体内和体外筛选中，pertscan在5%错误发现率下达到或超过共享空间检验，在聚焦的皮层筛选中回收更多实验验证的效应，在更大规模筛选中回收高达2.2倍的效应。我们还引入基因优先排序自编码器（gpAE），通过优先考虑响应基因，在共享潜在表征中保留扰动特异性信号。与未进行基因优先排序训练的可比自编码器及现有嵌入方法相比，gpAE嵌入能更有效地将有检测效应的扰动与对照分开，对弱和中等效应尤为明显。我们引入的基于分位数的解码器比广泛使用的（变分）自编码器更好地重建群体结构。

## Abstract
In single-cell CRISPR screens, perturbation effects range from broad transcriptional shifts to changes confined to a few genes. We develop pertscan, a statistical procedure that detects perturbations with transcriptomic effects by operating in each perturbation's most discriminative gene space instead of a shared feature space. Across 13 in vivo and in vitro screens, pertscan matches or exceeds shared-space tests at a 5% false discovery rate, recovering more experimentally validated effects in a focused cortical screen and up to 2.2 times as many effects in larger screens. We also introduce a gene-prioritized autoencoder (gpAE) that retains perturbation-specific signal within a shared latent representation by prioritizing responsive genes. gpAE embeddings separate perturbations with detected effects from controls more effectively than comparable autoencoders trained without gene prioritization and existing embedding methods, most clearly for weak and intermediate effects. A quantile-based decoder that we introduce reconstructs population structure better than widely used (variational) autoencoders.