---
title: "Benchmark Shortcuts, Literature Bias, and Clinical Confounding in Virtual-Cell Foundation Models"
title_zh: 虚拟细胞基础模型中的基准测试捷径、文献偏倚与临床混杂
authors: "Rocha-Gomes, J."
date: 2026-12-09
pdf: "https://www.biorxiv.org/content/10.64898/2026.12.06.771718v1.full.pdf"
tags: ["query:virtual-cell"]
score: 9.0
evidence: 审计面向药物与基因扰动的虚拟细胞基础模型
tldr: "虚拟细胞基础模型CellGemma宣称可预测扰动响应，但本文对其开展四支柱法证审计。审计结合已发表表格、13个解码器检查点、知识图谱、TISCH2队列、284万差异表达检验及1250余次GPU评估。结果显示基准收益约79.39%来自非架构性配方不对称，知识图谱93.39%依赖文本挖掘，临床训练存在族裔偏倚与患者泄漏。作者据此强调，虚拟细胞预测进入实验或临床前必须设置轻量生物与统计验证门。"
source: biorxiv
selection_source: fresh_fetch
motivation: 虚拟细胞模型被寄望于药物与基因扰动筛选，但其基准增益、知识来源和临床泛化是否可靠尚缺系统审计。
method: 整合论文表格、13个检查点、29.3万知识图谱边、TISCH2全队列、284万差异表达检验、1250余次GPU评估及原代人数据。
result: "基准增益79.39%来自配方不对称；残差条件解释35.42%方差；弱扰动预筛使FP-DEG最高膨胀52.66倍；临床先验因泄漏劣于零变化。"
conclusion: 虚拟细胞预测用于实验或临床决策前，需设置轻量生物与统计验证门，以识别基准捷径、文献偏倚和临床混杂。
---

## 摘要
大规模“虚拟细胞”基础模型旨在预测人类细胞在药物、遗传扰动和免疫信号作用下如何改变基因表达，为在昂贵的湿实验筛选之前优先排序候选物提供潜在途径。CellGemma（google/cellgemma-e4b；总参数8.45B/激活参数4.5B）是该方法的典型代表，在32个扰动基准上报告了相对于统计和图基线的显著提升（归一化恢复率 Normalized Recovery 0.489，而 Mean Shift 为0.327），并提名小分子以使甲状腺癌细胞对嵌合抗原受体（CAR）T细胞疗法敏感。在此，我们提出一项整合四支柱的取证式审计，涵盖 CellGemma 已发表表格、13个官方表达解码器检查点、293,630个知识图谱（KG）相互作用、61–195个训练细胞系、全部20个 TISCH2 肿瘤队列、284万项实验差异表达检验、超过1,250次实时4-bit GPU评估，以及原代人类数据集（GSE162632、GSE96583、GSE346114和Human Protein Atlas v24）。第一，在已发表消融实验的30个设置交集上，非架构性的公式不对称（向模型提供划分特定的平均响应先验，并采用50:1的非对称过预测收缩（alpha=50），而这些未给予基线）解释了 CellGemma 相对于直接多层模型增益的79.39%（70.9%来自先验，8.5%来自收缩），仅将20.61%归因于4.5B骨干和KG文本。在13个对照不相交划分上的416个因子模型中，残差条件化解释了划分内方差的35.42%（p = 2.00e-49），而架构仅解释6.45%；同时，对弱扰动进行预过滤（W >= 3.0–4.2）会在1,151个真正惰性扰动上将假阳性差异表达基因（FP-DEG）膨胀12.4倍–52.66倍（在闭式双线性基线 Rhaister+ 上为50.74 vs. 0.96；实时4-bit CellGemma 调用在K562敲低上为50.38 vs. 30.62个惰性FP-DEG，并以0.3868 vs. 0.4021的归一化恢复率落后于其自身的零LLM官方先验）。第二，提示中的KG边有93.39%依赖PubMed文本挖掘（49.0%没有任何物理蛋白质相互作用证据，54.63%仅通过文本挖掘才达到截断阈值，11.08%仅使用文本挖掘），这在研究充分的枢纽基因（r = 0.457）与研究不足的“暗基因组”基因（r = 0.178）之间造成2.57倍的泛化断崖。重建人类单蛋白 ChEMBL v37 结合可解释 CellGemma 的药物重定位命中：随剂量递增的脱靶杂泛性（0.05 uM时9.58个靶点到10 uM时55.67个靶点）、激动剂与敲低之间的符号反转，以及脱落酶稳定化；而 ENCODE SCREEN v4 和 AlphaGenome 1-Mb模型（ROC-AUC = 0.8992）揭示6.99倍的核染色质屏障（将闭合位点假阳性降低88.48%）。第三，训练暴露为81.97%–86.12%的欧洲血统癌细胞系（AMR/SAS为0%）；74.8%的临床TISCH2训练细胞是将肿瘤与邻近肺组织或离体输注袋配对，而非纵向活检；跨划分患者泄漏影响40.3%的留出鳞状细胞癌细胞，导致随附的临床先验表现比假设细胞零变化更差（W1 = 17.226 vs. 16.941）；供体基线校准（EquiCalib）恢复临床等效性，并将原代非洲血统病毒RMSE降至0.3423。第四，GPNMB耐受的TPC-1细胞高度共表达检查点和抗凋亡逃逸轴（PVR 116.8、BCL2L1 95.3、ADAM10 75.4、TIMP3 0.0 TPM），而健康屏障髓系细胞和心肌细胞表达大量基础GPNMB（重要器官风险2.072）。这些发现表明，在虚拟细胞预测指导实验室或临床决策之前，轻量级生物学与统计学验证门控为何至关重要。

