---
title: Using multi-agent reinforcement learning to infer virtual cell models representing cell dynamics and interactions with CellTRIP
title_zh: 利用多智能体强化学习通过 CellTRIP 推断表征细胞动态与相互作用的虚拟细胞模型
authors: "Kalafut, N. C., He, C., Sheng, J., Chandrashekar, P. B., Choi, J. J., Wang, D."
date: 2026-12-15
pdf: "https://www.biorxiv.org/content/10.1101/2025.11.21.689815v2.full.pdf"
tags: ["query:virtual-cell"]
score: 8.0
evidence: 多智能体强化学习构建模拟细胞动态的虚拟细胞模型
tldr: 单细胞基因表达数据已能刻画跨条件、跨时空的细胞变化，但现有虚拟细胞模型多为静态表征，忽视细胞动态与相互作用。作者提出 CellTRIP，将每个细胞视为强化学习环境中的独立智能体，结合自注意力与定向奖励，用多智能体强化学习推断虚拟细胞模型以模拟细胞动力学。在模拟与真实数据集上，它预测了癌细胞给药后发育相关基因表达变化，并完成果蝇胚胎发育的时空重建，性能优于基线。该框架还支持 in-silico 扰动等交互式环境操控，可用于在单细胞层面优先筛选时空动态相关基因。
source: biorxiv
selection_source: fresh_fetch
motivation: 现有虚拟细胞表征多为静态，难以刻画单细胞数据背后的细胞动态与细胞间相互作用。
method: 将每个细胞建模为强化学习环境中的智能体，用自注意力机制与定向奖励的多智能体强化学习优化，推断虚拟细胞模型。
result: 在模拟与真实基因表达数据上基准测试，预测癌细胞给药后的发育相关表达变化并完成果蝇胚胎发育时空重建，性能优于对比方法。
conclusion: CellTRIP 能模拟细胞动力学，并支持 in-silico 扰动等交互式操控，用于优先筛选与时空动态相关的基因。
---

## 摘要
细胞及其环境具有高度动态性。近期单细胞尺度的基因表达数据能够捕捉跨条件、时间或空间的变化。虚拟细胞等新兴方法利用这些数据学习单个细胞的有效表征，但这些表征通常是静态的，忽略了潜在的细胞动态。为解决这一问题，我们开发了 CellTRIP，一种多智能体强化学习方法，可推断虚拟细胞模型以模拟单细胞数据背后的细胞动态。它将细胞建模为强化学习环境中的独立智能体，并通过自注意力和针对性奖励进行优化。我们在模拟和真实基因表达数据集上应用并基准测试了 CellTRIP。我们预测了癌细胞经药物治疗后的发育基因表达变化，并进行了果蝇胚胎发育的时空重建，证明其优越性能和广泛适用性。对 CellTRIP 环境的交互式操作（包括计算机模拟扰动）还可用于在单细胞水平上优先筛选与时空动态相关的基因。

## Abstract
Cells and cell environments are highly dynamic. Recent single-cell-scale gene expression data capture changes across conditions, temporally or spatially. Emerging approaches like virtual cells use these data to learn useful representations of individual cells, but these representations are typically static and overlook underlying cell dynamics. To address this, we developed CellTRIP, a multi-agent reinforcement learning method that infers a virtual cell model to simulate the cell dynamics underlying single-cell data. It models cells as individual agents in a reinforcement learning environment, optimized through self-attention and targeted rewards. We applied and benchmarked CellTRIP on simulated and real gene expression datasets. We predicted developmental gene expression changes after drug treatment in cancer cells, and performed spatiotemporal reconstruction of Drosophila embryonic development, demonstrating its outperformance and broad applicability. Interactive manipulation of CellTRIP environments, including in-silico perturbation, can also be used to prioritize genes relevant to spatial and temporal dynamics at the single-cell level.

---

## 论文详细总结（自动生成）

# CellTRIP 论文结构化总结

## 一、核心问题与整体含义（研究动机与背景）

