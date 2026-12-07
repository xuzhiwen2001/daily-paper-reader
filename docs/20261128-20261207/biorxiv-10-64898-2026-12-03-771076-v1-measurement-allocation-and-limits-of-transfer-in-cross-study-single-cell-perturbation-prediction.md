---
title: Measurement allocation and limits of transfer in cross-study single-cell perturbation prediction
title_zh: 跨研究单细胞扰动预测中的测量分配与迁移极限
authors: "Zhang, T., Li, Y., Liu, J., Wang, H., Sheng, X., Cai, H."
date: 2026-12-04
pdf: "https://www.biorxiv.org/content/10.64898/2026.12.03.771076v1.full.pdf"
tags: ["query:virtual-cell"]
score: 9.0
evidence: 跨研究单细胞扰动响应预测与迁移边界
tldr: 跨研究单细胞扰动预测能否迁移到新细胞背景和未测靶点仍不清楚。作者统一多个独立Perturb-seq筛选，在Context-OOD、Target-OOD和Double-OOD设置下评估测量分配与模型迁移。结果显示同靶点测量均值是强基线，学习模型未稳定超越；每靶点32细胞分散到四个供体背景优于集中，局部锚点可恢复大部分增益。研究强调额外测量的价值取决于已有扰动证据及目标是响应准确性还是靶点区分能力。
source: biorxiv
selection_source: fresh_fetch
motivation: 新细胞背景和未测靶点上的扰动响应预测是虚拟细胞建模核心，但跨研究迁移边界与额外测量如何分配仍不明确。
method: 统一多个独立Perturb-seq筛选，设置研究家族留出、全局靶点留出及二者组合，系统比较基线、学习模型和不同测量分配策略。
result: "同靶点测量均值基线强且学习模型未稳定超越；32细胞/靶点分散四供体优于集中，局部锚点恢复78%增益；开发面板最佳模型在7323个面板外靶点未超零响应。"
conclusion: 额外测量的收益取决于已有扰动证据强弱，也取决于优化目标是响应准确性还是靶点区分能力。
---

## 摘要
预测新细胞环境中或针对未测量靶标的遗传扰动所引起的转录响应，是虚拟细胞建模的核心。在此，我们在研究家族留出（Context-OOD）、全局靶标留出（Target-OOD）及其组合（Double-OOD）条件下，分析了来自独立研究的协调化单细胞Perturb-seq筛选数据，以确定哪些信息可从现有测量中迁移，以及在何处增加测量能改善预测。在留出的研究家族中，对已测量的同靶标响应进行按来源缩放的均值构成了强基线，学习模型并未始终优于该基线。在X-Atlas中，有限细胞采样估计占测量响应能量的64%，而我们测试的未扰动细胞特征无法可靠预测每个查询情境所需的响应尺度。当每个靶标有32个参考细胞时，将测量分配到四个供体情境中，相较于集中于一个供体情境，可同时提高响应准确性和靶标区分度。在X-Atlas中，在每个查询情境中对八个局部锚定扰动各分析32个细胞，可恢复通过拟合单一尺度到留出响应所能获得的、相对于供体均值的增益的78%。在Double-OOD中，将4,096个细胞分配给局部锚点，相比在参考情境中分析评估靶标，获得更高的响应准确性，但靶标区分度略低。在Target-OOD中，先验信息模型的增益集中在具有可重复响应的靶标上，而在同一K562全基因组筛选中7,323个面板外靶标上，在开发面板上表现最好的模型并未优于零响应基线。因此，额外测量的价值取决于现有扰动证据，以及目标是响应准确性还是靶标区分度。

## Abstract
Predicting transcriptional responses to genetic perturbations in new cellular contexts or for unmeasured targets is central to virtual-cell modeling. Here we analyzed harmonized single-cell Perturb-seq screens from independent studies under study-family holdout (Context-OOD), global target holdout (Target-OOD) and their combination (Double-OOD) to determine what transfers from existing measurements and where additional measurements improve prediction. Across held-out study families, a source-scaled mean of measured same-target responses provided a strong baseline that learned models did not consistently outperform. In X-Atlas, finite-cell sampling accounted for an estimated 64% of measured response energy, and the unperturbed-cell features we tested did not reliably predict the response scale required in each query context. At 32 reference cells per target, distributing measurements across four donor contexts improved both response accuracy and target discrimination relative to concentrating them in one. In X-Atlas, profiling eight local anchor perturbations at 32 cells each in every query context recovered 78% of the gain over the donor mean attainable by fitting a single scale to the held-out responses. In Double-OOD, allocating 4,096 cells to local anchors yielded higher response accuracy but slightly lower target discrimination than profiling the evaluation targets in reference contexts. In Target-OOD, gains from prior-informed models were concentrated among targets with reproducible responses, and the model that performed best on the development panel did not outperform a zero-response baseline on 7,323 out-of-panel targets from the same K562 genome-wide screen. The value of additional measurements therefore depends on existing perturbation evidence and on whether the goal is response accuracy or target discrimination.

---

## 论文详细总结（自动生成）

# 论文结构化总结：跨研究单细胞扰动预测中的测量分配与迁移极限

## 1. 核心问题与研究动机

