---
title: "HERO-ST: structure-conditioned spatial propagation for histology-based prediction of spatial gene expression"
title_zh: HERO-ST：面向基于组织学的空间基因表达预测的结构条件化空间传播
authors: "Chen, X., Liu, X., Xie, Z., Li, M."
date: 2026-12-10
pdf: "https://www.biorxiv.org/content/10.64898/2026.12.08.772224v1.full.pdf"
tags: ["query:spatial-gene"]
score: 10.0
evidence: "从H&E组织学图像预测空间基因表达的图像到表达框架"
tldr: "空间转录组通量有限，促使从常规H&E组织学预测空间基因表达，但图方法易在组织界面过度平滑。HERO-ST整合深度病理特征、残差图传播、特权表达教师与局部差异目标，进行图像到表达预测。在20例透明细胞肾癌患者基准中，其界面边界对比误差低于DeepSpot、ResSAT和DANet，并提升全局相关性。该工作强调界面保真度应与全局精度并重。"
source: biorxiv
selection_source: fresh_fetch
figures_json: "[{\"url\": \"assets/figures/biorxiv/biorxiv-10-64898-2026-12-08-772224-v1/fig-001.webp\", \"caption\": \"\", \"page\": 4, \"index\": 1, \"width\": 5374, \"height\": 1915}, {\"url\": \"assets/figures/biorxiv/biorxiv-10-64898-2026-12-08-772224-v1/fig-002.webp\", \"caption\": \"\", \"page\": 7, \"index\": 2, \"width\": 4234, \"height\": 3255}, {\"url\": \"assets/figures/biorxiv/biorxiv-10-64898-2026-12-08-772224-v1/fig-003.webp\", \"caption\": \"\", \"page\": 8, \"index\": 3, \"width\": 6480, \"height\": 2000}, {\"url\": \"assets/figures/biorxiv/biorxiv-10-64898-2026-12-08-772224-v1/fig-004.webp\", \"caption\": \"\", \"page\": 10, \"index\": 4, \"width\": 4551, \"height\": 3740}, {\"url\": \"assets/figures/biorxiv/biorxiv-10-64898-2026-12-08-772224-v1/fig-005.webp\", \"caption\": \"\", \"page\": 11, \"index\": 5, \"width\": 3935, \"height\": 2863}, {\"url\": \"assets/figures/biorxiv/biorxiv-10-64898-2026-12-08-772224-v1/fig-006.webp\", \"caption\": \"\", \"page\": 30, \"index\": 6, \"width\": 1364, \"height\": 1479}, {\"url\": \"assets/figures/biorxiv/biorxiv-10-64898-2026-12-08-772224-v1/fig-007.webp\", \"caption\": \"\", \"page\": 31, \"index\": 7, \"width\": 1513, \"height\": 614}, {\"url\": \"assets/figures/biorxiv/biorxiv-10-64898-2026-12-08-772224-v1/fig-008.webp\", \"caption\": \"\", \"page\": 31, \"index\": 8, \"width\": 4290, \"height\": 1437}, {\"url\": \"assets/figures/biorxiv/biorxiv-10-64898-2026-12-08-772224-v1/fig-009.webp\", \"caption\": \"\", \"page\": 32, \"index\": 9, \"width\": 4532, \"height\": 1666}, {\"url\": \"assets/figures/biorxiv/biorxiv-10-64898-2026-12-08-772224-v1/fig-010.webp\", \"caption\": \"\", \"page\": 32, \"index\": 10, \"width\": 4548, \"height\": 2328}, {\"url\": \"assets/figures/biorxiv/biorxiv-10-64898-2026-12-08-772224-v1/fig-011.webp\", \"caption\": \"\", \"page\": 33, \"index\": 11, \"width\": 2792, \"height\": 2463}, {\"url\": \"assets/figures/biorxiv/biorxiv-10-64898-2026-12-08-772224-v1/fig-012.webp\", \"caption\": \"\", \"page\": 34, \"index\": 12, \"width\": 2736, \"height\": 1695}, {\"url\": \"assets/figures/biorxiv/biorxiv-10-64898-2026-12-08-772224-v1/fig-013.webp\", \"caption\": \"\", \"page\": 35, \"index\": 13, \"width\": 4079, \"height\": 6334}, {\"url\": \"assets/figures/biorxiv/biorxiv-10-64898-2026-12-08-772224-v1/fig-014.webp\", \"caption\": \"\", \"page\": 36, \"index\": 14, \"width\": 2160, \"height\": 1080}, {\"url\": \"assets/figures/biorxiv/biorxiv-10-64898-2026-12-08-772224-v1/fig-015.webp\", \"caption\": \"\", \"page\": 36, \"index\": 15, \"width\": 6480, \"height\": 2000}]"
motivation: "空间转录组测量通量受限，而H&E切片易得，需从组织形态准确预测空间基因表达，并避免组织界面分子过渡被过度平滑。"
method: 提出HERO-ST图像到表达框架，融合深度病理特征、残差图传播、特权表达教师和局部差异目标，以兼顾全局表达与界面保真。
result: 在20例患者基准中，HERO-ST界面BCE低于DeepSpot、ResSAT和DANet，全局相关性优于协议DeepSpot；HER2切片域一致性最高。
conclusion: 结果表明，组织学预测空间基因表达应同时评估界面保真度与全局精度，HERO-ST为跨组织界面预测提供了有效方案。
---

