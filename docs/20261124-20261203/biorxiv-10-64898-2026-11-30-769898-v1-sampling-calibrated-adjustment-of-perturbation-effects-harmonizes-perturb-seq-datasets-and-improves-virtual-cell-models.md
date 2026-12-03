---
title: Sampling-Calibrated Adjustment of Perturbation Effects harmonizes Perturb-Seq datasets and improves Virtual Cell models
title_zh: 采样校准的扰动效应调整可协调 Perturb-seq 数据集并改进虚拟细胞模型
authors: "Csendes, G., Czako, B., Gyüre, Z., Mero, L., Sanz, G., Sztilkovics, M., Szalay, K. Z., Szalai, B."
date: 2026-12-02
pdf: "https://www.biorxiv.org/content/10.64898/2026.11.30.769898v1.full.pdf"
tags: ["query:virtual-cell"]
score: 10.0
evidence: 协调Perturb-seq数据并提升虚拟细胞模型
tldr: 大规模Perturb-seq为构建虚拟细胞提供关键数据，但跨研究扰动响应一致性及技术因素影响尚不清楚。作者分析七个CRISPRi数据集，发现扰动效应幅度受实验室特异影响，并归因于每个扰动测得细胞数的采样变异。为此提出SCAPE，按采样预期校准扰动响应幅度。SCAPE降低实验室特异性、增强与DepMap基因必需性关联，并提升跨情境预测与转录组-活力联合建模等虚拟细胞任务表现，揭示采样畸变是易被忽视的重要局限。
source: biorxiv
selection_source: fresh_fetch
motivation: Perturb-seq跨研究扰动响应是否一致、技术因素如何影响其生物学解释和预测效用仍不清楚，需系统评估并校正。
method: 系统分析七个大规模CRISPRi Perturb-seq数据集，并通过对照细胞降采样实验量化采样变异，进而开发SCAPE校准扰动效应幅度。
result: SCAPE降低扰动效应幅度的实验室特异性，增强其与DepMap基因必需性关联，并提升跨情境预测及转录组与活力联合建模表现。
conclusion: 采样依赖性畸变是大规模Perturb-seq此前被低估的重要局限；校正后可改善生物学可解释性、跨研究可比性和虚拟细胞建模。
---

## 摘要
大规模 Perturb-seq 实验为遗传扰动引起的细胞响应提供了日益全面的测量，是理解基因功能和开发虚拟细胞模型的关键资源。然而，不同研究间扰动响应表示的一致性，以及技术因素对其生物学解释和预测效用的影响，仍知之甚少。在此，我们系统分析了七个大规模 CRISPRi Perturb-seq 数据集，发现尽管转录响应的方向在不同研究间具有中等程度的重现性，但扰动效应幅度表现出强烈的实验室特异性相似性。我们确定每个扰动的测量细胞数是这些差异的主要决定因素，细胞数较少的扰动表现出系统性膨胀的伪批量差异表达幅度。使用未扰动对照细胞进行的下采样实验重现了这一关系，表明仅采样变异性即可产生显著的表观扰动效应。为解决这一偏倚，我们开发了扰动效应采样校准调整（Sampling-Calibrated Adjustment of Perturbation Effects, SCAPE），一种根据仅由采样预期产生的效应来校准扰动响应幅度的归一化方法。SCAPE 降低了扰动效应幅度中的实验室特异性相似性，并增强了其与 DepMap 中独立基因必需性测量之间的关联。此外，SCAPE 在多种虚拟细胞建模范式中提升了扰动预测性能，包括跨背景预测以及转录组与活力信息的联合建模。总之，我们的发现揭示了采样依赖性失真是大规模 Perturb-seq 数据的一个重要且此前未被充分认识到的局限，并证明考虑这一效应可改善生物学可解释性、跨研究可比性和虚拟细胞建模。

## Abstract
Large-scale Perturb-seq experiments provide increasingly comprehensive measurements of cellular responses to genetic perturbations, forming a key resource for understanding gene function and developing Virtual Cell models. However, the consistency of perturbation-response representations across studies and the influence of technical factors on their biological interpretation and predictive utility remain poorly understood. Here, we systematically analyzed seven large-scale CRISPRi Perturb-seq datasets and found that, although the direction of transcriptional responses was moderately reproducible across studies, perturbation effect magnitudes showed strong laboratory-specific similarities. We identified the number of measured cells per perturbation as a major determinant of these differences, with perturbations represented by fewer cells exhibiting systematically inflated pseudo-bulk differential expression magnitudes. Downsampling experiments using unperturbed control cells reproduced this relationship, demonstrating that sampling variability alone can generate substantial apparent perturbation effects. To address this bias, we developed Sampling-Calibrated Adjustment of Perturbation Effects (SCAPE), a normalization method that calibrates perturbation-response magnitudes against the effect expected from sampling alone. SCAPE reduced laboratory-specific similarities in perturbation effect magnitudes and strengthened their association with independent gene essentiality measurements from DepMap. Furthermore, SCAPE improved perturbation prediction performance across multiple Virtual Cell modelling settings, including cross-context prediction and joint modelling of transcriptomic and viability information. Together, our findings reveal sampling-dependent distortion as an important and previously underappreciated limitation of large-scale Perturb-seq data and demonstrate that accounting for this effect improves biological interpretability, cross-study comparability, and Virtual Cell modelling.

---

## 论文详细总结（自动生成）

## 1. 核心问题与整体含义
- **研究动机**：大规模 CRISPRi Perturb-seq 已成为理解基因功能、训练 Virtual Cell（虚拟细胞）模型的核心数据资源，但不同研究产生的扰动响应表示是否一致、技术因素是否影响其生物学解释与预测效用，仍缺乏系统评估。
- **核心问题**：论文聚焦于常用的伪批量差异表达（pseudo-bulk differential expression, PB-DE）表示，追问：跨研究扰动响应的方向与幅度是否可重复？每个扰动的测量细胞数（\(n_{\text{cell}}\)）等技术因素是否会系统性扭曲扰动效应估计？
- **整体含义**：作者发现，扰动响应的**方向**具有中等跨研究可重复性，但**效应幅度**表现出强烈的实验室特异性；每个扰动捕获的细胞数是造成幅度差异的主要因素，少细胞扰动会出现系统性膨胀的 PB-DE 幅度。对照细胞降采样即可重现该关系，说明采样变异本身就能产生显著“表观扰动效应”。这揭示了一个此前被低估的 Perturb-seq 数据局限：即使单细胞总数很大，扰动层面的采样不确定性仍然存在，并可能影响数据整合、生物学解释和虚拟细胞模型训练。

## 2. 方法论：SCAPE 的核心
