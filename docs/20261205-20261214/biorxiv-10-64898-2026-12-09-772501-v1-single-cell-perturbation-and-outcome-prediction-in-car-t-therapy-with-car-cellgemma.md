---
title: Single-cell perturbation and outcome prediction in CAR-T therapy with CAR-CellGemma
title_zh: 基于CAR-CellGemma的CAR-T疗法单细胞扰动与结局预测
authors: "Ling, R., Zhang, C., Zhou, G., Xiong, G., Li, K., Chen, D., Chen, M., Zhou, R."
date: 2026-12-11
pdf: "https://www.biorxiv.org/content/10.64898/2026.12.09.772501v1.full.pdf"
tags: ["query:virtual-cell"]
score: 10.0
evidence: 预测全转录组扰动残差的单细胞扰动模型
tldr: CAR-T疗法受T细胞耗竭、共刺激信号差异和免疫抑制微环境限制。作者整合49个单细胞队列、555万细胞训练语言条件扰动模型CAR-CellGemma，单次前向预测全转录组扰动残差。模型在未见遗传扰动和六个外部临床中心上优于线性、图及单细胞基础模型，并能零样本筛选CAR构建与基因编辑，分层临床应答和PFS。该工作将单细胞扰动预测与CAR-T临床结局关联，为编辑筛选和疗效预判提供统一框架。
source: biorxiv
selection_source: fresh_fetch
figures_json: "[{\"url\": \"assets/figures/biorxiv/biorxiv-10-64898-2026-12-09-772501-v1/fig-001.webp\", \"caption\": \"\", \"page\": 20, \"index\": 1, \"width\": 2363, \"height\": 1841}, {\"url\": \"assets/figures/biorxiv/biorxiv-10-64898-2026-12-09-772501-v1/fig-002.webp\", \"caption\": \"\", \"page\": 21, \"index\": 2, \"width\": 2582, \"height\": 2184}, {\"url\": \"assets/figures/biorxiv/biorxiv-10-64898-2026-12-09-772501-v1/fig-003.webp\", \"caption\": \"\", \"page\": 22, \"index\": 3, \"width\": 2593, \"height\": 2298}, {\"url\": \"assets/figures/biorxiv/biorxiv-10-64898-2026-12-09-772501-v1/fig-004.webp\", \"caption\": \"\", \"page\": 23, \"index\": 4, \"width\": 2346, \"height\": 2281}, {\"url\": \"assets/figures/biorxiv/biorxiv-10-64898-2026-12-09-772501-v1/fig-005.webp\", \"caption\": \"\", \"page\": 24, \"index\": 5, \"width\": 2514, \"height\": 2361}, {\"url\": \"assets/figures/biorxiv/biorxiv-10-64898-2026-12-09-772501-v1/fig-006.webp\", \"caption\": \"\", \"page\": 26, \"index\": 6, \"width\": 2221, \"height\": 1882}, {\"url\": \"assets/figures/biorxiv/biorxiv-10-64898-2026-12-09-772501-v1/fig-007.webp\", \"caption\": \"\", \"page\": 27, \"index\": 7, \"width\": 2518, \"height\": 2333}, {\"url\": \"assets/figures/biorxiv/biorxiv-10-64898-2026-12-09-772501-v1/fig-008.webp\", \"caption\": \"\", \"page\": 28, \"index\": 8, \"width\": 2195, \"height\": 1665}, {\"url\": \"assets/figures/biorxiv/biorxiv-10-64898-2026-12-09-772501-v1/fig-009.webp\", \"caption\": \"\", \"page\": 29, \"index\": 9, \"width\": 2284, \"height\": 1683}, {\"url\": \"assets/figures/biorxiv/biorxiv-10-64898-2026-12-09-772501-v1/fig-010.webp\", \"caption\": \"\", \"page\": 30, \"index\": 10, \"width\": 1182, \"height\": 921}, {\"url\": \"assets/figures/biorxiv/biorxiv-10-64898-2026-12-09-772501-v1/fig-011.webp\", \"caption\": \"\", \"page\": 31, \"index\": 11, \"width\": 1291, \"height\": 1092}, {\"url\": \"assets/figures/biorxiv/biorxiv-10-64898-2026-12-09-772501-v1/fig-012.webp\", \"caption\": \"\", \"page\": 32, \"index\": 12, \"width\": 1297, \"height\": 1149}, {\"url\": \"assets/figures/biorxiv/biorxiv-10-64898-2026-12-09-772501-v1/fig-013.webp\", \"caption\": \"\", \"page\": 33, \"index\": 13, \"width\": 1173, \"height\": 1141}, {\"url\": \"assets/figures/biorxiv/biorxiv-10-64898-2026-12-09-772501-v1/fig-014.webp\", \"caption\": \"\", \"page\": 34, \"index\": 14, \"width\": 1257, \"height\": 1181}]"
motivation: CAR-T疗效受T细胞耗竭、共刺激信号差异及免疫抑制微环境制约，亟需可预测扰动与临床结局的模型。
method: 整合49个单细胞队列和555万细胞，用低秩适配CellGemma-E4B与有界FiLM训练CAR-CellGemma，单次前向预测扰动残差。
result: 在未见扰动和六个外部中心优于基线；零样本筛选36种编辑与CAR构建，分层应答（AUROC约0.64）和PFS（C-index 0.747）。
conclusion: 表明语言条件连续扰动建模可统一CAR-T编辑筛选与跨中心疗效预测，为机制研究和临床决策提供工具。
paper_media_checked: true
reading_section: deep
---

