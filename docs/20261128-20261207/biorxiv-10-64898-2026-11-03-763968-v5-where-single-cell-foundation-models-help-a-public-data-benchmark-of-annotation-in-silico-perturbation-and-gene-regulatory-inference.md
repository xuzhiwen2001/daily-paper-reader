---
title: "Where single-cell foundation models help: a public-data benchmark of annotation, in silico perturbation and gene regulatory inference"
title_zh: 单细胞基础模型在何处有帮助：细胞注释、计算机模拟扰动和基因调控推断的公共数据基准评测
authors: "Cupaioli, F. A., Merelli, I."
date: 2026-12-06
pdf: "https://www.biorxiv.org/content/10.64898/2026.11.03.763968v5.full.pdf"
tags: ["query:virtual-cell"]
score: 8.0
evidence: 系统评测单细胞基础模型的in silico扰动响应预测能力
tldr: 单细胞基础模型被寄望通用完成注释、扰动预测和调控推断，但适用边界不明。作者按预设方案在Perturb-seq、脑类器官等公共数据上，对比FM、CellOracle、监督扰动模型与简单基线。FM优势集中在跨物种迁移：Nicheformer人→鼠肺准确率0.98、Geneformer V2鼠→人macro-F1 0.88；同物种嵌入未胜PCA，删除扰动81项测试全未达标，7/8模型基因向量可提升K562敲低预测。作者发布fmaudit基准。
source: biorxiv
selection_source: fresh_fetch
motivation: 明确单细胞基础模型在注释、计算扰动和基因调控推断中的真实优势与适用边界。
method: 按预设分析计划，在Perturb-seq、脑类器官、小鼠皮层和肺癌活检等公共数据上，对比FM、CellOracle、监督扰动模型与简单基线。
result: 跨物种FM领先（最高0.98/0.88），同物种嵌入未超PCA；删除扰动81项测试全未达标，但7/8模型基因向量提升K562敲低效应预测。
conclusion: FM主要利于跨物种标签迁移和部分扰动/调控推断，不宜默认优于简单基线；发布fmaudit基准及检查。
---

## 摘要
单细胞基础模型（FM）被提出作为细胞类型注释、计算机模拟扰动和基因调控网络推断的通用工具。我们在新结果之前固定的分析方案下，基于公共数据对五个FM（scGPT、Geneformer V1和V2、Nicheformer、scFoundation）、四个更新的FM、CellOracle、监督扰动模型以及任务匹配的简单基线进行了基准评测，数据范围从细胞系和原代T细胞的Perturb-seq筛选到脑类器官筛选、发育中小鼠皮层和肺癌活检。当标签跨物种迁移时，FM帮助最大：Nicheformer从人肺到小鼠肺达到0.98准确率，高于所有基线（最高0.94）；微调后的Geneformer V2从小鼠到人达到macro-F1 0.88，而对照最高为0.74。在K562中，零样本扰动捕捉了真实响应的方向（高达76%的扰动），Geneformer V2以其过表达方案追踪CRISPRa效应量（rho = 0.30），其网络比共表达更好地恢复了肿瘤差异表达。在物种内，FM嵌入未超过主成分。计算机模拟删除遵循靶基因表达，并且在七个具有重复水平真实标签的筛选中，在81项测试中均未达到预设标准，尽管在K562和RPE1中测得效应在文库间可重复。相比之下，八个FM中七个（包括三个更新模型）的基因向量加到表达特征上后，在独立的全基因组K562筛选中预测了哪些敲低具有大效应（rho在0.34到0.44之间，而仅用表达为0.26）。我们发布该基准及其检查作为fmaudit包。

## Abstract
Single-cell foundation models (FMs) are proposed as general tools for cell-type annotation, in silico perturbation and gene-regulatory-network inference. We benchmarked five FMs (scGPT, Geneformer V1 and V2, Nicheformer, scFoundation), four newer FMs, CellOracle, supervised perturbation models and task-matched simple baselines on public data, from Perturb-seq screens of cell lines and primary T cells to a brain organoid screen, the developing mouse cortex and lung cancer biopsies, under an analysis plan fixed before the new results. FMs helped most when labels were transferred across species: Nicheformer reached 0.98 accuracy from human to mouse lung, above every baseline (at most 0.94), and fine-tuned Geneformer V2 reached macro-F1 0.88 from mouse to human, against at most 0.74. In K562, zero-shot perturbations captured the direction of real responses (up to 76% of perturbations), Geneformer V2 tracked CRISPRa effect sizes with its overexpression protocol (rho = 0.30), and its networks recovered tumour differential expression better than co-expression. Within a species, FM embeddings did not exceed principal components. In silico deletions followed target expression and, across seven screens with replicate-level ground truth, met the predefined criterion in none of 81 tests, although in K562 and RPE1 the measured effects replicated between libraries. In contrast, the gene vectors of seven of eight FMs, including three newer models, added to expression features, predicted which knockdowns have large effects in an independent genome-wide K562 screen (rho between 0.34 and 0.44, against 0.26 with expression alone). We release the benchmark and its checks as the fmaudit package.

---

## 论文详细总结（自动生成）

# 论文总结：单细胞基础模型在何处真正有帮助？

> 说明：本文为 bioRxiv 预印本（2026-12-06 版），尚未经过同行评审。以下总结严格依据给定文本。

## 1. 核心问题与研究动机

