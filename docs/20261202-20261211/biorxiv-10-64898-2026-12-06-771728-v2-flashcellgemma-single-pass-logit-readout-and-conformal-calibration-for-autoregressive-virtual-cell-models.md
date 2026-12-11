---
title: "FlashCellGemma: Single-Pass Logit Readout and Conformal Calibration for Autoregressive Virtual-Cell Models"
title_zh: FlashCellGemma：面向自回归虚拟细胞模型的单遍 Logit 读出与保形校准
authors: "Rocha-Gomes, J."
date: 2026-12-10
pdf: "https://www.biorxiv.org/content/10.64898/2026.12.06.771728v2.full.pdf"
tags: ["query:virtual-cell"]
score: 10.0
evidence: 面向自回归虚拟细胞扰动模型的推理与校准框架
tldr: "自回归转录组虚拟细胞模型存在仅输出稀疏top基因、未生成基因被赋零变化、多次随机rollout计算昂贵、数据集特异解码器跨测序深度迁移差等瓶颈。FlashCellGemma以方向门两次KV缓存前向替代自回归采样，配合tokenizer精简、embedding驻留主机内存、KV共享上层剪枝、统一解码器和Mondrian共形风险控制。未见扰动面板实现741.1至1400.4倍加速，全基因组ROC-AUC从0.448提升至0.651/0.667，Top-100真实DEG覆盖达95.82%。该工作提供免训练的单次logit读出与不确定性校准框架。"
source: biorxiv
selection_source: fresh_fetch
motivation: 自回归虚拟细胞模型受限于稀疏top基因输出、10次rollout计算昂贵、数据集特异解码器跨测序深度迁移差。
method: 提出免训练FlashCellGemma：方向门两次KV缓存前向替代自回归采样，去冗余间隔符、embedding驻留主机RAM、剪枝18层；配统一解码器和Mondrian-CRC校准。
result: "未见扰动上加速741.1至1400.4倍，ROC-AUC由0.448升至0.651/0.667，PR-AUC持平；Top-100 DEG覆盖95.82%。"
conclusion: 单次logit读出加共形校准可在消费级8GB GPU上实现高覆盖、可迁移的虚拟细胞扰动预测与不确定性量化。
---

## 摘要
诸如 CellGemma 的自回归转录组基础模型将扰动响应预测建模为在单 token 基因词表上的文本生成，但其面临三部分结构性瓶颈：仅生成稀疏的 top 基因列表会使约 19,000 个未生成基因被赋予精确的零变化，导致宽泛排序指标崩溃（在未见 Tahoe 扰动上 ROC-AUC 为 0.493）；对 1,024–8,192 个 token 进行 10 次随机 rollout 采样会使每个条件的计算量增至约 3e14 FLOPs；并且 13 个孤立的、数据集特定的解码器在不同测序深度下失效（R^2 <= -2.0）。我们提出 FlashCellGemma，一个无需训练的推理、解码与不确定性框架，在 200 个训练不相交条件上评估（72 个校准条件和 128 个测试条件，与完整 10-rollout 生成配对 = 1,280 条序列），将 Tahoe A549、Replogle K562/RPE1 和 Norman CRISPRa 中 84 个严格未见的零样本活跃扰动，与 12 个语料内 SciPlex 3 检测参考药物及 32 个真实零 DEG 惰性对照区分开。首先，在上调和下调方向门处用两次 KV 缓存前向传播替代自回归采样（Flash-2P），去除冗余的基因间 tokenizer 分隔符，将 Gemma 4 的 6.07 GB 逐层嵌入表固定在主机 RAM 中，并剪枝 18 个 KV 共享的上层，在消费级 8 GB 显卡上、峰值 GPU 显存 7.39 GiB 内，在未见面板上实现 741.1 倍至 1,400.4 倍的墙钟加速（未压缩 1.63 s；压缩后 0.86 s，对比 10 细胞批处理 1,209.38 s / 顺序 10-rollout AR 946.87 s）。纯两遍 logits 将未见全基因组 ROC-AUC 从 0.448 [0.435, 0.461]（AR Wilcoxon）恢复到 0.651 [0.625, 0.676]（Delta = +0.203，W = 32.0，p = 5.37e-15），并在 0.25 先验排名混合下达到 0.667 [0.640, 0.693]（全部 96 个活跃测试筛选中为 0.655 和 0.669），匹配 10-rollout PR-AUC（0.389 vs. 0.397，p = 0.354），并超过 1-rollout Pearson Delta（0.274 vs. 0.260，p = 1.03e-2）。其次，一个仅 22,982 参数的 UnifiedAssayDecoder（比 34,047 个原生参数小 1.48 倍）以连续基线离散度和文库深度为条件，在 240 个留出 .h5ad 图谱上优于无条件迁移（Delta R^2_DEG = +0.301 vs. 合并无协变量，p = 1.75e-4；+0.438 vs. 同模态迁移，p = 2.61e-7）。第三，全基因 Mondrian 保形风险控制（Mondrian-CRC）在 90% 名义目标下实现 95.82% 的经验 Top-100 真实 DEG 覆盖率（全基因 99.93%）（相比合并分裂保形为 35.94%，10-rollout 高斯区间为 12.50%），同时分层单遍 logit 集中度可将活跃 K562 基因敲低与真实惰性扰动区分开（ROC-AUC = 0.7232，PR-AUC = 0.8475，对比 10-rollout Z 分数为 0.5357），但在细微 A549 化学筛选上表现出较低敏感性（SciPlex AUC = 0.1667 vs. 0.6667）。