## 摘要
嵌合抗原受体T细胞（CAR-T）疗法可在血液系统恶性肿瘤和难治性自身免疫病中诱导持久缓解，但其临床疗效仍受T细胞耗竭、共刺激信号差异以及免疫抑制性肿瘤微环境的限制。在此，我们整合了49个人类单细胞RNA测序队列，包含5,553,113个质控后细胞、546名患者或供者，以及覆盖20,273个基因的19,662个配对转变，用于训练CAR-CellGemma。CAR-CellGemma是一种语言条件化的连续扰动模型，构建于低秩适应的CellGemma-E4B骨干和带界特征级线性调制（FiLM）之上。CAR-CellGemma可在单次前向传播中预测全转录组扰动残差。在留出基准上，它在未见遗传扰动方面优于线性、图模型和单细胞基础模型基线，并在六个外部临床中心实现泛化。移除语言骨干会使六模块CAR通路一致性降至约六分之一（+0.301 对 +0.050）。将模型零样本应用于一个盲法临床淋巴瘤输注产品时，对36种编辑和CAR构建体进行计算机筛选，可回收已验证的干性表观遗传和检查点增强因子（SUV39H1、DNMT3A、PDCD1、TCF7、ID3、NR4A1），并优于T细胞受体和效应分子敲除对照（8/8对照为阴性；P = 0.0063）。在未接触临床结局标签的情况下，将模型迁移至446名基线患者后，CAR-CellGemma可在未见医院中分层临床缓解（AUROC = 0.638）和完全缓解（AUROC = 0.640），且输注后早期里程碑更新可改善无进展生存分层（疾病分层C-index = 0.747；Harrell C = 0.778）。

## Abstract
Chimeric antigen receptor T-cell (CAR-T) therapy induces durable remissions in hematologic malignancies and refractory autoimmune diseases, yet clinical efficacy remains constrained by T-cell exhaustion, variable co-stimulatory signaling, and immunosuppressive tumor microenvironments. Here, we harmonize 49 human single-cell RNA sequencing cohorts comprising 5,553,113 quality-controlled cells, 546 patients or donors, and 19,662 paired transitions across 20,273 genes to train CAR-CellGemma, a language-conditioned continuous perturbation model built on a low-rank adapted CellGemma-E4B backbone and bounded feature-wise linear modulation (FiLM). CAR-CellGemma predicts whole-transcriptome perturbation residuals in a single forward pass. Across held-out benchmarks, it surpasses linear, graph, and single-cell foundation-model baselines on unseen genetic perturbations and generalizes across six external clinical centers. Removing the language backbone degrades six-module CAR pathway concordance sixfold (+0.301 versus +0.050). Applied zero-shot to a blind clinical lymphoma infusion product, an in silico screen of 36 edits and CAR constructs recovers validated epigenetic and checkpoint enhancers of stemness (SUV39H1, DNMT3A, PDCD1, TCF7, ID3, NR4A1) over T-cell receptor and effector knockout controls (8/8 controls negative; P = 0.0063). Transferred without exposure to clinical outcome labels across 446 baseline patients, CAR-CellGemma stratifies clinical response (AUROC = 0.638) and complete response (AUROC = 0.640) across unseen hospitals, and early post-infusion landmark updating improves progression-free survival stratification (disease-stratified C-index = 0.747; Harrell C = 0.778).

---

## 论文详细总结（自动生成）

# CAR-CellGemma 论文结构化总结

## 1. 核心问题与研究背景

