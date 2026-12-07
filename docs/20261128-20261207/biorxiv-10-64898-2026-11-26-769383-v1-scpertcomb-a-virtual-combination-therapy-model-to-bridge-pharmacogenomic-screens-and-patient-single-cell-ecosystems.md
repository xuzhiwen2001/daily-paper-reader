---
title: "ScPertComb: A virtual combination therapy model to bridge pharmacogenomic screens and patient single-cell ecosystems"
title_zh: ScPertComb：一种连接药物基因组学筛选与患者单细胞生态系统的虚拟联合治疗模型
authors: "Zhou, F., Yu, C., Wang, Y."
date: 2026-12-03
pdf: "https://www.biorxiv.org/content/10.64898/2026.11.26.769383v1.full.pdf"
tags: ["query:virtual-cell"]
score: 9.0
evidence: 在患者细胞中预测联合用药响应的虚拟细胞框架
tldr: 预测患者异质细胞群的药物反应是精准医学中AI虚拟细胞的核心难题，联合治疗却鲜有覆盖。ScPertComb将863个癌细胞系的药物基因组反应知识迁移到患者单细胞生态系统，构建跨尺度虚拟联合干预框架。在急性髓系白血病中，该模型解析谱系特异性治疗脆弱性并区分临床反应。该工作为患者特异性联合用药提供虚拟评估工具，推动治疗导向的AI虚拟细胞发展。
source: biorxiv
selection_source: fresh_fetch
figures_json: "[{\"url\": \"assets/figures/biorxiv/biorxiv-10-64898-2026-11-26-769383-v1/fig-001.webp\", \"caption\": \"Figure 2. | Cell-resolved ScPertSD predictions across additional AML treatment contexts. (A-C) UMAP features of AML cells colored by ScPertSD-predicted drug- response scores for (A) etoposide, (B) cytarabine and (C) mitoxantrone.\", \"page\": 0, \"index\": 1, \"width\": 1091, \"height\": 1280, \"label\": \"Figure\"}, {\"url\": \"assets/figures/biorxiv/biorxiv-10-64898-2026-11-26-769383-v1/fig-002.webp\", \"caption\": \"Figure 3. | Sensitivity analysis and independent clinical validation of ScPertComb. (A- B) AUROC estimates for CRS in CR and non-CR patients from the AML main cohort under alternative LDC combination therapy assumptions. (A) all LDC patients assigned to LDC_I, and (B) all LDC patients assigned to LDC_M, with 95% bootstrap confidence intervals. (C) Concordance of Hallmark pathway enrichment scores between LDC_I and LDC_M treatment assumptions in the AML main cohort. Pathways with significant concordant positive or negative enrichment under both LDC-I and LDC-M assumptions are shown in red and blu\", \"page\": 0, \"index\": 2, \"width\": 906, \"height\": 1280, \"label\": \"Figure\"}, {\"url\": \"assets/figures/biorxiv/biorxiv-10-64898-2026-11-26-769383-v1/fig-003.webp\", \"caption\": \"Figure 4. | ScPertSD resolves patient- and lineage-specific therapeutic vulnerability in AML. (A) Distribution of patients in the AML main cohort according to clinical response and administered combination therapy. (B) UMAP feature of pretreatment AML cells colored by annotated cell identity. (C-D) UMAP features colored by (C) patient of origin and (D) malignant versus non-malignant status. (E-F) UMAP features colored by ScPertSD-predicted drug-response scores for (E) idarubicin and (F) daunorubicin. Lower predicted AUC values indicate greater predicted drug sensitivity. (G) Relationship betwee\", \"page\": 0, \"index\": 3, \"width\": 941, \"height\": 1280, \"label\": \"Figure\"}, {\"url\": \"assets/figures/biorxiv/biorxiv-10-64898-2026-11-26-769383-v1/fig-004.webp\", \"caption\": \"\", \"page\": 0, \"index\": 4, \"width\": 440, \"height\": 173, \"label\": \"Figure\"}, {\"url\": \"assets/figures/biorxiv/biorxiv-10-64898-2026-11-26-769383-v1/fig-005.webp\", \"caption\": \"\", \"page\": 0, \"index\": 5, \"width\": 1280, \"height\": 1148, \"label\": \"Figure\"}, {\"url\": \"assets/figures/biorxiv/biorxiv-10-64898-2026-11-26-769383-v1/fig-006.webp\", \"caption\": \"\", \"page\": 0, \"index\": 6, \"width\": 1280, \"height\": 941, \"label\": \"Figure\"}]"
motivation: 预测患者异质细胞群对联合用药的反应是精准医学AI虚拟细胞的核心挑战，现有框架对此覆盖不足。
method: ScPertComb将863个癌细胞系的药物基因组反应知识迁移至患者特异性单细胞生态系统，构建跨尺度虚拟联合干预框架。
result: 在急性髓系白血病中，模型解析谱系特异性治疗脆弱性，并能区分患者临床反应。
conclusion: 该研究为患者特异性联合治疗提供虚拟评估工具，推动治疗导向的AI虚拟细胞发展。
---