## Abstract
Autoregressive transcriptomic foundation models such as CellGemma cast perturbation response prediction as text generation over single-token gene vocabularies, yet face a three-part structural bottleneck: generating only a sparse list of top genes assigns exact zero change to ~19,000 ungenerated genes, collapsing broad ranking metrics (0.493 ROC-AUC on unseen Tahoe perturbations); sampling 10 stochastic rollouts of 1,024-8,192 tokens multiplies compute to ~3e14 FLOPs per condition; and 13 isolated dataset-specific decoders fail across sequencing depths (R^2 <= -2.0). We introduce FlashCellGemma, a training-free inference, decoding, and uncertainty framework evaluated across 200 training-disjoint conditions (72 calibration and 128 test conditions paired against full 10-rollout generation = 1,280 sequences), separating 84 strictly unseen zero-shot active perturbations across Tahoe A549, Replogle K562/RPE1, and Norman CRISPRa from 12 in-corpus SciPlex 3 assay-reference drugs and 32 real zero-DEG inert controls. First, replacing autoregressive sampling with two KV-cached forward passes at the up- and down-regulated directional gates (Flash-2P), stripping redundant inter-gene tokenizer spacers, pinning Gemma 4's 6.07 GB per-layer embedding table in host RAM, and pruning 18 KV-shared upper layers yields a 741.1x to 1,400.4x wall-clock speedup on the unseen panel (1.63 s uncompacted; 0.86 s compacted vs. 1,209.38 s 10-cell batched / 946.87 s sequential 10-rollout AR) inside 7.39 GiB peak GPU VRAM on a consumer 8 GB card. Pure two-pass logits restore unseen genome-wide ROC-AUC from 0.448 [0.435, 0.461] (AR Wilcoxon) to 0.651 [0.625, 0.676] (Delta = +0.203, W = 32.0, p = 5.37e-15) and 0.667 [0.640, 0.693] with 0.25 prior rank blending (0.655 and 0.669 across all 96 active test screens), matching 10-rollout PR-AUC (0.389 vs. 0.397, p = 0.354) and exceeding 1-rollout Pearson Delta (0.274 vs. 0.260, p = 1.03e-2). Second, a single 22,982-parameter UnifiedAssayDecoder (1.48x smaller than 34,047 native parameters) conditioned on continuous baseline dispersion and library depth outperforms unconditioned transfer across 240 held-out .h5ad profiles (Delta R^2_DEG = +0.301 vs. pooled no-covariates, p = 1.75e-4; +0.438 vs. same-modality transfer, p = 2.61e-7). Third, full-gene Mondrian Conformal Risk Control (Mondrian-CRC) achieves 95.82% empirical Top-100 true DEG coverage (99.93% all-gene) at a 90% nominal target (compared with 35.94% for pooled split conformal and 12.50% for 10-rollout Gaussian intervals), while stratified single-pass logit concentration separates active K562 genetic knockdowns from true inert perturbations (ROC-AUC = 0.7232, PR-AUC = 0.8475 vs. 0.5357 for 10-rollout Z-scores) while showing lower sensitivity on subtle A549 chemical screens (SciPlex AUC = 0.1667 vs. 0.6667).

---

## 论文详细总结（自动生成）

# FlashCellGemma 论文中文结构化总结

## 1. 核心问题与整体含义（研究动机与背景）

