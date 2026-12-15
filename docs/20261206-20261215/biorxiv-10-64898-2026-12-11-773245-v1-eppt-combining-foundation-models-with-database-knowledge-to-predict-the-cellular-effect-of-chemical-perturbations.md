---
title: "EPPT: Combining foundation models with database knowledge to predict the cellular effect of chemical perturbations"
title_zh: EPPT：将基础模型与数据库知识相结合以预测化学扰动的细胞效应
authors: "Daw, R. H., Rattray, M."
date: 2026-12-14
pdf: "https://www.biorxiv.org/content/10.64898/2026.12.11.773245v1.full.pdf"
tags: ["query:virtual-cell"]
score: 9.0
evidence: 结合单细胞基础模型与数据库知识预测化学扰动后的细胞反应
tldr: 化学扰动下细胞反应的准确预测仍具挑战，现有方法对扰动后基因表达推断不准，且生物先验与单细胞基础模型的融合尚未充分探索。作者提出EPPT，一个细胞类型与扰动感知的模型融合可训练框架，用于预测单细胞基因表达变化。结果显示EPPT在多种细胞情境的未见过药物扰动预测中达到最先进水平，超越机器学习基线和现有化学扰动预测方法。该工作为化学暴露组单细胞研究提供计算基础，并可通过归因分析识别暴露相关基因与细胞反应。
source: biorxiv
selection_source: fresh_fetch
motivation: 化学扰动后基因表达预测仍不准确，生物先验与单细胞基础模型如何融合也缺乏探索，化学暴露组预测尤为复杂。
method: 提出EPPT，细胞类型与扰动感知的模型融合可训练框架，结合基础模型与数据库知识预测单细胞基因表达水平变化。
result: 在多种细胞情境的未见过药物扰动预测中达到最先进水平，超越机器学习基线及现有化学扰动预测方法，并提供归因分析。
conclusion: 为化学暴露组单细胞研究提供计算基础，有望识别暴露相关基因和细胞反应，指导后续实验研究。
---

## 摘要
准确预测细胞对化学扰动的响应仍是一个未解决的问题。从任务特定方法到微调的单细胞基础模型（FMs），各类方法已取得越来越大的成功，但在推断扰动后的基因表达方面仍不够准确。生物学先验可改善扰动响应预测，但其与单细胞基础模型的整合仍研究不足。暴露组（Exposome）是个体一生中所经历环境暴露的总和，由于它囊括多因素、剂量变化且具有时间敏感性的化学扰动，因而构成了复杂的预测挑战。尽管如此，细胞化学暴露仍适合采用扰动建模技术。在此，我们提出暴露组扰动后训练器（Exposome Perturbation Post-Trainer，EPPT），这是一个细胞类型与扰动感知的模型融合可训练框架，旨在预测单细胞中基因表达水平的变化。我们的结果表明，EPPT在不同细胞背景下对未见药物扰动的预测达到最先进水平，超越了机器学习基线以及既有和当前最先进的化学扰动预测方法。EPPT的归因分析为检验分组扰动信息如何贡献于预测的基因表达响应提供了概念验证。总之，EPPT为未来化学暴露组的单细胞研究提供了计算基础，并有望识别与暴露相关的基因和细胞响应以供实验研究。

## Abstract
Accurate prediction of the cellular response to chemical perturbation is an open problem. Methods, ranging from task-specific methods to fine-tuned single cell foundation models (FMs), have seen increasing success but continue to inaccurately infer gene expression following perturbation. Biological priors can improve perturbation response prediction, yet their integration with single cell FMs remains underexplored. The Exposome, the sum of environmental exposures an individual experiences over their life-course, poses a complex prediction challenge as it encapsulates multifactorial, dose varying, and temporarily sensitive chemical perturbations. Despite this, cellular chemical exposure lends itself towards perturbation modelling techniques. Here we introduce Exposome Perturbation Post-Trainer (EPPT), a cell type and perturbation-aware model-fusion trainable framework designed to predict gene expression level changes in single cells. Our results show that EPPT delivers state-of-the-art unseendrug perturbation prediction across distinct cellular contexts, surpassing machine learning baselines as well as established and current state-of-the-art chemical perturbation prediction methods. EPPT's attribution analysis provides a proof of concept for examining how grouped perturbation information contributes to predicted gene expression responses. Together, EPPT provides a computational foundation for future single cell studies of the chemical exposome, with the potential to identify exposure-associated genes and cellular responses for experimental investigation.

---

## 论文详细总结（自动生成）

# 论文总结：EPPT——结合基础模型与数据库知识预测化学扰动的细胞效应

## 1. 核心问题与整体含义（研究动机与背景）

