---
title: Plate design confounds donor variation and model evaluation in single-cell perturbation screens
title_zh: 孔板设计在单细胞扰动筛选中混淆供体变异与模型评估
authors: "Ghajari, G., Thirunarayan, K., Amsaad, F."
date: 2026-12-14
pdf: "https://www.biorxiv.org/content/10.64898/2026.11.04.764088v2.full.pdf"
tags: ["query:virtual-cell"]
score: 7.0
evidence: 面向单细胞扰动响应模型评估的设计感知框架
tldr: 多供者单细胞扰动筛选常把供者-扰动组合放入单孔、对照集中排布、供者共用同一版式，使技术效应伪装成生物学差异。作者用90种细胞因子筛选、两个化合物筛选、四个队列与模拟，提出设计感知框架：用重复对照孔估计孔能量、用跨半区估计器度量响应、用剔除惰性孔共享成分的评估分数评分。结果显示孔效应解释了丰富细胞类型中大部分重复对照变异，相同对照孔在标准阈值下相差数百个差异基因；标准评估下逊于无扰动预测器的深度学习模型，在扰动特异性差异上优于简单基线。这改变了对四项近期分析的解读。
source: biorxiv
selection_source: fresh_fetch
motivation: 多供者单细胞扰动筛选的版式设计可能把孔级技术效应误判为个体间生物学差异，并使模型基准评估失真。
method: 提出设计感知框架：重复对照孔估计孔能量、跨半区估计器无偏测量响应大小与形状、评估分数剔除与惰性孔共享成分，并用细胞因子与化合物筛选、四个队列及模拟验证。
result: 孔效应解释了丰富细胞类型中大部分重复对照变异，相同对照孔在标准阈值下相差数百个差异基因；标准评估下低于无扰动预测器的模型在扰动特异性差异上优于简单基线。
conclusion: 该框架改变了对四项近期分析的解读，表明需要设计感知的评估以避免把技术效应误读为生物学差异。
---

## 摘要
来自许多供体的免疫细胞单细胞筛选被用于研究个体反应差异的原因，并用于基准评估反应模型。每个供体-扰动组合通常占据一个孔，对照被分组，且供体共享同一布局，因此技术效应可能看起来像生物学效应。利用一个90种细胞因子筛选、两个化合物筛选、四个队列和模拟，我们表明：孔效应解释了丰度较高细胞类型中大部分重复对照变异，对照携带共享偏移，相同对照孔在标准阈值下有数百个差异表达基因不同，数量约与两种受体阴性蛋白相当。我们形式化了一个设计感知框架，包括基于重复对照孔的孔能量估计、不受采样噪声偏倚的响应大小和形状的跨半估计器，以及去除与惰性孔共享成分的评估分数，并表明它改变了对近期四项分析的解释。一个在标准评估下得分低于扰动无关预测器的深度学习模型，在三种细胞类型中的两种上对扰动特异性差异优于简单基线（在更严格对照下其中一种显著），但对与惰性孔共享成分的预测较差。

## Abstract
Single-cell screens of immune cells from many donors are used to study why individuals respond differently and to benchmark response models. Each donor-perturbation combination typically occupies one well, controls are grouped, and donors share one layout, so technical effects can look biological. Using a 90-cytokine screen, two compound screens, four cohorts and simulations, we show that well effects explain most replicate-control variation in abundant cell types, controls carry a shared offset, and identical control wells differ by hundreds of differentially expressed genes at a standard threshold, about as many as two receptor-negative proteins do. We formalize a design-aware framework, comprising a well-energy estimate from replicate control wells, a cross-half estimator of response size and shape that is not biased by sampling noise, and an evaluation score that removes the component shared with inert wells, and show that it changes the interpretation of four recent analyses. A deep-learning model that scores below a perturbation-agnostic predictor under standard evaluation outperforms a simple baseline on perturbation-specific differences in two of three cell types (significantly in one with stricter controls), but predicts less well the component shared with inert wells.