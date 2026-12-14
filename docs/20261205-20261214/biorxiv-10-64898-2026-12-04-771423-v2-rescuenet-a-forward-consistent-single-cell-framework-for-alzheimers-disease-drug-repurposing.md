---
title: "RescueNet: A Forward-Consistent Single-Cell Framework for Alzheimers Disease Drug Repurposing"
title_zh: RescueNet：一种用于阿尔茨海默病药物重定位的前向一致性单细胞框架
authors: "Li, Z., Huang, Y."
date: 2026-12-13
pdf: "https://www.biorxiv.org/content/10.64898/2026.12.04.771423v2.full.pdf"
tags: ["query:virtual-cell"]
score: 6.0
evidence: 基于单细胞转录组为疾病匹配可逆转其表达特征的化合物
tldr: 单细胞脑图谱可用于AD药物重定位，但预测型分类器可能给相关噪声基因分配反向权重，从而误判有害化合物。RescueNet以“前向一致性”为核心，仅当基因权重的符号与该基因的疾病表达变化一致时才保留，并串联疾病建模、基因归因、扰动翻译与多终点评估四阶段。该方法提升了跨队列基因排序的可复现性，在EHR AD风险上把保护性药物与风险药物的区分AUROC从0.46提高到0.67，且无需临床结局训练。其贡献在于减少符号反转导致的假阳性候选，为单细胞药物重定位提供更稳健框架。
source: biorxiv
selection_source: fresh_fetch
motivation: 单细胞药物重定位依赖疾病签名反向匹配，但纯预测模型可能给相关噪声基因赋予大而反号的权重，使有害药物看似有效。
method: RescueNet分四阶段：疾病建模、基因归因、扰动翻译、多终点评估；核心是仅保留与疾病表达变化同号的基因权重，并用Geneformer预测严重度及符号一致性过滤。
result: 疾病建模交叉验证/留出队列AUROC为0.842/0.801；基因排序跨队列Spearman从0.221升至0.564；EHR风险药物区分AUROC由0.46升至0.67。
conclusion: 前向一致性可纠正基因权重符号反转，提升跨队列稳健性与药物筛选准确度，为AD单细胞重定位提供可解释且少依赖临床结局的框架。
---

## 摘要
单细胞脑图谱可通过三步链条实现阿尔茨海默病（AD）药物重定位：从供体转录组对疾病建模，提取基因水平权重作为疾病特征签名，并搜索其转录效应可逆转该签名的化合物。然而，仅以预测为目标训练的分类器可能给那些仅仅抵消相关噪声的基因赋予很大的、符号相反的权重，使有害化合物看起来像治疗候选物。我们提出 RescueNet，一个基于前向一致性的四阶段框架：只有当基因权重的符号与该基因表达随疾病的实际变化方向一致时，才保留该权重。在第1阶段（疾病建模）中，汇总所有基因型并将 APOE4 等位基因计数作为输入，达到交叉验证 AUROC 0.842 和留出队列 AUROC 0.801（与 Geneformer V2 嵌入结合时分别为 0.838 和 0.793；Geneformer V2 嵌入在留出队列的 APOE4 携带者迁移中领先，达到 0.762）。在第2阶段（基因归因）中，利用 Geneformer 预测的其余细胞类型中的疾病严重程度来估计每种细胞类型的基因权重，使基因排序在队列间的可重复性提高 2.6 倍（Spearman 0.564 对 0.221），同时符号一致性过滤器校正了在诊断和神经病理学上训练的 12 网络集成模型的输入梯度。在第3阶段（扰动迁移）中，在评分前将化合物特征签名从癌细胞系映射到神经细胞和胶质肉瘤细胞，使与实测反应的一致性较直接迁移提高 1.42–2.15 倍。在第4阶段（多终点评估）中，训练中不使用临床结局，符号一致性过滤将根据电子健康记录（EHR）衍生的 AD 风险区分保护性药物与风险相关药物的 AUROC 从 0.46 提升至 0.67（p=0.003），与直接在 EHR 结局上训练的模型（0.666–0.682）相当，并高于官方 CMap（在 90 种匹配药物上为 0.67 对 0.55）。

## Abstract
Single-cell brain atlases enable Alzheimer's disease (AD) drug repurposing through a three-step chain: model disease from donor transcriptomes, extract gene-level weights as a disease signature, and search for compounds whose transcriptional effects reverse it. However, classifiers trained purely for prediction can assign large, sign-inverted weights to genes that merely cancel correlated noise, making a harmful compound look like a therapeutic candidate. We present RescueNet, a four-stage framework built on forward consistency: a gene's weight is retained only when its sign agrees with how that gene's expression actually changes with disease. In Stage 1 (disease modeling), pooling all genotypes with APOE4 allele count as an input reaches 0.842 cross-validated and 0.801 held-out-cohort AUROC (0.838 and 0.793 when combined with Geneformer V2 embeddings, which lead held-out-cohort APOE4-carrier transfer at 0.762). In Stage 2 (gene attribution), estimating each cell type's gene weights from Geneformer-predicted disease severity in the remaining cell types makes gene rankings 2.6 more reproducible across cohorts (Spearman 0.564 vs. 0.221), while a sign-agreement filter corrects the input gradients of a 12-network ensemble trained on diagnosis and neuropathology. In Stage 3 (perturbation translation), mapping compound signatures from cancer cell lines to neural and gliosarcoma cells before scoring improves agreement with measured responses 1.42-2.15x over direct transfer. In Stage 4 (multi-endpoint evaluation), without using clinical outcomes during training, sign-agreement filtering lifts separation of protective from risk-associated drugs against electronic health record (EHR)-derived AD risk from 0.46 to 0.67 AUROC (p=0.003), matching models trained directly on EHR outcomes (0.666-0.682) and scoring above official CMap (0.67 vs. 0.55 on 90 matched drugs).