## Abstract
Large-scale "virtual cell" foundation models seek to forecast how human cells alter gene expression in response to drugs, genetic perturbations, and immune signals, offering a potential route to prioritize candidates before costly wet-lab screening. CellGemma (google/cellgemma-e4b; 8.45B total / 4.5B active parameters) exemplifies this approach, reporting substantial gains over statistical and graph baselines across 32 perturbation benchmarks (Normalized Recovery 0.489 versus 0.327 for Mean Shift) and nominating small molecules to sensitize thyroid cancer cells to chimeric antigen receptor (CAR) T-cell therapy. Here we present an integrated four-pillar forensic audit spanning CellGemma's published tables, 13 official expression-decoder checkpoints, 293,630 knowledge-graph (KG) interactions, 61-195 training cell lines, all 20 TISCH2 oncology cohorts, 2.84 million experimental differential expression tests, over 1,250 live 4-bit GPU evaluations, and primary human datasets (GSE162632, GSE96583, GSE346114, and Human Protein Atlas v24). First, across the 30-setting intersection of published ablations, non-architectural formulation asymmetry (providing split-specific average response priors plus 50:1 asymmetric overprediction shrinkage (alpha = 50) withheld from baselines) accounts for 79.39% (70.9% prior plus 8.5% shrinkage) of CellGemma's gain over direct multilayers, leaving 20.61% to the 4.5B backbone and KG text. Across 416 factorial models on 13 control-disjoint splits, residual conditioning explains 35.42% of within-split variance (p = 2.00e-49) versus 6.45% for architecture, while pre-filtering weak perturbations (W >= 3.0-4.2) inflates false-positive differentially expressed genes (FP-DEGs) 12.4x-52.66x on 1,151 truly inert perturbations (50.74 vs. 0.96 on a closed-form bilinear baseline, Rhaister+; live 4-bit CellGemma calls 50.38 vs. 30.62 inert FP-DEGs on K562 knockdowns and trails its own zero-LLM official prior at 0.3868 vs. 0.4021 Normalized Recovery). Second, 93.39% of prompt KG edges rely on PubMed text mining (49.0% have zero physical protein-interaction evidence, 54.63% clear cutoff only via text mining, and 11.08% use text mining alone), creating a 2.57-fold generalization cliff between well-studied hubs (r = 0.457) and understudied "dark genome" genes (r = 0.178). Reconstructing human single-protein ChEMBL v37 binding resolves CellGemma's drug-repurposing hits through dose-escalating promiscuity (9.58 targets at 0.05 uM to 55.67 at 10 uM), agonist-vs.-knockdown sign inversions, and sheddase stabilization, while ENCODE SCREEN v4 and AlphaGenome 1-Mb models (ROC-AUC = 0.8992) reveal a 6.99-fold nuclear chromatin barrier (cutting closed-locus false positives by 88.48%). Third, training exposure is 81.97%-86.12% European-ancestry cancer lines (0% AMR/SAS), 74.8% of clinical TISCH2 training cells pair tumors against adjacent lung or ex vivo infusion bags rather than longitudinal biopsies, and cross-split patient leakage affects 40.3% of held-out squamous-cell carcinoma cells, causing the shipped clinical prior to perform worse than assuming zero cellular change (W1 = 17.226 vs. 16.941); donor-baseline calibration (EquiCalib) restores clinical parity and lowers primary African-ancestry viral RMSE to 0.3423. Fourth, GPNMB-resistant TPC-1 cells highly co-express checkpoint and anti-apoptotic escape axes (PVR 116.8, BCL2L1 95.3, ADAM10 75.4, TIMP3 0.0 TPM), while healthy barrier myeloid cells and cardiomyocytes express substantial basal GPNMB (vital-organ hazard 2.072). These findings show why lightweight biological and statistical verification gates are essential before virtual-cell predictions guide laboratory or clinical decisions.