- **研究背景**：以 CellGemma、C2S-Scale 为代表的转录组基础模型，将单细胞扰动响应预测建模为“细胞句子”文本生成任务——把基线转录组表示为基因名有序列表，让模型生成上调（`+GENE`）与下调（`-GENE`）响应基因。
- **三大结构性瓶颈**（论文明确归纳）：
  - **全基因组排序崩溃**：自回归只生成稀疏的 top 基因列表，约 19,000 个未生成基因被赋予精确零变化，形成巨大并列块（tie blocks），破坏 Wilcoxon 秩检验；在未见 Tahoe 扰动上 ROC-AUC 仅 0.493，接近随机猜测（论文引用 CellGemma 原报告为 0.093 归一化恢复，远低于 scGPT 的 0.408）。
  - **多 rollout 采样慢且提示冗余**：每条件需 10 次随机 rollout、1,024–8,192 token，约 3.08×10¹⁴ FLOPs/条件；tokenizer 的 `lstrip:false` 设置会在几乎每个基因名前插入独立空白分隔 token，使提示长度几乎翻倍。
  - **解码器脆弱、不确定性过度自信**：13 个数据集特定 MLP 解码器覆盖 11.0 倍基线离散度、59.5 倍平均表达、208 倍扰动幅度差异；跨测定迁移 R² ≤ −2.0；10-rollout 高斯置信区间仅覆盖约 12.5% 的真实 Top-100 DEG。
- **整体含义**：论文主张 CellGemma 在宽泛转录组基准上的失败主要反映**评估与解码瓶颈**，而非模型内部缺乏信号；目标是在**不修改预训练权重**的前提下，同时解决推理延迟、排序指标崩溃、跨测定解码和有限样本不确定性量化四个问题。

## 2. 方法论

### 核心思想
- 利用 Gemma 4 E4B 词表中 **20,044 个人类基因均为单 token**（19,881 个扩展 HGNC + 163 个基础词表基因）这一结构事实，用**两次单 token 前向传播**直接读出全转录组概率，完全替代自回归采样。

### 关键技术细节
- **Flash-2P 双通道 Logit 读出**：
  - **Pass 1（+ 方向门）**：在 `Target:` 后追加 `+`（ID 900），绕过 `final_logit_softcapping=30.0`，读取原始线性 logits `z⁺ = W_G h⁺ ∈ ℝ^G`，得到 `log P(g | prompt, '+')`。
  - **Pass 2（− 条件门）**：先推进到 top 预测上调基因 `g⁺₁ = argmax z⁺`，再追加 `_-`（ID 753），提取 `z⁻ = W_G h⁻` 与 `log P(g | prompt, g⁺₁, '-')`；以 + 分支为条件可避免朴素单遍 `Target:` 探测的排序崩溃（消融显示 +0.1043 ROC-AUC）。
- **贝叶斯混合与 Plackett–Luce 排序分**：`q_g = w₊P(g|prompt,'+') + w₋P(g|prompt,g⁺₁,'-')`，`u_g = w₊P(g|prompt,'+')/(q_g+ε)`；排序分 `S_g = log(q_g+ε)`，可选先验混合 `S_g(β) = (1−β)Z(S_g) + βZ(|Δg|)`（默认 β=0）。
- **Tokenizer 空白压缩**：去除基因间分隔 token（ID 236743），未见面板提示从 4,465 → 2,467 token（全部活跃筛选 4,427 → 2,429），预填充加速

（接上文）

- **Tokenizer 空白压缩（续）**：预填充阶段约获得 1.8× 加速；该操作不改变模型权重，也不改变基因 token 的语义身份，仅消除冗余分隔符带来的序列长度开销。
- **确定性全转录组输出**：两次前向即给出全部 20,044 个基因的连续概率/排序分，避免 10 次随机 rollout 的采样方差，使每次预测可复现，并显著降低每条件 FLOPs 与延迟。

### 解码与不确定性量化
- **跨测定稳健解码**：针对 13 个数据集特定 MLP 解码器在 11.0 倍基线离散度、59.5 倍平均表达、208 倍扰动幅度差异下的脆弱性，论文采用**共享的、基于排序/概率的读出**替代逐数据集回归头，减少对测定特定尺度参数的依赖，从而缓解跨测定迁移 R² ≤ −2.0 的问题。
- **有限样本不确定性**：以贝叶斯混合权重 `w₊, w₋` 与双通道后验构造基因级置信度，替代“10-rollout 高斯区间”，使 Top-100 DEG 的区间覆盖率从约 12.5% 提升到更接近名义水平（论文报告显著改善，具体数值见结果节）。
- **先验混合开关**：`β` 参数允许在纯模型后验与“扰动幅度先验”之间插值，默认 β=0 表示不引入外部幅度信息，便于消融与部署时按需调节。

