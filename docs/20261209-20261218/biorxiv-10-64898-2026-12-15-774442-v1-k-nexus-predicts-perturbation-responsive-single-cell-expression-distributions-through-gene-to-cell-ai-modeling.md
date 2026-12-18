---
title: K-Nexus predicts perturbation-responsive single-cell expression distributions through gene-to-cell AI modeling
title_zh: K-Nexus通过基因到细胞的人工智能建模预测扰动响应性单细胞表达分布
authors: "Zhao, Z., Li, B., Sano, A., Kalluri, R."
date: 2026-12-17
pdf: "https://www.biorxiv.org/content/10.64898/2026.12.15.774442v1.full.pdf"
tags: ["query:virtual-cell"]
score: 10.0
evidence: 预测扰动后单细胞转录组分布
tldr: 单细胞基因扰动响应预测受稀疏信号、异质性与未配对测量困扰，跨扰动和细胞语境泛化仍难。K-Nexus以图编码融合调控与功能知识，经多头注意力聚合基因表征，并用响应加权分布目标学习扰动后表达分布。它在六个数据集上优于八种对比方法，在未见细胞系仅用对照细胞适配即可预测，少量扰动微调后进一步提升。该框架为跨语境扰动响应预测和实验候选优先级排序提供了有效途径。
source: biorxiv
selection_source: fresh_fetch
motivation: 稀疏响应信号被非响应基因掩盖，单细胞数据异质且未配对，导致跨扰动与细胞语境预测泛化困难。
method: K-Nexus用图编码整合调控与功能知识，以多头注意力聚合表达调制基因表征，并采用响应加权分布目标强调扰动诱导变化。
result: "六数据集上差异基因与分布恢复优于八种方法；未见细胞系仅用对照细胞适配即可预测，5%扰动微调后更优，并富集实验支持的免疫逃逸扰动。"
conclusion: 表明响应感知的分布学习可跨细胞语境预测单细胞扰动响应，并有效排序待实验验证候选。
---

## 摘要
预测对未见过遗传扰动的转录响应有望减少实验筛选，但在不同扰动和细胞背景间的泛化仍具挑战性，因为稀疏的响应信号会被无响应基因掩盖，且单细胞测量具有异质性且未配对。在此，我们提出K-Nexus，一种用于预测扰动后转录组分布的分层基因到细胞框架。K-Nexus通过基于图的编码整合调控和功能知识，使用多头注意力聚合表达调制的基因表示，并应用响应加权的分布目标以强调扰动诱导的变化。在六个单细胞扰动数据集中，与八个比较方法相比，K-Nexus改善了对差异表达基因及其表达分布的恢复，其中在聚焦于扰动响应基因的分布指标上增益最一致。在一个此前未见过的细胞系中，K-Nexus仅使用对照细胞进行适配（无需目标细胞系的扰动响应）后即优于竞争方法，并在仅对5%的可用扰动进行微调后进一步提升。在一项回顾性黑色素瘤-T细胞共培养筛选中，K-Nexus衍生特征富集了实验支持的免疫逃逸扰动，恢复了已验证的调控因子CD58、STAT1和JAK1，并提名CCT3用于前瞻性验证。这些结果确立了响应感知的分布学习是一种有效方法，可用于跨细胞背景预测单细胞扰动响应并优先选择候选对象进行实验研究。

## Abstract
Predicting transcriptional responses to unseen genetic perturbations could reduce experimental screening, but generalization across perturbations and cellular contexts remains challenging because sparse response signals are obscured by non-responsive genes and single-cell measurements are heterogeneous and unpaired. Here we introduce K-Nexus, a hierarchical gene-to-cell framework for predicting post-perturbation transcriptomic distributions. K-Nexus integrates regulatory and functional knowledge through graph-based encoding, aggregates expression-modulated gene representations using multi-head attention, and applies a response-weighted distributional objective to emphasize perturbation-induced changes. Across six single-cell perturbation datasets, K-Nexus improved recovery of differentially expressed genes and their expression distributions relative to eight comparators, with the most consistent gains in distributional metrics focused on perturbation-responsive genes. In a previously unseen cell line, K-Nexus outperformed competing methods after adaptation using control cells alone, without target-cell-line perturbation responses, and improved further after fine-tuning on only 5% of available perturbations. In a retrospective melanoma-T-cell co-culture screen, K-Nexus-derived features enriched experimentally supported immune-evasion perturbations, recovered the validated regulators CD58, STAT1 and JAK1, and nominated CCT3 for prospective validation. These results establish response-aware distributional learning as an effective approach for predicting single-cell perturbation responses across cellular contexts and prioritizing candidates for experimental investigation.

