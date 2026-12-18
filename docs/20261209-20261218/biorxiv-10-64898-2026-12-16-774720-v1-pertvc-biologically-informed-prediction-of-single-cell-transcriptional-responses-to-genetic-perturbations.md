---
title: "PertVC: biologically informed prediction of single-cell transcriptional responses to genetic perturbations"
title_zh: PertVC：生物学信息引导的遗传扰动单细胞转录响应预测
authors: "Liu, G., Wang, T., He, H., Zhou, Q., Qi, X., Guo, S., Chang, S., Yan, J., Hu, J., Wang, H., Liu, J., Lin, Y., Li, S., Jiang, J., Feng, G., Wang, Y., Yang, G., Li, X."
date: 2026-12-17
pdf: "https://www.biorxiv.org/content/10.64898/2026.12.16.774720v1.full.pdf"
tags: ["query:virtual-cell"]
score: 10.0
evidence: 面向虚拟细胞建模的遗传扰动单细胞转录响应预测
tldr: 单细胞虚拟建模中，遗传扰动响应预测在未见扰动与细胞背景下泛化不足，尤其难以准确识别扰动诱导的差异表达基因。PertVC 融合多源先验引导的扰动编码与 DEG 感知学习，构建生物信息驱动的预测框架。它在多个公开基准的单基因与组合扰动任务上达到最先进性能，并捕捉功能相关基因扰动的生物一致响应。该工作还系统筛选评价指标、分析泛化因素，为准确预测与可解释评估提供支撑。
source: biorxiv
selection_source: fresh_fetch
motivation: 现有深度学习与线性基线在未见扰动和细胞背景下泛化有限，且对扰动诱导的差异表达基因预测不准，亟需生物先验驱动的建模与更可靠的评价体系。
method: PertVC 将多源先验引导的扰动编码与 DEG 感知学习相结合，系统筛选判别性指标，并分析扰动覆盖度等泛化影响因素。
result: 在多个公开基准上，PertVC 于单基因和组合扰动预测中取得最先进性能，优于现有深度学习方法与线性基线，并能捕捉功能相关基因扰动的生物一致转录响应。
conclusion: PertVC 提供了生物依据充分的扰动预测、多维评价与泛化分析框架，有助于基因调控解析和治疗发现。
---

## 摘要
准确地在计算机中预测细胞对遗传扰动的转录响应，对于解析基因调控和推动治疗发现至关重要。然而，虚拟细胞建模面临的一个根本挑战是模型在未见扰动和细胞情境中的泛化能力有限，尤其是在准确预测扰动诱导的差异表达基因（DEGs）方面。在此，我们提出 PertVC，这是一个融合多源先验引导的扰动编码与 DEG 感知学习的生物学信息引导框架，旨在提升扰动响应预测的准确性与泛化能力。我们进一步系统地筛选具有判别力的评估指标，并探究模型泛化背后的因素，强调了扰动覆盖度的重要性。在多个公开基准测试中，PertVC 在单基因与组合扰动预测方面均取得了最先进的性能，在整体评估中优于现有深度学习方法与线性基线。此外，PertVC 能够捕捉功能相关基因受扰动时具有生物学一致性的转录响应。综上，PertVC 为准确扰动预测、多维评估与泛化分析提供了一个具有生物学依据的框架。

## Abstract
Accurate in silico prediction of cellular transcriptional responses to genetic perturbations is critical for deciphering gene regulation and advancing therapeutic discovery. However, a fundamental challenge in virtual cell modeling is the limited generalization across unseen perturbations and cellular contexts, particularly in accurately predicting perturbation-induced differentially expressed genes (DEGs). Here, we introduce PertVC, a biologically informed framework that integrates multi-source prior-guided perturbation encoding and DEG-aware learning to improve the accuracy and generalizability of perturbation response prediction. We further systematically select discriminative evaluation metrics and investigate the factors underlying model generalization, highlighting the importance of perturbation coverage. Across multiple public benchmarks, PertVC achieves state-of-the-art performance in single-gene and combinatorial perturbation prediction, outperforming existing deep learning methods and linear baselines in overall evaluations. Furthermore, PertVC captures biologically coherent transcriptional responses to perturbations of functionally related genes. Together, PertVC provides a biologically grounded framework for accurate perturbation prediction, multidimensional evaluation, and generalization analysis.

---

## 论文详细总结（自动生成）

# PertVC 论文结构化总结

## 1. 核心问题与整体含义（研究动机与背景）

