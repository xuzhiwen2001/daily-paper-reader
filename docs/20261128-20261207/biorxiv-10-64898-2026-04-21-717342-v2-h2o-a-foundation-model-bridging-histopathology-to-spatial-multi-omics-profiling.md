---
title: "H2O: A Foundation Model Bridging Histopathology to Spatial Multi-Omics Profiling"
title_zh: H2O：连接组织病理学与空间多组学分析的基础模型
authors: "Gu, Y., Wu, Z., Yan, R., Wang, Z., Li, Y., Lin, S., Cui, Y., Lai, H., Luo, X., Zhou, S. K., Yuan, Z., Yao, J."
date: 2026-12-04
pdf: "https://www.biorxiv.org/content/10.64898/2026.04.21.717342v2.full.pdf"
tags: ["query:spatial-gene"]
score: 9.0
evidence: "从H&E组织学图像直接预测空间转录组与蛋白组"
tldr: "空间多组学成本高、难扩展，而H&E染色缺乏分子特异性。H2O用ViT与LLM对比学习对齐组织形态与分子语义，从常规H&E直接推断空间转录组和蛋白组。模型在130万配对切片、25种器官/癌种上训练，三项癌症基准优于SOTA，并还原MIF-CD74/CD44信号轴。该框架将病理图像转化为空间多组学入口，支持可扩展组织图谱构建。"
source: biorxiv
selection_source: fresh_fetch
motivation: "空间多组学受成本与通量限制，H&E虽普及却无分子特异性，亟需从常规病理推断空间分子图谱。"
method: "构建H2O通用框架，以ViT+LLM对比学习对齐形态与分子语义，在130万H&E-空间组学配对切片上训练。"
result: "在25种器官/癌种及三项癌症基准中优于SOTA，预测与测序高度一致，并从H&E还原MIF-CD74/CD44信号轴。"
conclusion: H2O将常规病理图像转化为空间转录组与蛋白组推断入口，提升组织表型分析并促进可扩展多组学图谱构建。
---

## 摘要
空间组学技术已彻底改变组织的分子分析，但仍受高成本和有限可扩展性的制约。尽管苏木精-伊红（H&E）染色无处不在，却缺乏分子特异性。在此，我们提出 H2O，一个通用人工智能框架，用于弥合组织病理学与空间多组学之间的模态差距，能够从常规 H&E 图像直接推断空间转录组学（ST）和空间蛋白质组学（SP）图谱。H2O 通过对比学习将视觉 Transformer（ViT）与大语言模型（LLM）集成，使组织形态学与语义分子知识对齐。这种跨模态方法使模型能够将空间表达谱纳入组织模式识别，有效解码组织形态背后的分子异质性。H2O 在涵盖 25 个器官和癌症类型的 130 万个配对 H&E-空间 patch 的泛组织数据集上训练，能够从组织学预测空间组学表达，与测序测量高度一致，并在三个癌症基准上持续优于最先进模型。值得注意的是，H2O 可直接从 H&E 图像中恢复 MIF-CD74/CD44 信号轴，凸显其在无分子分析情况下推断具有生物学意义的细胞间通讯的能力。将 H2O 应用于另外三个公共队列——涵盖胎儿和儿童胸腺组织、人转移性淋巴结和乳腺癌，涉及人类发育、3D 空间框架和整合多组学——可获得生物学一致的见解，表明其在多样化场景的真实世界应用中具有更高的准确性、鲁棒性和泛化能力。H2O 通过计算生成转录组和蛋白质组图谱，将常规组织病理学转化为空间分辨多组学分析的门户，从而增强组织表型分析，并实现可扩展的整合性组织图谱构建。

## Abstract
Spatial omics technologies have revolutionized the molecular profiling of tissues but remain constrained by high costs and limited scalability. While hematoxylin and eosin (H&E) staining is ubiquitous, it lacks molecular specificity. Here, we present H2O, a generalist AI framework that bridges the modality gap between histopathology and spatial multi-omics, enabling the direct inference of spatial transcriptomics (ST) and proteomics (SP) landscapes from routine H&E images. H2O integrates Vision Transformers (ViT) with Large Language Models (LLM) via contrastive learning to align histological morphology with semantic molecular knowledge. This cross-modal approach allows the model to incorporate spatial expression profiles into histological pattern recognition, effectively decoding the molecular heterogeneity underlying tissue morphology. Trained on a pan-tissue dataset of 1.3 million paired H&E-spatial patches across 25 organs and cancer types, H2O predicts spatial omics expression from histology with high concordance to sequenced measurements and consistently outperforms state-of-the-art models across three cancer benchmarks. Notably, H2O recovers the MIF-CD74/CD44 signaling axis directly from H&E images, highlighting its capacity to infer biologically meaningful cell-cell communication without molecular profiling. Applying on three additional public cohorts covering fetal and paediatric thymus tissues, human metastatic lymph node, and breast cancer, encompassing human development, 3D spatial frameworks, and integrative multi-omics, H2O yields biologically concordant insights, demonstrating superior accuracy, robustness, and generalizability across real-world applications in diverse scenarios. H2O converts routine histopathology into a portal for spatially resolved multi-omics profiling by computationally generating transcriptomic and proteomic landscapes, thereby enhancing tissue phenotyping and enabling scalable, integrative tissue-atlas construction.

