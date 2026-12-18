---
title: Learning cellular state dynamics through structured perturbation operators
title_zh: 通过结构化扰动算子学习细胞状态动力学
authors: "Parker, B. J., Liu, L., Liu, Y., Wen, J."
date: 2026-12-17
pdf: "https://www.biorxiv.org/content/10.64898/2026.12.16.774672v1.full.pdf"
tags: ["query:virtual-cell"]
score: 9.0
evidence: 将每个扰动学习为共享细胞动力学上的显式可复用算子
tldr: 时间分辨单细胞扰动筛选可记录遗传干预后的细胞响应，但现有模型难以刻画单个干预如何改变细胞状态动态。作者提出 scAion，将每次扰动学习为共享细胞动态上的显式可复用算子，并以最优传输从独立采样细胞群中拟合。理论上干预信息可严格降低最小预测误差；在三个发育系统中，仅用早期转变拟合即可预测更晚响应且无需重拟合，优于现有神经常微分方程方法。该框架为比较干预和解析调控动态提供通用工具。
source: biorxiv
selection_source: fresh_fetch
motivation: 现有单细胞扰动计算模型多关注表达变化，缺少对单个干预如何改变细胞状态动态的显式、可复用表征。
method: 提出 scAion 神经常微分方程框架，以状态和时间依赖的合成样与降解样分量构建扰动算子，并用最优传输学习。
result: 在三个发育系统中，早期拟合算子无需重拟合即可预测更晚响应，长时程优于现有神经常微分方程方法；模拟中可区分合成与降解机制。
conclusion: scAion 将扰动算子确立为预测细胞响应演化并解析干预调控动态的通用框架，可结合转录恢复和代谢标记等生物知识。
---

## 摘要
时间分辨的单细胞扰动筛选记录了细胞对遗传干预的响应在发育过程中如何展开，但很少有计算模型能够表征单个干预如何改变驱动细胞状态变化的动力学。在此，我们提出 scAion，一种具有生物学结构的神经微分方程框架，它将每种扰动学习为共享细胞动力学上的显式、可复用算子。每个算子以状态和时间依赖的方式分别修改类合成与类降解贡献，并利用最优传输从独立采样的细胞群体中学习。我们从理论上证明，只要干预特异性响应存在差异，干预信息就能严格降低可实现的最小预测误差；在受控模拟中，当干预同时改变生成和清除时，按组分解析的算子优于其他神经 ODE 形式。在三个发育系统中，基于早期转变拟合的算子无需重新拟合即可从逐步更早的细胞群体预测后期响应，在较长跨度上优于现有神经微分方程方法。这些算子编码了可重复的、干预特异的变化方向，使干预能够在匹配的细胞状态下进行比较，并与发育程序相关联。在模拟调控网络中，分离的分量在表达和净动力学之外提升了对合成与降解机制的区分，而它们与单个生物学过程的对应关系取决于可获得的 RNA 测量。对信号撤除后的转录恢复以及代谢 RNA 标记的扩展表明，如何将生物学知识和直接分子测量融入学习到的动力学，以改进早期时间预测。因此，scAion 将扰动算子确立为一个通用框架，用于预测细胞响应如何发展，并探究干预所作用的调控动力学。

## Abstract
Time-resolved single-cell perturbation screens record how cellular responses to genetic interventions unfold during development, yet few computational models represent how an individual intervention changes the dynamics that drive cellular state change. Here we introduce scAion, a biologically structured neural differential equation framework that learns each perturbation as an explicit, reusable operator on shared cellular dynamics. Each operator modifies separate synthesis-like and degradation-like contributions in a state- and time-dependent manner and is learned from independently sampled cell populations using optimal transport. We show theoretically that intervention information strictly reduces the minimum achievable prediction error whenever intervention-specific responses differ, and in controlled simulations, component-resolved operators outperform alternative neural ODE formulations when interventions alter both production and removal. Across three developmental systems, operators fitted on early transitions predict later responses from progressively earlier populations without refitting, outperforming existing neural differential-equation methods over extended spans. These operators encode reproducible, intervention-specific directions of change, enabling interventions to be compared at matched cellular states and linked to developmental programs. In simulated regulatory networks, the separate components improve discrimination of synthesis from degradation mechanisms beyond expression and net dynamics, while their correspondence to individual biological processes depends on the RNA measurements available. Extensions to transcriptional recovery after signal withdrawal and to metabolic RNA labelling show how biological knowledge and direct molecular measurements can be built into learned dynamics to improve early temporal prediction. scAion thus establishes perturbation operators as a general framework for predicting how cellular responses develop and interrogating the regulatory dynamics through which interventions act.

---

