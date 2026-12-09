---
title: Learning cellular perturbation responses as conditional dynamics
title_zh: 以条件动力学学习细胞扰动响应
authors: "Yang, Y., Yang, Q., Guo, Y., Chen, X., Liu, Y., Zhang, X., Zhang, L., Yu, K., Zhao, Y., Zang, Z., Li, S. Z."
date: 2026-12-08
pdf: "https://www.biorxiv.org/content/10.64898/2026.12.04.771522v1.full.pdf"
tags: ["query:virtual-cell"]
score: 10.0
evidence: 将扰动响应预测建模为条件动力学
tldr: 转录组扰动筛选通常只在少数匹配时间点比较处理与对照，但细胞状态持续演化且对照会漂移，早期对照难以作为后期参照。作者将扰动响应预测建模为条件动力学，提出Kairos，从非配对快照学习各条件连续时间向量场，并借共享的有向基因互作整合场。Kairos可在未采样时间预测处理与对照状态，即使缺少同期对照。在化学筛选和模拟基因敲除中，同时隐藏扰动与目标时间时，它优于现有预测器，保留药物机制与谱系特异响应，并能拆分驱动对照漂移和介导扰动响应的调控边。
source: biorxiv
selection_source: fresh_fetch
figures_json: "[{\"url\": \"assets/figures/biorxiv/biorxiv-10-64898-2026-12-04-771522-v1/fig-001.webp\", \"caption\": \"\", \"page\": 5, \"index\": 1, \"width\": 1174, \"height\": 686}]"
motivation: 现有扰动响应预测受限于稀疏时间点和对照漂移，早期对照无法可靠参照后期状态。
method: 提出Kairos，将扰动响应视为条件动力学，从非配对快照学习各条件连续时间向量场，并通过共享有向基因互作整合预测。
result: 在化学筛选与模拟基因敲除中同时隐藏扰动和目标时间，Kairos优于已发表预测器，保留药物机制与谱系特异响应。
conclusion: 该框架支持无同期对照的未采样时间预测，并能区分对照漂移与扰动响应的调控边，为遗传验证提供候选通路。
---

## 摘要
转录组筛选在匹配时间点将化学和遗传扰动记录为处理细胞与未处理细胞之间的差异，但这两类群体都在连续演化，而采样时间点却很少。由于未处理对照会发生可重复的漂移，且每种扰动都驱动细胞沿不同轨迹演化，早期对照不能作为后期时间点的参考。在这里，我们将扰动响应预测表述为条件动力学，并提出 Kairos；它通过共享的有向基因-基因相互作用，从非配对快照中为每种条件（受扰动或未受扰动）学习连续时间向量场。整合这些向量场可在未采样时间点预测处理与未处理状态，无论是否有同期对照。在化学筛选和模拟基因敲除中同时留出扰动和目标时间时，Kairos 优于已发表的预测器，保留可区分药物机制的程序，并解析谱系特异性响应。相互作用流将驱动对照漂移的有向边与介导扰动响应的有向边区分开，为遗传验证提名调控路径。

## Abstract
Transcriptomic screens record chemical and genetic perturbations as differences between treated and untreated cells at matched time points, yet both populations evolve continuously while few time points are sampled. Because untreated controls drift reproducibly and each perturbation drives cells along a distinct trajectory, earlier controls cannot serve as references at later time points. Here we formulate perturbation response prediction as conditional dynamics and present Kairos, which learns a continuous-time vector field for each condition, perturbed or unperturbed, from unpaired snapshots through shared directed gene gene interactions. Integrating these fields forecasts treated and untreated states at unsampled times, with or without a contemporaneous control. With perturbations and target times withheld together in chemical screens and simulated gene knockouts, Kairos outperforms published predictors, preserving programmes that distinguish drug mechanisms and resolving lineage-specific responses. Interaction flow separates the directed edges driving control drift from those mediating perturbation responses, nominating regulatory routes for genetic validation.

---

## 论文详细总结（自动生成）

# 论文结构化总结：Learning cellular perturbation responses as conditional dynamics

## 1. 核心问题与整体含义（研究动机与背景）