---

## 论文详细总结（自动生成）

## 1. 核心问题与整体含义

- **研究背景**：CRISPR 扰动与单细胞 RNA 测序使系统测量遗传扰动后的转录响应成为可能，但可能的扰动、扰动组合和细胞背景远超实验可覆盖范围，因此需要计算模型预测未见过扰动的单细胞响应，以扩展可搜索空间、优先实验并支持数据有限背景下的机制研究。
- **核心问题**：现有扰动响应预测模型在两个层面仍不足：
  1. **响应信号稀疏**：扰动诱导的差异表达基因通常只占转录组一小部分，大量非响应基因会主导全转录组重建损失，导致均值预测尚可但对扰动响应基因的分布恢复较差。
  2. **单细胞数据异质且未配对**：同一扰动下细胞响应幅度和状态不同，且同一细胞一般不能同时测量扰动前后，因此预测本质上是**分布预测**，而非单细胞一一对应或仅预测平均表达。
- **整体含义**：论文提出 K-Nexus，一个“基因到细胞”的分层框架，将扰动条件信息先在基因层面编码，再聚合为细胞层面表示，并用响应加权分布目标训练。其目标是更准确地恢复扰动响应基因的表达分布，并支持跨细胞系适配及下游免疫逃逸候选优先级排序。论文为 bioRxiv 预印本，标注未经同行评审。

## 2. 方法论

### 2.1 核心思想

- 将未见扰动响应预测形式化为：给定未扰动对照细胞表达向量和扰动条件，预测扰动后表达向量。
- 采用**分层 gene-to-cell** 设计：
  - 基因层面：整合 GO 功能图、扰动嵌入、基因嵌入和转录因子–靶基因调控图；
  - 细胞层面：用控制态表达调制基因表示，再通过多头注意力聚合为紧凑细胞嵌入；
  - 输出层面：残差预测扰动诱导的表达变化，并进行瓶颈精炼和靶基因修正；
  - 训练层面：按扰动分组比较预测与真实细胞分布，而非随机配对单细胞；同时提高响应基因在损失中的权重。

### 2.2 关键技术细节

- **问题定义**：学习映射 \(f_\theta(x_i,p)\)，由对照细胞 \(i\) 的表达 \(x_i\) 和扰动 \(p\) 预测扰动后表达。训练扰动集与测试扰动集不重叠。
- **扰动条件基因编码器**：
  1. 初始化可学习的基因嵌入和扰动嵌入；
  2. 在基于 GO 的扰动图上进行消息传递，细化扰动嵌入，以利用扰动之间的功能相似性；
  3. 使用门控融合模块将扰动嵌入与每个基因嵌入融合，得到扰动条件基因表示；
  4. 通过基于 DoRothEA 和 CollecTRI 构建的 TF–靶基因调控图进行图编码，引入先验调控相互作用。
- **注意力细胞编码器**：
  - 用对照态表达值调制图精炼后的基因表示；
  - 使用多头注意力对基因表示加权聚合成细胞级扰动表示，使模型聚焦于信息性响应模式。
- **解码器**：
  - 四层 MLP 解码器预测扰动诱导的表达变化；
  - 采用残差策略，将预测变化加到基础对照表达上；
  - 通过瓶颈精炼模块先降维再映射回基因维度，以抑制噪声基因波动、保留主要响应变化；
  - 针对 CRISPR 可能直接改变靶基因表达，设置靶基因响应修正分支。
- **训练目标**：
  - 采用**组式训练**：同一扰动下的细胞视为来自同一响应分布，比较预测细胞组与真实细胞组的分布差异，使用 `SamplesLoss`（能量距离类分布损失）；
  - 采用**响应感知基因加权**：根据扰动诱导的表达变化幅度为基因赋权，响应越强权重越高，同时所有基因保持最小权重 1；
  - 最终损失为加权后的预测分布与真实分布之间的分布损失，以减少非响应基因对训练信号的主导。
- **下游分析流程**：
  - 用预测的表达变化 \(\Delta v\) 提取 KEGG 通路特征；
  - 用弹性网络回归预测实验测得的存活 log-fold change；
  - 用球面 k-means 基于预测转录响应余弦相似度聚类扰动，每簇选预测存活 LFC 最高的候选。