## 摘要
预测患者异质性细胞群体中的药物应答是精准医学领域人工智能虚拟细胞的核心挑战。尽管已有新兴的先进框架，联合治疗却鲜有涵盖。联合治疗的临床疗效取决于其能否覆盖异质性恶性状态，同时限制对正常细胞的影响。在此，我们提出 ScPertComb，一种虚拟治疗框架，可将来自 863 个癌细胞系的药物基因组学应答知识迁移至患者特异性单细胞生态系统。在急性髓系白血病中，ScPertComb 解析了谱系特异性治疗脆弱性，并区分了临床应答。总之，ScPertComb 建立了一个用于患者特异性联合应答的跨尺度虚拟干预框架，推动了面向治疗的人工智能虚拟细胞在精准联合医学中的应用。

## Abstract
Predicting drug response across heterogeneous cell populations of patients is a central challenge for artificial intelligence virtual cells in the field of precision medicine. Despite the emerging advanced framework, combination therapy was rarely covered. Clinical efficacy of combination therapy depends on whether it covers heterogeneous malignant states while limiting effects on normal cells. Here, we present ScPertComb, a virtual treatment framework that transfers pharmacogenomic response knowledge from 863 cancer cell lines to patient-specific single-cell ecosystems. In acute myeloid leukemia, ScPertComb resolved lineage-specific therapeutic vulnerabilities and distinguished clinical response. In summary, ScPertComb established a cross-scale virtual intervention framework for patient-specific combination response, advancing treatment-oriented artificial-intelligence virtual cells for precision combination medicine.

---

## 论文详细总结（自动生成）

# ScPertComb 论文结构化总结

## 1. 核心问题与整体含义（研究动机与背景）

- **跨尺度鸿沟**：大规模药物基因组学筛选（GDSC、CCLE、CTRP、PRISM）在数百个癌细胞系中系统测量了药物反应，但属于可实验操作的 bulk 细胞系系统，只捕捉了临床肿瘤异质性的有限侧面；单细胞转录组能高分辨率解析患者特异性恶性/正常细胞群，却几乎不提供同一批细胞的匹配药物反应标签。因此，将实验药理学迁移为个体化治疗预测是一个根本性的跨尺度挑战。
- **联合治疗是临床主流，但现有 AI 虚拟细胞（AIVC）框架鲜有覆盖**。传统联合模型以"协同性（synergy）"为核心，但**药理协同与患者层面的治疗覆盖是不同概念**：一对协同药物仍可能对某患者的关键恶性状态全部无效；反之，交互作用温和但脆弱性互补的药物组合可能提供更广覆盖。
- **治疗逃逸的生物学后果不能仅由残留细胞数量决定**：干细胞样恶性群体与耐药、复发密切相关，对全部肿瘤细胞取平均会掩盖罕见但临床后果严重的耐药状态。因此虚拟模型需区分"简单预测耐药"与"兼具逃逸和再生/干性程序的高风险残留状态"。
- **整体含义**：作者提出 ScPertComb，把联合治疗建模的目标从"平均药敏预测/协同评分"转向"患者特异性虚拟治疗覆盖与残留细胞风险"，为精准联合医学提供治疗导向的 AIVC 工具。

