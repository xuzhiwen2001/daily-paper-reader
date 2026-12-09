---
title: Learning cellular perturbation responses as conditional dynamics
title_zh: 将细胞扰动响应学习为条件动力学
authors: "Yang, Y., Yang, Q., Guo, Y., Chen, X., Liu, Y., Zhang, X., Zhang, L., Yu, K., Zhao, Y., Zang, Z., Li, S. Z."
date: 2026-12-08
pdf: "https://www.biorxiv.org/content/10.64898/2026.12.04.771522v2.full.pdf"
tags: ["query:virtual-cell"]
score: 10.0
evidence: 将扰动响应预测表述为条件动力学并学习连续时间向量场
tldr: 转录组扰动筛选通常只在少量匹配时间点比较处理与对照，但细胞状态持续演化、对照漂移且各扰动轨迹不同，早期对照难以作为后期参考。Kairos将扰动响应预测建模为条件动力学，利用共享有向基因相互作用从非配对快照学习各条件的连续时间向量场。整合向量场可预测未采样时刻的处理与对照状态，并在化学筛选和模拟基因敲除中同时隐藏扰动与目标时间，性能优于已有方法。该框架还能分离对照漂移与扰动响应相关调控边，为机制解析和遗传验证提供候选路线。
source: biorxiv
selection_source: fresh_fetch
figures_json: "[{\"url\": \"assets/figures/biorxiv/biorxiv-10-64898-2026-12-04-771522-v2/fig-001.webp\", \"caption\": \"\", \"page\": 5, \"index\": 1, \"width\": 1174, \"height\": 686}]"
motivation: 扰动筛选时间点稀疏，未处理对照持续漂移，早期对照无法作为后期参考，需从非配对快照预测连续响应。
method: Kairos为每个扰动或未扰动条件学习连续时间向量场，并通过共享有向基因-基因相互作用从非配对快照训练。
result: 在化学筛选和模拟基因敲除中同时隐藏扰动与目标时间，Kairos优于已发表预测器，保留药物机制程序并解析谱系特异响应。
conclusion: 该方法将扰动响应统一为条件动力学，可预测无同期对照的未采样状态，并分离调控边提名遗传验证候选。
---

## 摘要
转录组筛选在匹配时间点将化学和遗传扰动记录为处理细胞与未处理细胞之间的差异，但这两类群体都在连续演化，而采样时间点很少。由于未处理对照会发生可重复的漂移，且每种扰动都驱动细胞沿不同轨迹演化，早期对照不能作为后期时间点的参考。在此，我们将扰动响应预测表述为条件动力学，并提出 Kairos，它通过共享的有向基因-基因相互作用，从非配对快照中为每种条件（受扰动或未受扰动）学习连续时间向量场。对这些场进行积分，可在有或没有同期对照的情况下预测未采样时间点的处理与未处理状态。在化学筛选和模拟基因敲除中将扰动与目标时间同时留出时，Kairos 优于已发表的预测器，保留了可区分药物机制的程序，并解析出谱系特异性响应。相互作用流将驱动对照漂移的有向边与介导扰动响应的有向边区分开，为遗传验证提名调控路径。

## Abstract
Transcriptomic screens record chemical and genetic perturbations as differences between treated and untreated cells at matched time points, yet both populations evolve continuously while few time points are sampled. Because untreated controls drift reproducibly and each perturbation drives cells along a distinct trajectory, earlier controls cannot serve as references at later time points. Here we formulate perturbation response prediction as conditional dynamics and present Kairos, which learns a continuous-time vector field for each condition, perturbed or unperturbed, from unpaired snapshots through shared directed gene gene interactions. Integrating these fields forecasts treated and untreated states at unsampled times, with or without a contemporaneous control. With perturbations and target times withheld together in chemical screens and simulated gene knockouts, Kairos outperforms published predictors, preserving programmes that distinguish drug mechanisms and resolving lineage-specific responses. Interaction flow separates the directed edges driving control drift from those mediating perturbation responses, nominating regulatory routes for genetic validation.