---

## 论文详细总结（自动生成）

# H2O 论文结构化总结

## 1. 核心问题与整体含义

- **研究动机**：空间组学（spatial transcriptomics, ST；spatial proteomics, SP）能够在空间维度上刻画转录本与蛋白质分布，对理解组织异质性至关重要，但受限于高昂成本、技术复杂度高、通量低，且与临床归档的 FFPE 样本不兼容，难以规模化推广。
- **关键矛盾**：H&E 染色是临床与科研中最普及、最廉价的常规病理检查，但**本质上缺乏分子特异性**，无法反映驱动疾病进展的转录组/蛋白质组异质性。
- **整体含义**：若能直接从常规 H&E 图像推断空间多组学图谱，即可把海量存量病理切片“激活”为分子信息入口，大幅降低空间组学研究门槛，支持可扩展的组织图谱构建与精准医学。
- **已有工作的不足**：现有图像基础模型（UNI、Virchow、CONCH 等）缺乏生化语义上下文；转录组基础模型（scGPT、scFoundation 等）缺乏空间形态学基础。早期跨模态方法（OmiCLIP、HisToGene、BLEEP、DeepPT）多依赖简单回归或检索机制，未利用组学基础模型中的先验知识，跨生物场景泛化能力差。

## 2. 方法论

### 2.1 核心思想
H2O 是一个**以空间组学为指导的组织病理图像基础模型**：通过对比学习把形态学图像基础模型（image FM）对齐到空间转录组基础模型（ST FM）的隐空间，使图像嵌入同时编码形态与分子语义，再由解码器输出每个 spot 的组学表达谱。

### 2.2 关键技术流程（两步式）

**第一步：构建两个基础编码器**
- **基因编码器**：以 scGPT 为骨干（33M 单细胞数据预训练），在 HEST-1k 的 130 万个 ST spot 上微调得到 scGPT-FT，以适配 ST 平台（10x Visium/Visium HD、Xenium）的稀疏计数、平台分布差异及 spot 内细胞混合等问题；微调目标为同时重建基因身份与连续表达值。
- **图像编码器**：自研 DINOv2 架构的病理 FM，在 TCGA（32 种癌型）+ GTEx（40 种组织）+ 内部乳腺癌队列上训练，共 **54,435,706 个 patch、44,992 个样本**；采用棋盘格采样（每张 WSI 最多 2,000 patch）以降低空间冗余、避免训练崩溃。

