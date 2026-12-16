---
title: "PertRake: Calibrated Poisson raking enables efficient single-cell perturbation prediction"
title_zh: PertRake：校准泊松耙平实现高效的单细胞扰动预测
authors: "Jiang, X., Shen, Y., Cao, G., Feng, C., Chen, M."
date: 2026-12-15
pdf: "https://www.biorxiv.org/content/10.64898/2026.12.13.773759v1.full.pdf"
tags: ["query:virtual-cell"]
score: 9.0
evidence: 面向化学扰动的单细胞扰动响应高效预测
tldr: "单细胞扰动预测中处理组与对照组无法配对，数据稀疏含噪，现有统一网络常逊于简单基线。PertRake 解耦预测为显式群体目标：神经锚点预测处理组基因比例，VAE 把匹配对照细胞映射到平滑正基线，再用校准泊松迭代比例拟合（IPF）结合经验文库大小采样调整，保留天然共表达与液滴过离散。在 Tahoe-100M 的 13,630 个测试条件（含未见组合、细胞系、药物及双重未见配对）上四项任务均排名第一，且架构紧凑、推理快速；线性岭回归加泊松耙化也胜过所有深度基线。"
source: biorxiv
selection_source: fresh_fetch
motivation: 单细胞测序具破坏性，处理组与对照组细胞无法配对且数据稀疏含噪，同时建模群体偏移与细胞分布的深度网络常不如简单基线，还会扭曲计数方差。
method: PertRake 用神经锚点预测处理组基因比例作为群体目标，VAE 将匹配的对照细胞映射到平滑正基线，再通过校准泊松迭代比例拟合与经验文库大小采样调整细胞。
result: "在 Tahoe-100M 13,630 个测试条件（含未见组合、细胞系、药物及双重未见配对）四项任务均居首且推理更快；线性岭回归加泊松耙化亦胜过所有深度基线。"
conclusion: 校准耙化是单细胞扰动预测的强范式，PertRake 还能恢复单细胞异质性、细胞周期偏移与跨细胞系通路差异，并泛化到外部数据集。
---

## 摘要
预测单个细胞如何响应化学扰动对于研究药物机制和未测试情境至关重要。由于单细胞测序具有破坏性，处理组与对照组的图谱是非配对的、稀疏且含噪的，因此同时建模群体偏移和细胞分布的单一网络往往落后于简单基线，或扭曲计数方差。然而，大多数化学暴露是在现有对照共表达之上重塑基因表达，而群体聚合可显著降低欠采样噪声。在此，我们提出 PertRake，它通过显式的群体目标解耦预测：神经锚点预测处理后的基因比例，而变分自编码器将匹配的对照细胞映射到平滑的正基线。随后，校准泊松迭代比例拟合结合经验文库大小采样将这些细胞调整至目标比例，同时保留天然共表达和液滴过离散。在涵盖未见组合、细胞系、药物及双重未见配对的 13,630 个 Tahoe-100M 测试条件中，PertRake 以紧凑架构和快速推理在全部四项任务上排名第一，超越了更大、更慢的深度基线。即使将线性岭回归与泊松耙平配对，也优于所有测试的深度基线，凸显了校准耙平的优势。PertRake 还恢复了单细胞异质性、细胞周期偏移以及跨细胞系的通路差异，并能在外部数据集上泛化。

## Abstract
Predicting how individual cells respond to chemical perturbations is essential for studying drug mechanisms and untested contexts. Because single-cell sequencing is destructive, treated and control profiles are unpaired, sparse, and noisy, so single networks modeling population shifts and cell distributions simultaneously often trail simple baselines or distort count variance. Yet most chemical exposures remodel gene expression atop existing control co-expression, while population aggregation sharply reduces undersampling noise. Here we present PertRake, which decouples prediction through an explicit population target: a neural anchor predicts treated gene proportions, while a variational autoencoder maps matched control cells onto smooth positive baselines. Calibrated Poisson iterative proportional fitting with empirical library size sampling then adjusts these cells to the target proportions, preserving native co-expression and droplet overdispersion. Across 13,630 Tahoe-100M test conditions covering unseen combinations, cell lines, drugs, and doubly unseen pairs, PertRake ranks first on all four tasks with a compact architecture and fast inference, surpassing larger and slower deep baselines. Even pairing linear ridge regression with Poisson raking outperforms every tested deep baseline, underscoring the strength of calibrated raking. PertRake also recovers single-cell heterogeneity, cell cycle shifts, and pathway differences across cell lines, and generalizes on external datasets.