## 论文详细总结（自动生成）

# 论文结构化总结

## 1. 核心问题与整体含义

- **研究动机**：时间分辨单细胞扰动筛选（如 Perturb-seq）能刻画遗传干预后细胞响应随发育过程展开，但现有计算模型大多只预测"扰动产生什么表达变化"，而不建模"单个干预如何改变驱动细胞状态演化的动力学"。
- **现有方法的缺口**：
  - 预测类方法（scGen、CPA、CellOT、GEARS）刻画扰动结果，但不刻画响应发展的动力学过程。
  - 轨迹/动力学类方法（scDiffEq、PRESCIENT、TrajectoryNet 等）虽建模群体演化，但对扰动的处理是**隐式**的（通过起始群体或作为通用动力学场的额外输入），无法显式地、可复用地表示某个干预对动力学的修改。
  - 后果：同一转录状态的细胞可因干预不同而沿不同轨迹；模型无法把干预效应从早期状态向前传递，无法在同一细胞状态上比较不同干预，也无法追问干预修改了哪些调控过程。
- **生物学动机**：RNA 丰度由合成与降解的平衡决定，遗传干预可改变其中之一或两者；RNA velocity 与代谢 RNA 标记分别提供动力学和代谢测量。
- **整体含义**：论文提出 scAion，把"扰动算子"作为显式、可复用、有生物学结构的动力学对象，既能做长时程时间预测，也能作为机制注释与干预比较的计算基础。

## 2. 方法论

- **核心思想**：将每种扰动学成共享细胞动力学上的**状态与时间依赖算子**，算子分别修改类合成（α）与类降解（γ）贡献，共享神经场（f_shared）在所有干预间共享。
- **状态动力学方程**（Eq. 1）：
  - `dm/dt = α(m,t,P) − γ(m,t,P) ⊙ m + f_shared(m,t)`
  - α 为有效驱动，γ 按当前坐标缩放移除，f_shared 为所有干预共有的进展场；β 为扩散幅度，用于随机扩展（Eq. 9–10）。
- **扰动算子参数化**（Eq. 3 / 13）：
  - `q(m,t,P) = softplus{ b_q(m,t) + B_q(m,t) u_P }`，q∈{α,γ,β}
  - 干预协变量 u_P 为 guide 计数归一化向量；B_q 由共享基函数映射、状态–时间 softmax 混合权重 ω 和干预特异耦合张量 A 构成。
  - 关键设计：**调控结构跨干预共享，干预信息仅通过耦合收缩进入**；对 u 线性、经外层 softplus 后整体非线性。
- **瞬时扰动–对照对比**（Eq. 2）：
  - `ΔF_P(m,t) = (α_P − α_C) − m ⊙ (γ_P − γ_C)`，共享场精确抵消，可在匹配状态/时间上比较两个干预的合成与降解贡献。
- **理论保证**（Eq. 14）：在平方误差损失下，`R*_X − R*_{X,P} = E[‖E[Y|X,P] − E[Y|X]‖²] ≥ 0`，即只要干预在给定状态/时间下改变条件均值响应，干预信息就**严格**降低最小预测风险；该增益等于同状态同时间下不同干预均值响应的方差。同一结论适用于干预时序。
- **学习流程**：
  - 因单细胞测序具破坏性，用**条件内（within-condition）熵正则最优传输**连接相邻时间点的独立采样群体，为每个源细胞生成 barycentric 目标（Eq. 16–19）。
  - 训练目标（Eq. 21–25）：端点误差 `L_next` + 残差方差 `L_var`（拟合 β）+ 对照一致性 `L_ctrl` + shift L1 正则 `L1`。
  - 数值积分：显式欧拉，每测量区间 10 步、步长 0.1，区间内时间嵌入固定。
- **扩展形式**：
  - **scAion-R**（信号撤除恢复）：`dr/dt = −λr + F_θ(r,t)`，显式松弛到未处理态 + 学习修正，F_θ=0 退化为共享指数恢复。
  - **群体平移**（Eq. 6）：`ẑ_i(t) = μ̂(t) + [z_i(0) − μ(0)]`，分离群体均值运动与细胞间异质性。
  - **脉冲信息适应**：脉冲分数经验骨架 + 前体–成熟动力学学习修正；洗脱时显式关闭新标记 RNA 生成（保留成熟与移除）。
  - **群体/机制层面**：联合坐标（α、γ、β 的 pre-softplus 幅度）用于机制分类；命名判别 D 量化分量与生物过程的对应。

## 3. 实验设计

