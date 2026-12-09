---
title: Out-of-distribution audit and post-hoc calibration of the CellGemma single-cell foundation model
title_zh: CellGemma 单细胞基础模型的分布外审计与事后校准
authors: "Pham, T. L., Nguyen, D. K., Dang Dinh, P. D."
date: 2026-12-08
pdf: "https://www.biorxiv.org/content/10.64898/2026.12.06.771668v1.full.pdf"
tags: ["query:virtual-cell"]
score: 8.0
evidence: 对预测扰动响应的单细胞基础模型进行分布外审计
tldr: "单细胞基础模型常被用于预测扰动后的转录响应，但其分布外（OOD）可靠性缺乏系统检验。本文对Google DeepMind的两阶段CellGemma系统开展预注册审计，覆盖5个人类单细胞队列、225,517个细胞和63个评估单元。结果显示官方Stage-2解码器显著优于Stage-1，但两阶段模型仍落后于域内基线和LightGBM，并在部分肿瘤队列上出现相关性反转。作者进一步揭示自一致性低、标签置换下崩溃等隐患，并提出零泄漏三级事后校准流程，显著降低误差与幻觉。"
source: biorxiv
selection_source: fresh_fetch
figures_json: "[{\"url\": \"assets/figures/biorxiv/biorxiv-10-64898-2026-12-06-771668-v1/fig-001.webp\", \"caption\": \"\", \"page\": 14, \"index\": 1, \"width\": 3720, \"height\": 1612}, {\"url\": \"assets/figures/biorxiv/biorxiv-10-64898-2026-12-06-771668-v1/fig-002.webp\", \"caption\": \"\", \"page\": 15, \"index\": 2, \"width\": 3720, \"height\": 1749}, {\"url\": \"assets/figures/biorxiv/biorxiv-10-64898-2026-12-06-771668-v1/fig-003.webp\", \"caption\": \"\", \"page\": 15, \"index\": 3, \"width\": 3720, \"height\": 1480}, {\"url\": \"assets/figures/biorxiv/biorxiv-10-64898-2026-12-06-771668-v1/fig-004.webp\", \"caption\": \"\", \"page\": 15, \"index\": 4, \"width\": 3720, \"height\": 1534}, {\"url\": \"assets/figures/biorxiv/biorxiv-10-64898-2026-12-06-771668-v1/fig-005.webp\", \"caption\": \"\", \"page\": 16, \"index\": 5, \"width\": 3720, \"height\": 1532}]"
motivation: LLM骨干的单细胞基础模型被寄望预测扰动转录响应，但其分布外可靠性几乎未经系统审计，亟需预注册的独立评估。
method: "对CellGemma两阶段系统在5个独立人类单细胞队列（共225,517细胞、63个评估单元）做OOD审计，并设计零泄漏三级事后校准流程。"
result: "Stage-2解码器较Stage-1提升明显，但仍落后Population Mean-Shift、Geneformer和LightGBM，抗PD-1结直肠癌相关反转；校准降低MSE、幻觉缩减81.5%。"
conclusion: CellGemma的OOD可靠性不足且存在标签依赖与重要器官基因重叠等隐患，事后校准可有效缓解但不能替代根本改进。
---

## 摘要
基于大语言模型主干的单细胞基础模型已被提出用于预测扰动引起的转录响应，但其分布外（OOD）可靠性在很大程度上仍未得到检验。在此，我们对 Google DeepMind 的两阶段 CellGemma 系统（google/cellgemma-e4b 加领域匹配的 ExpressionDecoders）开展了一项预注册的 OOD 审计，覆盖五个独立的人类单细胞队列，共计 225,517 个细胞和 63 个评估单元，包括 CRISPRi iPSCs（KOLF2.1J）、胰腺癌细胞（GSE292402）、化疗前后配对的卵巢癌（GSE165897）、抗 PD-1 治疗前后配对的结直肠癌（GSE205506）以及健康器官（Tabula Sapiens）。官方 Stage-2 ExpressionDecoders 使 CellGemma 较 Stage-1 残差 token 显著提升（Spearman r +0.0422，Top-100 方向准确率 +53.51 个百分点，FDR < 0.001），但两阶段 CellGemma 仍落后于域内 Population Mean-Shift（-0.1435）、Geneformer（-0.1435）和 LightGBM（-0.0595，均 FDR < 0.0001），并在抗 PD-1 结直肠肿瘤上出现相关性反转（-0.0422）。内部审计揭示：随机自一致性低（平均 Jaccard = 0.1121）；无效扰动下的残差范数不变（L2 = 2.0088，而干净扰动为 2.0196）；基因标签置换后 Stage-1 崩溃（-0.0310，FDR < 0.0001）；与重要器官高表达基因的 Top-50 重叠率为 75.00% 至 84.18%。一套零泄漏的三层事后校准流程降低了预测误差（MSE -0.0005，FDR < 0.0001），将零扰动幻觉缩小 81.5%（L2 = 0.3722），并使 Top-50 重要器官重叠率降低 76.65 个百分点（FDR < 0.0001）。