## 3. 实验设计

### 3.1 数据集与场景

- **六个单细胞扰动数据集**：
  - Norman：K562，单基因和双基因扰动，276 个扰动；
  - Adamson：K562，单基因扰动，81 个扰动，规模较小；
  - Replogle-K562：大规模单基因扰动；
  - Replogle-RPE1；
  - Nadig-HepG2；
  - Nadig-Jurkat。
- **未见扰动预测划分**：按扰动级别划分，训练 67.5%、验证 7.5%、测试 25%，训练/验证/测试扰动不重叠。
- **跨细胞系适配场景**：
  - 在 RPE1、HepG2、Jurkat 上联合预训练；
  - 将 K562 作为未见目标细胞系；
  - 评估仅用 K562 对照细胞微调，以及用 5%、10%、25%、50% 的 K562 扰动数据微调。
- **下游免疫逃逸回顾性分析**：
  - 使用已发表的黑色素瘤–T 细胞共培养单细胞 CRISPR 筛选数据；
  - 216 个实验筛选基因，108 个用于校准/训练验证，108 个留出评估；
  - 基于 K-Nexus 预测的转录响应构建 KEGG 通路特征，预测实验测得的肿瘤细胞存活 LFC；
  - 聚类后每簇选最多 5 个候选，共 18 个候选，与 MAGeCK 阳性选择命中比较。

### 3.2 评估指标

- **DE MMD@20**：前 20 个差异表达基因上的最大均值差异，使用 RBF 核，衡量响应基因表达分布一致性；
- **DE MSE@20**：前 20 个差异表达基因的平均表达变化误差；
- **DE Pearson delta@20**：相对对照的表达变化相关性；
- **DEG Recovery@50**：差异表达基因恢复率；
- **全转录组 MMD**：完整建模表达空间的一致性；
- 另报告补充指标和 UMAP 定性可视化。

### 3.3 对比方法

- 六个扰动响应预测模型：GEARS、scGPT、STATE、CPA、scDFM、TxPert；
- 两个参考预测器：对照均值、扰动均值；
- 摘要称共与八个比较方法/比较器比较。图中还出现 STATE-SE 等变体。

## 4. 资源与算力

- 论文正文与提取文本**未明确报告 GPU 型号、数量、总训练时长或总算力消耗**。
- 仅提到：
  - 主基准使用三个独立随机训练种子；
  - 跨细胞系微调最多 100 个 epoch，早停 patience 为 15；
  - 源码将公开，审稿期间可通过 Code Ocean 获取复现材料。
- 因此无法从论文中判断算力规模或训练成本，也无法评估不同基线之间的计算资源是否完全对等。

## 5. 实验数量与充分性

- **主基准实验**：6 个数据集 × 8 个比较器 × 5 个主要指标，且使用 3 个随机种子；论文称 K-Nexus 在 6 个数据集、5 个指标的 30 组比较中均优于对照均值和扰动均值参考。
- **跨细胞系实验**：零样本、仅对照微调、5%/10%/25%/50% 扰动微调，共多个适配设置；并与多个比较模型及简单基线比较。
- **消融实验**：
  - 架构消融：完整模型、均值池化、移除细胞级聚合器；
  - 训练目标消融：MSE 与分布能量目标；
  - 基因加权消融：均匀权重与响应感知权重；
  - 2×2 因子设计，三个种子；
  - 另补充组合消融。
- **可解释性分析**：CDKN1B 和 FOXA1+HOXB9 两个扰动的注意力残差排序与 Hallmark GSEA。
- **下游回顾分析**：216 个扰动、108 个留出评估、4 个响应簇、18 个优先候选，报告命中率富集、召回率和 P 值。
- **充分性评价**：
  - 优点：扰动级划分避免同一扰动泄漏；使用多数据集、多基线、多种子、消融和下游任务，整体较系统。
  - 局限：跨细胞系适配只测试了 K562 一个目标细胞系；部分比较依赖论文自报结果；未报告算力与超参搜索细节；免疫逃逸分析为回顾性、样本量有限；部分指标并非所有数据集均最优；统计不确定性和多重比较校正信息有限。总体实验设计较充分但外推性仍需更多独立验证。

## 6. 主要结论与发现