- **应用背景**：单细胞 RNA 测序（scRNA-seq）与 CRISPR 类基因扰动实验（敲除、敲低、激活、过表达）是解析基因调控网络、识别治疗靶点的核心手段，但实验成本高、耗时长，大规模组合扰动尤为困难。因此，**在计算机中（in silico）预测扰动后的单细胞转录响应**（虚拟细胞建模）成为可扩展的替代方案。
- **现有方法与问题**：
  - 方法已从统计模型演进到深度学习：scGen（VAE + 潜空间算术）、GEARS（基因共表达 + GO 图神经网络）、CPA（条件生成框架），以及 scGPT、scFoundation、Geneformer、GeneCompass、STATE 等单细胞基础模型。
  - **评估不一致**：已有系统性基准显示简单基线（均值预测、线性模型）在未见单基因/组合扰动上可匹敌甚至优于复杂深度模型（Ahlmann-Eltze et al.）；而另一类研究在更合理校准、具有生物相关性的指标下发现深度模型确实优于基线。结论分歧凸显**评估协议与指标选择对结论的高度敏感性**。
  - **三大技术缺口**：① 多源互补生物知识如何融合以提升对未见扰动的迁移仍不清楚；② 常规训练目标偏重全局转录组重建，**低估了扰动诱导的差异表达基因（DEGs）**；③ 跨扰动、跨数据集、跨细胞情境泛化的**决定因素缺乏系统理解**；④ 提升的计算预测是否对应**功能相关基因（如蛋白复合物组分）间的生物学一致响应**尚待检验。
- **整体含义**：论文提出 **PertVC**，一个"生物学信息引导"的扰动响应预测框架，同时配套"判别性指标筛选 + 多维评估 + 泛化因素定量剖析 + 生物一致性验证"，试图把该领域从"单一指标刷分"推进到"生物可解释的预测与评估体系"。

## 2. 方法论

### 2.1 总体架构（四个模块）
1. **细胞表征提取**：用预训练单细胞基础模型（主用 **STATE** 的 State Embedding，也评测 scGPT、scFoundation）从对照/扰动细胞中提取冻结的细胞嵌入；沿用 STATE 的**集合（set-based）建模**，把细胞组织为对照细胞集合与扰动细胞集合，预测群体级响应而非孤立单细胞。
2. **多源生物先验引导的扰动编码**：融合 8 类基因级嵌入源——ESM-2 蛋白序列嵌入（最后一层 CLS token）、GenePT（NCBI 摘要 / NCBI+UniProt 注释两类）、GO（BP/MF/CC）、NCBI 基因描述、SPACE 网络嵌入（PPI 拓扑）、SPACE 序列嵌入、WaveGC、**DepMap CRISPR 基因效应（Achilles 必需性谱）**。做法：原始嵌入**拼接 → PCA 降维**（如 256/512/768/1024 维）→ 线性投影 + LayerNorm → 扰动 token $e_p$。
3. **细胞转换模块** $f_{trans}$：输入（对照细胞嵌入集合, 扰动嵌入）→ 预测扰动后细胞嵌入集合。实现为**一维 U-Net**（沿细胞维度）：编码器各阶段为残差卷积块 + 多头自注意力，步幅卷积下采样，转置卷积上采样 + 跳跃连接（1×1 卷积融合），瓶颈处加入残差注意力块聚合全局扰动信息；对照细胞嵌入与扰动嵌入先投影到共享潜空间后**逐元素相加**。备选架构为 **LLaMA Transformer**。嵌入层损失为**分布匹配损失**（正文概述称 MMD，方法部分给出 Energy Distance / Sinkhorn 最优传输形式：$\mathcal{L}_{EED}=\frac{1}{M^2}\sum_{i,j}k(x_i,x_j)+\frac{1}{M^2}\sum_{i,j}k(y_i,y_j)-\frac{2}{M^2}\sum_{i,j}k(x_i,y_j)$，$k$ 为高斯核）。
4. **基因表达解码器 + DEG 感知损失**：残差 MLP（LayerNorm → Linear → GELU → Dropout + 恒等捷径）不直接回归表达矩阵，而是输出两个量——**变化幅度** $\hat\delta$ 与**离散变化等级** $\hat\tau$，重建 $\Delta \hat X = \hat\tau \odot \hat\delta$。$\tau$ 可为 3 类（−1/0/1）、5 类（−2..2）或非均匀 **7 类**（−3..3，区分弱/强上下调）。其中 $\tau=0$ 显式对应"非 DEG 背景噪声"，把模型容量集中在 DEG 上。

