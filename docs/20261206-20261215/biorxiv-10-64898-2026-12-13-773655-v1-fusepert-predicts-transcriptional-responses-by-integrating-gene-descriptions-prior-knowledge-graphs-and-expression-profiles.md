---
title: "FusePert predicts transcriptional responses by integrating gene descriptions, prior knowledge graphs and expression profiles"
title_zh: FusePert通过整合基因描述、先验知识图谱和表达谱预测转录响应
authors: "Dong, K., Zhang, S."
date: 2026-12-14
pdf: "https://www.biorxiv.org/content/10.64898/2026.12.13.773655v1.full.pdf"
tags: ["query:virtual-cell"]
score: 10.0
evidence: 预测CRISPR扰动转录响应的神经网络框架
tldr: 汇总CRISPR筛选能测量数千种扰动下的转录响应，但覆盖全部基因、基因对和细胞背景的成本过高。FusePert联合基因表达谱、基因描述的语言模型嵌入与多先验知识图谱，用保留来源信息的多图Transformer同时建模基因作为扰动靶点和读出。它在12个基准上优于7种方法，并可泛化到未见细胞背景与基因对。该框架还能重加权先验连接，构建有向响应网络和无向功能网络，为预测和解释扰动响应提供统一方案。
source: biorxiv
selection_source: fresh_fetch
motivation: 现有扰动预测多把基因只当作靶点或读出，且孤立使用基因描述或先验图谱，难以同时建模基因的这两种角色并泛化到新背景。
method: FusePert用表达谱、基因描述语言模型嵌入和多先验图谱初始化基因表示，再用保留来源信息的多图Transformer融合互补先验。
result: 在12个扰动基准上，FusePert预测准确度和扰动特异性优于7种方法，并泛化到留出细胞背景和未见基因对。
conclusion: 拟合注意力可重加权先验连接，生成有向响应与无向功能网络，为虚拟细胞模型中的扰动预测与解释提供统一框架。
---

## 摘要
混合CRISPR筛选可测量对数千种扰动的转录响应，但对基因、基因对和细胞背景进行全面分析仍然代价高昂。大多数扰动预测方法将基因建模为靶标或读出，但很少同时兼顾这两种角色，且往往孤立地使用基因描述或先验图谱。在此我们提出FusePert，这是一个神经网络框架，通过联合整合表达谱、基因描述的语言模型嵌入和多个先验知识图谱，将每个基因在两种角色中建模。这些嵌入用于初始化表示，随后由保留来源信息的多图Transformer通过整合互补的先验图谱对其进行细化。在12个扰动基准上，FusePert在预测准确性和扰动特异性方面优于七种现有方法，并可泛化到留出的细胞背景和未见过的基因对。除预测外，拟合得到的注意力机制会重新加权先验连接，并产生有向响应网络和无向功能网络，将扰动靶标与下游程序联系起来。因此，FusePert为预测和解释扰动响应提供了一个统一框架，展示了如何将基因描述和先验图谱结合以迈向虚拟细胞模型。

## Abstract
Pooled CRISPR screens measure transcriptional responses to thousands of perturbations, yet exhaustive profiling across genes, gene pairs and cellular contexts remains prohibitive. Most perturbation prediction methods model genes as targets or readouts, but rarely in both roles, and often use descriptions or prior graphs in isolation. Here we present FusePert, a neural network framework that models each gene in both roles by jointly integrating expression profiles, language-model embeddings of gene descriptions and multiple prior knowledge graphs. These embeddings initialize the representations, which a provenance-preserving multi-graph transformer refines by integrating complementary prior graphs. Across 12 perturbation benchmarks, FusePert outperforms seven existing methods in prediction accuracy and perturbation specificity and generalizes to held-out cellular contexts and unseen gene pairs. Beyond prediction, the fitted attention reweights prior connections and yields directed response and undirected functional networks that link perturbation targets to downstream programs. FusePert thus provides a unified framework for predicting and interpreting perturbation responses, showing how gene descriptions and prior graphs can be combined toward virtual-cell models.

---

## 论文详细总结（自动生成）

## 1. 核心问题与整体含义