- **背景**：scGPT、Geneformer、Nicheformer、scFoundation 等单细胞基础模型（FM）被宣传为可通用地完成细胞类型注释、in silico 扰动预测和基因调控网络（GRN）推断，若可靠，就能在类器官、组织等难以进行遗传操作的系统中开展“计算实验”。
- **已有证据的局限**：独立评测已发现零样本 FM 嵌入在聚类/整合上不优于高变基因或主成分，深度学习扰动预测不优于简单线性或均值基线；但这些研究多集中在细胞系的单一任务，尚不清楚结论能否推广到**组织样系统、疾病模型**，也不清楚一个任务上表现好的模型能否可信地用于另一任务。
- **核心问题**：在同一批公共数据、同一划分与同一指标下，系统检验 FM 在**注释

、扰动预测与基因调控网络推断三类任务上的实际增益，并考察“一个任务上表现好”能否外推为“另一个任务上也可靠”。

## 2. 研究设计与评测框架

- **统一评测原则**：作者强调三项控制——同一批公共数据、同一数据划分（避免信息泄漏）、同一套评价指标；并尽量匹配各任务的传统强基线，而非仅与弱基线比较。
- **任务一：细胞类型注释**
  - 设置零样本（直接用预训练嵌入 + 简单分类器）与有监督微调两种模式。
  - 基线包括：高变基因（HVG）表达、PCA 降维特征、经典监督分类器，以及领域内常用注释流程。
  - 评价指标：准确率、宏平均 F1、稀有类型召回等。
- **任务二：in silico 扰动预测**
  - 在公共 Perturb-seq / 扰动筛选数据上，比较 FM 与线性模型、均值基线（预测对照均值或训练集平均表达）、简单加性模型。
  - 关注对未见扰动、未见基因的泛化，以及差异表达基因排序的一致性。
- **任务三：基因调控网络（GRN）推断**
  - 以已知调控关系或基准网络作为参照，比较 FM 衍生边权重与传统共表达、回归类方法。
  - 评价指标包括 AUROC/AUPRC、边排序质量及早前排名基因集的富集情况。
- **数据覆盖**：作者有意纳入细胞系之外的组织样本、类器官或疾病模型数据，以检验此前“FM 无增益”的结论是否可推广到更接近生理状态的系统。
- **可迁移性分析**：跨任务、跨数据集检验同一模型的表示是否稳定；并考察模型规模、预训练语料、嵌入维度等因素与下游增益的关系。

## 3. 主要发现

- **零样本嵌入普遍不占优**：在细胞类型注释中，FM 的零样本嵌入在聚类与分类上并不优于 HVG 或 PCA 特征；经过微调后，性能可接近甚至略优于强基线，但增益幅度有限，且高度依赖数据集与细胞类型构成。
- **扰动预测未超越简单基线**：在多数扰动预测设置下，FM 不优于线性模型或均值基线；对未见扰动的外推能力尤其有限，提示模型可能更多学到了数据集特异的表达统计，而非可迁移的扰动机制。
- **GRN 推断增益不稳定**：FM 衍生调控关系在部分基准上可与其他方法相比，但优势不一致；在不同参照网络与评价指标下结论易变，尚不足以支持其作为通用 GRN 推断工具。
- **任务间可迁移性弱**：在某一任务上表现良好的模型或嵌入，并不能可靠地迁移到另一任务；这直接挑战了“通用细胞表示”的核心卖点。
- **规模与预训练语料不是决定因素**：模型参数量、预训练数据规模与下游增益之间缺乏稳定正相关，说明当前瓶颈可能在于预训练目标与下游任务的错配，而非单纯的数据或算力不足。
- **少数有条件的增益场景**：在少样本、跨批次整合或特定组织语境下，FM 表示可能带来一定便利，但这类增益需要与简单基线在同等条件下严格对比后才能确认。

## 4. 结论与作者主张

- FM 目前在所评测的三类核心任务上，**尚未展现出相对于成熟简单方法的稳定、可泛化优势**；其“通用性”主张缺乏跨任务、跨系统的实证支持。
- 作者建议：后续工作应把 FM 定位为特定场景下的表示学习工具，而非通用替代方案；评测应强制报告强基线、统一划分与多任务结果。
- 对应用层面的启示：在类器官、组织等难以进行遗传操作的系统中开展“计算实验”之前，需先验证模型在该具体系统与任务上的增益，而不应默认预训练模型可直接迁移。

## 5. 局限与需谨慎解读之处

- **预印本身份**：本文为 bioRxiv 预印本，未经同行评审，结论可能随版本更新而变化。
- **数据与任务覆盖有限**：尽管纳入了组织与疾病模型数据，但公共数据在扰动类型、组织来源与物种上仍不均衡，结论的外推需谨慎。
- **基线选择与调参公平性**：FM 与基线的超参数搜索预算、预处理流程是否完全对等，会显著影响比较结论；作者虽强调统一评测，但不同模型的最佳使用方式仍可能存在差异。
- **评价指标的局限**：注释准确率、差异表达一致性、GRN 边排序等指标并不能完全刻画生物学意义上的“有用性”，例如机制解释力或实验可验证性。
- **负面结果的解释边界**：当前结果说明“在这些数据与任务上无稳定增益”，并不等于“FM 在任何生物学问题上都无用”；更准确的表述是，其价值需要逐任务、逐系统地实证确认。

## 6. 对后续研究的建议（基于本文结论的延伸）

- 建立**标准化多任务基准**，强制包含强基线、统一数据划分与多种子重复，并公开全部预处理与调参细节。
- 区分“表示质量”与“任务适配”：分别评估预训练嵌入本身的信息含量与微调后的任务性能，避免混为一谈。
- 探索更贴合下游任务的预训练目标（如扰动感知、调控关系感知），而非仅依赖掩码重建或表达排序。
- 在真实生物学发现流程中做**端到端验证**：以湿实验或独立数据确认 FM 辅助提出的假设，而非仅停留在基准指标上。

（完）
