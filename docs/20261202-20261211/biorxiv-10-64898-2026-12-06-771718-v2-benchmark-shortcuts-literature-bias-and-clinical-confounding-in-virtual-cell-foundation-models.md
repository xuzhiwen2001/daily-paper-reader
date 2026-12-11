---
title: "Benchmark Shortcuts, Literature Bias, and Clinical Confounding in Virtual-Cell Foundation Models"
title_zh: 虚拟细胞基础模型中的基准捷径、文献偏倚与临床混杂
authors: "Rocha-Gomes, J."
date: 2026-12-10
pdf: "https://www.biorxiv.org/content/10.64898/2026.12.06.771718v2.full.pdf"
tags: ["query:virtual-cell"]
score: 9.0
evidence: 对虚拟细胞基础模型预测扰动诱导基因表达的取证式审计
tldr: "虚拟细胞基础模型 CellGemma 声称能预测扰动响应并指导 CAR-T 联合用药，但其评测可信度存疑。作者整合已发表表格、13 个解码器、知识图谱、TISCH2 队列、284 万差异表达检验和 1,250 余次 GPU 评测开展四支柱审计。结果显示性能增益主要来自基准配方捷径和非架构先验，知识图谱受文献偏倚，临床先验受祖源与患者泄漏混杂。研究强调虚拟细胞预测进入实验或临床前必须设置生物学与统计验证闸门。"
source: biorxiv
selection_source: fresh_fetch
motivation: CellGemma 等虚拟细胞模型宣称可预测药物与基因扰动，但基准捷径、文献偏倚和临床混杂可能夸大其泛化与转化价值。
method: "作者对 CellGemma 做四支柱取证审计，覆盖 13 个解码器、29.3 万知识图谱边、TISCH2 队列、284 万差异表达检验和 1,250 余次 GPU 评测。"
result: "关键结果：79.39% 增益来自配方不对称，93.39% 知识图谱边依赖文本挖掘，临床先验因祖源偏倚和患者泄漏而失效。"
conclusion: 虚拟细胞预测在指导实验或临床决策前，必须加入轻量级生物学与统计验证闸门，以识别基准捷径、文献偏倚和临床混杂。
---

## 摘要
大规模“虚拟细胞”基础模型旨在预测人类细胞在药物、遗传扰动和免疫信号作用下如何改变基因表达，为在昂贵的湿实验筛选之前优先选择候选提供潜在途径。CellGemma（google/cellgemma-e4b；总参数8.45B/激活参数4.5B）是这一方法的代表，报告在32个扰动基准上相较统计和图基线取得显著提升（归一化恢复率0.489，而Mean Shift为0.327），并提名小分子使甲状腺癌细胞对嵌合抗原受体（CAR）T细胞疗法敏感。在此，我们呈现一项综合性的四支柱法证审计，涵盖CellGemma已发表表格、13个官方表达解码器检查点、293,630个知识图谱（KG）交互、61-195个训练细胞系、全部20个TISCH2肿瘤队列、284万次实验差异表达检验、超过1,250次实时4位GPU评估，以及原代人数据集（GSE162632、GSE96583、GSE346114和Human Protein Atlas v24）。第一，在已发表消融实验的30种设置交集上，非架构性公式不对称（提供划分特异性平均响应先验，加上未向基线提供的50:1非对称过度预测收缩（alpha = 50））占CellGemma相对于直接多层模型增益的79.39%（70.9%来自先验，8.5%来自收缩），剩余20.61%归因于4.5B主干和KG文本。在13个对照不相交划分上的416个析因模型中，残差条件化解释划分内方差的35.42%（p = 2.00e-49），而架构为6.45%；同时，对弱扰动进行预过滤（W >= 3.0-4.2）会使1,151个真正惰性扰动上的假阳性差异表达基因（FP-DEGs）膨胀12.4倍至52.66倍（在闭式双线性基线Rhaister+上为50.74对0.96；在K562敲低上，实时4位CellGemma调用为50.38对30.62个惰性FP-DEGs，并且其归一化恢复率以0.3868对0.4021落后于其自身的零LLM官方先验）。第二，93.39%的提示KG边依赖PubMed文本挖掘（49.0%没有物理蛋白相互作用证据，54.63%仅通过文本挖掘才达到阈值，11.08%仅使用文本挖掘），在研究充分的枢纽基因（r = 0.457）与研究不足的“暗基因组”基因（r = 0.178）之间造成2.57倍泛化悬崖。重建人类单蛋白ChEMBL v37结合数据后，可将CellGemma的药物重定位命中解析为剂量递增的多靶点性（0.05 μM时9.58个靶点至10 μM时55.67个靶点）、激动剂与敲低之间的符号反转以及脱落酶稳定化；而ENCODE SCREEN v4和AlphaGenome 1-Mb模型（ROC-AUC = 0.8992）揭示6.99倍核染色质屏障（将闭合位点假阳性降低88.48%）。第三，训练暴露为81.97%-86.12%欧洲血统癌症细胞系（AMR/SAS为0%），74.8%的临床TISCH2训练细胞将肿瘤与邻近肺组织或离体输注袋配对，而非纵向活检，跨划分患者泄漏影响40.3%的留出鳞状细胞癌细胞，导致交付的临床先验表现差于假设零细胞变化（W1 = 17.226对16.941）；供体基线校准（EquiCalib）恢复临床同等性，并将原发非洲血统病毒RMSE降至0.3423。第四，GPNMB耐药TPC-1细胞高度共表达检查点与抗凋亡逃逸轴（PVR 116.8、BCL2L1 95.3、ADAM10 75.4、TIMP3 0.0 TPM），而健康屏障髓系细胞和心肌细胞表达大量基础GPNMB（重要器官风险2.072）。这些发现表明，在虚拟细胞预测指导实验室或临床决策之前，轻量级生物学与统计学验证关口为何至关重要。

