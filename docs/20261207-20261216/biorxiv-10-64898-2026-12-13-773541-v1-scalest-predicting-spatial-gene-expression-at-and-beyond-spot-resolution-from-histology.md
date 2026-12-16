---
title: "ScaleST: Predicting Spatial Gene Expression at and Beyond Spot Resolution from Histology"
title_zh: ScaleST：从组织学图像预测位点分辨率及更高分辨率空间基因表达
authors: "He, X., Li, S., Qiu, Y., Zhu, Z."
date: 2026-12-15
pdf: "https://www.biorxiv.org/content/10.64898/2026.12.13.773541v1.full.pdf"
tags: ["query:spatial-gene"]
score: 9.0
evidence: "从H&E组织学图像直接预测spot级与超分辨率空间基因表达"
tldr: "空间转录组成本高、采样受限，从常规H&E图像预测基因表达是可行的替代方案，但仅靠spot级标注难以得到精细分辨率图谱。ScaleST通过扩大邻域注意力，融合细粒度形态与周围组织架构，在8 μm网格上解码表达图，并以spot内平均匹配实现弱监督训练。在三个乳腺癌与皮肤鳞癌队列（35例患者、116张切片）上，spot级PCC较最强基线提升14.4–16.2%，超分辨预测平均PCC 0.375、SSIM 0.496，优于iStar的0.351与0.226。该框架为常规病理切片的精细分子表征提供了统一方案。"
source: biorxiv
selection_source: fresh_fetch
motivation: "空间转录组昂贵且采样稀疏，从H&E切片预测表达可降低成本，但仅有spot级标注时，如何同时获得spot级与更精细分辨率预测仍未解决。"
method: ScaleST在扩展邻域上用注意力融合细粒度形态与周围组织架构，解码为8 μm网格表达图；训练时以spot内预测均值匹配实测表达，并加任务特定后处理增强空间一致性、抑制背景。
result: "spot级预测平均PCC较最强基线提升14.4–16.2%；超分辨预测平均PCC 0.375、SSIM 0.496（iStar为0.351、0.226）；细胞类型注释一致率60.7%，高于iStar的47.3%。"
conclusion: ScaleST统一实现spot级与超分辨空间基因表达预测，并支持空间域识别、细胞组成推断与细胞注释，可从常规组织学图像进行精细分子表征。
---

## 摘要
空间转录组学为组织异质性提供了分子视角，但其成本和空间采样限制了广泛应用。直接从常规组织学图像预测基因表达提供了一种有前景的替代方案，然而当训练仅可获得位点级测量时，生成准确的位点级估计和更精细分辨率图谱仍具挑战。在此，我们提出ScaleST，一个从苏木精-伊红（H&E）图像进行位点级和超分辨率空间基因表达预测的统一框架。ScaleST通过扩展邻域上的注意力机制整合细粒度形态与周围组织结构，生成上下文表征，并将其解码为8 μm网格上的基因表达图谱。该模型在位点级监督下学习这些图谱，通过将每个测量位点内平均后的预测与观测表达相匹配。随后，任务特定的后处理促进位点预测的空间一致性，并抑制超分辨率图谱中的背景表达。在位点级预测中，ScaleST在三个包含35名患者和116张组织切片的乳腺癌和皮肤鳞状细胞癌队列中，相较于每个队列中最强基线，将平均皮尔逊相关系数（PCC）提高了14.4–16.2%。在超分辨率预测中，ScaleST在样本内重建和样本外预测中均恢复了精细分辨率表达模式；在后一种设置下，其平均PCC为0.375，结构相似性指数（SSIM）为0.496，而iStar分别为0.351和0.226。预测的表达图谱进一步支持空间域识别、细胞类型组成推断和细胞类型注释，在样本内设置下细胞类型注释一致率达到60.7%，而iStar为47.3%。总之，这些结果凸显了ScaleST作为一个从常规组织学图像进行空间基因表达预测和组织结构精细分辨率分子表征的框架。