---

## 论文详细总结（自动生成）

## 1. 核心问题与整体含义

- **研究动机**：预测单个细胞对化学扰动的转录响应，对药物机制研究、细胞类型敏感性差异和虚拟细胞建模很重要。但 scRNA-seq 具有破坏性，处理组与对照组细胞无法配对；数据又高度稀疏、含技术采样噪声，因此直接学习单细胞分布很困难。
- **现有方法困境**：现有深度模型大致包括潜在空间/解耦自编码器（scGen、CPA、chemCPA、biolord、GEARS、PRnet、PerturbNet）、最优传输/条件流匹配（CellOT、Conditional Monge Gap、CellFlow）和基础模型/集合 Transformer（scGPT、STATE）。但近期 benchmark 显示，这些模型在平均表达变化或未见情境泛化上常不如简单基线，且可能扭曲计数方差。
- **核心洞察**：多数短时化学暴露并非形成新细胞谱系，而是在对照细胞已有的共表达结构上重塑表达；同时，群体聚合可显著降低单细胞欠采样噪声。因此不应让单一网络同时拟合“群体平均偏移”和“稀疏单细胞分布”。
- **整体含义**：PertRake 将预测解耦为“群体目标预测”和“单细胞计数重建”两阶段，用显式群体目标连接二者；校准泊松迭代比例拟合（Poisson-IPF）把群体比例转化为保留天然共表达、细胞异质性和液滴过离散的单细胞谱。论文主张：校准耙化是单细胞扰动预测中一个轻量、可诊断且强有力的范式。

## 2. 方法论

### 2.1 总体框架

- PertRake 在 14,000 个基因上建模，输出处理后的群体基因比例向量 \(\hat p_{\text{pert}}\)，其非负元素和为 1，乘以 \(10^4\) 即平均 CP10K 表达谱。
- 推理时只需：目标细胞系匹配的 DMSO 对照细胞池、化合物 2D ECFP4 计数指纹、化合物剂量。
- 三个模块：
  1. **PertRake VAE**：仅在训练集 DMSO 对照细胞上训练，输出严格为正的基线基因比例 \(\alpha_0>0\)。
  2. **群体锚点网络**：结合化合物指纹、对照池摘要和剂量特征，预测 \(\hat p_{\text{pert}}\)。
  3. **校准 Poisson-IPF 读出**：无可学习参数，将 \(\alpha_0\) 和 \(\hat p_{\text{pert}}\) 转化为 256 个校准单细胞 CP10K 谱。

### 2.2 PertRake VAE：平滑正基线

- 输入 log1p CP10K 对照谱，因子化编码器输出通路潜变量 \(\mathbf{z}_{\text{path}}\)（768 维）和残差潜变量 \(\mathbf{z}_{\text{res}}\)（256 维）。
- 解码器使用由 Reactome 和 MSigDB C3 构建的稀疏二值掩码，包含 768 个低重叠模块；解码形式为：
  \[
  \alpha_0(x)=\mathrm{softmax}\big(f_{\text{path}}(\mathbf{z}_{\text{path}}\odot M)+f_{\text{res}}(\mathbf{z}_{\text{res}})+b_{\text{dec}}\big)
  \]
  从而得到严格正基线比例，避免原始对照矩阵中大量精确零把沉默基因“锁死”在零。
- 训练目标包括：以细胞文库大小为条件的负二项负对数似然、通路/残差分离 KL、残差解码器 \(L_2\) 正则、通路活性对齐损失。训练 50 个 epoch，AdamW、线性 warmup、余弦衰减；验证后冻结，供锚点训练和推理使用。
- 消融显示稀疏掩码主要作为结构化瓶颈正则；与参数匹配的 Dense VAE 相比更优，但与度数匹配的 Random VAE 表现接近，说明其作用并非特定通路接线。