## 2. 方法论：核心思想、关键技术细节与算法流程

### 2.1 总体框架（两阶段）

- **第一阶段 ScPertSD**：单药脆弱性模型，将药物特异性药理特征与样本特异性细胞上下文特征联合融合，为每个药物独立训练回归模型，预测细胞系/单细胞的药物反应（AUC，越低越敏感）。
- **第二阶段 ScPertComb**：将同一临床联合方案中所有药物的单药预测在单细胞分辨率上整合，重建"虚拟治疗覆盖景观"，识别被至少一种药物覆盖的细胞与被所有药物逃逸的"虚拟残留状态"，并结合干性权重计算 Combination Residual Score（CRS）。

### 2.2 ScPertSD 的四类特征

- **药物–基因网络特征（network）**：对每个药物计算基因表达与 AUC 的 Pearson 相关，Fisher z 变换并按标准误标准化；自适应阈值选基因，剔除跨药物关联频率高于 95 分位的非特异基因；映射到 STRING PPI 网络，Reactome 通路注释，HotNet 识别稠密响应子网，DIAMOnD 扩展精炼，得到药物特异性基因模块（GMT 格式）。
- **扰动状态特征（state）**：用预训练 Transformer 状态转移模型 ST-Tahoe，以 2,000 高变基因的基线表达为输入，预测处理后状态，Δ = 预测处理态 − 基线态，标准化后取前 100 个主成分；76 个药物中仅 33 个被 ST-Tahoe 支持。
- **自编码器特征（autoencoder）**：对称全连接自编码器，MSE 损失、Adam 优化、60 轮，取 256 维瓶颈层作为样本级转录组特征。
- **单细胞基础模型特征（scGPT 等）**：使用 scGPT、scBERT、tGPT、UCE、scFoundation 提取固定维样本特征；基因级输出按模型词表匹配基因取平均。

### 2.3 建模与防泄漏设计

- 每个药物独立训练回归模型，响应变量为实验 AUC；5 折交叉验证做模型选择。
- 候选特征选择：LASSO、树模型、递归特征消除、不选择；候选估计器：正则线性、贝叶斯/稳健回归、树集成、梯度提升、SVR、神经网络、dummy 基线。
- **防信息泄漏**：标准化、监督特征选择、药物网络构建均在每个 CV 折的训练分区内独立完成，再原样应用于留出集；最终用全部标注细胞系重训后做单细胞推断。
- 特征性能综合评估：熵权 TOPSIS + 多重性校正 bootstrap tilting（MABT，2,000 次 bootstrap）引导的收缩惩罚，得到跨药物稳健排名。

### 2.4 联合模型 ScPertComb

- **联合耐药状态**：对细胞 c 与方案 r，
  $$\text{Res}(c,r)=\prod_{j\in r} I[s(c,j)>\tau_j]$$
  其中 $s(c,j)$ 为 ScPertSD 预测的 AUC，$\tau_j$ 为耐药阈值。$\text{Res}=1$ 表示对所有药物耐药（虚拟残留状态），$\text{Res}=0$ 表示被至少一种药物覆盖。
- **干性权重** $W_c = I_c \times R_c$：
  - $I_c$（绝对丰度强度）：以健康骨髓参考（GSE120221）中 HSC/MPP vs 非 HSC/MPP 的差异基因构建干性签名 $G$（要求 $\log_2 FC>2.0$ 且中位表达差 $d_g>0$），按
    $$I_c=\frac{1}{|G|}\sum_{g\in G}\max\left(0,\frac{X_{gc}-M_g^{nonHSC}}{M_g^{HSC}-M_g^{nonHSC}}\right)$$
    计算并截断于 0。
  - $R_c$（患者内相对位置强度）：用 UCell（Mann–Whitney U 统计量，maxRank=1500）打分，再在每位患者内做 ECDF 变换，得到细胞在患者内部的相对干性排序。