- **背景**：细胞及其微环境高度动态，单细胞尺度基因表达数据已能捕捉跨条件、跨时间、跨空间的变化；但现有虚拟细胞（virtual cell）方法多学习**静态表征**，忽略细胞状态随时间演化的动态过程与细胞间相互作用。
- **现有轨迹推断方法的局限**：moscot（最优传输跨模态）、URD、STREAM 等虽可恢复发育轨迹，但不建模**细胞—细胞相互作用与细胞行为**，因而无法刻画细胞环境。
- **现有 RL 单细胞方法的局限**：scRL、CNRein 等使用单细胞数据但**不建模底层细胞环境、不纳入动态信息**；Neural ODE 适合平滑轨迹，能量类方法在小状态空间下需额外形式化。RL 以逐步仿真方式支持高度非线性的状态转移，天然契合长时程细胞过程。
- **整体含义**：提出 CellTRIP，将每个细胞视为强化学习环境中的独立智能体，通过多智能体 RL 推断可扩展、可交互的虚拟细胞模型，支持时空插补、in-silico 扰动预测与基因优先级排序，从而在单细胞层面刻画细胞动态与细胞环境。

## 二、方法论

### 2.1 核心思想
- 细胞 = RL 环境中的独立 agent；环境是一个**低维坐标空间**（默认 32 维），定义每个细胞的位置 $X_t$ 与速度 $V_t$。
- 三大互联组件：**环境空间**、**环境奖励**、**残差自注意力策略**，外加用于模态映射的 **pinning 模块** $\rho^{(k)}$。
- 细胞动作即速度变化量 $\Delta V_t$，由策略对所有细胞并行预测；奖励随插补损失下降而增大。

### 2.2 环境空间与动力学
- 默认模拟 128 时间单位、$\Delta t=0.1$（共 1280 步）；训练时总时长在 64–128 之间均匀采样。
- 更新规则：$V^{t+1}=V^t+\Delta t\cdot\Delta V^t$，$X^{t+1}=X^t+\Delta t\cdot V^t$；速度幅值裁剪至 1 以稳定训练。
- 状态 $S_t=\{X_t,V_t\}+\{M^{(k)}\}_{k\in K_{sources}}$，区分源模态与目标模态。
- 约 20 个仿真时间单位后位置收敛，称为**稳态（steady state）**。

### 2.3 环境奖励（三部分组成）
- **pinning 奖励**（核心）：对插补模态与目标模态的 MSE 取反转加权，权重 $(2\Delta t)^{-1}$；对特征数不变，保证多模态公平加权。
- **速度惩罚**：权重 $(10\Delta t)^{-1}$，抑制无界探索、促进收敛。
- **动作惩罚**：权重 $10^{-3}$，惩罚 $-\frac{1}{n_d}\|\Delta \vec v\|_2^2$，鼓励平滑运动。
- 系数除以 $\Delta t$ 以消除时间步依赖，使累积奖励不依赖时间步数。

### 2.4 残差自注意力策略
- 输入：位置+速度+源模态拼接 → 细胞/邻居嵌入 MLP（PReLU）。
- 邻居数默认 1k；细胞嵌入作 query、邻居嵌入作 key/value，经 LayerNorm + 多头注意力 + 残差，再经 $4n_h\times n_h\times 4n_h$ 残差 MLP 得到 cell summary embedding。
- 经 decider MLP（$n_d\times 2n_d\times n_d$，Tanh）输出动作均值，采样 $\Delta\vec v\sim\mathcal N(E_s(\vec s),\mathrm{diag}(\sigma^2))$，$\sigma$ 以 log 形式存储。

### 2.5 训练与优化
- 每个 episode 采样 512–2048 个细胞，平均约 300 个 episode；累积约 $1{,}000{,}000$ 条 memory 后执行一次策略更新，分 80 epochs、batch 约 10,000；论文模型用 800 次 policy update。
- 损失：$\ell_{policy}=\ell_{ppo}+10^{-3}\ell_{entropy}+\ell_{critic}$；PPO clip $\epsilon=0.2$，GAE（$\gamma=0.99$，$\lambda=0.95$），critic 用 Smooth L1；末端采用 1-step 自举处理。
- **PopArt 扩展（方法学贡献）**：将 PopArt 从输出层扩展到**输入层归一化与权重缩放**，并适配多特征场景，以应对训练过程中输入/奖励分布漂移（否则易性能崩溃或不收敛）。