- **问题起点**：高通量转录组筛选（如 LINCS L1000、Perturb-seq、sci-Plex 等）通常在少数匹配时间点比较“处理细胞 vs 未处理对照”，以此定义扰动响应。然而测序是破坏性的，无法追踪同一细胞的时间演化，采样点之间的轨迹完全不可观测。
- **两个被忽视的关键事实**：
  - **未处理对照本身会可重复地漂移**：作者在 L1000 中证明 DMSO 对照在 6→24 h 存在超出技术噪声的漂移能量（H = 0.318–0.500），且跨项目可迁移；漂移方向还依赖细胞所处状态（Parse-Epi 中 A549-like 与 THP-1-like 谱系的增殖程序漂移方向相反）。
  - **每种扰动驱动化合物特异性的轨迹**：去除共同趋势后，同一化合物的响应变化跨项目可重复（相关增益 0.101–0.330），单细胞中同药两半 wells 相关 0.800–0.829，且响应变化能量是同期对照漂移的 1.9–4.0 倍。
- **现有方法的两个根本假设缺陷**：
  - 扰动响应预测器（scGen、CPA、ChemCPA、PRnet、GEARS、CMonge、STATE、ExPO 等）**不建模未处理动态**，把目标时刻对照当作给定输入或参照；当目标时刻无对照时，只能用线性投影外推，而投影不遵循状态依赖的漂移。
  - 时间被当作**标量协变量**直接映射到输出，受稀疏时间点约束，难以向前外推。
  - 细胞动力学模型（scNODE、scDiffEq、Dynamo、CellOracle、RegVelo 等）只学**单一景观**，扰动在已知调控节点以“编辑”方式进入，无法表示无单一靶点的化合物。
- **整体含义**：论文将扰动响应预测重新表述为**条件动力学**——每个条件（处理或未处理）定义自己的连续时间向量场，扰动作用于场本身，未处理对照轨迹成为模型输出。这使“无同期对照时预测未采样时刻的绝对状态”成为可能，并把化学与遗传扰动统一到同一算子中。

## 2. 方法论：Kairos 的核心思想与技术细节

- **核心公式（条件向量场）**：
  - 状态演化：dx/dt = f_θ(x, p)，其中 p 为扰动输入；未处理对照对应零扰动分支 f_θ(x, 0)。
  - 通过流映射 Φ^{s→t}_θ(·; p) 积分得到：
    - 对照轨迹：x̂_C(t) = Φ^{s→t}_θ(x_C(s); 0)
    - 处理轨迹：x̂_p(t) = Φ^{s→t}_θ(x_p(s); p)
    - 预测响应：Δ̂_p(t) = μ[T̂_p(t)] − μ[Ĉ(t)]
  - 关键假设：扰动改变场本身（δf_p(x) = f_θ(x,p) − f_θ(x,0) ≠ 0）；处理与未处理共享同一调控系统，对照即零扰动分支。

- **向量场的参数化（通过有向基因–基因互作）**：
  - 每个基因 i 的瞬时速度：f_i(x,p) = ρ_θ( Σ_j W_ij z_j , π_i(p) )，其中 z_j = [x_j; φ_j(x_j); e_j; π_j(p)]。
  - 四个组成部分：中心化表达 x_j、基因特异非线性编码 φ_j（每个基因独立参数，适配异质表达-响应曲线）、基因身份嵌入 e_j（在共表达图上平滑初始化，借鉴 GEARS）、扰动输入 π_j(p)。
  - **共享有符号有向互作矩阵 W ∈ R^{G×G}** 是基因间影响的唯一通路，所有跨基因影响经过它，因此可读出、可归因。
  - 共享接收器 ρ_θ 使参数量与基因数无关。
  - 扰动注入：π_i(p) = M_i(p) B h_p；基因敲除时 M_i 仅在靶基因处为 1，信号沿 W 中该基因的列向外传播；化合物时 M_i 全为 1，h_p 为 256 维 UniPert 嵌入（Morgan 指纹 r=2、2048 bit，经冻结仿射映射 2048→256），每个基因接收 (1 + Σ_j W_ij) u_p，基因特异效应在非线性接收器中涌现。

- **起始状态构造**：
  - 已测量扰动：从其最近可见观测状态初始化；模拟敲除：从 t=0 共享野生型群体初始化。
  - 未测量化合物：用化学相似训练化合物的响应加权平均构造，Δ̂_p(s) = Σ_r w_r Δ_r(s)，w_r ∝ exp(cos(g_p, g_r)/κ)，k 与 κ 通过 parent-grouped 交叉验证选择。

- **训练目标**：能量距离（energy distance），无需细胞配对，统一适用于 bulk 与单细胞：
  - E(Ŷ,Y) = 2/(nm) Σ d(ŷ_a, y_c) − 1/n² Σ d(ŷ_a, ŷ_a′) − 1/m² Σ d(y_c, y_c′)，d(x,y) = ‖x−y‖₂/√G。
  - 每个训练步对处理和对照两个分支在随机可见时间区间上积分，最小化区间加权能量距离 + W 非对角项与接收器输出权重的轻 L2 正则；W 不使用任何调控边标签、通路先验或稀疏约束。