## Abstract
Large-scale "virtual cell" foundation models seek to forecast how human cells alter gene expression in response to drugs, genetic perturbations, and immune signals, offering a potential route to prioritize candidates before costly wet-lab screening. CellGemma (google/cellgemma-e4b; 8.45B total / 4.5B active parameters) exemplifies this approach, reporting substantial gains over statistical and graph baselines across 32 perturbation benchmarks (Normalized Recovery 0.489 versus 0.327 for Mean Shift) and nominating small molecules to sensitize thyroid cancer cells to chimeric antigen receptor (CAR) T-cell therapy. Here we present an integrated four-pillar forensic audit spanning CellGemma's published tables, 13 official expression-decoder checkpoints, 293,630 knowledge-graph (KG) interactions, 61-195 training cell lines, all 20 TISCH2 oncology cohorts, 2.84 million experimental differential expression tests, over 1,250 live 4-bit GPU evaluations, and primary human datasets (GSE162632, GSE96583, GSE346114, and Human Protein Atlas v24). First, across the 30-setting intersection of published ablations, non-architectural formulation asymmetry (providing split-specific average response priors plus 50:1 asymmetric overprediction shrinkage (alpha = 50) withheld from baselines) accounts for 79.39% (70.9% prior plus 8.5% shrinkage) of CellGemma's gain over direct multilayers, leaving 20.61% to the 4.5B backbone and KG text. Across 416 factorial models on 13 control-disjoint splits, residual conditioning explains 35.42% of within-split variance (p = 2.00e-49) versus 6.45% for architecture, while pre-filtering weak perturbations (W >= 3.0-4.2) inflates false-positive differentially expressed genes (FP-DEGs) 12.4x-52.66x on 1,151 truly inert perturbations (50.74 vs. 0.96 on a closed-form bilinear baseline, Rhaister+; live 4-bit CellGemma calls 50.38 vs. 30.62 inert FP-DEGs on K562 knockdowns and trails its own zero-LLM official prior at 0.3868 vs. 0.4021 Normalized Recovery). Second, 93.39% of prompt KG edges rely on PubMed text mining (49.0% have zero physical protein-interaction evidence, 54.63% clear cutoff only via text mining, and 11.08% use text mining alone), creating a 2.57-fold generalization cliff between well-studied hubs (r = 0.457) and understudied "dark genome" genes (r = 0.178). Reconstructing human single-protein ChEMBL v37 binding resolves CellGemma's drug-repurposing hits through dose-escalating promiscuity (9.58 targets at 0.05 uM to 55.67 at 10 uM), agonist-vs.-knockdown sign inversions, and sheddase stabilization, while ENCODE SCREEN v4 and AlphaGenome 1-Mb models (ROC-AUC = 0.8992) reveal a 6.99-fold nuclear chromatin barrier (cutting closed-locus false positives by 88.48%). Third, training exposure is 81.97%-86.12% European-ancestry cancer lines (0% AMR/SAS), 74.8% of clinical TISCH2 training cells pair tumors against adjacent lung or ex vivo infusion bags rather than longitudinal biopsies, and cross-split patient leakage affects 40.3% of held-out squamous-cell carcinoma cells, causing the shipped clinical prior to perform worse than assuming zero cellular change (W1 = 17.226 vs. 16.941); donor-baseline calibration (EquiCalib) restores clinical parity and lowers primary African-ancestry viral RMSE to 0.3423. Fourth, GPNMB-resistant TPC-1 cells highly co-express checkpoint and anti-apoptotic escape axes (PVR 116.8, BCL2L1 95.3, ADAM10 75.4, TIMP3 0.0 TPM), while healthy barrier myeloid cells and cardiomyocytes express substantial basal GPNMB (vital-organ hazard 2.072). These findings show why lightweight biological and statistical verification gates are essential before virtual-cell predictions guide laboratory or clinical decisions.