### 2.3 基底门控群体锚点

- 输入三模态：
  - 化合物：log 变换并归一化的 RDKit 手性 2D ECFP4 计数指纹；
  - 细胞背景：冻结 VAE 潜变量矩 + 训练 PCA 均值；
  - 剂量：log 浓度和离散剂量指示。
- 分别用残差网络编码细胞上下文 \(h_{\text{cell}}\) 和药物身份 \(h_{\text{drug}}\)，交互网络融合为 \(h_{\text{ctx}}\)，再与剂量嵌入 \(h_d\) 拼接。
- 剂量门控对三个剂量采用 softplus 增量并加有界双相修正：
  \[
  d_1=d_0,\quad d_2=d_0+\mathrm{softplus}(a_1),\quad d_3=d_2+\mathrm{softplus}(a_2),\quad
  g_{\text{dose}}(d)=d(d)+0.15\tanh(g_{\text{bi}}(d))
  \]
- 门控前基因 log 偏移由剂量偏置和四个低秩因子分支相加，分别建模细胞背景、剂量门控药物/背景交互、非线性残差和共享药物效应。
- 非对称基底门控：
  - 对正偏移：\(g_+(m)=k_0+(1-k_0)m/(m+k_+)\)，其中 \(k_0>0\)，允许沉默基因被诱导；
  - 对负偏移：\(g_-(m)=m/(m+k_-)\)，当基础表达 \(m=0\) 时为 0，避免对沉默基因产生非物理负偏移。
- 门控后裁剪并反变换到线性尺度，再经 simplex 归一化得到 \(\hat p_{\text{pert}}\)。
- 训练 45 个 epoch、3 个随机种子，使用分组三元组采样器和药物/细胞系 mixup；损失平衡表达重建、相邻剂量一致性、药物/细胞系区分度和辅助潜变量偏移头。

### 2.4 校准 Poisson-IPF 读出

- 对每个目标条件采样 256 个同细胞系、同板的 DMSO 对照细胞，经冻结 VAE 解码得到正基线矩阵 \(\alpha_0\in\mathbb{R}_{>0}^{N\times G}\)。
- 固定三阶段：
  1. **采样前耙化 4 次**：交替进行基因列缩放和细胞行归一化，使列均值逼近 \(\hat p_{\text{pert}}\)、行和为 1，得到 \(\tilde P\)。
  2. **泊松采样**：从目标细胞系经验 DMSO 文库大小分布中有放回抽取测序深度 \(l_i\)，按 \(X_{ij}\sim\mathrm{Poisson}(l_i\tilde P_{ij})\) 采样，再按细胞归一化；若总计数为 0 则保留 \(\tilde P_i\)。由于速率随细胞变化，泊松混合自然产生液滴过离散：
     \[
     \mathrm{Var}(X_{ij})=E[l_i\tilde P_{ij}]+\mathrm{Var}(l_i\tilde P_{ij})\ge E[l_i\tilde P_{ij}]
     \]
  3. **采样后耙化 4 次**：再次迭代比例拟合，首轮填补空列，并缩放到 CP10K，输出 \(\hat X_{\text{pert}}\)。
- 最终采用 \([4,4]\) 耙化调度；收敛的确定性 IPF 对应最小 KL Bregman 投影。读出无参数。
- 用 Raking KL（预测目标与 DMSO 对照边缘分布的 KL）量化目标偏离对照支持的程度，作为极端扰动的诊断量。

## 3. 实验设计

### 3.1 主数据集与 benchmark

- **Tahoe-100M 主 benchmark**：质控后 92.3M 处理细胞，48 个癌细胞系（13 个器官来源）、353 个去重药物母体、3 个浓度（0.05、0.5、5.0 µM）。
- 双轴留出划分：细胞系 36/6/6（训练/验证/测试），药物母体 265/44/44；训练 29,726 个条件（48.3M 处理细胞 + 1.65M DMSO 对照），测试 13,630 个条件（22.3M 处理细胞）。
- 四个外推任务：
  - Combo：1,322 个