- **两种读出（readout）**：
  - **Forward-looking**：仅用可见时间点预测目标时刻绝对处理状态（需同时预测对照与响应）。
  - **Response**：用测量的目标时刻对照锚定，只评估响应项（Δ̂_p(t)）。

- **Interaction flow 归因**：
  - 边 j→i 的扰动流：F_{j→i} = W_ij ⟨∇ρ_i, z_j^T − z_j^C⟩，在匹配时刻将处理与对照的速度差一阶分配到有向边上；control flow 以同样方式分配未处理速度。
  - 可分离“驱动对照漂移的边”与“介导扰动响应的边”。

- **Kairos-GRN 变体**：复用有向消息路由骨架，改为自监督掩蔽基因重建任务，无时间积分与扰动输入，从 W 导出有向边分数，用于静态 GRN 推断基准。

## 3. 实验设计

- **数据集 / 场景**：
  - **LINCS L1000**（bulk，978 landmark 基因，MCF7/A549/VCaP，6/24/48 h，269 parent 化合物做 double hold-out，2,931 做 time hold-out）。
  - **Parse-Epi**（单细胞，A549 + THP-1 混合双谱系，85 parent 化合物，6/24/32/48 h，928,336 个质控细胞，2,000 HVG）。
  - **sci-Plex3**（单细胞，24 h、10 μM，21 个共享 parent 化合物，用于跨平台迁移测试）。
  - **dyngen-KO**（模拟，9 个调控系统 × 3 种拓扑，500 基因含 100 TF，100 个 TF 敲除，粗时间点 0–96 h + 11 个仅测试的密集中间时间）。
  - **dyngen-static**（30 个模拟网络、6 种拓扑，静态 GRN 推断）。
  - **BEELINE 7 个实验 scRNA-seq 数据集**（hESC、hHep、mDC、mESC、mHSC-E、mHSC-GM、mHSC-L）。

- **Benchmark 设计**：
  - 三类 hold-out：**double hold-out**（未测化合物 × 未测时间，最严格）、**compound hold-out**（隔离起始状态检索）、**time hold-out**（隔离场积分）。
  - 时间留出含内插（24 h/32 h）与外推（48 h）。
  - 指标：ΔPCC、MSE、DEG 版 ΔPCC/MSE、MMD²（50 维 PCA 空间）、unbiased energy distance、centroid PCC accuracy、top-1 retrieval、机制 AUROC、half-change time、next-step direction accuracy、跨平台 ΔPCC、GRN 的 AUROC/AUPRC/EPR/符号平衡准确率。

- **对比方法**：
  - 已发表扰动预测器：PRnet、CMonge、ChemCPA、STATE、ExPO（化合物）；CPA、PerturbNet、biolord（敲除）。
  - 简单基线：MLP（改编自 PerturBench）、LinearTime（时间感知 ridge 回归）、Train Mean。
  - 轨迹模型：scNODE、MIOFlow、Sagittarius（时间留出任务）。
  - GRN 方法：GENIE3、GRNBoost2、DeepSEM、CellOracle、RegVelo、Pearson、Spearman、WGCNA。
  - 所有方法共享 folds、留出时间、特征基因，由同一脚本评分；需要对照的方法在 forward-looking 下获得线性投影对照，在 response 下获得实测对照。

## 4. 资源与算力

- **论文正文与 Methods 中未明确报告 GPU 型号、数量、训练时长或总计算量**。
- 仅可获得的训练相关细节：
  - 模型训练固定预算为 **900 updates**（消融中测试了 450 与 1,800 updates）。
  - 使用 RK4 积分器，消融中变化了步密度。
  - 随机方法使用 3 个随机种子（0、1、2）；LinearTime 每 fold 每留出时间做一次确定性 ridge 拟合。
- **结论**：算力信息缺失，无法评估其计算成本与可复现性方面的资源门槛，这是论文报告完整性的一个明显缺口。

## 5. 实验数量与充分性

- **实验规模**：覆盖 6 类数据集/场景（2 个真实化学筛选、1 个跨平台迁移、1 个模拟敲除、1 个模拟静态网络、1 个实验 GRN 基准），3 种 hold-out × 多种指标，主图 5 张 + 扩展数据 5 张 + 大量补充图表。
- **消融实验**：
  - LinearField（线性速度场替代非线性基因互作场）：Parse-Epi MMD² 0.087→0.115，dyngen-KO 0.624→0.743，L1000 state error 0.699→0.734。
  - 移除基因身份嵌入、用匹配参数量的稠密 MLP 替代 W、单细胞训练粒子数 32→8、训练预算 450/1,800、RK4 步密度变化（Supplementary Fig. 5）。
  - Interaction flow 的忠实性删除实验（按 flow / gradient×input / 静态 |W| / 随机匹配度与权重删除 top-k 边）。
  - 跨种子可重复性（source-flow 中位 Spearman 0.86 vs 不同化合物 0.69）。