## 摘要
空间转录组学可提供组织结构的详细分子测量，但其通量限制了可检测组织的范围，从而推动了直接基于常规苏木精-伊红（H&E）组织学图像预测基因表达的研究。标准图方法可能会过度平滑异质组织界面处的分子转变。我们提出 HERO-ST，一种图像到表达框架，结合深度组织病理学特征、残差图传播、特权表达教师模型和局部差异目标。在包含 20 名留出的透明细胞肾细胞癌患者的患者不相交基准中，HERO-ST 在独立定义的界面上取得了比 DeepSpot、ResSAT 和 DANet 方案更低的边界对比误差（BCE），同时相较于 DeepSpot 方案提高了全局相关性。在与骨干网络和预算匹配的 DeepSpot 相比时，HERO-ST 仍保持更低的界面 BCE，但全局相关性差异较小且有利于 DeepSpot。在 312 个共有基因中，每位患者平均有 77.5% 的可分析基因相较于 DeepSpot 方案表现出正相关效应。组件消融实验支持训练目标对界面 BCE 和全局相关性的贡献。在对 6 个 HER2 切片的二次分析中，HERO-ST 在所评估的预测方法中与病理学家注释区域的平均一致性最高（调整兰德指数 0.1674；归一化互信息 0.2261）。这些发现凸显了在基于组织学的空间基因表达预测中，同时评估界面保真度与全局准确性的价值。

## Abstract
Spatial transcriptomics delivers detailed molecular measurements of tissue architecture, yet its throughput limits how much tissue can be assayed, motivating gene expression prediction directly from routine haematoxylin and eosin (H&E) histology. Standard graph-based methods can over-smooth molecular transitions across heterogeneous tissue interfaces. We present HERO-ST, an image-to-expression framework combining deep histopathology features, residual graph propagation, a privileged expression teacher, and a local-difference objective. In a patient-disjoint benchmark of 20 held-out clear-cell renal cell carcinoma patients, HERO-ST achieved lower boundary contrast error (BCE) on independently defined interfaces than protocol DeepSpot, ResSAT, and DANet, while improving global correlation over protocol DeepSpot. Against backbone- and budget-matched DeepSpot, HERO-ST retained lower interface BCE, with a modest global-correlation difference favouring DeepSpot. Across 312 common genes, an average of 77.5% of analysable genes per patient showed positive correlation effects over protocol DeepSpot. Component ablations supported contributions from the training objectives to interface BCE and global correlation. In a secondary analysis of six HER2 sections, HERO-ST had the highest mean agreement with pathologist-annotated domains among the evaluated prediction methods (adjusted Rand index 0.1674; normalised mutual information 0.2261). These findings highlight the value of assessing interface fidelity alongside global accuracy in histology-based spatial gene expression prediction.

---

## 论文详细总结（自动生成）

# HERO-ST 论文结构化总结

## 1. 核心问题与研究背景

- **空间转录组的瓶颈**：空间转录组（ST）能在保留二维坐标的同时测量基因表达，但测序/成像平台成本高、通量低、需要专门设施与严格组织保存，难以覆盖大队列和回顾性生物样本库。
- **用 H&E 替代测序**：常规 H&E 染色切片记录与分子状态相关的形态和组织结构，且已大量存于临床档案，因此“从组织学图像预测 spot 级空间表达”成为有吸引力的替代路线。
- **现有方法的两条主线**：
  - 早期 CNN（ST-Net）及后续对比学习类方法（BLEEP、mclSTExp、HECLIP、SciSt）强化图像–表达对齐；
  - 图/注意力类方法（Hist2ST、THItoGene、DeepSpot、ResSAT、DANet、TRIPLEX）引入空间邻域聚合。
- **核心痛点——界面过度平滑**：坐标邻域常跨越肿瘤边缘、间质带、免疫浸润区、坏死边界等异质组织界面；均匀或无权消息聚合会把表示拉向局部平均（图学习中的 over-smoothing），从而抹平界面处的分子跃变。
- **评估盲区**：现有协议几乎只用全切片相关性（PCC）打分，可能奖励“空间平滑”而掩盖局部边界衰减。论文主张同时评估**界面保真度**与**全局精度**，并提出边界对比误差（BCE）作为界面指标。