---

## 论文详细总结（自动生成）

# 论文结构化总结

## 1. 核心问题与整体含义

- **研究背景**：以 CellGemma 为代表的“虚拟细胞”基础模型，试图根据药物、基因扰动或免疫信号预测细胞转录组响应，从而在湿实验前筛选候选药物或靶点。CellGemma 报告在 32 个扰动基准上显著优于 Mean Shift、GEARS、scGPT 等基线，并提名小分子增强甲状腺癌对 anti-GPNMB CAR-T 的敏感性。
- **核心问题**：论文质疑这类模型的基准优势是否真实反映因果泛化能力，还是来自基准配方、质量控制、知识图谱文献偏倚、临床队列混杂和靶点安全性评估缺失。
- **整体含义**：虚拟细胞模型在进入实验室或临床决策前，需要轻量级但严格的生物学与统计学“验证闸门”；否则高基准分数可能掩盖系统性失败模式，如对惰性扰动误报、对研究不足基因失效、药物机制符号反转、临床先验不如“零变化”基线、忽略健康器官抗原表达等。

## 2. 方法论：四支柱取证审计

论文不重新训练或修改 CellGemma 的 4.5B 权重，而是对已发布表格、检查点、知识图谱、临床队列和原代人类数据做端到端审计，并提出若干轻量验证工具。

- **支柱一：基准配方与 QC 幸存者偏倚审计**
  - 在已发表消融的 **30 个精确匹配设置**中分解归一化恢复率增益，比较 MLP Direct、MLP Residual、CellGemma（α=1/50）等。
  - 核心机制：CellGemma 预测的是相对划分级平均响应先验 Δ 的**残差**，并使用 **50:1 非对称过度预测收缩**（α=50），而多数基线直接预测原始表达变化（Δ=0，α=1）。
  - 非对称损失可写为：若预测变化幅度超过真实变化，则权重为 α；否则权重为 1。模型输出形式为 \(\hat y_g=\max(0,x_g+\Delta_g+\hat r_g)\)。
  - 构建 **4×2×4×13=416 个析因模型**，覆盖 Direct/Residual 目标与 α∈{1,5,20,50}，在 13 个三路控制不相交划分上做 Type II ANOVA，分离残差先验、架构和交互效应。
  - 审计预过滤阈值 \(W\ge3.0\text{–}4.2\) 对 **1,151 个真正惰性扰动**的假阳性 DEG 影响；并用 4-bit CellGemma 在 24 个 K562 敲低上做 live 评估。
- **支柱二：知识图谱、药物多靶点与染色质门控**
  - 解析 CellGemma 提示用知识图谱文件：19,881 个基因、293,630 条边，按 STRING v12 通道拆分为文本挖掘、共表达、物理 PPI 等。
  - 用 NCBI gene2pubmed 引用十分位分析“暗基因组”与高研究枢纽的泛化悬崖；做 target-disjoint 交叉验证和 16 个基因的 live KG prompt 消融。
  - 反演 CellGemma 的 harmonic rank concordance 评分，并用 ChEMBL v37 严格人类单蛋白结合数据重建药物–靶点关系；用 Hill 占据率 \(\theta=[D]/([D]+K_{\text{eff}})\) 评估 0.05–10 μM 下的多靶点扩张。
  - 用 ENCODE SCREEN v4、AlphaGenome 1-Mb 模型和 UniBind/JASPAR 评估启动子染色质可及性；训练 **PolyChrom-Gate** 逻辑回归门控闭合染色质假阳性。