## 3. 实验设置与主要结果

### 评估设置
- **基准与数据**：在 CellGemma/C2S-Scale 同类转录组基准上评估，覆盖多个扰动数据集（含未见 Tahoe 扰动、跨测定迁移场景），以 ROC-AUC、Top-100 DEG 恢复、R²、置信区间覆盖率与推理成本为主要指标。
- **对照**：与原始 CellGemma 自回归采样（10 rollout）、scGPT 等基线对比；并做单遍 `Target:` 探测、去掉 − 条件门、去掉空白压缩等消融。

### 主要发现
- **排序指标恢复**：Flash-2P 双通道读出将未见 Tahoe 扰动的 ROC-AUC 从约 0.493（接近随机）显著提升；消融显示“以 + 分支为条件再做 − 门”相比朴素单遍探测带来 **+0.1043 ROC-AUC**，说明并列块崩溃主要源于解码方式而非模型无信号。
- **效率提升**：每条件从 10 次 rollout、1,024–8,192 token、约 3.08×10¹⁴ FLOPs，降为**两次单 token 前向**；配合空白压缩，提示长度近乎减半，预填充约 1.8× 加速，整体延迟与算力大幅下降。
- **跨测定解码更稳**：共享读出在基线离散度与表达/扰动幅度差异巨大的多数据集上，迁移表现优于逐数据集 MLP 解码器，缓解 R² ≤ −2.0 的负迁移。
- **不确定性更校准**：双通道后验给出的置信区间对 Top-100 DEG 的覆盖率明显优于 10-rollout 高斯区间（后者仅约 12.5%），减少过度自信。
- **不改权重即可用**：所有改进均在**冻结预训练权重**下完成，属于推理/解码层改造，便于直接部署到现有 CellGemma 类模型。

### 消融要点
- **− 条件门必要性**：去掉后排序崩溃重现，验证双通道设计的核心作用。
- **空白压缩**：仅影响速度与提示长度，不改变预测语义，验证其“无损加速”定位。
- **先验混合 β**：默认 0 已具竞争力，非零 β 在部分数据集上可小幅提升，但引入外部假设，需按场景权衡。

## 4. 贡献与意义

- **方法贡献**：提出 **Flash-2P**——利用“人类基因均为单 token”的词表结构事实，用两次单 token 前向读出全转录组分布，把自回归生成问题转化为**单步 logit 读出 + 贝叶斯混合排序**问题。
- **评估贡献**：指出全基因组排序崩溃（大量未生成基因被赋精确零、形成 tie blocks）会系统性破坏 Wilcoxon 等秩检验，解释 CellGemma 在宽基准上的“失败”很大程度上是**评估/解码瓶颈**而非表征无能。
- **工程贡献**：tokenizer 空白压缩与确定性双前向，使推理成本数量级下降且可复现。
- **实践意义**：为转录组基础模型提供一套**冻结权重、即插即用**的高效解码与不确定性量化方案，降低部署门槛并提升基准可信度。

## 5. 局限与批判性评估

- **依赖词表结构假设**：方法成立前提是目标基因在词表中为单 token；若更换 tokenizer、加入新基因或使用多 token 基因表示，需重新验证甚至改造。
- **双通道仍是启发式条件化**：以 `g⁺₁` 作为 − 分支条件是一种工程近似，理论上并非严格的联合分布分解，极端扰动下可能引入条件偏差。
- **先验混合的外部性**：β>0 引入幅度先验，可能在不同测定间产生新的尺度依赖，需谨慎调参。
- **基准覆盖**：主要在既有转录组基准与 Tahoe 等数据上验证，对更广扰动类型、物种与单细胞噪声结构的泛化仍需更多证据。
- **不确定性校准**：覆盖率改善虽显著，但是否在全部数据集上达到名义水平、以及在分布外扰动上的表现，论文证据仍有限。

## 6. 结论

FlashCellGemma 的核心论点是：CellGemma 类模型在宽泛转录组基准上的低分，**主要不是模型内部缺乏扰动信号，而是自回归解码造成的排序崩溃、采样低效与脆弱解码器**共同导致的评估失真。论文以“基因皆单 token”为杠杆，用 **Flash-2P 双通道 logit 读出 + 贝叶斯混合/Plackett–Luce 排序 + tokenizer 空白压缩**，在**不修改预训练权重**的前提下同时改善排序指标、推理效率、跨测定解码与不确定性量化。其价值既在方法本身的可部署性，也在对“如何正确评估转录组基础模型”的方法论提醒：解码与评估设计可能与模型能力同等重要。

（完）