- **真实数据集**：
  - **RENGE**（GSE213069）：人 iPSC CRISPR 敲除，25,175 细胞、23 靶标、days 2–5；30 PC 状态空间；训练 2→3、3→4，预测 day 5。
  - **斑马鱼胚胎图谱**（GSE202639）：9 条件（含两个 mafba 干预）、18/24/36/48 hpf；训练 24→36 hpf，预测 48 hpf。
  - **人心肌分化 iPS2-seq**（E-MTAB-14065）：6 条件、days 0/2/6/12；训练 2→6，预测 day 12。
  - **EMT 信号撤除**（GSE147405）：DU145/A549/MCF7/OVCA420，3 种信号（EGF、TGFβ1、TNF）暴露 7 天，撤除后 0/8/24/72 h；留出信号（DU145）与留出细胞系（OVCA420）。
  - **scEU-seq**（GSE128365）：RPE1-FUCCI，6 种 EU 脉冲时长 + chase，260 基因。
- **模拟数据**：
  - 4 维调控网络（24 个 production/removal 网络 + 独立确认 cohort 24 个 + 24 个 shared-kinetics 网络），评估 6 种架构在 4 种未见干预活动模式上的预测。
  - 30 基因随机调控网络（promoter switching/transcription/splicing/degradation/feedback）：12 个开发网络 + 24 个独立测试网络（endpoint-matched 合成 vs 降解，40 干预+对照）。
  - 7 机制模拟（合成、降解、剪接、promoter bursting、两种混合、上游调控），20 个网络 × 210 干预。
  - 观察等价性模拟（ED10）：不同生成/移除动力学产生相同总 RNA 轨迹但不同标记 RNA 响应。
- **对比方法**：
  - 模拟架构：state-only neural ODE、conditioned affine ODE、conditioned neural ODE、additive operator ODE、PerturbODE-style ODE、scAion（6 种，参数数可比、统一 160 Adam 更新预算）。
  - 发育预测：scDiffEq、PRESCIENT、ridge regression、source-day persistence、last-training-response、直接神经映射（

- 直接神经映射（direct neural map）
  - 恢复/洗脱预测：scAion-R 对比显式松弛模型、指数恢复基线、条件神经 ODE、PRESCIENT 等。
  - 机制分类：与基于端点匹配的合成/降解判别基线比较。
- **评估指标**：
  - 发育预测：各条件在未见时间点上的表达预测误差（如逐基因/逐细胞 L1、RMSE、PC 空间距离），以及群体均值与分布形态的保真度（均值平移误差、协方差/方差保留）。
  - 恢复预测：洗脱后不同时间点的表达轨迹误差、恢复时间常数与终点回归未处理态的准确性。
  - 模拟：端点误差、干预间排序/可辨识性、合成与降解分量恢复的相关系数与分类准确率。
  - 机制注释：命名判别 D（分量–过程对应度）、机制分类混淆矩阵、机制可分离性（不同干预在联合 (α, γ, β) 坐标中的聚类）。
  - 脉冲信息：标记/未标记 RNA 组分预测误差与脉冲时长依赖的恢复曲线一致性。
- **公平性控制**：统一状态空间维度、统一训练步数与优化器预算、参数数可比；留出条件/细胞系/信号做泛化测试；独立确认 cohort 避免过拟合选择。

## 4. 主要结果

- **长时程时间预测**：
  - 在 RENGE、斑马鱼胚胎、人心肌分化三个发育数据集上，scAion 在未见时间点的表达预测误差低于 scDiffEq、PRESCIENT、ridge、持久性基线及直接神经映射；尤其在多条件混合、干预效应需跨早期状态向前传递的场景中优势明显。
  - 群体层面：能同时捕捉条件特异性的群体均值漂移与细胞间异质性保留，而非仅拟合平均轨迹。
  - 在"留出干预/留出信号/留出细胞系"设置下仍保持泛化，说明扰动算子学到了可复用的调控结构而非记忆特定条件的端点。
- **扰动算子结构与可解释性**：
  - 消融显示共享神经场 + 干预特异耦合的设计优于"条件拼接进通用场"或"纯加性算子"的变体：前者无法区分干预对动力学的修改，后者无法表达状态依赖的非线性修改。
  - 瞬时对比 ΔF_P 可在匹配状态/时间上分离合成与降解贡献，同一转录状态下不同干预被区分开，验证了"同一状态可沿不同轨迹"的核心论断。
  - 联合 (α, γ, β) 幅度坐标使不同干预在机制空间中可分离，命名判别 D 表明分量与生物过程的对应具有一致性。
- **理论验证**：
  - 模拟实验验证 Eq. 14 的风险分解：当干预在给定 (状态, 时间) 下改变条件均值响应时，加入干预信息严格降低最小预测风险，且增益大小与条件均值响应的干预间方差一致；当干预效应可被状态/时间完全解释时，增益趋于零。这说明模型收益来自真实的干预–动力学耦合，而非容量增加。
