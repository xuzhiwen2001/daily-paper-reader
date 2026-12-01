---
title: "CARD: causal representation and continuous dynamics for generalizable cellular perturbation response prediction"
title_zh: CARD：用于可泛化细胞扰动响应预测的因果表征与连续动力学
authors: "Fan, L., Wang, Y., Yin, C., Shan, S., Gu, Q., Liu, Y., Li, H., Lu, H., Chen, M., Lu, B., Gao, X., Feng, X., Sun, H."
date: 2026-11-30
pdf: "https://www.biorxiv.org/content/10.64898/2026.11.26.769387v1.full.pdf"
tags: ["query:virtual-cell"]
score: 10.0
evidence: 用连续动力学生成式预测细胞扰动响应
tldr: 细胞对基因扰动的响应预测受系统偏差干扰，且端点模型难刻画状态转变过程。CARD将初始细胞状态、扰动基因语义与局部因果调控上下文结合，用整流流模型学习从扰动前到扰动后的连续动态。在五个单细胞扰动数据集上，CARD在单基因、双基因及未见扰动预测中均优于现有方法，并能识别疾病相关转变的关键调控因子。该框架为可泛化的干预建模提供了因果与动态结合的新思路。
source: biorxiv
selection_source: fresh_fetch
motivation: 现有扰动响应预测易受系统变异干扰，端点模型也难以揭示干预如何重塑细胞状态，因此需要兼顾因果表征与连续动态的可泛化方法。
method: CARD整合初始细胞状态、扰动基因语义和局部因果调控上下文，以整流流模型条件化建模从无扰动到扰动状态的连续转变。
result: 在五个单细胞扰动数据集上，CARD在单基因、双基因和未见扰动预测中稳定优于现有方法，并优先恢复扰动特异响应、识别疾病相关关键调控因子。
conclusion: CARD表明因果调控表征与连续动力学结合可提升细胞干预响应的可泛化预测，并可通过药物相关基因代理扩展到药物诱导的转录响应。
---

## 摘要
预测细胞对遗传扰动的响应仍具挑战性，因为系统性变异可能掩盖扰动特异性效应，而基于终点的模型对干预如何重塑细胞状态所提供的洞察有限。在此，我们提出 CARD，一种将因果调控表征与连续动力学相耦合的生成式框架，用于建模扰动诱导的响应。CARD 整合初始细胞状态、被扰动基因语义以及局部因果调控背景，以条件化一个刻画从未扰动状态到扰动状态连续转变的 rectified-flow 模型。在五个单细胞扰动数据集上，CARD 在单基因、双基因和未见扰动方面始终优于现有方法。除预测准确性外，CARD 优先恢复了对细胞周期各阶段系统性偏倚具有鲁棒性的扰动特异性响应，并识别了疾病相关细胞转变的关键调控因子。CARD 还可通过药物相关基因代理，从遗传扰动泛化到药物诱导的转录响应。总之，这些结果确立了 CARD 作为一个具有因果基础且动态的框架，用于可泛化干预建模，推动虚拟细胞模型迈向更可靠的细胞响应预测。

## Abstract
Predicting cellular responses to genetic perturbations remains challenging because systematic variation can obscure perturbation-specific effects, while endpoint-based models provide limited insight into how interventions reshape cellular states. Here we introduce CARD, a generative framework coupling causal regulatory representation with continuous dynamics to model perturbation-induced responses. CARD integrates initial cellular state, perturbed-gene semantics and local causal regulatory context to condition a rectified-flow model of continuous transitions from unperturbed to perturbed states. Across five single-cell perturbation datasets, CARD consistently outperformed established methods for single-gene, dual-gene and unseen perturbations. Beyond predictive accuracy, CARD preferentially recovered perturbation-specific responses robust to systematic bias across cell-cycle phases and identified key regulators of disease-associated cellular transitions. CARD can also generalized from genetic perturbations to drug-induced transcriptional responses through drug-associated gene proxies. Together, these results establish CARD as a causally grounded and dynamic framework for generalizable intervention modelling, advancing virtual-cell models towards more reliable prediction of cellular responses.

---

## 论文详细总结（自动生成）

## 1. 核心问题与整体含义