### 2.2 损失函数
- DEG 感知损失 = **DEG 子集上的加权回归** + **变化等级的多类交叉熵**：
 $\mathcal{L}_{DEG}=\alpha\cdot\frac{1}{K}\sum_{g\in DEGs}\mathcal{E}(|\delta_g|,|\hat\delta_g|)+\beta\cdot CE(\tau,\hat\tau)$
- 总损失：$\mathcal{L}_{total}=\lambda_1\mathcal{L}_{EED}+\lambda_2\mathcal{L}_{DEG}$（嵌入级分布对齐 + 基因表达级 DEG 监督）。

### 2.3 评估指标的系统筛选
- 提出/采用**判别比框架（DRF, discriminative ratio framework）**，用"候选指标区分正样本 vs 负对照的能力"来筛选指标；在 DRF 值较高的 H1、K562、RPE1 三个数据集上执行筛选，在 DRF 相近时优先选择数学形式互补的指标。
- 最终确定**三维度六指标**：
  - 差异表达一致性：**DE Spearman**（各扰动显著 DEG 数目的排序相关性）、**DE Overlap@N**（top-N DEG 重合率）、**DE ROC-AUC**（区分显著/非显著 DEG）；
  - 扰动响应判别：**PDS (cosine)**，$PDS_p=1-rank_p/P$（预测扰动效应与对应真实效应的匹配排名）；
  - 表达预测精度：**wMSE**（按观测 DE 分数加权，强调响应基因）、**Pearson (delta)**（扰动相对对照的均值变化向量的相关性）。

## 3. 实验设计

### 3.1 数据与标准化
- 9 个公开扰动数据集：**Norman**（K562 组合过表达）、**Joung**（转录因子过表达图谱）、**K562**（Replogle 全基因组 Perturb-seq）、**HEK293 / HCT116**（X-Atlas/Orion）、**RPE1**（Replogle）、**HepG2 / Jurkat**（DepMap 共同必需基因筛选）、**H1**（Virtual Cell Challenge 数据集）。
- 统一预处理：基于 Ensembl 做基因标识对齐，投影到约 **18,000 个核心基因**的公共特征空间；扰动标签统一命名，各类阴性对照统一重标为 non-targeting。

### 3.2 三类基准场景
1. **同细胞系内单基因扰动预测**（主基准 H1；另测 K562、Joung）；
2. **多细胞系训练 → 未见 H1 单基因扰动**（H1 训练集 + Jurkat / K562-GWPS / K562 / RPE1）；
3. **组合扰动预测**（Norman，按成分是否在训练中出现分为 **cmbs0 / cmbs1 / cmbs2**）。

### 3.3 对比方法
ContextMean（情境均值）、PerturbMean（扰动效应均值基线）、**Linear**（PCA 基因嵌入 + 岭回归，双基因用加性基线）、**GEARS**（官方实现，top 5,000 HVG）、**STAMP**（scGPT+STAMP，DEG→方向→幅度子任务分解）、**scFoundation**（+GEARS 式模块）、**scGPT**（微调）、**STATE**（benchmark 提供的嵌入+扰动特征）。非直接输出表达矩阵的方法均先转换为扰动后表达谱，再在统一协议下评估。

### 3.4 消融与泛化实验
- 消融四组：① 基础模型嵌入（STATE / scGPT / scFoundation）；② 扰动编码器 **16 种**先验组合（单源、双源、三源 GenePT+DepMap+ESM）；③ 折叠变化分类粒度（7/5/3 类与 NoFC 无分类）；④ 转换架构（U-Net vs LLaMA）。
- 泛化分析：扰动重叠度（K562/Jurkat，另用 RPE1 复现）、源细胞情境（K562/Jurkat/HCT116/HEK293，匹配扰动数）、响应强度（DEG 数 vs DE Overlap@N）、扰动多样性 vs 细胞系多样性。
- 生物学验证：150 个留出 H1 靶点上的 ΔPDS；5 个蛋白复合物（m6A 甲基转移酶、SAGA、Cohesin、线粒体复合物 I、Mediator）的**精确置换零分布**检验 + BH 校正 + Fisher 精确检验；METTL3/METTL14 一致性、火山图与 GO 富集。

## 4. 资源与算力

- 实现：PyTorch，运行于 **NVIDIA A100 / A800 GPU**。
- 训练配置：AdamW，线性 warmup（前 2,000 步）+ 半余弦退火，基础学习率约 $1\times10^{-4}$（原文排版损坏为 "1 × 10 XY"，推断为 $10^{-4}$），**40,000 步**，batch 为 16 条"细胞句子"×128 个细胞，消融实验随机种子 42。
- **未明确说明**：GPU 具体数量、总 GPU 小时/训练时长、模型参数量、各基准的重复运行次数均未报告，无法估算总算力开销。