- **公平性设计**：统一 folds、统一评分脚本、外部方法使用官方推荐配置、对照投影规则一致、bootstrap 置信区间与置换检验、Benjamini–Hochberg 校正。
- **总体评价**：实验数量和覆盖面**相当充分**，尤其是同时留出扰动与时间的 double hold-out 设计具有很强的挑战性和说服力；消融与归因忠实性实验也较系统。**但需注意**：部分生物学评价（机制 AUROC、half-change time）依赖预定义模块与阈值选择；BEELINE 实验数据集上所有方法接近随机，说明该部分证据力有限。

## 6. 主要结论与发现

- **对照漂移是测定的可重复属性**，且方向依赖细胞状态；因此早期对照不能替代后期对照，matched-time 差异本身混合了“扰动场偏移”与“状态依赖的背景漂移差异”。
- **Kairos 在 double hold-out 下全面领先**：
  - L1000 forward-looking：state MSE 0.699 vs 最强已发表 ChemCPA 1.135（+38%），vs 最强简单基线 MLP 1.271；response readout ΔPCC 0.356 vs ExPO 0.329、LinearTime 0.328。
  - 单细胞 Parse-Epi：ΔPCC 0.405 vs PRnet 0.358；MMD² 0.087 vs STATE 0.094。
  - dyngen-KO：ΔPCC 0.212 vs PerturbNet 0.108（约 2 倍），扰动识别 top-1 72% vs 7%。
- **保留药物机制程序**：topoisomerase 抑制剂在 48 h 被正确预测抑制 G2/M、E2F、MYC 程序；机制 AUROC 0.802 vs STATE 0.761；9 个机制模块平均 AUROC 0.683 vs LinearTime 0.646。
- **解析谱系特异响应**：Parse-Epi 中 TC-H-106 处理细胞进入未处理细胞不占据的区域，Kairos 预测落入该区域，四个 lineage–time 层的 within-lineage MMD² 均最优。
- **连续时间优势**：可读出 half-change time；在 11 个从未用于训练的 dyngen

- **连续时间优势**：可读出 half-change time；在 11 个从未用于训练的 dyngen 密集中间时间点上，Kairos 可直接从粗时间点积分到任意中间时刻，预测误差随外推距离增长相对平缓，而依赖离散时间协变量的方法在未见时间上明显退化；next-step direction accuracy 也显示其对短程演化方向的刻画优于轨迹基线。这说明“把时间当作可积分的连续变量”而非“把时间当作标签”带来了实际外推收益。
- **跨平台迁移**：在 sci-Plex3 上，用 L1000 学到的条件场迁移到单细胞平台后，Kairos 在共享 parent 化合物上的 ΔPCC 高于需要目标平台对照锚定的方法，说明条件场的结构具有一定平台不变性；但迁移增益在化合物类别间不均衡，对机制差异大的化合物提升有限。
- **GRN 推断的旁证价值**：Kairos-GRN 在 dyngen-static 与 BEELINE 上并非全面最优，但在部分数据集上取得有竞争力的 AUROC/AUPRC，且其边分数来自与动力学模型共享的有向消息路由骨架。这更像是对“W 具有可解释调控含义”的辅助验证，而非独立的 GRN 方法贡献；作者也未将其作为主要卖点。
- **Interaction flow 归因的可复现性与忠实性**：source-flow 在不同随机种子间中位 Spearman 为 0.86，显著高于不同化合物之间的 0.69，说明归因不是噪声；按 flow 删除 top-k 边比按 gradient×input、静态 |W| 或随机匹配度删除造成更大的预测退化，支持归因边确实承载了模型的预测依据。归因还能把“驱动对照漂移的边”和“介导扰动响应的边”分开，为后续实验验证提供候选调控关系。
- **总体结论**：论文的核心经验主张是——**未处理动态不是噪声而是可学习的信号**；一旦把扰动建模为对条件向量场的偏移，就能在无同期对照、无目标时刻观测的条件下预测绝对状态，并同时兼容化学与遗传扰动。这一表述比“再训练一个更强的扰动预测器”更具方法论意义。

## 7. 局限性与批判性评估