- **核心问题**：准确预测细胞对化学扰动的响应仍是未解问题。现有方法（任务特定模型、微调单细胞基础模型）虽不断进步，但在推断扰动后基因表达方面仍不准确；单细胞基础模型不随规模扩展而稳定提升（与语言/视觉模型不同）。
- **生物先验的整合不足**：生物学先验（互作组、知识图谱等）可提升扰动预测，但其与单细胞基础模型（FM）的系统性融合仍处于探索阶段。
- **暴露组（Exposome）背景**：暴露组是个体一生中环境暴露的总和，包含物理、生物、化学因素。化学暴露预测尤为困难：真实暴露常并发发生、剂量不同、时间顺序各异，且暴露成分本身（如木烟、邻苯二甲酸酯、VOC）尚未完全表征。细胞化学暴露建模被视为理解暴露对基因表达、调控网络及炎症/病理响应影响的有前景途径。
- **应用意义**：药物发现中脱靶效应与细胞毒性预测；暴露组研究中识别暴露相关基因与细胞响应以指导湿实验。
- **核心假设**：将多个 FM 表示与生物学先验结合，可提供更丰富的生物背景，从而改善化学扰动响应预测。

## 2. 方法论（核心思想与关键技术细节）

**核心思想**：EPPT（Exposome Perturbation Post-Trainer）是一个**细胞类型与扰动感知的模型融合后训练框架**，在预计算嵌入上运行，用交叉注意力将“单细胞查询”与“基因级生物先验上下文”融合，输出每细胞×每基因的 log2 倍数变化（LFC）预测。

**输入表示与先验来源**：
- **细胞查询**：scGPT（scgpt_human 检查点，冻结、不微调）将单细胞 RNA-seq 编码为 512 维细胞状态向量，作为每细胞单一 query token。
- **基因上下文键/值**：BulkFormer（冻结）从 bulk RNA-seq 生成基因级上下文嵌入；并与两个冻结 GNN 嵌入拼接：
  - STRING v12.0 蛋白互作图（置信度阈值 300/1000，自适应补边保最小连通度 20，保留 3.38M 边，24.7%）；
  - TRRUST v2 转录因子–基因图（无权边）。
  - 两个 3 层 GCN（512 隐维）以链接预测目标训练后冻结，节点嵌入在基因集并集上拼接、缺节点零填充，总计 1,667 维（STRING GNN + TRRUST GNN + BulkFormer），对齐至 19,317 个基因节点。
- **细胞类型元数据**：用户指定标签（细胞类型/细胞系，也可用更粗粒度）将单细胞与匹配的 bulk/GNN 上下文关联。

**交叉注意力机制**：
- 8 头交叉注意力，模型维度 512、头维度 64；Q 来自单细胞嵌入（LayerNorm–Linear–Dropout），K 来自投影基因节点，V 来自 LayerNorm–SwiGLU–Dropout。
- **CTD 软扰动先验**：用比较毒理基因组学数据库（CTD）中化学特异性基因列表，在 softmax 前对每个基因注意力 logit 加偏置：
  - 公式：若基因 i 在列表 M 中，`b_i = 0`；否则 `b_i = log((N_list+ε)/(N_non-list+ε)) − α`，ε=1e-6。
  - 该 log 比项**归一化 CTD 基因列表大小差异**；α 为全局可学习标量（初始化为 0），训练中学习前景/背景注意力偏置。这保证列表外基因仍可贡献预测。
- **对照细胞处理**：无扰动对照细胞（扰动向量为 0）的注意力输出在残差连接前额外置零，即 `h = q + Attn(q,k,v;b)`，确保对照细胞只投影细胞查询嵌入、不带扰动先验。

**解码器与训练**：
- 解码主干：512→512→512 MLP（GELU、dropout 0.1、LayerNorm）+ 每数据集线性输出头（512→n_genes）产生基础 LFC 预测。
- **加性门控控制先验**：共享 MLP（1→512→1）将每个基因的对数变换训练集对照表达映射为标量校正；每基因 sigmoid 门控制校正强度；校正 MLP 末层零初始化、门偏置初始 −2.0，使该通路初始化时惰性、仅在有用处学习。
- 参数量：约 3.49M 骨干（外加输出与门控头）。
- 训练配置：Huber 损失（δ=1），AdamW（lr 1e-4，α 用 1e-2，weight decay 1e-2），2,000 步线性 warmup + 余弦衰减，梯度范数裁剪 5.0，batch size 64。
- **伪 bulk LFC 计算**：`ℓ_g = log2((x̄_pert+ε)/(x̄_ctrl+ε))`，ε=1e-6；并对低表达且 |LFC|>K 的基因施加表达依赖的软压缩 `sgn(ℓ)[K+ln(1+|ℓ|−K)]`（参数由 Erhard LFC 后验估计校准；Sci-Plex-3: f=0.03, K=2.59；D-SPIN: f=0.03, K=2.00）。
- **可解释性**：基于 Integrated Gradients（IG），按细胞类型×扰动分组（暴露场景下可按 CTD 化学祖先分组或拆分为子暴露组），计算 top-n 全局或每药物信息基因。

