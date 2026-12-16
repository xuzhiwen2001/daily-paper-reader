---
title: Multi-parametric MRI encodes signals that predict spatial gene expression in the mouse brain
title_zh: 多参数MRI编码的信号可预测小鼠脑中的空间基因表达
authors: "Xu, B., Jin, Y., Krishnamurthy, N., Kureshi, F., Berry, D. B., Stelzer, I. A., Niethammer, M."
date: 2026-12-16
pdf: "https://www.biorxiv.org/content/10.64898/2026.12.14.773995v1.full.pdf"
tags: ["query:spatial-gene"]
score: 7.0
evidence: 用U-Net从MRI影像预测空间基因表达图谱
tldr: 空间转录组可绘制全脑基因表达，但需破坏性处理；能否用无创MRI直接预测空间表达图尚缺验证。研究以成年雄性小鼠脑六种群体平均MRI对比度为输入，训练2.5D U-Net，并在对侧半球预留冠状切片上做跨半球评估，排除测试切片及其镜像。20个MRI相关基因的五网络集成平均Pearson r=0.757、R²=0.568，全部500个基因单基因网络平均r=0.473、R²=0.222，显著优于局部纹理线性基线。结果证明MRI可编码并预测空间基因表达，且对白质相关基因提供超出区域均值的连续信号。
source: biorxiv
selection_source: fresh_fetch
motivation: 空间转录组需破坏性处理，无法对同一活体样本反复获取分子图谱；现有MRI与转录组研究多停留在空间相关性，缺少直接预测空间基因表达的验证。
method: 采用成年雄性小鼠脑六种群体平均MRI对比度，训练2.5D U-Net；在一侧半球训练、对侧预留冠状切片测试，并排除测试切片及镜像以防泄漏。
result: 20个MRI相关基因五网络集成平均r=0.757、R²=0.568；500个基因单基因网络平均r=0.473、R²=0.222，显著优于局部纹理线性基线。
conclusion: 证明多参数MRI可非侵入预测空间基因表达；区域解剖贡献灰质精度，MRI对白质相关基因提供超出区域均值的连续信号。
---

## 摘要
空间转录组学可绘制完整组织切片上的基因表达图谱，但需要破坏性处理。从磁共振成像（MRI）估计这些图谱可提供无创分子信息，但直接的空间预测在很大程度上仍未经检验。在此，我们表明，六种群体平均MRI对比度可预测对齐到共同解剖坐标框架的成年雄性小鼠脑中的空间基因表达图谱。我们在一个半球上（排除预留的冠状切片层）训练2.5D U-Net，并在对侧半球的预留切片层上进行评估，同时将测试切片层及其镜像对应层均排除在训练之外。在20个MRI相关基因中，五网络集成达到平均Pearson r=0.757（平均R²=0.568）；在所有500个测量基因中，单基因网络达到平均r=0.473（平均R²=0.222），显著优于具有局部纹理特征的线性基线。与精细解剖区域均值参考进行基准比较表明，尽管区域解剖结构解释了灰质中的大部分准确性，但MRI在白质相关基因中增加了纤维束内连续信号。这些发现为将MRI-转录组分析从空间相关性扩展到显式基因表达预测建立了概念验证。

## Abstract
Spatial transcriptomics maps gene expression across intact tissue sections but requires destructive processing. Estimating these maps from magnetic resonance imaging (MRI) could provide non-invasive molecular information, yet direct spatial prediction remains largely untested. Here, we show that six population-averaged MRI contrasts predict spatial gene-expression maps in an adult male mouse brain aligned to a common anatomical coordinate framework. We trained 2.5D U-Nets on one hemisphere outside reserved coronal slabs and evaluated them on the reserved slabs of the opposite hemisphere, excluding both test slabs and their mirror counterparts from training. Across 20 MRI-associated genes, a five-network ensemble achieved mean Pearson r=0.757 (mean R2=0.568); across all 500 measured genes, single-gene networks achieved mean r=0.473 (mean R2=0.222), substantially outperforming linear baselines with local texture features. Benchmarking against a fine anatomical region-mean reference showed that while regional anatomy accounts for much gray-matter accuracy, MRI adds continuous within-tract signal across white-matter-associated genes. These findings establish a proof of concept for extending MRI-transcriptomic analysis from spatial correlations to explicit gene-expression prediction.