## 2. 方法论

### 2.1 核心思想
- 设计假设：**形态学应调控消息如何传播，而不仅是作为输入特征**。用形态相似性与目的端“衰减分数”共同调制图上的边权与门控，使模型在异质界面处减少跨区聚合，同时保留每个 spot 的残差自路径。

### 2.2 输入与图构建
- 每个切片构建一个**有向 6-近邻坐标图**，边 $(i,j)$ 表示从源 $i$ 到目的 $j$ 的消息。
- 图像块经**冻结的 Phikon-v2** 提取 1024 维特征，线性投影到 256 维 $z_i$；冻结骨干的理由：每折仅 12 张训练切片，微调 303M 参数易过拟合，且可缓存特征、保证与对照共享同一特征。
- 两个轻量头输出传播衰减分数 $b_i\in(0,1)$ 与复杂度分数 $c_i\in(0,1)$，**无代理监督**，仅由任务损失更新。

### 2.3 形态条件化传播（关键公式的文字说明）
- 定义四个边量：
  - 空间邻近 $p_{ij}=\exp(-\|r_i-r_j\|_2/\sigma_s)$，$\sigma_s=3$；
  - 形态余弦 $\chi_{ij}=z_i^\top z_j/(\|z_i\|\|z_j\|)$；
  - 未归一化得分 $q_{ij}=a_s p_{ij}+a_m\chi_{ij}-a_b b_j-a_c c_j$；
  - 源端 softmax 权重 $\alpha_{ij}=\exp(q_{ij})/\sum_{k\in N_i}\exp(q_{ik})$。
- 系数 $a_u=\mathrm{softplus}(\tilde a_u)\ge 0$：邻近与形态只能**抬高**边分，目的端衰减与复杂度只能**压低**边分。
- 目的端单调门控：$\gamma_j^{(r)}=\mathrm{sigmoid}[-(\kappa^{(r)}b_j+\beta^{(r)})]$，$\kappa^{(r)}\ge0$，故 $b_j$ 越大，进入 $j$ 的消息被压得越少（门越小）。
- 残差更新：$m_j^{(r)}=\sum_{i:(i,j)\in E}\alpha_{ij}W_m^{(r)}h_i^{(r)}$；$h_j^{(r+1)}=h_j^{(r)}+\mathrm{ReLU}(W_u^{(r)}[h_j^{(r)}\|\gamma_j^{(r)}m_j^{(r)}])$。
- 门放在**目的端**：接收方减少外来上下文，但仍可作为源向邻居供信息；共 2 层传播。

### 2.4 特权表达教师（仅训练时）
- 表达编码器（Linear–ReLU–Linear MLP）把 $Y$ 映射为 $H_{expr}$。
- 教师均值 $\mu_i^t=W_\mu\phi([h_i^{img}\|\mathrm{Attn}(h_i^{img};H_{expr})])$；**交叉注意力与融合 MLP 不接收梯度、保持随机初始化**，仅共享预测头与嵌入随训练变化。
- 推理时移除表达编码器与教师，仅用 H&E 图像块与坐标。

### 2.5 训练目标（五项损失加权求和）
- **异方差高斯 NLL** $L_{het}$：$e^{-\ell_{ig}}(\mu_{ig}-y_{ig})^2+\ell_{ig}$，允许噪声大的基因–spot 对具有更大预测方差。
- **教师一致性** $L_{cons}$：图像均值向 stop-gradient 教师均值靠拢。
- **跨模态 InfoNCE** $L_{nce}$：同一 spot 的图像/表达嵌入在切片内全部 spot 中做对比，温度 0.1。
- **结构感知硬负对比** $L_{hn}$：以平均衰减分数 $\bar b_{ij}$ 与真实表达差 $\delta_{ij}$ 的 70 分位数为界，定义正边集 $P$ 与硬负边集 $N$；正边收缩、负边 hinge 保持间隔 $m=1$。
- **局部差异保持** $L_{ld}$：对训练图**所有边**匹配预测差与实测差，边权 $w_{ij}=1+3\bar b_{ij}$。
- 总损失权重：$\lambda_{cons}=1.0$、$\lambda_{nce}=0.5$、$\lambda_{hn}=1.0$、$\lambda_{ld}=4.0$；所有队列共用同一目标。