---

## 论文详细总结（自动生成）

# 论文结构化总结：虚拟细胞基础模型中的基准测试捷径、文献偏倚与临床混杂

## 1. 核心问题与整体含义

- **研究动机**：大规模"虚拟细胞"基础模型（如 CellGemma，8.45B 总参数/4.5B 激活参数）声称能预测细胞在药物、基因扰动和免疫信号下的转录组响应，从而在昂贵湿实验前优先排序候选物。CellGemma 在 32 个扰动基准上报告 Normalized Recovery 0.489（Mean Shift 为 0.327），并提名小分子使甲状腺癌对 CAR-T 敏感。
- **核心问题**：已有独立评估表明，简单线性预测器和数据集平均值常能匹敌深度网络；但此前基准未系统审视"基准配方、QC 截断、文献知识图谱、多靶点药理学、启动子染色质可及性、临床队列设计与遗传血统"如何在全流程中相互作用。
- **整体含义**：高相关分数可能掩盖系统性失败模式——对惰性分子幻觉变化、对研究不足基因失效、激动剂极性反转、忽视健康器官抗原表达。作者提出"四支柱法证审计"，主张在虚拟细胞预测指导实验或临床决策前，必须设置轻量级生物学与统计验证门。

## 2. 方法论

- **核心思想**：不修改、不重训 CellGemma 的 4.5B 权重，沿"统计目标设计 → 知识图谱先验 → 临床队列构建 → 转化靶点安全"四层追踪每个阶段的失败模式，并配套引入轻量级验证门（Rhaister+、PolyChrom-Gate、ClinPerturb-Clean、EquiCalib、FlashCellGemma 单次 logit 校准）。
- **关键技术细节**：
  - **配方不对称分解**：在已发表消融的 30 设置精确交集上，比较 MLP Direct（Δ=0, α=1）、MLP Residual（Δ 先验, α=1）、CellGemma（α=1/50）。CellGemma 目标为 $\hat{y}_g=\max(0, x_g+\Delta_g+\hat{r}_g)$，损失为 $\mathcal{L}_\alpha=w_g(\alpha)(\hat{y}_g-y_g)^2$，其中过预测时 $w_g=\alpha$（α=50），否则为 1。
  - **416 因子模型网格**：4 种架构 × Direct/Residual 目标 × α∈{1,5,20,50} × 13 划分，采用三向控制不相交设计（训练控制/推断控制/评估参照控制分离），避免共享控制伪影与分子特征泄漏。
  - **KG 通道分解**：将 293,630 条 prompt 边拆分为物理 PPI、文本挖掘、共表达等通道，结合 NCBI 引用十分位做靶点不相交的 1-hop 传播与核岭回归评估。
  - **ChEMBL Hill 占据率**：将单蛋白人源 ChEMBL v37 亲和力转为浓度依赖占据率 $\theta(c,t;[D])=\frac{[D]}{[D]+K_{\text{eff}}(c,t)}$，在 0.05–10 µM 范围重建多靶点药理学。
  - **染色质门控**：用 ENCODE SCREEN v4 DNase/ATAC 定义开放启动子（Z≥1.64），训练逻辑回归 PolyChrom-Gate；用 AlphaGenome 1-Mb 模型预测染色质状态并检验 TF 结合位点。
  - **EquiCalib 校准**：基于未扰动基线表达与 12 基因免疫基调 $T_d$ 做岭回归，再对残差做 K -shot 经验贝叶斯收缩，先验方差纳入 GTEx V10 cis-eQTL 与 gnomAD v4 Hudson $F_{ST}$。
  - **转化安全门**：整合 GSE346114 甲状腺癌细胞系 RNA-seq 与 HPA v24 健康单细胞共识，评估抗原转录、脱落酶/抑制剂平衡、抗凋亡与检查点配体。