## Abstract
Spatial transcriptomics offers a molecular view of tissue heterogeneity, but its cost and spatial sampling constrain widespread use. Predicting gene expression directly from routine histology offers a promising alternative, yet producing accurate spot-level estimates and finer-resolution maps remains challenging when only spot-level measurements are available for training. Here, we present ScaleST, a unified framework for spot-level and super-resolution spatial gene expression prediction from hematoxylin and eosin (H&E) images. ScaleST integrates fine-grained morphology with surrounding tissue architecture through attention over an expanded neighborhood, producing contextualized representations that are decoded into gene expression maps on an 8 um grid. The model learns these maps under spot-level supervision by matching predictions averaged within each measured spot to observed expression. Task-specific postprocessing then promotes spatial consistency in spot predictions and suppresses background expression in super-resolution maps. For spot-level prediction, ScaleST improved mean Pearson correlation coefficients (PCCs) by 14.4-16.2% relative to the strongest baseline in each cohort, across three breast cancer and cutaneous squamous cell carcinoma cohorts comprising 35 patients and 116 tissue sections. For super-resolution prediction, ScaleST recovered fine-resolution expression patterns in both in-sample reconstruction and out-of-sample prediction, achieving a mean PCC of 0.375 and structural similarity index (SSIM) of 0.496 in the latter setting, compared with 0.351 and 0.226 for iStar, respectively. Predicted expression maps further supported spatial-domain identification, cell-type composition inference and cell-type annotation, achieving 60.7% cell type annotation agreement compared with 47.3% for iStar in the in-sample setting. Together, these results highlight ScaleST as a framework for spatial gene expression prediction and fine-resolution molecular characterization of tissue architecture from routine histology.

---

## 论文详细总结（自动生成）

# ScaleST 论文结构化总结

## 1. 核心问题与整体含义

- **背景**：空间转录组（Spatial Transcriptomics, ST）能把基因表达定位到组织空间位置，是研究肿瘤微环境和组织异质性的关键工具，但成本高、空间分辨率与基因覆盖度之间存在固有权衡，难以在大规模队列中普及。
- **替代路径**：常规 H&E 染色组织学图像廉价、易得，同时保留了细胞形态与组织架构信息；随着配对 ST–组织学数据资源（如 HEST-1k）和病理基础模型（UNI、UNI2-h、CTransPath、HIPT 等）的出现，**直接从组织学图像预测空间基因表达**成为有前景的计算方案。
- **核心痛点（两个未解决问题）**：
  1. **空间关系建模不足**：早期方法（如 ST-Net）逐 spot 独立预测，忽略邻近区域关系；HisToGene 等用绝对位置编码的 ViT，未显式编码 spot 间的**相对空间关系**。
  2. **patch 内部空间结构被压缩**：多数方法将图像 patch 池化为单一向量，丢失 patch 内细粒度形态的二维排布，因此难以支撑**超分辨率**（finer-than-spot）表达图谱重建。
- **整体含义**：论文提出 ScaleST，将问题从"单向量 spot 回归"重构为"**空间稠密表达解码**"，在**仅有 spot 级测量作为监督**的条件下，统一实现（i）spot 级表达预测与（ii）8 μm 网格超分辨率表达图谱重建，并支持空间域识别、细胞类型解卷积、细胞类型注释等下游分子表征任务。

---

## 2. 方法论

### 2.1 核心思想
- 以**物理尺度对齐**为基础，将整张切片映射到统一物理坐标系，使冻结病理基础模型的每个空间 token 对应 **8×8 μm 网格单元**；用**局部分支（细粒度形态）**与**Halo 上下文分支（周围组织微环境）**融合出上下文表征，再用改进 U-Net 解码为 8 μm 稠密表达图；训练时以"**spot 内预测均值 = 实测表达**"实现弱监督；推理时按任务做差异化后处理。

### 2.2 关键技术细节