## 5. 实验数量与充分性评估

- **规模**：3 类基准场景 × 约 7–8 个对比方法；4 组消融（其中编码器先验对比含 16 种配置）；3–4 项泛化分析（含 RPE1 复现）；150 个留出扰动的逐扰动分析 + 5 个复合物的统计检验；另参与 2025 Virtual Cell Challenge 通用赛道独立盲测（第 2 名）。
- **充分性**：覆盖过表达（Norman、Joung）与敲低（K562、RPE1、HEK293、HCT116、HepG2、Jurkat、H1）两类扰动、单基因/组合、同细胞系/跨细胞系，数据维度较全面；指标维度覆盖三类互补维度，避免单指标偏倚；统计检验使用精确零分布与 BH 校正，较规范。
- **公平性**：所有方法共享相同预处理、划分与表达级评估协议，并明确交代非表达矩阵输出方法的转换方式；基线采用官方仓库与推荐超参。
- **保留意见**：
  - 主要消融仅用**单一随机种子（42）**、未见多次重复或置信区间/显著性检验，指标差异（如 DE Spearman 0.528 vs 0.522）

的统计显著性未经检验，难以判断是否为噪声。
  - 先验编码器 16 种组合的消融在单一数据集（K562？）上完成，缺少跨数据集复现，因此“多源先验优于单源”的结论外推性有限。
  - 部分对比方法（scGPT、scFoundation、STATE）并非原论文面向扰动预测任务设计的专用模型，其调参深度与 PertVC 不完全对等，可能低估或高估基线能力；GEARS 受限于 top 5,000 HVG，与 PertVC 的 18,000 基因空间存在信息量差异，虽然论文声称统一协议，但输入基因数不一致仍可能引入偏差。
  - DRF 指标筛选本身依赖“正样本 vs 负对照”的构造方式，若负对照定义不同，筛选出的六指标集合可能变化，论文未报告筛选的敏感性分析。
  - 泛化因素分析为相关性/分层描述性分析，未做多因素联合建模或因果性检验，“扰动重叠度”“源细胞情境”等因素彼此可能共线，难以分离各自贡献。
  - 生物学验证集中在 5 个复合物与 150 个留出靶点，样本量相对有限；ΔPDS 提升的效应量是否具有实际生物学意义（而非统计显著但幅度微小）缺少明确判据。

## 6. 主要结论与贡献

- **方法贡献**：提出 PertVC，将①冻结单细胞基础模型嵌入、②多源生物先验（序列/注释/通路/网络/CRISPR 必需性）融合的扰动编码、③集合级 U-Net 细胞转换、④DEG 感知的“幅度×离散等级”解耦解码器整合为统一框架，是首个系统性地把 DepMap 基因效应谱等“功能必需性”先验纳入扰动响应预测的工作之一。
- **评估贡献**：提出判别比框架（DRF）用于指标筛选，建立“差异表达一致性 + 扰动响应判别 + 表达预测精度”的三维度六指标体系，为领域内评估协议分歧提供了一种可操作的仲裁思路。
- **实证结论**：
  - 在 H1 主基准及 K562、Joung 上，PertVC 在 DE Spearman、DE Overlap@N、DE ROC-AUC、PDS、wMSE、Pearson(delta) 等指标上整体优于 ContextMean、PerturbMean、Linear、GEARS、STAMP、scGPT、scFoundation、STATE 等对比方法，且优势主要体现在**差异表达相关指标**而非全局重建指标——支持“常规训练目标低估 DEG”的核心论断。
  - 跨细胞系泛化（多细胞系训练→未见 H1 扰动）中仍保持领先，但优势幅度小于同细胞系场景，提示细胞情境迁移仍是主要瓶颈。
  - 组合扰动（Norman cmbs0/1/2）中，随成分在训练中出现比例下降（cmbs0→cmbs2），所有方法性能递减，PertVC 在 cmbs2（双成分均未见）上相对优势更明显，说明先验引导对“全新组合”的迁移有帮助。
  - 消融显示：多源先验（尤其 GenePT+DepMap+ESM 三源组合）优于单源；7 类非均匀折叠变化分级优于 5/3 类与无分类；U-Net 与 LLaMA 转换架构性能接近但 U-Net 更稳定/高效（原文表述需核实）。
  - 泛化分析表明：**扰动重叠度**与**源细胞情境匹配度**是跨数据集泛化的主导因素，响应强度（DEG 数）与扰动多样性亦显著相关，而单纯增加细胞系多样性收益有限。
  - 生物学验证：在 150 个留出 H1 靶点上 ΔPDS 显著为正；5 个蛋白复合物（m6A 甲基转移酶、SAGA、Cohesin、线粒体复合物 I、Mediator）中预测的复合物组分间响应一致性显著高于精确置换零分布（BH 校正后），METTL3/METTL14 等已知互作对的方向与幅度预测一致，火山图与 GO 富集显示预测 DEG 富集于与扰动基因功能相关的通路。
