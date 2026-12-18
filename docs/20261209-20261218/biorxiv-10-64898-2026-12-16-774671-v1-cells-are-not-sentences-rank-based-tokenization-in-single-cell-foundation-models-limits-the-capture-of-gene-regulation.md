---
title: "Cells are not sentences: rank-based tokenization in single-cell foundation models limits the capture of gene regulation"
title_zh: 细胞不是句子：单细胞基础模型中基于排序的分词限制了基因调控的捕获
authors: "Xue, Z., Gao, Y., Jia, Y., Casale, F. P., Theis, F. J., Wang, W., Kotlarz, D."
date: 2026-12-17
pdf: "https://www.biorxiv.org/content/10.64898/2026.12.16.774671v1.full.pdf"
tags: ["query:virtual-cell"]
score: 7.0
evidence: 分析单细胞基础模型在调控网络推断和扰动预测中的局限
tldr: 单细胞基础模型常把细胞视为按表达秩排序的基因序列，但其在调控网络推断和扰动预测上提升有限。研究区分基因共现与共变，比较秩标记化与表达感知模型在模拟和真实数据中的表现。结果显示秩模型主要学到排序共现而非调控共变，GRN恢复近随机，嵌入不优于PCA/共现，扰动预测也未超均值基线。表明需改进表达编码与训练目标。
source: biorxiv
selection_source: fresh_fetch
motivation: scFM在细胞分类等基准表现好，但在调控网络推断与扰动预测上提升有限，尚不清楚这是否源于预训练学到的基因关系。
method: 区分基因共现与共变，比较秩标记化与表达感知模型；用模拟GRN、真实ChIP-seq、T细胞CRISPRi及扰动响应预测评估。
result: 秩标记化模型对齐共现而非共变，GRN恢复近随机；嵌入与PCA/共现相当，T细胞状态变化不匹配CRISPRi效应，扰动预测未超均值基线。
conclusion: 秩训练强化共现却不捕捉调控共变；改进表达编码与训练目标是提升scFM调控推断和扰动预测的关键。
---

## 摘要
单细胞基础模型（scFMs）通过将细胞视为基因标记序列（通常按表达秩排序）来学习基因表达表征。这些模型在细胞类型分类基准中表现具有竞争力，但在调控网络推断和扰动预测方面，相对于更简单的方法往往仅带来有限提升。在此，我们探究这些局限是否与预训练期间学习到的基因关系有关。具体而言，我们区分共现（反映跨细胞共享的秩上下文）与共变（反映表达水平的协同变化）。两个基因在按表达排序的序列中可能占据相距较远的位置，却因调控相互作用而共变。因此，我们检验基于秩的模型学习哪些关系，以及这些模型表征是否提供超越这些统计关联的调控信息。在训练过程中，按秩分词的 transformer 将其基因几何结构与秩共现而非共变对齐，而基于表达的方法对齐得明显更好。在基因调控网络（GRN）推断评估中，按秩分词模型恢复模拟 GRN 的水平接近随机，而表达感知方法取得了更高的恢复率。在真实单细胞数据中，预训练嵌入恢复 ChIP-seq 相互作用的效果与图谱规模 PCA 和共现相当。在不同 T 细胞状态间，模型推导的基因相似性变化与 CRISPRi 效应变化几乎没有对应关系。在扰动响应预测中，其表征也未优于简单的均值基线，而外部基因知识带来了明显更大的增益。因此，捕获由排序衍生的关联并未转化为调控预测中实质性的额外性能提升。这些发现表明，按秩分词训练可以强化基因共现，却无法捕获由基因调控引起的共变。我们确定表达编码和训练目标是改进 scFMs 以用于调控推断和扰动预测的共同优先事项。我们的研究揭示了将语言模型形式适配到单细胞数据的一个局限。因此，朝向机制性细胞建模的进展，应通过替代编码方法是否能够捕获状态依赖的基因调控效应来评估，而不仅看其在细胞水平分类和迁移中的表现。

## Abstract
Single-cell foundation models (scFMs) learn representations of gene expression by treating cells as sequences of gene tokens, often ordered by expression rank. These models perform competitively in benchmarks of cell-type classification, yet they often provide limited improvements over simpler methods for regulatory network inference and perturbation prediction. Here we investigate whether these limitations relate to the gene relationships learned during pretraining. Specifically, we distinguish co-occurrence, reflecting shared rank contexts across cells, from co-variation, reflecting coordinated changes in expression levels. Two genes can occupy distant positions in expression-ranked sequences yet co-vary as a result of regulatory interactions. We thus test which relationships rank-based models learn and whether these model representations provide regulatory information beyond these statistical associations. During training, rank-tokenized transformers aligned their gene geometry with rank co-occurrence rather than co-variation, whereas expression-based approaches aligned substantially better. In GRN inference evaluation, rank-tokenized models recovered the simulated GRN at near-chance levels, while expression-aware approaches achieved higher recovery. In real single-cell data, pretrained embeddings recovered ChIP-seq interactions comparably to atlas-scale PCA and co-occurrence. Across T-cell states, changes in model-derived gene similarities showed little correspondence with changes in CRISPRi effects. Their representations also did not improve over a simple mean baseline in perturbation-response prediction, compared to substantially larger gains from external gene knowledge. Thus, capturing ranking-derived associations did not translate into substantial additional performance for regulatory prediction. These findings show that rank-tokenized training can reinforce gene co-occurrence without capturing co-variation caused by gene regulation. We identify expression encoding and training objectives as joint priorities for improving scFMs for regulatory inference and perturbation prediction. Our study exposes a limitation of adapting language-model formulations to single-cell data. Progress towards mechanistic cell modeling should therefore be assessed by whether alternative encoding approaches capture state-dependent gene regulatory effects, beyond their performance in cell-level classification and transfer.