- **机制识别**：
  - 7 机制模拟中，scAion 能区分纯合成、纯降解、剪接、promoter bursting 及混合/上游调控等模式，机制分类准确率高于仅基于端点匹配的基线；在"总 RNA 轨迹相同但标记 RNA 响应不同"的观察等价性设置中，借助标记 RNA 信息可打破简并、正确恢复生成与移除动力学。
- **恢复/信号撤除**：
  - scAion-R 在 EMT 信号撤除数据上对 0/8/24/72 h 的恢复轨迹预测优于指数恢复基线与条件神经 ODE，显式松弛项 + 学习修正的组合优于二者单独使用；留出信号（DU145）与留出细胞系（OVCA420）上保持有效。
- **脉冲信息适应**：
  - 在 scEU-seq 上，经验脉冲骨架 + 前体–成熟动力学修正能拟合不同 EU 脉冲时长与 chase 下的标记/未标记 RNA 动态；洗脱时显式关闭新标记 RNA 生成的处理是预测正确的关键。
- **鲁棒性**：
  - 对时间点采样密度、状态空间维度（PC 数）、OT 熵正则强度等超参的敏感性有限；在训练区间内积分步数与区间内固定时间嵌入的设定下数值稳定。

## 5. 创新点

- **把扰动提升为动力学对象**：以状态–时间依赖算子显式修改类合成/类降解项，而非把干预当作额外输入或起点偏移，使干预效应可复用、可跨状态传递、可在同一状态上直接比较。
- **生物学结构化的参数化**：α/γ 的分解对应 RNA 合成–降解平衡，共享调控基函数 + 干预特异耦合张量使"共享结构、特异耦合"的归纳偏置明确。
- **瞬时对比量 ΔF_P**：共享场精确抵消，提供干预间在匹配状态/时间上的可控比较，为机制注释提供可解释接口。
- **理论保证**：给出干预信息降低最小预测风险的严格结论及其等于条件均值响应方差的解释，把"为何需要显式干预建模"形式化。
- **数据与训练适配**：针对破坏性测序的条件内熵正则 OT 目标构造、残差方差拟合 β、对照一致性约束；以及面向脉冲/洗脱实验的标记 RNA 生成开关与 scAion-R 恢复形式。
- **多任务统一**：同一框架同时支撑长时程预测、恢复预测、机制分类与干预比较，而非各任务各自建模。

## 6. 局限与展望

- **数据依赖与假设**：
  - 依赖多时间点、多条件的配对式采样设计；条件内 OT 连接是近似，若相邻时间点间隔过大或群体变化剧烈，barycentric 目标可能失真。
  - 显式分解为"类合成/类降解"是有效参数化而非真实生化速率的直接测量，α、γ 的生物学解读需谨慎，命名判别 D 只是对应度的量化而非因果证明。
  - 共享神经场假设所有干预共享同一进展场，若干预根本性改变调控网络拓扑（而非速率），该假设可能不成立。
- **识别性**：
  - 仅用总 RNA 时合成与降解存在简并；论文借标记 RNA 与观察等价性模拟缓解，但真实数据中标记信息常缺失或噪声大。
  - 干预协变量 u_P 用 guide 计数归一化向量表示，对多靶点/剂量/脱靶效应的表达有限。
- **实验覆盖**：
  - 真实数据规模与条件数仍有限（数十条件、数个时间点），向大规模 Perturb-seq（数百至数千干预）与更长时程的外推尚待验证。
  - 主要验证集中于转录组层面，蛋白/表观层面的动力学与干预效应未涉及。
- **计算与工程**：
  - 每区间多步积分 + OT 求解带来计算开销，超大规模细胞数下的可扩展性需进一步优化。
  - 时间嵌入在区间内固定、显式欧拉的步长选择等数值设定对刚性动力学可能不足。
- **展望**：
  - 将算子扩展到多组学（蛋白、染色质可及性）与组合干预（多 guide、剂量–时间曲线）。
  - 结合因果/干预实验设计，主动选择最有信息量的干预与时间点以提升算子识别性。
  - 把 ΔF_P 与下游调控网络推断、靶点发现流程对接，从"预测响应"走向"解释并设计干预"。

## 7. 一句话总结

scAion 把每种遗传干预学成共享细胞动力学上的显式、可复用的状态–时间算子（分别修改类合成与类降解项），在理论上保证干预信息严格降低预测风险，并在发育预测、信号撤除恢复、脉冲标记与机制识别等多类任务上验证了其预测能力与机制可解释性。

（完）