## Abstract
Single-cell foundation models built on large language model backbones have been proposed to predict transcriptional responses to perturbations, yet their out-of-distribution (OOD) reliability remains largely untested. Here we present a preregistered OOD audit of Google DeepMind's two-stage CellGemma system (google/cellgemma-e4b plus domain-matched ExpressionDecoders) across five independent human single-cell cohorts totaling 225,517 cells and 63 evaluation units, spanning CRISPRi iPSCs (KOLF2.1J), pancreatic cancer cells (GSE292402), paired pre/post-chemotherapy ovarian cancer (GSE165897), paired pre/post anti-PD-1 colorectal cancer (GSE205506), and healthy organs (Tabula Sapiens). Official Stage-2 ExpressionDecoders substantially improved CellGemma over Stage-1 residual tokens (+0.0422 Spearman r, +53.51 percentage points Top-100 direction accuracy, FDR < 0.001), yet two-stage CellGemma still trailed in-domain Population Mean-Shift (-0.1435), Geneformer (-0.1435), and LightGBM (-0.0595, all FDR < 0.0001), and inverted correlation on anti-PD-1 colorectal tumors (-0.0422). Internal audits revealed low stochastic self-consistency (mean Jaccard = 0.1121), invariant residual norms on ineffective perturbations (L2 = 2.0088 versus 2.0196 on clean perturbations), Stage-1 collapse upon gene-label permutation (-0.0310, FDR < 0.0001), and 75.00% to 84.18% Top-50 overlap with vital-organ high-expression genes. A zero-leakage three-tier post-hoc calibration pipeline lowered prediction error (-0.0005 MSE, FDR < 0.0001), shrank null hallucination by 81.5% (L2 = 0.3722), and reduced Top-50 vital-organ overlap by 76.65 percentage points (FDR < 0.0001).

---

## 论文详细总结（自动生成）

# 论文结构化总结：CellGemma 单细胞基础模型的分布外审计与事后校准

## 1. 核心问题与整体含义

- **研究动机**：以 LLM 为主干的单细胞基础模型（Geneformer、scGPT、GEARS 等）被寄望于预测细胞在药物或基因扰动后的转录组响应，但独立基准研究反复显示，复杂深度模型在严格无泄漏的数据划分下常常打不过线性基线或“群体均值漂移”（Population Mean-Shift）基线。
- **具体对象**：Google DeepMind 于 2026 年 12 月发布的 **CellGemma**（8B 总参数 / 4.5B 有效参数，基于 Gemma 4 E4B），是**两阶段生成式**系统：
  - Stage-1：把基线表达（`Source:`）与预训练均值漂移基线（`Mean Global prediction:`）编码为最多 1,000 个 HGNC 基因符号的有序列表，自回归生成带符号的残差基因 token（+GENE / -GENE）；
  - Stage-2：用领域匹配的轻量 MLP `ExpressionDecoder`（vcc / tahoe / tisch）把残差 token 与基线表达重建为连续表达谱与 log-fold change。
- **核心问题**：这类“语言条件化”的两阶段架构在**分布外（OOD）**数据上是否可靠？是否存在对无效扰动的“自信幻觉”、对提示词/基因标签的伪依赖、以及在真实临床肿瘤上的方向反转与生物安全风险？
- **整体含义**：作者以**预注册**方式（OSF，先于任何数据下载与模型推理）对 CellGemma 做独立 OOD 审计，并提出一套**零泄漏三级事后校准**流程，试图回答“生成式生物基础模型距离临床可用还有多远”，并为该类模型建立可复用的审计范式（对齐 DOME、TRIPOD+AI 报告规范）。

## 2. 方法论

### 2.1 总体框架：GATE 1–4 四阶段 SOP