- **研究动机**：混合 CRISPR 筛选可并行测量数千个基因扰动后的转录响应，但无法穷尽所有基因、基因对和细胞背景。相同扰动在不同细胞类型/培养条件下可能产生不同响应；基因对组合数量随靶点数二次增长，且联合效应可能非加性。
- **现有方法缺口**：现有扰动预测方法大致分为三类：①从表达谱学习扰动表示（CPA、Ahlmann-Eltze 线性模型）；②利用先验图编码基因关系（GEARS、TxPert）；③利用语言模型编码基因描述（Scouter、scLAMBDA）。这些方法大多只把基因建模为“扰动靶标”或“表达读出”之一，且常孤立使用基因描述或先验图谱。
- **关键评估问题**：许多方法虽能预测共享的扰动响应，但难以捕捉扰动特异性；Systema 提出的 centroid accuracy（CA）显示，多数方法在未见单基因扰动上仅略高于 perturbed-mean 基线。
- **整体含义**：FusePert 试图把基因同时建模为“扰动靶标”和“表达读出”，联合整合表达谱、基因描述语言模型嵌入和多个先验知识图谱，形成一个既可预测、又可解释扰动响应的统一框架，面向虚拟细胞模型。

## 2. 方法论

- **核心思想**：每个基因由一个统一的图融合表示编码，再分别投影为扰动靶标向量和表达读出向量；扰动响应由“基础细胞状态 + 靶标向量诱导的位移”预测，读出基因通过内积解码。
- **基础细胞状态**：对每个扰动细胞，按细胞背景和实验批次匹配对照细胞，取对照细胞平均 log-normalized 表达谱，经 cell encoder 编码为 128 维基础状态 \(u_{\text{cell}}\)。
- **基因初始表示**：使用 Qwen3-Embedding-8B 对 NCBI 基因描述生成 4096 维嵌入，PCA 降至 512 维，再经仿射变换和 GELU 映射为 128 维初始节点状态；无文本嵌入的基因使用可训练零初始化向量。
- **先验知识图谱**：整合四个来源：
  - STRING：蛋白关联；
  - Gene Ontology：功能注释 Jaccard 相似性；
  - DepMap：CRISPR 敲除基因效应谱余弦相似性；
  - JUMP：基因敲除后形态相似性。
  每个来源内保留 top-20 邻居，GO/DepMap/JUMP 还要求相似度 ≥0.1；合并为“保留来源信息”的并集图，每条边保留四个二值来源指示，双向表示并加自环。
- **多图 Transformer**：4 层、每层 4 个注意力头，头维度 32。注意力分数同时依赖 query-key 表示和该边由哪些先验来源支持；对支持来源使用归一化指示 \(p_{ij,r}=1/\sqrt{m}\)，每个来源学习边向量和偏置；softmax 聚合邻居 value，经残差、LayerNorm 和前馈网络更新节点表示，最终得到统一基因表示 \(v_{\text{unified}}\)。
- **双角色投影**：从 \(v_{\text{unified}}\) 分别投影得到扰动靶标向量 \(v_{\text{pert}}\) 和表达读出向量 \(v_{\text{readout}}\)，两个投影矩阵初始化为单位阵。
- **扰动响应预测**：
  - 对单基因或基因对靶标集合 \(T\)，先求和靶标向量，经 MLP 得到相对基础状态的位移，再与 \(u_{\text{cell}}\) 相加得到扰动后状态 \(z(T)\)。
  - 对每个读出基因 \(j\)，用缩放内积 \(z(T)^\top v_{\text{readout}}^{(j)}/\sqrt{D}\) 加基因偏置预测 log 表达率；若 \(j\) 本身是扰动靶标，再加直接靶标校正项，CRISPRa 取正号、CRISPRi/敲除取负号。
  - 使用负二项分布建模原始计数，预测值转换为 log-normalized 表达。
- **损失函数**：负二项似然损失 + 靶标表达损失 + Top-50 响应损失 + 响应方向余弦/相关损失，权重分别为 \(1, 0.25, 1, 0.10\)。
- **训练设置**：AdamW；学习率前 10% 从 \(10^{-5}\) 线性升至 \(10^{-3}\)，再余弦衰减至 \(10^{-5}\)；单基因 batch=512、最多 100 epoch、60 epoch 后早停 patience=

patience 由验证集早停策略确定，并以验证集损失选择最佳检查点；组合扰动设置下通过较小 batch 或梯度累积控制显存。优化过程使用梯度裁剪与混合精度训练，输入表达谱采用 log-normalized 计数，负二项损失直接在原始计数尺度上计算，再转换为 log-normalized 表达用于评估。