**（1）物理尺度对齐与多尺度表征**
- 依据切片原始像素尺寸，将组织图像、spot 中心与半径映射到标准化物理坐标系；冻结的 **UNI2-h** 编码器对每个 patch 同时输出 16×16 空间 token 与 1 个 CLS token（各 1,536 维）。
- 切片以 **50% 重叠**切分为中心 tile（6×6 patches，对应输出网格 H×W = 96×96），并向四周扩展 2 层 patch 形成 **10×10 patch 的 Halo 上下文窗口**。

**（2）局部分支与 Halo 上下文分支**
- **局部分支**：将中心 tile 的空间 token 按空间排布重组为与 H×W 网格对齐的特征图，并与归一化到 [0,1] 的逐细胞平均 RGB 通道拼接，得到 H_L（保留 patch 内形态变化）。
- **Halo 上下文分支**：对窗口中所有 patch 的 CLS token 线性降维，加入**二维相对位置嵌入**，经单层多头自注意力（配合注意力掩码排除越界 patch）建模 patch 间相对空间关系；仅保留中心 tile 的上下文 token 并按 patch 覆盖范围上采样，得到 H_C。
- **融合**：F = Conv1×1([H_L; H_C]) ∈ R^{C×H×W}，C = 512。

**（3）空间表达解码器**
- 改进 U-Net：五级编码器（卷积 + 2×2 最大池化）；瓶颈堆叠 **7 个 ConvMixer block**（残差深度可分离 + 逐点卷积）；四级解码器在跳跃连接中引入**多尺度注意力门（MSAG）**，并联逐点/标准/空洞卷积以残差门控调制浅层特征。
- 回归头为 1×1 卷积 + **Softplus** 激活，输出非负表达图：Z = Softplus(W_out ∗ D(F) + b_out) ∈ R^{G×H×W}_{≥0}。

**（4）spot 级弱监督学习**
- 对每个 spot i（中心 s_i、半径 r_i），取其覆盖网格集合 Ω_i，做**spot 内均值聚合**：ŷ_ig = (1/|Ω_i|) Σ_{u∈Ω_i} Z_g(u)。
- 损失为 batch 内 MSE 与**逐基因 Pearson 相关损失**的联合：L = (1/BG)ΣΣ(ŷ−y)² + λ(1 − (1/G)Σ PCC)，λ = 0.5；即 MSE 锚定绝对表达量级，PCC 保证跨 spot 空间对比。

**（5）分辨率特异的推理与后处理**
- **ScaleST-Spot**：沿用 spot 内均值聚合得到 spot 表达向量，再做**切片内高斯加权 KNN 平滑**（K = 8 近邻含自身，带宽 σ = 1.5 × 切片内最近邻距离中位数）。
- **ScaleST-SR**：跨所有覆盖组织的 tile 推理，在重叠区中点裁剪拼接为全切片 8 μm 图谱；为抑制弥散背景，将训练域 spot 随机分 5 折做**out-of-fold（OOF）预测**，对每个基因取"标签为 0 的 spot 的 OOF 预测的 0.98 分位数"作为阈值 τ_g，做硬阈值截断：Z̃_g(u) = Z_g(u)·I(Z_g(u) > τ_g)。

### 2.3 训练与推理流程概览
冻结 UNI2-h 提取特征 → 双分支（局部 + Halo）融合为 F → U-Net 解码为 8 μm 非负表达图 → spot 内平均后与实测表达计算 MSE + PCC 联合损失 → 推理时按任务选择 Spot（均值聚合 + KNN 平滑）或 SR（全切片拼接 + OOF Q98 背景抑制）模式 → 下游分析（空间域聚类、STRIDE 解卷积、scClassify 细胞注释）。

---

## 3. 实验设计

