---
title: "RescueNet: A Forward-Consistent Single-Cell Framework for Alzheimers Disease Drug Repurposing"
title_zh: RescueNet：一种用于阿尔茨海默病药物重定位的前向一致性单细胞框架
authors: "Li, Z., Huang, Y."
date: 2026-12-11
pdf: "https://www.biorxiv.org/content/10.64898/2026.12.04.771423v1.full.pdf"
tags: ["query:virtual-cell"]
score: 7.0
evidence: 单细胞疾病建模与化合物转录逆转的药物重定位框架
tldr: 单细胞脑图谱为AD药物重定位提供三步链，但纯预测分类器可能给相关噪声基因赋予符号反转权重，误判有害化合物。RescueNet以“前向一致性”四阶段框架约束基因权重符号与疾病表达变化一致，结合Geneformer建模、跨细胞类型归因与扰动翻译。结果跨队列AUROC达0.842/0.801，基因排序可重复性提升2.6倍，EHR风险分离AUROC由0.46升至0.67。该框架提升AD重定位可靠性并优于官方CMap。
source: biorxiv
selection_source: fresh_fetch
motivation: 现有基于单细胞转录组的AD药物重定位依赖分类器权重，但预测性权重可能因相关噪声而符号反转，导致有害化合物被误判为候选。
method: RescueNet四阶段框架：池化APOE4计数建模疾病，用Geneformer预测严重度做跨细胞类型归因并施加符号一致性过滤，将化合物签名翻译到神经与胶质瘤细胞，再做多终点评估。
result: 疾病建模AUROC达0.842/0.801；基因排序可重复性提升2.6倍；EHR风险分离AUROC由0.46升至0.67，90个匹配药物上0.67高于CMap的0.55。
conclusion: 前向一致性可校正基因权重符号，使无临床结局训练的重定位评估更可靠，并达到直接EHR模型水平。
---

## 摘要
单细胞脑图谱可通过三步链实现阿尔茨海默病（AD）药物重定位：从供体转录组建模疾病，提取基因水平权重作为疾病特征签名，并搜索其转录效应可逆转该签名的化合物。然而，仅以预测为目标训练的分类器可能给仅用于抵消相关噪声的基因赋予大幅、符号反转的权重，从而使有害化合物看起来像治疗候选药物。我们提出RescueNet，一个基于前向一致性的四阶段框架：仅当某基因权重的符号与该基因表达随疾病实际变化的方向一致时，才保留该权重。在阶段1（疾病建模）中，合并所有基因型并以APOE4等位基因计数作为输入，达到0.842的交叉验证AUROC和0.801的留出队列AUROC（与Geneformer V2嵌入结合时分别为0.838和0.793；该嵌入在留出队列APOE4携带者迁移中表现最佳，为0.762）。在阶段2（基因归因）中，基于Geneformer在其余细胞类型中预测的疾病严重程度来估计每种细胞类型的基因权重，使基因排序在不同队列间的可重复性提高2.6倍（Spearman 0.564 vs. 0.221），而符号一致性过滤器可校正基于诊断和神经病理学训练的12网络集成模型的输入梯度。在阶段3（扰动翻译）中，在评分前将化合物特征签名从癌细胞系映射到神经细胞和胶质肉瘤细胞，相比直接迁移，与实测响应的一致性提高1.42–2.15倍。在阶段4（多终点评估）中，在训练期间不使用临床结局的情况下，符号一致性过滤将与电子健康记录（EHR）衍生的AD风险相对应的保护性药物与风险相关药物的区分能力从0.46 AUROC提升至0.67（p=0.003），与直接基于EHR结局训练的模型（0.666–0.682）相当，并优于官方CMap（在90种匹配药物上为0.67 vs. 0.55）。

## Abstract
Single-cell brain atlases enable Alzheimer's disease (AD) drug repurposing through a three-step chain: model disease from donor transcriptomes, extract gene-level weights as a disease signature, and search for compounds whose transcriptional effects reverse it. However, classifiers trained purely for prediction can assign large, sign-inverted weights to genes that merely cancel correlated noise, making a harmful compound look like a therapeutic candidate. We present RescueNet, a four-stage framework built on forward consistency: a gene's weight is retained only when its sign agrees with how that gene's expression actually changes with disease. In Stage 1 (disease modeling), pooling all genotypes with APOE4 allele count as an input reaches 0.842 cross-validated and 0.801 held-out-cohort AUROC (0.838 and 0.793 when combined with Geneformer V2 embeddings, which lead held-out-cohort APOE4-carrier transfer at 0.762). In Stage 2 (gene attribution), estimating each cell type's gene weights from Geneformer-predicted disease severity in the remaining cell types makes gene rankings 2.6 more reproducible across cohorts (Spearman 0.564 vs. 0.221), while a sign-agreement filter corrects the input gradients of a 12-network ensemble trained on diagnosis and neuropathology. In Stage 3 (perturbation translation), mapping compound signatures from cancer cell lines to neural and gliosarcoma cells before scoring improves agreement with measured responses 1.42-2.15x over direct transfer. In Stage 4 (multi-endpoint evaluation), without using clinical outcomes during training, sign-agreement filtering lifts separation of protective from risk-associated drugs against electronic health record (EHR)-derived AD risk from 0.46 to 0.67 AUROC (p=0.003), matching models trained directly on EHR outcomes (0.666-0.682) and scoring above official CMap (0.67 vs. 0.55 on 90 matched drugs).