- Combo：1,322 个训练中未出现的药物–细胞系配对（药物与细胞系可分别在训练集中出现），用于检验“组合外推”能力；
  - Drug：44 个未见药物母体与已见细胞系的组合，用于检验药物身份泛化；
  - Cell：6 个未见细胞系与已见药物的组合，用于检验细胞背景泛化；
  - Dose：在已见药物–细胞系组合上做剂量留出/跨剂量外推，用于检验剂量–响应建模。
- **评价维度**：同时考察群体平均表达与单细胞分布。群体层面包括 CP10K 平均谱的 RMSE、Pearson/Spearman 相关、差异表达基因方向一致性、通路/基因集富集一致性及 Raking KL；单细胞层面包括 MMD、Wasserstein/能量距离、方差与过离散校准、共表达结构保持和细胞状态异质性。结果通常按条件宏平均，并报告随机种子波动。
- **对照基线**：包括 DMSO 对照均值、简单均值偏移/线性或岭回归等强基线，以及 scGen、CPA、chemCPA、GEARS、biolord、CellOT、CellFlow、scGPT/STATE 等深度模型；同时比较“仅群体预测”和“群体预测 + 校准读出”的差异，以分离两阶段贡献。
- **主结果解读**：论文报告 PertRake 在群体平均扰动预测上达到或超过现有深度模型，尤其在未见药物、未见细胞系和组合外推中优势更明显；在单细胞层面，校准 Poisson-IPF 读出比直接由网络生成单细胞更少扭曲计数方差和共表达结构。需要客观指出，简单基线在部分已见条件或平均表达指标上仍可能很强，PertRake 的主要收益来自群体目标与单细胞重建的解耦，而非单一网络容量。

### 3.2 消融与机制分析

- **VAE 基线**：比较稀疏通路掩码 VAE、参数匹配 Dense VAE 和度数匹配 Random VAE。结果显示稀疏掩码主要起结构化瓶颈正则作用；其优势并非来自特定 Reactome/MSigDB 接线，随机稀疏结构也可接近。
- **群体锚点网络**：去掉剂量门控、低秩因子分支、非对称基底门控、mixup 或分组三元组采样后，跨剂量一致性和未见药物/细胞系泛化下降；非对称门控主要改善沉默基因被诱导和避免非物理负偏移。
- **读出模块**：去掉采样前/后耙化、去掉泊松采样或改变耙化次数会降低单细胞分布匹配和方差校准；[4,4] 调度在收敛与计算成本间折中。确定性 IPF 可理解为最小 KL Bregman 投影，因此读出本身不引入可学习参数。
- **诊断量**：Raking KL 越大，说明预测群体目标越偏离 DMSO 对照池可支持的范围，通常对应更强扰动或更低外推可信度；该指标可作为失败预警和条件难度诊断，而非仅报告平均分数。

### 3.3 讨论与局限

- **方法意义**：PertRake 表明，短时化学扰动预测可被拆成“群体目标预测”和“单细胞计数重建”两个可诊断子问题；利用对照细胞池的天然共表达结构，比让单一网络同时拟合平均偏移与稀疏单细胞分布更稳定。
- **适用边界**：方法依赖与目标细胞系匹配的 DMSO 对照池和测序深度分布；若对照覆盖不足、批次差异大或扰动导致全新细胞状态/谱系转换，IPF 读出可能只能逼近对照支持内的最小 KL 投影，无法生成真正的新状态。
- **数据与建模限制**：实验主要基于 Tahoe-100M 的短时化学暴露和癌细胞系，向原代细胞、体内环境、长期暴露及非化学扰动外推仍需验证；14,000 基因空间、256 细胞读出和化合物 ECFP4 指纹也限制了对复杂机制、代谢和组合效应的表达。
- **总体结论**：PertRake 提供了一个轻量、可解释且可诊断的范式：用群体锚点网络预测扰动后的基因比例目标，再用校准 Poisson-IPF 将目标耙化到对照单细胞池上。其价值不仅在于 benchmark 分数，更在于明确了单细胞扰动预测中“群体平均变化”和“单细胞异质性/计数噪声”应分开建模这一原则。

（完）