- **GATE 1（数据与 QC）**：统一用 Scanpy 处理，保留原始 UMI；线粒体比例 < 15%，检出基因数 200–6,000（KOLF2.1J iPSC 因测序深度极高，上限放宽至 10,000）；Scrublet 去双细胞；基因名映射到 45,585 个 HGNC 官方符号，并与 CellGemma 的 20,357 基因词表取交集。
- **GATE 2（扰动质量分层）**：每个扰动 vs 内部对照（NTC / DMSO）做 Wilcoxon 秩和检验（BH FDR < 0.05），分为 **Clean**（≥50 细胞、中位 UMI ≥1,500、≥20 DEG、CRISPRi 敲低 ≥50%）、**Noisy_Null**（30–49 细胞、敲低 <20%、或 <5 DEG）与 **Intermediate**，得到 63 个独立评估单元。
- **GATE 3A（外部基准）**：两阶段推理 + 五个比较器。
- **GATE 3B（内部机制审计）**：随机自一致性、prompt 消融、模式坍缩。
- **GATE 4（生物安全审计 + 校准）**：重要器官基因重叠评估与三级事后校准。

### 2.2 两阶段推理细节

- 伪 bulk 计数做文库归一化（target_sum = 1e4）+ log1p；按 Gemma 4 官方对话模板构造 prompt，注入官方前言、结构化扰动元数据（CRISPRi 的基因敲低 + 知识图谱句；药物名 + PubChem SMILES + 浓度；临床队列用方案名文本）、`Source:`（基线 top-1000 表达基因）与 `Mean Global prediction:`（top-1000 基线基因）。
- Stage-1 以 `do_sample=True, temperature=0.7, max_new_tokens=512` 执行**两次独立随机采样**，用于计算 token Jaccard 自一致性 $J_u$ 与两次预测均值。
- 两阶段预测：$\text{predicted\_lfc} = (\text{baseline} + \text{residual\_vec}) - c_u$，其中 $\text{baseline}=\max(0, c_u + m_d)$，$m_d$ 为预训练 `mean_delta_global`。

### 2.3 Prompt 消融（机制解耦）

- **Condition A（Standard）**：原样。
- **Condition B（Masked）**：把扰动名替换为中性描述，检验是否靠“背药名”。
- **Condition C（Permuted）**：在基线表达向量上随机置换基因符号，检验模型是否真的读取细胞上下文。
- 同时用全局 vs 数据集内两两余弦相似度、Jaccard、Shannon 熵量化**模式坍缩**。

### 2.4 三级事后校准（零泄漏，不使用真值 tier 标签）

1. **Tier 1 自一致性门控**：用测试时两次采样的 Jaccard 加权 Stage-2 残差，$r_{\text{gated}} = J_u \cdot r_{S2}$。
2. **Tier 2 非负 L2 缩放重标定**：在**折外训练集**上估计非负权重 $(\alpha_1, \alpha_2 \ge 0,\ \lambda = 10)$，$\text{pred}_2 = \alpha_1 m_d + \alpha_2 r_{\text{gated}}$。
3. **Tier 3 器官特异性衰减**：对落在重要器官高表达基因集 $V$ 上的正预测乘以 0.10。

### 2.5 统计方法

- 配对比较用双侧 Wilcoxon 符号秩检验（n = 63 / 39 / 24），1,000 次单元级 bootstrap 求 95% CI，BH 控制 FDR < 0.05。

## 3. 实验设计

### 3.1 数据集（5 个严格 OOD 队列，共 225,517 个 QC 后细胞）

| 队列 | 场景 | 最终细胞数 | 与 CellGemma 词表重叠基因 |
|---|---|---|---|
| KOLF2.1J CRISPRi | 人 iPSC 全基因组 CRISPRi 筛选 | 16,715 | 18,679 |
| GSE292402 | KP4 胰腺癌细胞 + 100 nM Trametinib vs DMSO | 97,659 | 19,445 |
| GSE165897 | 11 例配对化疗前后 HGSOC 原发肿瘤 | 51,014 | 17,451 |
| GSE205506 | 8 例严格配对抗 PD-1（特瑞普利单抗）前后 dMMR/MSI-H CRC | 55,563 | 19,492 |
| Tabula Sapiens | 健康肺/心/肝/肾参考（用于生物安全审计） | 4,566 | 19,725 |

- 原始筛选自 502,694 个细胞（PRISMA 2020），排除与 CellGemma 十个微调语料重叠的数据集。

### 3.2 Benchmark 与指标

- **指标**：Spearman r、Pearson r、MSE、Top-100 DEG 方向准确率、precision@20、AUROC(top-100)、预测 L2 范数、token Jaccard 自一致性、Top-100 召回率、条件符号准确率、Top-50 符号反转率、Top-50 重要器官重叠率。
- **比较器**（同一 HGNC 基因交集、5 折 CV、seed = 42）：
  1. Zero-change
  2. 折外 Population Mean-Shift
  3. 折外 Ridge（alpha = 10，输入 $[c_u, m_d]$）
  4. 折外 LightGBM（100 棵树）
  5. Geneformer（1,152 维嵌入 + 折外 Ridge，alpha = 1.0）