- **临床痛点**：CAR-T 疗法虽在血液肿瘤和难治性自身免疫病中可实现持久缓解，但原发耐药与复发仍常见，主要受三重因素制约：T 细胞内在耗竭及 NK 样功能失调、共刺激信号架构差异、骨髓/肿瘤微环境的髓系与基质免疫抑制，以及靶抗原下调或丢失。
- **数据割裂**：临床前扰动筛选（CRISPR KO/CRISPRa/模块化敲入/合成 CAR 信号库）与纵向临床 CAR-T 单细胞图谱在基因面板、元数据 schema、细胞类型定义上互不兼容，难以联合建模“基因改造 × 体内微环境”对转录轨迹的共同影响。
- **方法学缺口**：
  - 单细胞基础模型（Geneformer、scGPT、scFoundation、UCE）与扰动预测器（GEARS、CPA）在**未见扰动**上常被证明不如正则化线性基线（Coexpr-SVD、Ridge）。
  - 自回归单细胞语言模型（CellGemma）支持自然语言条件化，但逐 token 生成需数十秒/扰动、将连续表达压缩为离散 rank token，且在不规范临床样本上易产生线粒体/血红蛋白伪影。
  - 现有临床结局预测器（ScRAT、PERCEPTION、CellPhenoX）仅基于**静态治疗前**细胞图谱推断风险，未建模输注后 T 细胞与肿瘤细胞的转录响应。
- **整体含义**：论文试图用一个统一的“语言条件连续扰动模型”，同时打通**临床前编辑筛选**与**跨医院临床结局预测**，回答“如何快速、可泛化地预测 CAR-T 扰动后的全转录组响应，并将其转化为患者层面的疗效分层”。

## 2. 方法论

### 2.1 核心思想
- 将扰动预测建模为**连续残差回归**而非离散 token 生成：给定基线表达，单次前向预测全部 20,273 个基因的表达偏移。
- 用**预训练语言骨干编码生物学先验**（基因功能、CAR 信号基序、基线细胞句子），再通过**有界 FiLM** 调制连续表达编码器，实现“知识条件化”的扰动特异性。

### 2.2 数据 harmonization
- 统一到固定的 **20,273 基因 HGNC 词表**，每队列带二值“实测基因掩码”，中位覆盖率 96.0%。
- 计数矩阵按 library size 归一化至 10⁴ 并做 log(1+x)；QC 去除低 UMI、高线粒体比例、双细胞。
- 配对转变聚合为**患者/供者隔室级 pseudobulk 与 metacell**，共 19,662 对、12,143 个扰动实体/临床状态。

### 2.3 模型架构
- **语言骨干**：CellGemma-E4B（42 层 Gemma 4 因果语言模型，跨层共享 KV 注意力）。
  - 仅对 **258 个 KV-sharing-safe 的 query/output/MLP 线性投影**挂 rank-16 LoRA（占骨干参数 **0.446%**）。
  - 40/42 层选择性梯度检查点 + 缓存保持共享 KV 前向，验证隐藏态余弦 **0.999999** 的位精确一致性。
- **结构化生物语境提示**：扰动身份、扰动模式、GO 描述符、合成 CAR 胞内信号基序、细胞隔室、按 rank 排序的 top-1,000 基线表达基因句子。
- **池化与投影**：末层掩码均值池化得 2,560 维向量，投影为 `h_ctx ∈ R^512`。
- **表达编码**：`[x_ctrl, x_base − x_ctrl]` 编码为 `h_expr ∈ R^512`。
- **有界 FiLM 调制**：
  - `γ = 1 + 0.25·tanh(W_γ h_ctx)`，`β = W_β h_ctx`
  - `h_mod = γ ⊙ h_expr + β`
- **融合与解码**：
  - 拼接 `[h_ctx | h_mod | h_ctx ⊙ h_mod] ∈ R^1536`，经两层 SiLU 残差 MLP 得 `h_fused ∈ R^512`
  - 单次解码：`Δ_neural = W_dec h_fused + 0.25·tanh(W_diag h_fused) ⊙ x_ctrl`
- **两种推理模式**：
  - **Pure**：`r̂ = max(−x_base, Δ_neural)`
  - **Skip（Ridge 锚定）**：`r̂_skip = max(−x_base, r̂_ridge + tanh(g₀ + g_φ(h_ctx))·Δ_neural)`，其中 `r̂_ridge` 为训练队列内严格拟合的 512-HVG 分组 out-of-fold Ridge 残差，`g₀ = 0.55`；解码器与门控末层零初始化，使 Step 0 精确等于 Ridge 基线。

### 2.4 训练策略
- **800 优化步**：50 步 head-only warmup（lr = 10⁻³）+ 750 步联合训练（LoRA lr = 5×10⁻⁵，有效 batch = 16）。
- **五桶极性平衡采样**：30% 临床 CAR-T、25% CRISPR LOF、18% CRISPR GOF/KI、15% 合成 CAR 构建、12% 细胞因子/药物筛选；另加 132 条基础模型自蒸馏 replay prompt。
- **技术伪影控制**：将 MT-、HB-、核糖体应激转录本从临床训练损失掩码 `M_b` 中排除，实现“学习到的目标卫生”，推理时不做掩码。
- **六项生物复合损失**：
  - `L_dense = 1.0·L_Huber(0.25)(M_b) + 1.5·L_Huber(0.25)(T512) + 0.50·(1