### 2.6 评估指标
- **BCE**（主局部指标）：$\mathrm{BCE}=\sum_{e\in I}\|\Delta\mu_e-\Delta Y_e\|_1/\sum_{e\in I}\|\Delta Y_e\|_1$；零跳跃预测器 BCE=1.0，>1 表示预测跳跃反而增加误差。
- **全局 PCC**：切片内逐基因 Pearson 相关的算术平均；MAE 为次要检查。
- **ARI/NMI**：HER2 上与病理学家注释域的一致性。
- 统计：患者级等权聚合、患者重采样 BCa 95% 区间、精确符号翻转检验、组内 Holm 校正。

## 3. 实验设计

### 3.1 数据集与场景
- **主队列（Kidney ccRCC）**：HEST-1k 中 24 张 Visium 切片、24 名不同患者；固定 5 个患者不相交划分（种子 0–4），每折 12 训练/6 验证/6 测试，5 个测试集并集覆盖 **20 名留出患者**，共 30 个测试 seed–section 对。
- **HER2 队列**：Andersson HER2 阳性乳腺癌 36 张遗留 ST 切片、8 名患者（每人 3–6 张连续切片）；8 张有 spot 级病理注释，其中 **6 张（B1、C1、D1、E1、F1、G2）** 为主分析，A1、H1 仅作敏感性分析。
- **Brain EPM 队列**：14 张 Visium 切片、10 名患者，用于跨队列文献方法比较。
- **预处理统一**：每 spot 文库归一化到 10,000、log(1+x)、仅用训练 spot 拟合基因均值/方差、仅用训练切片选 512 个高变基因（HVG）；图像块 224×224 RGB；每张切片一张坐标图，spot 不跨折。

### 3.2 Benchmark 与对比方法
- **主对比（邻域聚合类）**：DeepSpot（官方 spot 级核心，Inception-v3、10 epoch）、ResSAT、DANet。
- **上下文对比（对齐类/多分辨率）**：HECLIP、mclSTExp、TRIPLEX。
- **HER2/Brain 文献对比**：ST-Net、HisToGene、BLEEP、Hist2ST、受控 TRIPLEX。
- **内部对照**：patch-only 回归、均匀 GCN、强平滑对照。
- **匹配对照**：将 DeepSpot 换成与 HERO-ST 相同的 Phikon-v2 骨干、并匹配 30 epoch 预算（另含 Inception-v3+30 epoch 的预算匹配变体），共 3 个新变体。
- **界面定义**：主界面由训练集拟合的 16 维表达 PCA 与 0.95 分位阈值定义，**不使用 HERO-ST 输出**；另设 held-out-gene 界面（训练方差排名 513–1024 的基因）与 HER2 病理注释界面作补充检查。

## 4. 资源与算力

- **模型规模**：HERO-ST 总参数 **305,085,387**，其中可训练 **1,733,579**，冻结 **303,351,808**；checkpoint 约 **1.221 GB**。
- **训练时长**：在实验主机上，5 次训练运行平均 **221.5 秒**（范围 196.3–253.6 秒）；30 epoch、Adam、学习率 $10^{-3}$、权重衰减 $10^{-5}$、每批一张全切片图。
- **推理**：代表性 Kidney 切片 INT6（1,667 spots）在**单张 RTX 3090** 上，未缓存端到端推理（含 Phikon-v2 特征提取）**12.786 秒**、峰值显存 **3.297 GB**；特征缓存后 **0.0094 秒 / 1.295 GB**（非端到端部署时间）。
- **未明确说明**：GPU 数量（仅提及单张 RTX 3090 与“实验主机”）、总 GPU 小时、各基线方法的训练开销；论文未给出完整算力预算表。

## 5. 实验数量与充分性

### 5.1 实验规模
- **主基准**：5 个种子 × 20 名患者 × 6 个外部基线 + 3 个匹配 DeepSpot 变体。
- **消融**：**13 个新组件变体**（去边权、去目的门、去边权+门、均匀 GCN、源端门、对称门、双端惩罚、教师关闭、去 $L_{cons}$、去 $L_{nce}$、去 $L_{hn}$、随机负样本、教师直接监督）+ **1 个单独分析的 $L_{ld}$ 消融**。
- **界面稳健性**：held-out-gene 界面（Jaccard 0.48）、病理注释界面、5 个对比分层（contrast strata）、界面 vs 内部比较（7 组）、方向余弦/跳跃保留/幅度缩放分解。
- **基因层面**：312 个跨种子共有基因、6 个预选标记基因（VEGFA、ACTA2、EGLN3、COL1A1、NDUFA4L2、EPAS1；CA9 因缺失被排除）。
- **外部队列**：HER2 6 张（+2 张敏感性）、Brain 14 张；HER2 上 4 种预测方法的 ARI/NMI 比较。
- **案例展示**：预定义规则选出最佳例 INT21、代表例 INT19、失败例 INT7，并配