- **研究背景**：单细胞 CRISPR 扰动筛选（如 Perturb-seq）使大规模刻画基因扰动后的转录组响应成为可能，但实验可覆盖的扰动空间远小于基因组组合空间，尤其双基因扰动和未见扰动难以直接测量。
- **核心问题**：现有扰动响应预测模型多学习“观测状态之间的统计映射”，容易把批次效应、技术噪声、细胞状态异质性、细胞周期等系统变异误当作扰动特异性响应，产生假阳性；同时，基于终点的预测难以刻画干预如何连续重塑细胞状态。
- **整体含义**：论文主张扰动预测本质上是**干预建模**问题，可靠模型不仅要重构扰动后状态，还要区分“扰动导致的变化”与“系统变异相关的变化”，并泛化到未见、双基因及跨模态干预。CARD 试图把因果调控表征与连续动力学结合，推动虚拟细胞模型从“重现观测状态”走向“预测干预响应”。

## 2. 方法论

### 2.1 核心思想

CARD 将每个扰动表示为由三个生物 determinants 构成的条件：

- **初始细胞状态**：扰动发生时细胞处于什么转录状态；
- **被扰动基因的功能语义**：扰动基因“做什么”；
- **局部因果调控上下文**：扰动基因“调控什么”、效应可能沿哪些调控关系传播。

这三类表征经门控融合形成扰动特异性条件向量，条件化一个 rectified-flow 生成模型，学习从无扰动状态到扰动后状态的连续转变。

### 2.2 上下文表征模块

- **初始细胞状态嵌入**：用两层 MLP + BatchNorm 将控制细胞表达谱映射为 \(h_{\text{state}}\)。
- **基因功能嵌入**：使用预训练 GenePT 向量作为基因功能先验；对每个扰动基因做共享线性投影并加和，双基因扰动采用加性组合，得到 \(h_{\text{func}}\)。
- **因果调控上下文嵌入**：
  - 从共表达网络出发，对候选基因对做条件独立性检验，剔除可由其他变量解释的关联，构建无向“因果骨架”；
  - 保留边以绝对 Pearson 相关加权；
  - 用 GNN 在骨架上传播基因位置嵌入；
  - 对扰动基因及其一阶邻居进行扰动中心聚合，单基因赋予扰动基因更高权重，双基因分别计算后平均，对照样本取全基因均值，得到 \(h_{\text{graph}}\)。
- **自适应门控融合**：拼接三类嵌入，经两层网络生成逐特征门控，并以残差路径保留原始条件信息，输出条件向量 \(c\)。

### 2.3 连续动力学模块

- 将无扰动状态记为 \(z(0)\)，观测扰动后状态记为 \(z(1)\)，学习条件速度场 \(v_\theta(z,t,c)\)。
- 训练时采样时间 \(t\sim U(0,1)\)，沿线性路径构造中间状态：
  \[
  z(t)=(1-t)z(0)+t z(1)
  \]
  目标速度为 \(z(1)-z(0)\)。
- 速度网络以当前状态、正弦时间嵌入和条件向量 \(c\) 为输入，主干采用 **KAN（Kolmogorov-Arnold Network）** 层，结合 SiLU 基路径与可学习 B 样条路径；输出投影初始化为零以稳定训练。
- 训练目标为 rectified-flow 速度匹配损失，并加入 KAN 样条系数正则；使用 AdamW、步进学习率衰减和逐元素梯度裁剪。
- 推理时从观测控制状态 \(z(0)\) 出发，数值积分学习到的速度场至 \(t=1\)，使用固定步长 Euler 积分得到预测扰动后状态。
- 泛化逻辑：条件化于细胞状态、基因功能和因果调控上下文，而非绑定训练中见过的扰动，因此可推广到未见扰动和双基因组合。

### 2.4 下游应用思路

- 用模拟扰动识别驱动细胞状态转变的候选调控因子；
- 通过药物相关基因代理，将遗传扰动知识迁移到药物诱导的转录响应预测和药物重定位评估。

## 3. 实验设计

### 3.1 数据集与场景

- **五个单细胞扰动数据集**：
  - Adamson：未折叠蛋白响应相关 Perturb-seq；
  - Dixit：Perturb-seq；
  - K562 与 RPE1：Replogle 基因组规模 Perturb-seq；
  - Norman：双基因组合扰动数据。
- **单基因扰动预测**：在 K562、RPE1、Dixit、Adamson 上评估。
- **双基因扰动预测**：在 Norman 上按训练可见性分为：
  - `combo_seen0`：双基因组合完全未见；
  - `combo_seen1`：部分见过；
  - `combo_seen2`：完全见过。