- **患者级 CRS**：
  $$CRS_p=\frac{\sum_{c\in C_p} W_c \times \text{Res}(c,r)}{|C_p|}\times 100\%$$
  即"干性加权的虚拟残留细胞负担"，而非单纯耐药细胞比例。
- **临床判别与跨队列整合**：AUROC（DeLong 95% CI）、Wilcoxon 秩和检验、Cliff's delta；跨队列将原始 CRS 转为队列内 mid-rank 百分位后合并；并用样本量平方根加权的 Lipták–Stouffer 逆正态法与 Fisher 合并概率检验做荟萃分析。

## 3. 实验设计：数据集、场景、Benchmark 与对比方法

### 3.1 训练数据

- **DepMap + PRISM Repurposing Secondary Screen**：863 个癌细胞系（69 种癌型）、76 个药物；药物反应为 8 剂量曲线下面积 AUC；表达为 log₂(TPM+1)；少于 350 个标注细胞系的药物被排除。

### 3.2 单药评估与对比

- **特征消融**：4 类特征单独及多模态组合（network、state、autoencoder、scGPT），以 cytarabine、etoposide 等为例展示 12 种领先组合的五指标表现（AUROC、R²、Pearson r、相关性 P、MSE）。
- **方法对比**：单药层面与 **scDEAL**（分类 AUROC）和 **LEAP**（Pearson 相关）比较；并按化疗、靶向、免疫治疗药物类别分层评估。

### 3.3 正交验证：单细胞谱系追踪

- **GSE223003**：Kuramochi 卵巢癌细胞 + olaparib（ReSisTrace，条形码连接处理前姐妹细胞与处理后存活克隆）。
- **GSE279162**：WM989 黑色素瘤细胞 + dabrafenib 或 trametinib（克隆条形码）。
- 两类数据均严重偏向敏感结局（死亡比例分别为 90.10%、94.80%、96.40%），ScPertSD 仅用处理前 профиль预测，与谱系定义的存活/死亡标签比较。

### 3.4 临床单细胞队列

- **主队列 HRA00100965**：13 例儿童 AML，71,254 个恶性细胞 + 26,775 个非恶性细胞；9 例 SDC（标准剂量 cytarabine + daunorubicin + etoposide），4 例 LDC-I/LDC-M（低剂量 cytarabine + idarubicin 或 mitoxantrone）；结局 10 CR + 3 PR。
- **验证队列 GSE235063**：儿童 AML，bortezomib + cytarabine + daunorubicin + etoposide；排除少于 100 细胞的样本后 16 例（4 例无复发/删失 vs 12 例复发）。
- **验证队列 GSE240618**：20 例成人 AML，"7+3"（cytarabine + idarubicin）或类似诱导方案；15 CR + 5 non-CR。
- **健康骨髓参考 GSE120221**：20 名健康成人，用于构建干性参考轴。

### 3.5 联合模型评估与对比

- **临床判别**：CRS 区分 CR/non-CR，主队列及 LDC-I/LDC-M 亚组分别评估；两个独立队列外部验证（不调参）；两儿童队列合并（14 CR + 15 non-CR）做池化 AUROC 与荟萃分析。
- **联合方案排序 benchmark**：与 **PDSP**、**BAITSAO** 对比；基线方法需将单细胞聚为 pseudo-bulk，多药方案用两两药物分数平均近似；对每位患者将临床实际方案在候选方案中的百分位排名作为比较指标（单侧 Mann–Whitney U）。
- **消融实验**：在三个队列中比较"仅干性权重""仅虚拟残留状态""完整 CRS"。
- **生物学分析**：虚拟残留细胞的 Hallmark 通路富集（排除用于构建 W 的 40 个轴基因以避免循环）；LDC-I 与