### 3.1 数据集与场景
| 场景 | 数据集 | 规模 | 说明 |
|---|---|---|---|
| spot 级预测 | **HER2ST**（乳腺癌） | 8 患者 / 36 切片 | 患者留出交叉验证（8 折 leave-one-patient-out） |
| spot 级预测 | **STNet**（乳腺癌） | 23 患者 / 68 切片 | 8 折患者分组交叉验证 |
| spot 级预测 | **cSCC**（皮肤鳞状细胞癌） | 4 患者 / 12 切片 | 4 折 leave-one-patient-out |
| 超分辨率预测 | **HBC**（人乳腺癌，Xenium，313 基因） | S1R1、S1R2 | Xenium 分子计数聚合成伪 Visium spot（55 μm 直径、100 μm 间距）作训练监督，Xenium 派生的 8 μm 图谱作评测参考 |

- 总计 **35 名患者、116 张切片**；每个队列独立构建 **HVG1000** 基因面板（共享基因交集、非零过滤、总量归一化 + log 变换，切片为 batch），标签按 ST-Net 做法做总量归一化、log 变换与邻域均值平滑。
- HBC 评估两种设定：**样本内重建**（S1R2 训练并评测，epoch 50）与**跨切片样本外预测**（S1R1 训练、S1R2 评测，epoch 20）。

### 3.2 Benchmark 与评价指标
- **spot 级**：PCC（全 HVG1000，记为 PCC_ALL）、Spearman、MAE、MSE、RMSE；另设两个生物学子集——**SVG100**（按切片中位 Moran's I 排序的前 100 个空间可变基因）与**已发表乳腺癌/cSCC signature 基因集交集**（166 / 126 / 86 个基因）。
- **超分辨率**：与 Xenium 派生 8 μm 参考图谱比对（逐基因空间 min–max 归一化后）计算 PCC、Spearman、SSIM（组织区、背景置零）、MAE、MSE、RMSE。
- **下游任务**：空间域识别（ARI、NMI，对照专家病理注释或实测表达聚类）、STRIDE 细胞类型解卷积（逐细胞类型 PCC）、scClassify 细胞类型注释（一致率、macro-F1、覆盖率，对照 Flex 单细胞参考）。

### 3.3 对比方法
- **spot 级（12 个基线）**：ST-Net、EGN、BLEEP、iStar、IGI-DL、TRIPLEX、mclSTExp、MERGE、STFlow、HiST、HiFusion、Path2Space。
- **超分辨率（3 个基线）**：iStar、Pixel2Gene、XFuse。
- 所有基线使用公开实现复现，**同一基因面板、同一表达预处理、同一患者级外层训练/测试划分**；保留各自训练目标与推理流程，仅在输出维度与数据接口上适配；只在方法产生有效预测的 spot 上评测。

### 3.4 训练设置
- 除冻结 UNI2-h 外，所有可训练模块联合优化，AdamW（学习率 1e-4、权重衰减 1e-4）、batch size = 2 tiles、随机种子固定 42；spot 级模型训练 50 epochs；HBC 样本内 50 epochs、跨切片 20 epochs。

### 3.5 消融实验
- **模型组件/目标消融**（cSCC HVG1000 原始 spot 预测，7 个变体）：w/o Local、w/o RGB、w/o Halo、w/o Softplus、w/o PCC loss、w/o MSE loss，对比 Full。
- **后处理消融**：spot 级高斯 KNN 平滑（cSCC）、SR 级 OOF Q98 背景抑制（HBC 样本外）。

---

## 4. 资源与算力

- **论文未报告具体算力信息**：未给出 GPU 型号、数量、训练时长或能耗数据。
- 仅可间接推断：训练开销包括冻结的 **UNI2-h** 编码器（ViT-H 级病理基础模型）前向特征提取，以及若干轻量可训练模块（Halo Transformer 单层、ConvMixer 瓶颈、U-Net 解码器）；batch size 很小（2 tiles），spot 级模型 50 epochs。
- 文中仅在致谢中提到由**深圳大学智能计算中心**提供支持。若需复现成本评估，需另行参考其公开代码（GitHub: LikeAPhoenix/ScaleST-paper）自行估算。