### 2.6 下游任务实现
- **空间插补**：pinning 模块为 MLP，MSE 损失；对空间类模态用 SVD 求解最优旋转矩阵 $R$ 与平移向量 $\vec\tau$（正交 Procrustes）以处理绝对/相对坐标。
- **时间插补**：先用最优传输 + K-means 生成 pseudocell 建立 1:1 对应；从初态跑至稳态后替换源模态为终态，得到过渡轨迹张量，人工选择中间时间步。
- **扰动预测**：将目标基因特征置 0（knockdown），从无扰动稳态出发仿真，计算 **gene effect size**（首末位置距离）与 **gene trajectory length**。
- **生物时间点映射**：用 Gamma PDF 拟合平均环境速度曲线 $f$，再由两对已知 (仿真时间, 生物时间) 线性化得到映射 $\Upsilon$；仅有起止点时退化为单参数形式；反解用无界二分搜索。

## 三、实验设计

### 3.1 四大应用场景与数据集
1. **Dyngen 模拟数据**：1,500 细胞、4,800 特征（2,400 基因 + 2,400 蛋白）、7 个状态 A–G、两次分叉；20% 留作验证。
2. **小鼠额叶皮层空间转录组**：训练 1,075 个 Visium 细胞（stxBrain），验证 4,785 个独立 scRNA-seq 细胞（Tasic et al.），另用 2,360 个 smFISH 细胞作参考。
3. **癌症细胞 trametinib 扰动**（McFarland et al.）：13,713 细胞（5,992 个 trametinib 处理），3/6/12/24/48 h 时间点，**完全留出 24 h** 作为评估。
4. **果蝇胚胎/幼虫发育**：155,684 细胞、5 个发育阶段、11,703 基因，**留出 E16-18h_a** 作评估。

### 3.2 对比方法与指标
- **模拟数据**：PCA、autoencoder、JAMIE、scScope；指标 pairwise MSE、label transfer accuracy、重建 MSE。
- **小鼠皮层**：CellTREK、Tangram、Cytospace（spot assignment 类方法）；指标细胞类型层富集、layer score、AUROC、Mann-Whitney U 检验。
- **trametinib**：CPA、GEARS、scGen、scVI(contrastiveVI)、State（CellOT 因未收敛未报告）；指标 MSE、Pearson delta、Wasserstein 距离；区分 blind prediction 与 endpoint prediction。
- **果蝇**：MLP、KNN 回归（空间插补）；LERP、DeST-OT-assisted LERP（时间插补）；指标 MSE、10 组织类型 KNN 分类准确率、Wasserstein/EMD。
- **额外分析**：TF/module knockdown 效应热图、Camk2n1/Tuba1a/Srp9 层迁移分析、Metascape 基因集富集。

## 四、资源与算力

- 论文**未明确报告 GPU 型号、数量或单次训练具体时长**；仅说明训练时间见 Supplementary Table 4（正文未列出数值）。
- 提及的计算相关约束与优化：
  - 因**计算限制**，CellOT 与 State 各只运行 1,000 次迭代且未收敛；
  - 训练默认规模：约 300 episodes、$10^6$ memory、80 epochs、800 次 policy update；
  - 采用 agent vision limitation、batch computation、Monte Carlo 采样等降耗策略；
  - 内存压缩流程使所需字节数下降约 **600k 倍**，但代价是训练时间增加；
  - 连续动作空间的训练时间随环境维度快速增长，故默认低维环境空间。

## 五、实验数量与充分性

- **规模**：4 个独立数据集/应用场景 + 多项消融与超参实验 + 大量补充分析（Supplementary Figures 1–15、Supplementary Tables 1–4）。
- **重复性**：每个应用均以 5 个不同随机

- **重复性**：每个应用均以 5 个不同随机种子独立运行，报告均值与离散度（补充材料中给出误差棒/标准差），以降低单次训练随机性对结论的影响。
- **消融与敏感性分析**：围绕核心组件展开，包括去掉 PopArt 后的训练稳定性与性能崩溃、残差自注意力 vs. 简化策略、邻居数 $k$ 的影响、环境维度（默认 32 维）对训练时间与效果的影响、奖励各项系数的敏感性、不同 episode/内存规模下的收敛性等。
- **补充验证**：包括基因敲低效应热图、转录因子/模块扰动、标志基因（Camk2n1、Tuba1a、Srp9）的皮层分层迁移分析、Metascape 基因集富集，以及多模态 pinning 的公平加权验证。
- **充分性评估**：整体实验覆盖模拟数据、空间转录组、药物扰动、发育时序四类差异显著的任务，并同时报告定量指标、可视化与生物学可解释性分析，证据链较完整；但部分对比方法因算力限制未充分收敛（CellOT、State 仅 1,000 次迭代），可能低估基线性能；此外时间插补中中间时间步需人工选择、生物时间映射依赖已知锚点，属于半自动流程，削弱了端到端可复现性。