## 3. 实验设计

- **数据/场景**：
  - CellGemma 已发表 32 个基准设置（Tables A.4–A.16）、13 个官方 ExpressionDecoder 检查点、`mean_delta_global.json` 先验、29.4 MB prompt KG（19,881 基因/293,630 边）。
  - 五个单细胞扰动筛选：Dong PBMC、Kang PBMC（GSE96583）、Norman CRISPRa（GSE133344）、Replogle K562、SciPlex 3（GSE139944，188 化合物经 SMILES 解析）。
  - 临床：全部 20 个 TISCH2 队列；原代人类数据 GSE162632（45 AFR/44 EUR H1N1 供体）、GSE96583（57 供体-谱系 IFN-β）、GSE346114（甲状腺癌细胞系）、HPA v24。
  - 外部资源：STRING v12、ChEMBL v37、ENCODE SCREEN v4、UniBind、JASPAR 2024、AlphaGenome、GTEx V10、gnomAD v4、Cellosaurus v50、DepMap 血统。
- **Benchmark**：Normalized Recovery（主指标）、Pearson Δ、genome-wide DEG ROC-AUC、Top-20 DEG 1-Wasserstein 距离（$W_1$）、惰性扰动 FP-DEG 计数、RMSE（跨血统校准）。
- **对比方法**：Mean Shift、MLP Direct、MLP Residual、TxPert、STATE-SE 600M、Tx1-3B、GEARS、C2S-Scale 27B、scGPT、Rhaister+（闭式双线性）、GATv2-lite、GEARS-lite、零 LLM 官方先验、Control Cell 基线、4-bit CellGemma（官方/同划分过滤/未过滤先验）。

## 4. 资源与算力

- 文中明确：本地 `google/cellgemma-e4b` 评估在 **bitsandbytes 4-bit NF4 双量化**下运行，**8 GB VRAM GPU**，bfloat16 计算，6.07 GB Per-Layer Embedding 表采用主机固定 CPU 切片流式加载。
- 规模：超过 **1,250 次实时 4-bit GPU 评估**；416 个训练模型（紧凑基线，非 4.5B 重训）。
- **未明确说明**：GPU 具体型号、数量、总训练/推理时长、能耗；作者亦指出本地为量化推理而非未量化 bfloat16，主要归因结论来自已发表 bfloat16 表格与发布权重。