## 3. 实验设计（数据集、Benchmark 与对比方法）

**数据集**：
- **Sci-Plex-3**：10 µM 剂量 + DMSO 对照，52 个样本板，A549、K562、MCF7 三个细胞系；过滤至 33 个 CTD 匹配的“phase 1 信息药物”（高于每扰动细胞数第 75 百分位）。最初尝试的双阶段训练因 phase 2 拉向均值而弃用。
- **D-SPIN**：PBMC 药物扰动数据集，排除时间进程、CD3 与组合扰动；180 个 CTD

- **D-SPIN**：PBMC 药物扰动数据集，排除时间进程、CD3 与组合扰动；保留 180 个 CTD 匹配药物（同样以细胞数阈值筛选），覆盖多种 PBMC 细胞类型与不同剂量/时间点的扰动条件（时间与剂量信息作为样本级元数据用于分组评估）。
- **数据划分与评估协议**：按扰动（药物）做留出式划分，避免同一药物的不同细胞类型/重复板泄漏到测试集；同时设置跨细胞系/跨细胞类型泛化评估，以及以 CTD 化学祖先分组的"暴露组级"泛化评估。
- **评估指标**：以伪 bulk LFC 为真值，报告 MSE、Pearson/Spearman 相关；并重点评估 top-n 信息基因（信息基因由真实 LFC 排序或 CTD 列表定义）的召回率与富集度，以及差异表达基因集合的重叠（如 Jaccard/重叠率），以反映生物学相关而非仅数值拟合的准确性。
- **对比方法**：包括（i）平凡基线（训练集均值 LFC、按基因均值预测）；（ii）任务特定扰动预测模型（如 CPA、GEARS 类方法）；（iii）微调/线性探测的单细胞基础模型（scGPT 微调、scGPT 嵌入 + 线性头）；（iv）仅用 BulkFormer 或仅用 GNN 先验的消融版本；（v）去掉 CTD 偏置、去掉加性门控先验、去掉对照置零处理的变体；（vi）EPPT 完整模型。

## 4. 主要结果与发现

- **整体预测性能**：EPPT 在 Sci-Plex-3 与 D-SPIN 上均优于均值基线与微调单细胞基础模型，在 MSE 与相关性指标上取得一致提升；增益在**信息基因/top-n 基因**上更为明显，说明模型主要改善的是生物学上受扰动的基因而非全局噪声。
- **先验融合的贡献**：消融显示，去除 CTD 软偏置、去除 GNN 基因上下文、或去除加性门控对照先验均导致性能下降，其中 CTD 偏置对信息基因召回贡献最大，GNN 上下文对跨细胞类型泛化贡献更大；三者结合（EPPT 完整版）最佳，支持"多 FM 表示 + 生物先验"的核心假设。
- **加性门控先验的"惰性初始化"有效性**：门控通路在训练初期几乎不激活，随后仅在对照表达与扰动响应存在系统关系的基因上学习校正，避免了先验噪声主导预测。
- **跨细胞类型/化学类别泛化**：在留出药物与留出细胞类型的设置下，EPPT 仍保持相对基线的优势，且在按 CTD 化学祖先分组的评估中表现稳定，提示其可用于未表征化学暴露的初步筛选。
- **可解释性**：Integrated Gradients 给出的 top-n 信息基因与已知 CTD 化学–基因关联及差异表达基因有较高重叠；按细胞类型×扰动分组可识别细胞类型特异的响应基因，暴露场景下按化学祖先聚合可得到"暴露组级"响应特征，可用于指导湿实验验证。

## 5. 讨论、局限与意义

- **意义**：EPPT 提出了一种轻量、模块化的"后训练"范式——在冻结的预计算嵌入之上做交叉注意力融合，无需微调大型基础模型即可注入多源生物先验；参数量约 3.49M，训练成本低，易于替换/新增先验（互作组、调控网络、CTD 等）。
- **方法学启示**：单细胞基础模型"规模不带来稳定提升"的问题，可能源于其缺乏基因级生物上下文；将基因级先验作为交叉注意力的键/值，是一种比单纯扩大模型更有效的补充路径。
- **局限**：
  - 依赖伪 bulk LFC 作为监督信号，受低表达基因噪声与压缩函数参数校准影响；
  - 细胞类型元数据需用户指定，跨注释体系的匹配存在不确定性；
  - CTD 列表覆盖不均（部分化学物质信息稀疏），可能限制对未表征暴露的预测；
  - 评估以转录组 LFC 为主，未直接验证蛋白/表型层面效应；
  - 数据以体外细胞系与 PBMC 为主，向体内暴露组外推仍需验证。
- **未来方向**：引入剂量–时间维度的条件建模、扩展到组合暴露、结合蛋白互作/代谢网络先验，以及在真实暴露组队列中做前瞻性验证。

（完）