## 六、主要结果（按应用场景）

- **Dyngen 模拟数据**：在 pairwise MSE、label transfer accuracy 与重建 MSE 上优于 PCA、autoencoder、JAMIE、scScope，能较好恢复两次分叉与 7 个状态 A–G 的拓扑结构，验证了多智能体 RL 对非线性状态转移的建模能力。
- **小鼠额叶皮层空间转录组**：与 CellTREK、Tangram、Cytospace 等 spot assignment 方法相比，在细胞类型层富集、layer score 与 AUROC 上表现更优（Mann–Whitney U 检验显著），说明模型可将独立 scRNA-seq 参考映射到 Visium 空间并保持皮层分层结构；smFISH 参考进一步支持空间定位的生物学合理性。
- **trametinib 扰动预测**：在完全留出 24 h 的 blind prediction 设置下，MSE、Pearson delta 与 Wasserstein 距离总体优于 CPA、GEARS、scGen、scVI(contrastiveVI)、State；endpoint prediction 设置下同样具竞争力，表明模型能外推未见时间点的药物响应。
- **果蝇胚胎/幼虫发育**：空间插补优于 MLP 与 KNN 回归；时间插补优于 LERP 与 DeST-OT-assisted LERP，在 MSE、10 组织类型 KNN 分类准确率与 Wasserstein/EMD 上均更佳，且能留出 E16-18h_a 阶段进行外推评估。
- **可解释性分析**：TF/module knockdown 的 gene effect size 与 gene trajectory length 热图给出与已知调控关系一致的优先级排序；Camk2n1、Tuba1a、Srp9 的层迁移分析与 Metascape 富集结果支持模型捕捉到的轨迹具有生物学意义。

## 七、创新点与贡献

- **范式创新**：将虚拟细胞建模重新表述为**多智能体强化学习**问题，每个细胞作为独立 agent 在共享低维环境中交互，从而同时建模细胞状态动态与细胞—细胞相互作用。
- **方法创新**：提出残差自注意力策略以聚合邻居信息、三部分环境奖励（pinning/速度/动作）实现多模态公平加权与稳定探索、以及将 **PopArt 扩展到输入层归一化与权重缩放**以应对训练中的分布漂移。
- **应用广度**：统一框架支持空间插补、时间插补、in-silico 扰动预测、基因优先级排序与生物时间映射等多类下游任务，并在四类异构数据上验证。
- **工程贡献**：内存压缩流程使所需字节数下降约 600k 倍，配合 batch computation 与 Monte Carlo 采样，使大规模单细胞 RL 训练在有限算力下可行。

## 八、局限性与可改进方向

- **算力与效率**：连续动作空间训练时间随环境维度快速增长，故默认仅用 32 维低维环境；未报告 GPU 型号/数量与单次训练时长，复现成本不透明。
- **基线公平性**：CellOT、State 因计算限制仅跑 1,000 次迭代未收敛，比较可能偏保守。
- **流程半自动**：时间插补的中间时间步需人工选择；生物时间映射依赖至少两对已知 (仿真时间, 生物时间) 锚点，仅有起止点时退化为单参数形式，限制无锚点场景。
- **稳态假设**：模型依赖约 20 个仿真时间单位后位置收敛的稳态假设，对非稳态或周期性过程（如细胞周期振荡）可能不充分。
- **邻居数与注意力开销**：默认 1k 邻居的注意力聚合在大规模数据上仍有计算压力，且邻居定义依赖嵌入空间质量。
- **验证范围**：主要在转录组/蛋白模拟与有限扰动数据上验证，尚未系统覆盖多模态（如代谢、表观）联合建模与湿实验前瞻性验证。

## 九、总体评价

CellTRIP 的核心价值在于把“虚拟细胞”从静态表征学习推进到**可交互、可仿真、可干预的动态多智能体系统**，在方法学上把 RL、注意力邻居聚合与多模态 pinning 结合，并在模拟、空间、扰动、发育四类任务上给出较完整的定量与生物学验证。其不足主要集中在算力透明度、基线收敛性、流程自动化程度与稳态假设上；若能在更高维环境、更多模态与前瞻性实验验证上继续推进，该框架有望成为单细胞动态建模与 in-silico 扰动预测的通用工具。

（完）