- **细胞周期偏倚分析**：Adamson 中 68,603 个细胞按 G0/G1、S、G2/M 分期，定义细胞周期独立响应基因（CCIRGs）作为扰动特异性参考。
- **疾病相关转变应用**：人胰腺 β 细胞 ND→T2D，8,961 个 ND β 细胞、6 个扰动条件、287 个 T2D 细胞、3,007 个共享基因。
- **药物响应与重定位应用**：sci-Plex 药物扰动数据；Fulvestrant、Capecitabine、Fluorouracil 在 MCF7 中评估；Bosutinib 在 K562 CML 与 MCF7 乳腺癌细胞间做跨疾病背景分析。

### 3.2 Benchmark 与对比方法

- 对比方法：**CPA、GEARS、BioLord、CellOracle-GRN**。
- 主要指标：
  - NMSE（归一化均方误差）；
  - Pearson correlation；
  - Pearson delta；
  - 错误方向比例（fraction of incorrectly predicted directions）。
- 评估重点：由于多数基因扰动后变化很小，全转录组指标可能被非响应基因主导，因此主要评估 **top-20 DEGs**，全转录组指标作为补充。
- 主实验使用 **五个随机种子**。

### 3.3 主要实验组

- 单基因扰动：4 个数据集，多指标比较。
- 双基因扰动：Norman 三种 seen 设置，另含代表性扰动 ECT2、CDKN1A+CDKN1B 的个案展示。
- 细胞周期偏倚：phase-specific DEG 分析、CCIRGs precision 与 capture rate；FARSB、EIF2B2 等 held-out 扰动。
- 消融实验：在 Adamson、Dixit、Norman 上比较：
  - 去掉预训练基因语义嵌入（w/o GPT Emb）；
  - 去掉局部因果图引导（w/o CauG）；
  - 将 KAN 速度场替换为 MLP。
- 下游应用：
  - 胰腺 β 细胞 ND→T2D 转变预测与调控因子优先级；
  - 药物响应预测：Fulvestrant/CDK6、Capecitabine/PIK3CA、Fluorouracil/IGF2BP2 代理；
  - Bosutinib 跨疾病背景重定位案例：K562 中 154 个 DEG、MCF7 中 364 个 DEG、47 个共享基因；用 EIF4G1 代理模拟 MCF7，恢复 27/47 个共享响应基因（57.4%），并做通路富集。

## 4. 资源与算力

- 论文正文、方法和可用文本中**未明确报告 GPU 型号、GPU 数量、训练时长、总计算量或能耗**。
- 仅报告了优化相关设置：AdamW、步进式学习率衰减、逐元素梯度裁剪、五个随机种子等。
- 因此无法从文中判断其计算成本，也无法评估不同方法在算力预算上是否完全对等；这对复现性和基线公平比较构成一定限制。

## 5. 实验数量与充分性

- **实验数量较多**：
  - 单基因预测覆盖 4 个数据集；
  - 双基因预测覆盖 Norman 的 3 种泛化设置；
  - 使用 5 个随机种子；
  - 包含多指标评估、代表性扰动个案、细胞周期偏倚分析、3 个数据集上的消融实验；
  - 另有胰腺 β 细胞疾病转变和药物响应/重定位两个下游应用。
- **充分性**：
  - 主基准覆盖单基因、双基因、未见组合和系统偏倚，维度较全面；
  - 细胞周期分析不仅看重构误差，还看扰动特异性与方向一致性，评估视角较深入；
  - 消融实验验证了三类表征和 KAN 速度场的互补贡献。
- **客观与公平性**：
  - 使用统一指标、多个随机种子，并报告 top-20 DEG 与全转录组指标，整体较规范；
  - 但文中未说明基线方法的超参数搜索预算、训练轮数或算力对齐情况，难以完全排除基线未充分调优的可能；
  - top-20 DEG 评估聚焦响应基因，能突出扰动信号，但也可能对全局表达保真度的代表性有限，因此作者保留全转录组指标作为补充；
  - 预印本尚未经同行评审，结论仍需独立复现和实验验证。

## 6. 主要结论与发现

- CARD 在五个单细胞扰动数据集上，对单基因、双基因及未见扰动均稳定优于 CPA、GEARS、BioLord 和 CellOracle-GRN。
- 在 K562 上 top-20 DEG 的 NMSE 为 0.67，优于 GEARS/BioLord 的 0.71、CPA 的 0.96 和 CellOracle-GRN 的 1.28；在 RPE1 上 NMSE 为 0.56，为最低。
- CARD 同时较好保持转录组整体相关性及扰动响应方向，错误方向比例较低。
- 在 Norman 最严格的 `combo_seen0` 设置中，CARD 的 top-20 DEG 中位 NMSE 约 0.42，而 CPA 和 CellOracle-GRN 超过 0.95；错误方向比例为 0.13，CPA 为 0