---

## 5. 实验数量与充分性

### 实验规模（大致统计）
- **spot 级主实验**：3 个队列 × 13 种方法 × 多指标（PCC/MAE/MSE 等）+ 2 个生物学子集（SVG100、signature 基因）+ 代表性基因可视化 + 空间域对照专家注释（3 张 HER2ST 切片）。
- **超分辨率主实验**：HBC 2 张切片 × 2 种设定（样本内 / 样本外）× 4 种方法 × 多指标。
- **下游分析**：cSCC STRIDE 解卷积（8,265 个 spot、5 种细胞类型、4 患者）、cSCC 空间域（表达驱动 + 细胞组成驱动两路）、HER2ST 空间域、HBC 空间域（2 切片）、HBC 细胞类型注释（77,971 个共同细胞、8 类细胞、样本内 + 样本外）。
- **消融**：7 组组件/目标消融 + 2 组后处理消融（另有补充表报告全部队列后处理结果）。

### 充分性与公平性评价
- **较充分之处**：跨 3 个独立队列（两种癌种）+ 1 个高分辨率 Xenium 数据集；spot 级采用**患者留出**（非切片留出），避免同一患者切片泄漏，评估严格；基线数量多（12 个）且覆盖回归、对比学习、检索、图网络、流匹配、生成模型等多种范式；基线复现统一了基因面板、标签预处理与数据划分，并各自保留原训练目标，公平性较好；同时报告相关性、误差与结构相似性多视角指标。
- **不足之处**：
  - 消融**仅在 cSCC 一个队列、且仅用原始 spot 预测**进行，未在 HER2ST/STNet/HBC 上验证组件贡献的普适性。
  - 未报告多次随机种子的均值±标准差或统计显著性检验（仅固定 seed 42），差异是否显著不明。
  - 超分辨率基准**仅 1 个数据集、1 名患者的 2 张相邻切片**，样本量极小。
  - 基线超参按各自原实现/论文设定，未对所有基线做等预算调优，可能对个别方法不完全公平（尤其 Path2Space 等需内部交叉验证的方法）。
  - 下游分析部分只展示单张代表性切片（如 HER2ST H1

……下游分析部分只展示单张代表性切片（如 HER2ST H1 切片）的定性可视化，缺少对下游任务在全部切片上的定量汇总与方差报告。
  - 超分辨率评测的参考图谱由 Xenium 分子计数聚合而来，本身带有稀疏性与抽样噪声，评测指标的绝对值受参考构建方式影响；且 HBC 训练标签是"Visium 化"的伪 spot，与真实 Visium 数据分布存在域差异，跨平台泛化性尚未验证。
  - 未评估计算成本与推理速度（如与基线的显存/时间对比），而这在"超分辨率全切片稠密解码"这类高开销任务中是重要实用维度。
  - 基因面板固定为 HVG1000，未考察对低表达基因、非 HVG 或全转录组外推的表现；SVG100 与 signature 子集虽部分缓解了"只看高变基因"的质疑，但仍属事后子集分析。

---

## 6. 可复现性与开放性

- **代码公开**：作者提供 GitHub 仓库（LikeAPhoenix/ScaleST-paper），有利于复现主干流程。
- **数据来源**：HER2ST、STNet、cSCC 均为已发表公开数据集；HBC 基于公开 Xenium 人乳腺癌数据，伪 Visium spot 的构造规则（55 μm 直径、100 μm 间距）在文中明确给出，理论上可重建。
- **关键超参透明**：学习率、权重衰减、batch size、epoch 数、随机种子（42）、PCC 损失权重 λ=0.5、KNN 的 K=8 与带宽 σ=1.5×中位最近邻距离、OOF 折数（5 折）与阈值分位数（0.98）等均有明确报告，复现友好度较高。
- **潜在不透明点**：
  - 未给出各基线复现的具体版本、超参搜索空间与调优预算；
  - 未提供预训练权重下载与推理脚本的细节说明（仅给出仓库地址）；
  - 未报告硬件与训练时长，复现成本难以预估；
  - "逐细胞平均 RGB"的细胞分割/核检测流程（用何种分割器、参数如何）在总结所依据的正文中描述较简，可能影响 H_L 的可复现性。