**第二步：对比对齐 + 解码预测**
- 图像 patch 经 ViT 得到 384 维嵌入，再线性投影到 512 维（\(v_i\)）。
- **邻域上下文聚合**：取 K 个近邻 patch 的嵌入堆叠，经 1D 卷积（kernel=9）+ 全局平均池化得到 512 维上下文向量（\(c_i\)），模拟人眼借助周边区域推断中心区域。
- **直径条件化 FiLM**：将 spot 直径索引（2μm/55μm/100μm/150μm/其他）嵌入为 128 维，线性映射为 FiLM 的缩放/偏移参数 \((\gamma_i,\beta_i)\)，对图像流与上下文流做调制：\(v'_i=(1+\gamma_i)\odot \hat{v}_i+\beta_i\)，以保留平台与分辨率信息、改善跨平台迁移。
- **解码器**：拼接两路 512 维特征为 1024 维，经 3 层 MLP 输出 H 维基因表达（H 为高变基因数，统一 panel 为 5,033 个基因）。
- **损失函数**：总损失 \(L_{total}=\alpha L_{con}+\beta L_{rec}\)，其中 \(L_{con}\) 为温度缩放的 batch 内图文对比损失（正样本为配对 H&E-ST，负样本为 batch 内交叉配对），\(L_{rec}\) 为预测表达与真实表达的 MSE。
- **SP 扩展**：在 ST 解码器之外并联一个结构相同的 SP 解码器，共享同一图像输入，实现同时预测转录组与蛋白质组。

### 2.3 下游任务接口
模型输出可直接用于：上下文感知基因表达预测、多模态聚类（k-means/Leiden/WNN）、细胞间通讯推断（CellNEST）、时序轨迹重建、3D 空间连续性分析、多组学整合与解耦。

## 3. 实验设计

### 3.1 数据集与场景

| 用途 | 数据集 | 规模/说明 |
|---|---|---|
| 图像 FM 预训练 | TCGA + GTEx + 内部乳腺癌 | 54.4M patch，44,992 样本 |
| ST FM 微调 & H2O 训练 | HEST-1k | 1.3M 配对 patch，1,229 个 ST-WSI 样本，25 器官 |
| 主基准测试 | HEST-1k-ccRCC（24 样本）、HEST-1k-PRAD（23 样本） | 留出样本，且在 scGPT 微调与对比学习阶段均已排除以防泄漏 |
| 外部泛化 | HEST-1k-IDCLymphNode | 独立癌种（乳腺浸润性导管癌腋窝淋巴结） |
| 发育系统 | HTSA 人类胸腺图谱 | 28 样本，13 周胎龄至 2 岁 |
| 3D 构建 | OpenST 转移性淋巴结 | 30 张连续切片（19 对 ST-H&E + 11 张仅 H&E） |
| 多组学整合 | HTAPP 乳腺癌 | 8 对 MERFISH（ST）+ CODEX（SP）+ H&E |

### 3.2 评价指标
PCC、SRCC、CCC、RMSE 四项互补指标；聚类任务用 ARI、AMI；另有基因层面 top-PCC 占比、功能富集（GSEA）等。

### 3.3 对比方法
- **OmiCLIP**（视觉-组学基础模型，含 Align/Retrieve 与 Loki PredEx）
- **HisToGene**（改为 224×224 patch 以公平对比）
- **BLEEP**（ResNet50 + 对比学习）
- **DeepPT**（ResNet-50 回归，采用原论文归一化方案）

### 3.4 下游验证维度
空间域识别（k-means，k=4）、Leiden 聚类（按 MUSE 框架分为 reproduced/newly discovered/regrouped）、CellNEST 细胞通讯、Cell2location 去卷积、3D 渲染（ParaView）、WNN 多模态整合。

## 4. 资源与算力

- **论文正文（含 Methods）未明确给出 GPU 型号、数量、训练时长、显存占用或总计算量（FLOPs）等信息。**
- 仅可间接得知数据规模：图像 FM 预训练 54.4M patch、H2O 对比训练 1.3M 配对样本、scGPT 微调 1.3M spot。按常规经验这属于较大规模训练，但**缺乏可复现的算力披露**，是本文在透明度上的一个缺口。

## 5. 实验数量与充分性

### 5.1 实验组数概览
- **主基准**：2 个癌种（ccRCC、PRAD）× 4 个对比方法 + H2O，四项指标。
- **外部泛化**：1 个独立数据集（IDCLymphNode），跨癌种零样本/迁移测试。
- **基因层面分析**：2,000 基因全局集、top-PCC 基因数、逐基因 PCC 散点、Top-100 差距基因、GSEA 功能富集、标记基因空间图可视化。
- **下游任务**：聚类（k-means + Leiden + t-SNE + ARI/AMI）、细胞通讯（1,036 个配体-受体对、30 个密集通讯区域、MIF-CD44/CD74 级联）、去卷积。
- **跨场景应用**：HTSA（发育时序、细胞类型去卷积、基因轨迹）、OpenST（3D 重建、切片级 PCC、z 轴截面、3D 渲染）、HTAPP（LOOV 8 折、ST/SP 双模态、WNN 整合、免疫细胞亚群分析）。
- **消融实验**：文中提及 Extended Data Fig. 3 对邻域模块与 FiLM 模块做了消融，但正文未给出具体数值细节；另有 Extended Data Fig. 2、4–8 补充分析。

### 5.2 充分性与公平性评估
- **优点**：覆盖“癌症基准 → 跨癌种泛化 → 发育时序 → 3D 空间 → 多组学整合”五个维度，验证链条较完整；主基准严格留出且在预训练阶段排除，避免信息泄漏；对比方法均按原论文设置适配（如 HisToGene 改 patch 尺寸、DeepPT 用原归一化），公平性较好。
- **不足**：主定量基准仅两个癌种，且 HEST-1k 本身是训练集来源，真正的“外部”定量验证只有 IDCLymphNode 一个；消融实验细节未在正文呈现；缺乏与更多近期空间组学预测方法（如 METI、scGPT-spatial 等）的直接对比。

## 6. 主要结论与发现

1. **预测精度领先**：在 ccRCC、PRAD 两个基准及 IDCLymphNode 外部验证上，H2O 在 PCC/SRCC 上均优于 OmiCLIP、HisToGene、BLEEP、DeepPT；在 2,000 基因集中取得最多“最佳预测基因”份额，逐基因对比中多数基因相关性更高。
2. **分子先验带来实质增益**：与最佳非先验方法差距最大的基因富集于明确生物学通路，说明 scGPT-FT 提供的转录组先验是关键。
3. **聚类保真度显著提升**：H2O 预测表达聚类与实验 ST 聚类的 ARI 0.66 vs 图像嵌入 0.34，AMI 0.63 vs 0.44；Leiden 聚类还能发现图像空间中被掩盖的新簇。
4. **功能信号可复原**：CellNEST 从 H2O 预测中识别出 1,036 个配体-受体互作，MIF-CD44 与 MIF-CD74 为最显著对，与 MIF 抗凋亡保护的既有文献一致。
5. **发育系统可泛化**：在 HTSA 中重现了 CD19“胎儿沉默、出生后上调”以及 SPP1 胎儿高表达、出生后下降、病理再激活的模式；SPP1/CCL2/IL33 呈现从胎儿被膜区向儿童髓质区的重分布。
6. **3D 构建可行**：OpenST 上切片级预测与实验高度一致，3D 渲染揭示 ACTA2+ CAF 与 SPP1+ 巨噬细胞勾勒侵袭前沿、穿越 LYZ 富集淋巴结实质的连续轨迹，为 2D 无法分辨。
7. **ST/SP 互补**：HTAPP 上 H2O 预测蛋白质组甚至优于转录组（归因于 CODEX 稀疏性更低）；WNN 整合可解析单一模态下过度碎片化或被遮蔽的肿瘤亚区，蛋白信号在 Treg、活化 T 细胞、B 细胞中异质性更强。

## 7. 优点

- **方法层面**：
  - 首次将“组学基础模型（scGPT）作为监督信号”引入病理图像 FM 对齐，而非简单图像-表达回归，属于范式上的推进。
  - 针对 ST 平台异质性设计了**直径条件化 FiLM** 与**邻域上下文聚合**两个模块，直接回应“同一像素尺寸对应不同真实组织尺度”这一空间组学核心难题。
  - 双解码器设计使单一图像输入可同时输出 ST 与 SP，扩展性强。
- **数据层面**：图像 FM 预训练规模大（54.4M patch、44,992 样本、32 癌型 + 40 组织），并刻意混合 FFPE 与新鲜冷冻样本以弥合域差；棋盘格采样抑制冗余，工程细节考虑周全。
- **验证层面**：验证维度横跨时间（发育）、空间（3D）、模态（ST+SP），且每个场景都给出与既有生物学共识的对照（如 MIF-CD44/CD74、CD19 个体发育、SPP1 病理再激活），生物可解释性强。
- **工程可用性**：把常规 H&E 转化为分子图谱，成本极低，具备临床转化与大规模组织图谱构建的想象空间。

## 8. 不足与局限

- **算力披露缺失**：未报告 GPU 型号/数量/训练时长，复现成本与门槛不透明。
- **分辨率限制**：预测基于固定 224×224 patch + 8 邻域，**并非真正的单细胞分辨率**，可能遗漏细胞级分子异质性；作者亦承认未来需多分辨率学习与单细胞空间多组学整合。
- **SP 分支较弱**：蛋白质组预测仅靠轻量 MLP，缺乏类似 ST 的大规模预训练编码器，难以刻画蛋白调控与通路级组织，尚属“概念验证”。
- **生成能力缺失**：H2O 是预测性而非生成式框架，无法合成全切片尺度图谱。
- **数据覆盖偏差**：稀有组织与欠代表病种覆盖有限，可能限制零样本泛化；训练高度依赖 HEST-1k 的分布，存在数据集偏倚风险。
- **基准广度有限**：定量主基准仅两个癌种，真正独立的外部定量验证仅 IDCLymphNode 一个；未与更多最新方法对比；消融细节未在正文展开。
- **下游依赖误差传播**：细胞通讯、去卷积等分析均建立在预测表达之上，预测误差会级联放大，论文对这些下游结论的置信区间/敏感性分析着墨较少。
- **临床验证缺位**：尚未在前瞻性临床队列或预后/疗效预测任务上验证其转化价值，3D 风险分层等仅为展望。

（完）