---

## 论文详细总结（自动生成）

# 论文结构化总结：Learning cellular perturbation responses as conditional dynamics

## 1. 核心问题与整体含义

- **背景**：高通量转录组筛选（L1000、Perturb-seq、sci-Plex 等）在匹配时间点记录化学/遗传扰动下处理细胞与未处理细胞的差异。但测序具有破坏性，无法追踪同一细胞，筛选通常只采样 1–3 个时间点。
- **关键观察**：未处理对照（DMSO）在采样间隔内会发生**可重复的漂移**，且漂移方向依赖细胞当前所处的转录状态（如 A549-like 与 THP-1-like 谱系的增殖程序在 6→48 h 呈相反变化）；每种扰动又驱动细胞沿**化合物特异性轨迹**演化，其响应变化幅度大于同期对照漂移。
- **现有方法的两个根本缺陷**：
  - 扰动响应预测器（scGen、CPA、ChemCPA、PRnet、GEARS、CMonge、STATE、ExPO 等）**不建模未处理动力学**：目标时刻的对照被当作给定输入或参考，缺少同期对照时只能用线性投影替代，而投影无法反映状态依赖的漂移；时间仅作为标量协变量直接映射到输出。
  - 细胞动力学模型（scNODE、scDiffEq、Dynamo、CellOracle、RegVelo 等）只学习**单一景观**，模拟扰动只是在固定景观内移动细胞，且扰动必须作用于已知调控节点，无法表示无单一靶点的化合物。
- **核心命题**：将扰动响应预测重新表述为**条件动力学（conditional dynamics）**——每个条件（处理或未处理）定义各自的连续时间向量场，扰动作用于场本身，未处理对照轨迹成为模型输出而非输入。这使模型能在无同期对照的情况下预测未采样时刻的绝对状态与响应。

## 2. 方法论：Kairos

### 2.1 核心思想

- 用向量场 $f_\theta(x,p)$ 描述表达状态 $x$ 下各基因的变化速率；积分该场将状态推演到任意时刻。扰动 $p$ 是场的输入，因此每个扰动拥有自己的场与景观；未处理细胞沿零扰动场 $f_\theta(x,0)$ 演化。
- 两条建模假设：
  1. 扰动重塑动力学景观：$\delta f_p(x)=f_\theta(x,p)-f_\theta(x,0)\neq 0$，扰动特征必须直接进入向量场。
  2. 同一实验的处理与未处理细胞共享同一调控系统，未处理对照即零扰动分支。
- 轨迹与响应：
  $$\hat{x}_C(t)=\Phi_\theta^{s\to t}(x_C(s);0),\quad \hat{x}_p(t)=\Phi_\theta^{s\to t}(x_p(s);p),\quad \hat{\Delta}_p(t)=\mu[\hat{T}_p(t)]-\mu[\hat{C}(t)]$$

### 2.2 通过有向基因–基因相互作用参数化

- 每个基因 $j$ 构造消息 $z_j=[x_j;\phi_j(x_j);e_j;\pi_j(p)]$：中心化表达、基因特异非线性编码 $\phi_j$（逐基因独立参数以适配异质响应曲线）、基因身份嵌入 $e_j$（在共表达图上平滑，借鉴 GEARS）、扰动输入 $\pi_j(p)$。
- 共享的**有符号有向交互矩阵** $W\in\mathbb{R}^{G\times G}$ 路由消息，共享接收器 $\rho_\theta$ 将所有基因的聚合消息映射为各基因瞬时速度：
  $$f_i(x,p)=\rho_\theta\Big(\sum_j W_{ij}z_j,\ \pi_i(p)\Big)$$
  接收器大小与基因数无关，$W$ 是基因间影响的唯一通路，因而可读出交互骨架。

### 2.3 扰动注入