## 3. 实验设计与评估

- **数据划分**：论文围绕“未见扰动”泛化设置组织实验，重点区分三类测试情形：①未见单基因扰动；②训练中未出现的基因对组合；③扰动靶标与读出基因均与训练分布存在偏移的组合场景。细胞背景与实验批次被显式纳入条件，用于检验模型是否能区分同一扰动在不同细胞环境中的响应。
- **评估指标**：除整体表达重建误差与相关性外，重点采用 centroid accuracy（CA）衡量预测扰动质心与真实扰动质心的接近程度，并以 perturbed-mean 作为关键基线；同时报告差异表达基因 top-50 重叠、响应方向余弦/相关性以及组合扰动的非加性效应捕捉能力。CA 的作用在于避免“只预测共享响应、忽略扰动特异性”的模型获得虚高评价。
- **基线设置**：与线性扰动模型、CPA、GEARS、TxPert、Scouter、scLAMBDA 等代表性方法比较，并报告 perturbed-mean、加性组合基线等简单参照。比较覆盖单基因与基因对扰动、跨细胞背景以及不同 CRISPR 模式（CRISPRa、CRISPRi/敲除）。

## 4. 主要发现

- **单基因扰动**：FusePert 在未见单基因扰动上相较 perturbed-mean 和多数学习型基线取得更好的 CA 与响应方向一致性，说明统一基因表示与双角色投影有助于保留扰动特异性，而不仅是拟合共享的表达偏移。
- **组合扰动**：在未见基因对设置中，模型对非加性组合效应的预测优于纯加性基线，表明靶标向量求和后经 MLP 生成位移的机制能够表达一定程度的组合交互；但组合外推仍是难度最高的场景，性能随组合新颖度和靶标覆盖度下降。
- **跨背景与批次泛化**：显式引入匹配对照细胞编码的基础状态 \(u_{\text{cell}}\)，使同一扰动在不同细胞背景下的预测能够产生条件化差异；论文报告该设计对跨细胞系/批次评估有正向贡献，但泛化程度受训练中细胞背景覆盖范围限制。
- **读出基因预测**：通过 \(v_{\text{readout}}\) 内积解码并加入靶标直接校正项，模型在扰动靶标自身表达变化上更稳定；CRISPRa 与 CRISPRi/敲除采用相反符号的校正，符合激活与抑制的方向性先验。

## 5. 消融与可解释性

- **消融分析**：论文通过移除语言模型基因描述、移除先验知识图谱、仅保留单一图来源、取消双角色投影、去除靶标校正项以及逐项去除损失组件，检验各模块贡献。总体结论是：文本嵌入主要提供冷启动基因语义，先验图主要补充功能与依赖关系，双角色投影和靶标校正对扰动特异性与靶标表达预测尤为关键；多源图融合优于任一单一来源。
- **图注意力与边来源**：多图 Transformer 的注意力同时受节点表示和边来源指示影响，使模型能够区分 STRING、GO、DepMap、JUMP 对某条基因关系的支持程度。注意力权重可用于分析哪些先验关系在特定扰动预测中被强调，但应视为模型内部分配而非因果解释。
- **表示空间分析**：统一基因表示 \(v_{\text{unified}}\) 可同时支持靶标与读出角色，论文通过投影矩阵、基因邻域和响应方向分析展示其具有一定生物学一致性；这类分析提供可解释线索，但仍需实验验证。

## 6. 局限与结论

- **局限**：①先验图谱覆盖不均，未收录基因或低质量边会削弱预测；②基因描述文本质量与物种/注释完整性影响文本嵌入；③模型主要预测稳态扰动响应，未显式建模时间动态与细胞状态转移；④高阶组合、强非加性交互和完全分布外细胞背景仍是挑战；⑤可解释性分析多为事后关联，缺少系统实验验证；⑥负二项建模与图融合带来较高计算成本，扩展到全基因组组合扰动仍需工程优化。
- **结论**：FusePert 的核心贡献在于把基因同时作为“扰动靶标”和“表达读出”进行统一建模，并将表达谱、语言模型基因描述与多源先验知识图谱融合到同一图表示中。该框架在未见单基因与组合扰动预测上提供了有竞争力的结果，尤其强调扰动特异性评估与可解释性；其定位是面向虚拟细胞模型的扰动响应预测框架，而非直接替代实验筛选。

（完）