- 另设 **CellGemma_Stage1**（仅残差 token）作为内部消融对照，以分离两阶段各自贡献。

## 4. 资源与算力

- 论文明确说明全部数据摄取、QC、两阶段推理与统计在**可复现云算力**上完成：**Kaggle 平台，30 GB RAM CPU + 双 Tesla T4 GPU**。
- 模型以 **bfloat16 推理**运行（`google/cellgemma-e4b`），**未涉及任何模型训练或微调**；事后校准仅为轻量后处理（非负 L2 回归 + 加权）。
- **未报告**具体 GPU 小时数、总推理时长、单次前向耗时或能耗；也未给出模型参数量之外的显存占用细节。这是资源报告上的一个空白。

## 5. 实验数量与充分性

### 5.1 实验规模

- **主基准**：63 个评估单元 × 6 个模型（CellGemma 两阶段、Stage-1、Mean-Shift、Ridge、LightGBM、Geneformer、Zero-change）多指标对比。
- **内部审计**：39 个 Clean + 原发患者单元 × 3 种 prompt 条件（Standard / Masked / Permuted）；24 个 Noisy_Null 扰动的幻觉分析；两次独立采样的自一致性统计。
- **校准评估**：63 个单元校准前后配对比较（MSE、L2、符号反转、器官重叠）。
- **生物安全**：5 个队列的 Top-50 重要器官重叠率，校准前后对称评估。

### 5.2 充分性与公平性评价

**优点侧：**
- 预注册 + 先于数据下载锁定 SAP，显著降低 p-hacking 与事后挑指标的风险。
- 严格 OOD：明确排除 CellGemma 的 10 个微调语料；比较器全部折外拟合，Geneformer 也走零泄漏流程。
- 采用“外部基准 + 内部机制审计”双轨设计，不只比分数，还追问失败原因（自一致性、标签依赖、静态先验）。
- 使用单元级配对检验 + bootstrap CI + FDR 校正，统计规范。

**不足侧：**
- **样本量偏小**：GSE292402 仅 4 个单元（作者自陈双侧 Wilcoxon 最小 p = 0.125），必须依赖池化到 n = 63 才能获得统计效力；部分队列结论的稳健性受限。
- **比较器被迫替换**：因 Kaggle 密钥服务与 scikit-learn ≥1.6 / scanpy ≥1.11 兼容性问题，TabPFN 与 scGPT 被 LightGBM 与 Geneformer 替代；GSE339457 因 .rds 格式未能纳入——削弱了与最新基线（尤其 scGPT）的可比性。
- **未重训练解码器**：Stage-2 使用官方预训练头（vcc/tahoe/tisch），跨 assay 归一化偏移不可避免，可能低估 CellGemma 在有监督目标域数据下的潜力。
- **公平性张力**：Geneformer + Ridge 与 Mean-Shift 在多个队列上给出**完全相同**的数值（如 0.2384 / 85.13%），提示 Geneformer 嵌入在小样本上收敛到队列均值截距，这既是发现也可能是比较器设置（alpha 选择）导致的结果，需要更细的超参敏感性分析。
- 未做多随机种子、多温度（仅 T = 0.7）、多 decoder 组合的系统敏感性实验。

## 6. 主要结论与发现

1. **Stage-2 解码器确有实质增益，但不足以翻盘**：相比 Stage-1 残差 token，两阶段在 63 单元上平均 Spearman r +0.0422、Top-100 方向准确率 +53.51 个百分点、MSE −0.0032（均显著）；能追平线性 Ridge 的秩相关，但 Top-100 方向准确率仍低 9.84 个百分点。
2. **仍系统性落后于简单/域内基线**：相对 Population Mean-Shift 与 Geneformer 均低 0.1435 Spearman r、方向准确率低 19.68 个百分点；相对 LightGBM 低 0.0595（全部 FDR < 0.0001）。在 Clean KOLF2.1J 上 r = 0.1285（Mean-Shift 0.2384），GSE292402 上 r = −0.0241（Mean-Shift 0.3807）。
3. **临床泛化断裂**：化疗后 HGSOC 尚有中等相关（r = 0.1069，AUROC 0.8748），但**抗 PD-1 CRC 出现负相关（r = −0