- **外部验证**：在 2025 Virtual Cell Challenge 通用赛道盲测中获第 2 名，提供了一定的独立外部佐证。

## 7. 局限与开放问题

- **统计严谨性**：核心消融与部分对比缺少多随机种子重复、置信区间与显著性检验；模型间微小差异的可靠性存疑。
- **算力与可复现性**：未报告 GPU 数量、训练总时长、参数量、推理成本；预处理细节（如 PCA 维度选择依据、各先验权重）与超参搜索空间披露不足，独立复现难度较高。
- **先验依赖与偏差**：DepMap 必需性谱、PPI 网络、GO 注释本身存在细胞系特异性与注释偏差；先验缺失或低质量基因（如新注释基因、非编码基因）上的表现未评估。
- **扰动类型覆盖**：以过表达与 CRISPRi/敲低为主，对敲除（KO，尤其移码/无义介导降解）、激活（CRISPRa）、药物扰动、时间序列动态响应、剂量效应均未涉及。
- **单细胞层面保真度**：采用集合级建模与分布匹配损失，预测的是群体分布而非单细胞异质性；对细胞亚群特异响应、稀有细胞类型、扰动后细胞状态转变（如分化、凋亡）的刻画能力未验证。
- **组合扰动外推**：cmbs2 场景性能仍显著低于 cmbs0/1，说明对完全未见成分的组合预测仍远未达到可用精度；高阶组合（>2 基因）未测试。
- **生物学验证深度**：复合物一致性检验仅 5 个案例，且基于相关性/一致性统计，未做湿实验验证或与独立扰动数据集的交叉验证；ΔPDS 的效应量是否具备生物学可解释性缺少判据。
- **评估框架本身的局限**：DRF 筛选依赖负对照构造，指标集合可能随数据/任务变化；六指标虽互补，但缺少一个综合的、有生物学语义的“决策级”指标（如下游靶点发现召回率）。

## 8. 对领域的启示与可迁移思路

- **“评估先行”**：论文的核心方法论启示是——在模型比较之前先系统筛选判别性指标，并用正/负对照校准指标的区分力，这一思路可直接迁移到其他生成式生物模型（如蛋白质设计、药物响应预测）的评测体系构建。
- **先验融合的工程范式**：把“序列（ESM-2）+ 文本注释（GenePT）+ 通路（GO）+ 网络（SPACE）+ 功能必需性（DepMap）”拼接后 PCA 降维再投影的做法简单、模块化、可扩展，便于后续接入新的基因级嵌入源，也便于做先验贡献的逐源归因。
- **DEG 感知的解耦解码**：将变化分解为“幅度 × 离散方向等级”、并显式建模“非 DEG 背景类”，是一种把生物先验（大多数基因在扰动下不变）注入损失函数的轻量方案，可推广到其他稀疏响应预测任务（如药物转录组响应、疾病 vs 正常差异表达预测）。
- **集合级（set-level）建模**：以细胞集合而非单细胞为预测单元，配合分布匹配损失，规避了单细胞噪声与批次效应，是 scRNA-seq 扰动预测中值得关注的建模取舍；但也提示需要补充单细胞级评估来界定其适用边界。
- **泛化因素的定量剖析**：把“扰动重叠度 / 源细胞情境 / 响应强度 / 多样性”作为可测量维度做分层分析，为数据采集策略（应优先增加扰动覆盖还是细胞系覆盖）提供了可操作的实证依据——结论倾向于**优先扩充扰动与情境匹配度**，而非盲目堆叠细胞系。

## 9. 一句话总结

PertVC 以“多源生物先验引导的扰动编码 + 集合级 U-Net 转换 + DEG 感知解耦解码”为核心，配合判别比指标筛选与三维度六指标评估体系，在 9 个扰动数据集、三类基准场景上系统优于现有基线，并通过复合物一致性等生物学验证与 Virtual Cell Challenge 盲测佐证其有效性；其主要不足在于统计重复不足、算力与复现细节披露有限、对单细胞异质性与高阶/新型扰动类型的外推能力仍待检验。

（完）