- **支柱三：祖源 census、TISCH2 临床审计与 EquiCalib 校准**
  - 用 Cellosaurus v50 与 DepMap SNP 祖源推断审计 61–195 个训练细胞系及 Tahoe-100M 细胞量加权祖源。
  - 逐样本解析 20 个 TISCH2 队列，将临床配对分为 Class I 纵向活检、Class II 非配对肿瘤、Class III 邻近肺组织或离体输注袋替代物，并检查跨划分患者泄漏。
  - 提出 **ClinPerturb-Clean** 排除混杂替代物；提出 **EquiCalib**：基于供体未扰动基线免疫 tone、线性基线校准和 Empirical Bayes 收缩，并纳入 GTEx V10 cis-eQTL 方差与 gnomAD v4 AFR–EUR \(F_{ST}\)。
- **支柱四：CAR-T 逃逸轴与健康器官安全性门控**
  - 联合 GSE346114 甲状腺癌细胞系 RNA-seq 与 HPA v24 健康单细胞表达，评估 GPNMB 抗原、ADAM10/TIMP3 脱落平衡、BCL2L1/MCL1 抗凋亡、PVR 检查点配体及健康组织基础表达。
  - 构建“重要器官风险”评分，比较 GPNMB 与 MSLN、ERBB2 等 CAR-T 靶点。

## 3. 实验设计与 Benchmark

- **主要数据集/场景**：
  - 五个单细胞扰动筛选：Dong PBMC、Kang PBMC、Norman CRISPRa、Replogle K562、SciPlex 3；共 13 个三路控制不相交划分、2,952 个条件、17,706 个 pseudobulk。
  - CellGemma 已发表 32 个基准设置及 30 个匹配消融交集；13 个官方 ExpressionDecoder 检查点。
  - 1,151 个零 DEG 惰性扰动；24 个分层 K562 敲低（8 惰性、8 中等、8 强）。
  - 知识图谱：19,881 基因、293,630 条边；Replogle K562 与 Norman K562 target-disjoint 验证。
  - 药物数据：19,880 个敲低与 1,284 个药物评分反演；24 个参考化合物及 10 个 Table A.21 候选的 ChEMBL v37 单蛋白结合。
  - 染色质：2,836,638 个差异表达检验；59 个 SMILES/target-disjoint 测试组、987,384 个留出检验。
  - 临床/人群：全部 20 个 TISCH2 肿瘤队列；GSE162632（45 AFR、44 EUR H1N1 供体）；GSE96583（57 个 donor–lineage IFN-β 条件）；ClinPerturb-Clean 的 66 个条件；198 条件×5 rollout 的 4-bit CellGemma 评估。
  - 转化：GSE346114 的 TPC-1、B-CPAP、IHH-4、FTC-133（每系 3 重复）；HPA v24 六种实体瘤 CAR-T 靶点。
- **Benchmark 指标**：
  - Normalized Recovery、Pearson Δ、惰性扰动上的 FP-DEG 数、Top-20 DEG 的 1-Wasserstein 距离 \(W_1\)、ROC-AUC、PR-AUC、RMSE、Pearson 相关、ANOVA 方差解释比例等。
- **对比方法/基线**：
  - Mean Shift、TxPert、STATE-SE 600M、Tx1-3B、GEARS、MLP Direct、MLP Residual、C2S-Scale 27B、scGPT、CellGemma（α=1/50）、零 LLM 官方先验。
  - 审计中构建的紧凑基线：Rhaister+ 闭式双线性模型、MLP、GATv2-lite、GEARS-lite。
  - 临床/校准对照：Control Cell（预测零变化）、shipped TISCH2 prior、EquiCalib、PolyChrom-Gate。

## 4. 资源与算力

- 文中明确提到本地 `google/cellgemma-e4b` 评估在 **8 GB VRAM GPU** 上以 **bitsandbytes 4-bit NF4 双量化**、bfloat16 计算执行，并用 host-pinned CPU slice streaming 处理 6.07 GB Per-Layer Embedding 表。
- 进行了 **超过 1,250 次 live 4-bit GPU 评估**；24 个 K562 敲低使用 10 rollouts、`max_new_tokens=1,024`、温度 0.7；更广泛的 198 条件×5 rollout 使用 `max_new_tokens=128`。
- **未明确报告**：GPU 具体型号、GPU 数量、总训练/推理时长、能耗；416 个紧凑析因模型的训练算力也未量化。
- 重要限制：作者**没有重新训练或微调 CellGemma 4.5B 权重**；主要归因来自已发表 bfloat16 表格和公开权重检查，局部 live 实验在固定 4-bit 权重上隔离先验与 prompt 效应。

## 5. 实验数量与充分性

- **实验规模较大且多支柱