## 5. 实验数量与充分性

- **实验规模**：
  - 416 个因子模型 × 13 个控制不相交划分（2,952 条件、17,706 配对伪块）。
  - 1,151 个去重真正惰性扰动（W<1.96，零 BH-FDR DEG）用于 FP-DEG 审计。
  - 24 个分层 Replogle K562 敲低（8 惰性/8 中等/8 强）× 10 rollout；198 条件 × 5 rollout 病毒/TISCH2 扫描。
  - 2,836,638 项差异表达检验（Tahoe-100M A549 + Norman K562），987,384 项留出测试、59 个未见扰动组。
  - 19,880 敲低 × 1,284 药物的谐波秩一致性重建（MAE=0.0026）；24 参考化合物 + 10 个 Table A.21 候选物的 ChEMBL 占据率。
  - 80 个位点-谱系对的 AlphaGenome 评估；61/195 细胞系血统普查；20 个 TISCH2 队列逐样本审计。
- **充分性评价**：
  - **优点**：覆盖统计配方、KG、染色质、药理学、血统、临床设计与转化安全多个层面；采用三向控制不相交、靶点/SMILES 不相交划分，显著降低共享控制与标签泄漏；对每个失败模式均给出量化修复验证（如 EquiCalib、PolyChrom-Gate）。
  - **局限**：部分对照为紧凑匹配特征基线（GATv2-lite/GEARS-lite，d=48），非供应商检查点或 4.5B 从头重训；本地为 4-bit 量化推理；198 条件扫描使用 128 token 截断，可能截断强干扰素响应下调尾部；前瞻性 CAR-T 结果仅 5 个化合物实测。整体公平性较好，但"架构贡献"的估计受量化与紧凑基线替代限制。

## 6. 主要结论与发现

- **支柱一（配方与 QC）**：30 设置交集上，79.39% 的增益来自非架构性配方不对称（70.9% 先验 + 8.5% α=50 收缩），仅 20.61% 归因于 4.5B 骨干与 KG 文本；416 模型中残差条件化解释 35.42% 划分内方差（p=2.00e-49），架构仅 6.45%；QC 预过滤（W≥3.0–4.2）使惰性扰动 FP-DEG 膨胀 12.4×–52.66×；4-bit CellGemma 在官方先验下 0.3868，反低于零 LLM 先验 0.4021，且每惰性敲低调用 50.38 个 FP-DEG。
- **支柱二（KG、药理与染色质）**：93.39% 的 prompt KG 边含文本挖掘，49.0% 零物理 PPI 证据，11.08% 纯文本挖掘；造成枢纽基因（r=0.457）与暗基因组（r=0.178）间 2.57× 泛化断崖。药物重定位命中存在剂量递增脱靶（0.05 µM 9.58 靶点 → 10 µM 55.67）、激动剂-敲低符号反转（tesaglitazar/prednisone/tazarotene）、脱落酶稳定化（marimastat 抑制 MMP14/ADAM17）；6.99× 开放/闭合染色质可诱导性屏障，PolyChrom-Gate 在匹配调用量下减少 88.48% 闭合染色质假阳性。
- **支柱三（血统与临床）**：训练暴露 81.97%–86.12% 欧洲血统癌细胞系，0% AMR/SAS；74.8% TISCH2 训练细胞为邻近肺或输注袋替代物而非纵向活检；跨划分患者泄漏（su010）影响 40.3% SCC 测试细胞；随附临床先验在 Class I 纵向活检上 $W_1$=17.226，劣于零变化基线 16.941；EquiCalib 将 AFR H1N1 RMSE 从 1.613 降至 0.341（-78.8%），并恢复纵向等效性（16.878）。
- **支柱四（转化安全）**：TPC-1 细胞虽被提名