---

## 7. 局限性与开放问题

1. **监督信号的天花板**：训练仅以 spot 内均值为监督，本质上无法约束 spot 内部 8 μm 网格间的相对表达分配——超分辨率图谱的"组内分布"是由解码器先验与形态线索隐式决定的，缺乏直接验证手段（Xenium 参考只能做整体相关性/结构相似性检验，无法逐细胞核验）。
2. **分辨率与噪声的权衡**：OOF Q98 硬阈值虽能抑制背景弥散，但会系统性截断低表达基因的真实信号；阈值依赖"标签为 0 的 spot"这一假设，在稀疏表达或背景定义不清的数据上可能失效。
3. **尺度依赖**：方法以"UNI2-h token ↔ 8 μm 网格"的固定物理对齐为前提，若换用其他基础模型（不同 patch 尺寸/步长）或不同物种/染色方案，需重新标定对齐关系。
4. **跨平台与跨癌种泛化**：仅在乳腺癌与 cSCC 上验证，且超分辨率仅 1 名患者 2 张切片；对罕见癌种、多中心染色差异、冰冻 vs 石蜡切片的鲁棒性未知。
5. **下游任务的深度**：解卷积与细胞注释依赖外部工具（STRIDE、scClassify）与参考单细胞数据，ScaleST 提供的增益更多体现在"输入表达图质量"而非端到端替代；空间域识别也未与专门的病理-组学联合聚类方法做系统对比。
6. **统计严谨性**：单一种子、无置信区间与显著性检验，微小指标差异的可靠性存疑；未来需多次重复与配对检验。

---

## 8. 总体评价与意义

- **贡献定位**：ScaleST 的核心贡献不在于"又一个新的 spot 回归模型"，而在于**把组织学→空间表达的范式从"逐 spot 标量回归"推进到"物理尺度对齐下的稠密空间解码"**，并用"spot 内均值弱监督"这一简洁约束，使 8 μm 超分辨率重建在仅有 spot 级标签时成为可能。这一重构具有方法论层面的示范意义。
- **技术亮点**：
  1. **物理坐标系对齐**贯穿全流程（图像、spot、token、输出网格统一到微米尺度），使模型输出可直接与 Xenium 等亚 spot 技术对比，是该领域少见的结构化设计；
  2. **局部形态 + Halo 相对位置上下文**的双分支设计，针对性地回应了"patch 内结构被池化压缩"与"spot 间相对关系缺失"两个痛点；
  3. **多尺度注意力门（MSAG）+ ConvMixer 瓶颈**的 U-Net 解码器在保留细粒度结构的同时控制参数量；
  4. **分辨率特异的后处理**（Spot 模式 KNN 平滑、SR 模式 OOF Q98 截断）体现了对"训练/推理目标不一致"的工程洞察。
- **实证强度**：spot 级实验覆盖 3 个独立队列、12 个基线、患者级留出划分，公平性与广度在同类工作中属较好水平；但超分辨率实验与消融的覆盖面明显偏窄，统计报告不够严谨，是主要短板。
- **应用价值**：可直接服务于肿瘤微环境空间异质性分析、低成本队列的"虚拟 ST"生成、以及以 H&E 为入口的下游分子表征（空间域、细胞组成、细胞类型注释），对资源受限场景具有现实意义。
- **一句话结论**：ScaleST 以"尺度对齐 + 弱监督稠密解码"为骨架，把组织学预测空间转录组推进到超分辨率层面，方法设计扎实、spot 级验证充分，但超分辨率证据链（数据量、统计检验、跨平台泛化）仍需补强，整体属于**问题重构型的高价值工作**，而非单纯的性能刷榜。

（完）