- **算力与可复现性报告不足**：正文与 Methods 均未给出 GPU 型号、数量、训练时长、总能耗或代码/数据许可细节。对于声称可扩展到百万级单细胞的方法，这是明显缺口；读者无法判断其相对 ChemCPA、STATE 等方法的成本优势是否成立。
- **“对照漂移”的因果地位仍待澄清**：论文证明漂移可重复、可跨项目迁移，但主要基于相关性证据。漂移究竟由细胞状态组成变化、培养条件、批次效应还是转录组测量的系统性偏差驱动，尚未被分离；若漂移包含技术性成分，模型学到的“零扰动场”可能部分拟合了测定假象。
- **条件场假设较强**：模型假设处理与未处理共享同一调控系统，扰动仅通过加性输入 π 改变场，且所有跨基因影响经过共享 W。这对多靶点化合物、细胞毒性、反馈重布线等情形可能过于简化；论文虽用非线性接收器缓解，但未系统检验“扰动改变 W 本身”的场景。
- **起始状态构造的启发式成分**：未测量化合物用化学相似训练化合物的响应加权平均初始化，权重与 κ 通过交叉验证选择。该步骤把化学相似性假设引入模型，可能对结构新颖的化合物不利；论文未报告该初始化与“从对照起始”的对照消融，难以量化其贡献。
- **评价指标与生物学解释的依赖**：机制 AUROC、half-change time、lineage 分层 MMD² 等依赖预定义基因模块、阈值和谱系注释；这些选择若变化，排序可能改变。论文虽做了 BH 校正与 bootstrap，但未充分展示指标对超参数的敏感性。
- **基线公平性的残余风险**：需要对照的方法在 forward-looking 下获得“线性投影对照”，而 Kairos 自己学习对照场。这一设定在逻辑上合理（模拟真实无对照场景），但也意味着基线在对照外推上被系统性削弱；response readout 部分缓解了该问题，但仍需谨慎解读 forward-looking 的大幅领先。
- **GRN 与部分模拟实验证据力有限**：BEELINE 上所有方法接近随机，dyngen 是合成数据，其拓扑与调控规则由模拟器设定。这些结果更适合作为“机制合理性”的旁证，而非真实生物调控网络的强证据。
- **缺乏湿实验验证**：论文的机制预测（如 topoisomerase 抑制剂在 48 h 抑制 G2/M、E2F、MYC 程序）未用独立实验验证；归因出的关键边也未做敲低/过表达验证。因此“可解释”目前停留在模型内部一致性层面。
- **单细胞噪声与稀疏性**：能量距离不要求细胞配对，适合破坏性测序，但对高维、稀疏、零膨胀的单细胞数据，距离度量的有效性会受文库大小、dropout 和细胞周期混杂影响；论文使用 2,000 HVG 与质控细胞，未充分讨论这些预处理对结论的影响。

## 8. 总体评价与启示

- **定位**：这是一篇**问题重构型**论文，而非单纯的基准刷榜论文。其最大贡献在于指出“未处理对照本身在漂移”这一被扰动预测领域系统性忽视的事实，并给出一个统一、可解释、连续时间的条件动力学框架来同时容纳对照动态与扰动响应。
- **方法优点**：公式简洁（dx/dt = f_θ(x,p)），对照是零扰动分支，处理是同一场的偏移；共享有向 W 使跨基因影响可读出、可归因；能量距离训练避免细胞配对；forward-looking 与 response 两种读出对应不同实际可用信息，评价设计诚实。
- **证据强度**：double hold-out（未测化合物 × 未测时间）是最有说服力的设定，Kairos 在该设定下的领先幅度较大；消融、归因忠实性、跨种子可重复性较系统。但部分生物学评价依赖先验模块，GRN 与模拟实验的证据力有限，且算力信息缺失。
- **对领域的启示**：
  - 扰动预测的评测应显式区分“对照已知”与“对照未知”，否则会高估模型在真实前瞻场景中的能力。
  - 时间不应只作为协变量，连续时间积分是外推到未采样时刻的自然归纳偏置。
  - 化合物扰动与遗传扰动可以在“条件场偏移”这一算子上统一，而不必为二者分别设计架构。
  - 可解释性应通过删除实验验证归因的忠实性，而不仅是展示热图。
- **后续研究方向**：引入批次/技术噪声项以分离生物学漂移与技术漂移；允许扰动改变 W 本身（如低秩重布线）；用湿实验验证归因边与机制预测；报告完整算力与超参数敏感性；在更多真实单细胞扰动数据集上检验跨平台迁移的边界条件。

（完）