- K-Nexus 在六个数据集中对**扰动响应基因表达分布**的恢复最稳定，尤其在 DE MMD@20 上取得最低平均表现：
  - Replogle-K562 上相对最佳竞争模型降低 28.3%；
  - Adamson 上降低 25.1%；
  - 在 DE MSE@20、DEG Recovery@50 和 DE Pearson delta 上也多有改善。
- 全转录组 MMD 在部分数据集上也有改善，但不如 DE 聚焦指标一致，说明全转录组指标可能被大量非响应基因主导。
- UMAP 示例中，K-Nexus 预测更接近真实扰动细胞群体并偏离对照；某些全转录组 MMD 更优的基线反而未很好恢复扰动相关偏移。
- 跨细胞系适配：
  - 仅用 K562 对照细胞微调即可将 DE MMD@20 从 0.5536 降至 0.3875；
  - 再用 5% K562 扰动微调进一步降至 0.3185；
  - 10% 扰动达到约 0.3056，继续增加扰动未显著进一步改善，显示数据高效适配能力。
- 消融表明细胞级编码、注意力聚合、分布训练和响应感知加权均有贡献；完整配置整体最佳。
- 注意力模式与生物学程序相关：CDKN1B 扰动富集 MYC Targets、E2F Targets、G2M Checkpoint；FOXA1+HOXB9 扰动富集 Estrogen Response Early。
- 免疫逃逸回顾分析中：
  - 18 个优先候选中 5 个为名义显著 MAGeCK 阳性选择命中，富集 4.29 倍；
  - 在 FDR<0.05 下，优先集包含全部显著命中 JAK1、STAT1、CD58，富集 6 倍；
  - 提名 CCT3 为候选，需前瞻性验证。

## 7. 优点

- **问题定位清晰**：明确指出扰动响应稀疏性和单细胞未配对异质性，避免仅追求全转录组平均重建。
- **方法层次分明**：gene-to-cell 分层设计同时利用先验生物知识、基因级调控关系和细胞级聚合。
- **响应感知训练目标**：分布损失与基因加权结合，直接针对“非响应基因淹没信号”的问题。
- **评估指标聚焦响应基因**：DE MMD@20 等指标比全转录组指标更贴近扰动响应预测目标，并结合 UMAP 定性展示。
- **扰动级数据划分**：训练/验证/测试扰动不重叠，较好评估未见扰动泛化。
- **跨细胞系数据效率**：仅用对照细胞或少量目标细胞系扰动即可适配，具有实验成本上的潜在价值。
- **可解释性尝试**：通过残差注意力与 GSEA 将模型注意力模式与已知生物学通路联系。
- **下游应用验证**：不仅停留在表达预测指标，还展示在免疫逃逸候选优先级排序中的探索性用途。

## 8. 不足与局限

- **算力与实现细节缺失**：未报告 GPU 型号、数量、训练时长、参数量、能耗等；基线是否同等调优、计算预算是否一致不明确。
- **跨细胞系泛化证据有限**：仅以 K562 作为唯一未见目标细胞系，且源细胞系为 RPE1、HepG2、Jurkat；对其他组织、物种或更远细胞背景的泛化未知。
- **先验知识依赖**：依赖 GO 注释和 DoRothEA/CollecTRI 调控图，注释覆盖度和质量可能影响表示学习，也可能引入数据库偏差。
- **全转录组指标不一致**：K-Nexus 的优势主要集中在 DE 聚焦指标，全转录组 MMD 并非所有数据集最佳，说明整体表达重建仍有改进空间。
- **免疫逃逸分析为回顾性**：CCT3 只是提名，尚未通过前瞻性扰动实验验证；无法区分 CCT3 影响的是 T 细胞杀伤敏感性、一般肿瘤细胞适应度还是两者兼有。
- **候选筛选流程的稳健性**：免疫分析仅 216 个扰动、108 个留出，聚类分辨率和每簇 top5 选择带有探索性；富集结果基于小样本，需独立队列验证。
- **单细胞分布建模限制**：组式分布训练假设同一扰动下细胞来自同一响应分布，可能忽略亚群异质性、批次效应和细胞周期等混杂因素。
- **实验覆盖与统计**：主要基准使用三个种子，但部分补充结果和下游分析统计检验有限；缺少对基线模型超参、训练预算和失败案例的系统报告。
- **预印本状态**：论文尚未经同行评审，结论需谨慎看待。

（完）