- **背景**：虚拟细胞建模的核心目标，是预测遗传扰动在新细胞背景或未测靶点上的转录响应。Perturb-seq 等技术可单次筛选数千靶点，但全基因组测量在不同细胞背景间分布极不均衡。
- **现有方法的局限**：已有方法分别利用未扰动细胞、生物知识图谱或相关背景的扰动响应进行预测，但尚不清楚：当查询背景、靶点或两者都不在参考筛选中时，究竟有多少信息可迁移。
- **评估困难**：即便在同一筛选内，简单均值/线性基线也常匹敌复杂模型；模型排名随评分指标（如差异表达基因加权）而变；共享转录程序可制造“高准确率”假象；有限细胞采样本身限制了可解释信号的上限。
- **关键缺口**：
  - 零样本跨研究误差中，多少来自测量噪声，多少来自响应幅度或基因层面模式的差异，尚不清楚；
  - 未扰动对照谱能否预测所需的幅度校正，尚不清楚；
  - 在固定细胞预算下，额外测量应如何在靶点与背景间分配，缺乏系统评估。
- **整体含义**：论文主张把“响应准确性”与“靶点区分能力”分开评估，并在噪声上限约束下理解迁移极限，从而为实验设计和基准建立提供依据。

## 2. 方法论

### 2.1 核心思想
协调多个独立 Perturb-seq 研究，构建三类分布外（OOD）留出设置，系统比较“简单可解释基线”与“复杂学习模型”，并量化额外测量在不同分配策略下的边际收益。

### 2.2 关键技术细节

- **响应定义**：伪批量响应 = 靶点扰动细胞均值 − 同背景非靶向对照细胞均值（CP10K + log1p，对齐基因轴），评分时遮蔽被扰动基因本身。
- **源缩放供体均值（s\*D，核心基线）**：
  - 对每个靶点，将各供体背景中同靶点的实测响应等权平均得到 D；
  - 乘以非负尺度 s\*，s\* 在跨家族源侧伪查询上闭式拟合，最大化相对零预测的平均 Skill：
    - `s* = max(0, Σ_q ⟨D_q, Y_q⟩_M / Z_q ÷ Σ_q ‖D_q‖²_M / Z_q)`，其中 `Z_q = ‖Y_q‖²_M`；
  - 该尺度在评分前冻结（X-Atlas 折中 s\*=0.4283）。
- **局部锚点重缩放（S1）**：
  - 在查询背景中测量 K 个锚点扰动（与评分靶点不重叠）；
  - 由配对局部响应与同靶点供体预测估计投影比 `r = max(0, Σ_a ⟨D_a, Y_a⟩_M / Σ_a ‖D_a‖²_M)`；
  - 最终尺度 `s = (1−λ)s* + λr`，λ 在源侧伪查询上按网格搜索选取（X-Atlas 8×32 时 λ=0.65，TeloHAEC 为 0.80）。
- **评价指标**：
  - **Skill** = `1 − SSE(Y, Ŷ)/SSE(Y, B)`，参考预测 B 依分析而定（零响应、源训练均值或折内训练均值）；
  - **Centered PCC**：扣除基因跨靶点均值后的响应模式一致性；
  - **PDS（扰动区分分数）**：在每个背景内对预测与观测响应的余弦距离排序，衡量靶点区分能力（原始版与中心化版）。
- **噪声上限估计**：利用每靶点最多 32 个扰动细胞与 512 个对照的储备，估计采样方差占观测响应能量的比例，得到 Skill 上限。
- **基于对照的校正尝试**：基因表达门控、检测率中位数中心化校正、靶基因对照缩放、PCA 子空间分解重缩放、供体按嵌入/表达相似度重加权等。
- **Double-OOD 分配策略**：
  - S：不加测量；T：在参考背景中测评分靶点；C：在两个查询背景中各测 64 个局部锚点；TC：二者混合（各 64 + 32）；总计 4,096 个扰动细胞、每测量 32 细胞；
  - C/TC 用锚点估计基因级偏移与全局尺度，对 F5 预测做校正。
- **Target-OOD 模型**：F5r（Full Fusion 残差集成，29 个生物先验通道 + 查询对照谱）、PIE、Direct Ridge、Prior-kNN、GEARS；并用扰动细胞分半估计信噪比（SNR）分层。

## 3. 实验设计

### 3.1 数据集与场景
- **Core-6 主基准**：来自 3 个研究家族的 6 个背景——Nadig（HepG2、Jurkat）、Replogle（K562、RPE1）、X-Atlas/Orion（HCT116、HEK293T）；共 2,224 个靶点、6,394 个基因。
- **回顾性验证集**：TeloHAEC（Schnitzler 内皮筛选，GSE210681）；Feng 第 3 天靶向筛选（PRJEB81502，6 个背景、288 个共享靶点）。
- **Target-OOD 开发基准**：9,428 个靶点×背景查询、2,388 个靶点、6,550 个基因、5 个外层靶点折；另用同一 K562 全基因组筛选中 **7,323 个面板外靶点**做外部检验。

### 3.2 Benchmark 设置
- **Context-OOD**：留一研究家族（3 折），查询家族无扰动响应，但同靶点在其他家族有测量。
- **Target-OOD**：靶点在所有背景中全局留出，但同背景其他靶点可用。
- **Double-OOD**：3 个家族折 × 5 个靶点划分 = 15 折，每折 5 个随机种子。
- **补充诊断**：供体替换（同家族 vs 跨家族）、分半重评分、加权评分（t²、|t|、无权）、尺度交换、SNR 分层。

### 3.3 对比方法
- Context-OOD：Zero、GM（源训练均值）、DM（未缩放供体均值）、s\*D、M5a（8 特征岭回归）、Ridge（36 特征）、PIE、scGPT、STATE。
- Target-OOD：F5r、PIE、Direct Ridge、Prior-kNN、GEARS、背景内训练均值、