- $\pi_i(p)=M_i(p)\,B\,h_p$，$B$ 为可学习线性投影，$M_i$ 为二值掩码；$p=0$ 时 $\pi_i(0)=0$。
- **基因敲除**：仅目标基因 $M_i=1$，信号沿 $W$ 中该基因的列向外传播。
- **化合物**：所有基因 $M_i=1$，$h_p$ 为 256 维 UniPert 嵌入（半径 2、2048 位 Morgan 指纹经冻结仿射映射），每个基因接收 $(1+\sum_j W_{ij})u_p$——单一化合物表示按各基因入边权重缩放，基因特异效应在非线性接收器中涌现。

### 2.4 起始状态构造

- 已测量扰动：从其最近可见观测状态初始化；模拟敲除：从共享 $t=0$ 未扰动群体初始化。
- 未测量化合物无自身观测：$\hat{\Delta}_p(s)=\sum_{r\in N_k(p)}w_r\Delta_r(s)$，$w_r\propto\exp(\cos(g_p,g_r)/\kappa)$，即化学相似训练化合物响应的加权平均加到可见对照上；$k$ 与 $\kappa$ 由父代分组交叉验证选择（排除查询化合物及其盐/别名）。

### 2.5 训练与读出

- 以**能量距离**最小化预测与观测群体差异，无需配对细胞，bulk 与单细胞统一；bulk 下等价于 2 倍缩放欧氏距离。同时对处理分支与控制分支积分并加权，加轻量 L2 正则；$W$ 不使用任何调控边标签或通路先验，完全从时序表达学习。
- 两种读出共用同一预测轨迹：
  - **Forward-looking**：仅用可见时间输出绝对处理状态（需同时预测对照与响应），检验模型能否自行生成参考。
  - **Response**：用测得的对照锚定预测响应，隔离匹配时间响应对比。

## 3. 实验设计

### 3.1 数据集 / 场景

| 数据集 | 类型 | 规模与设置 |
|---|---|---|
| LINCS L1000 | bulk | MCF7/A549（另含 VCaP），978 landmark 基因，6/24/48 h，10 μM；double hold-out 含 269 个父化合物 |
| Parse-Epi | 单细胞 | 85 个父化合物，A549+THP-1 混合双谱系，6/24/32/48 h，2.5 μM，928,336 个 QC 细胞 |
| dyngen-KO | 模拟 | 9 个调控系统 × 3 种拓扑，100 个 TF 敲除，500 基因，t∈{0,8,…,96}，64 细胞/条件，另设 11 个测试专用密集时间点 |
| sci-Plex3 | 单细胞（迁移） | 24 h、10 μM，21 个共享父化合物，不重训练 |
| dyngen-static | 模拟（静态 GRN） | 30 个网络、6 种拓扑 |
| BEELINE | 实验 scRNA-seq（GRN） | 7 个数据集 |

### 3.2 任务与基准

- 三类留出：**double hold-out**（化合物×时间同时隐藏，最严格）、**compound hold-out**（隔离起始状态检索）、**time hold-out**（隔离场积分，L1000 含 2,931 个父化合物）。
- 指标：状态 MSE、ΔPCC、DEG 限制版 ΔPCC/MSE、MMD²（50 维 PCA 空间）、Centroid PCC accuracy、top-1 retrieval、机制 AUROC、AUPRC/EPR/平衡符号准确率、方向筛选准确率、P@10。

### 3.3 对比方法

- 化合物预测器：PRnet、CMonge、ChemCPA、STATE、ExPO。
- 基因敲除预测器：CPA、PerturbNet、biolord。
- 简单基线：MLP（改编自 PerturBench）、LinearTime（时间感知岭回归）、Train Mean。
- 轨迹模型：scNODE、MIOFlow、Sagittarius。
- GRN 方法：GENIE3、GRNBoost2、DeepSEM、CellOracle、RegVelo、Pearson、Spearman、WGCNA。
- 公平性措施：所有方法共享 folds、留出时间、特征基因与统一评分脚本；需要对照的方法在 forward-looking 下获得线性投影对照，
