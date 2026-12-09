---
title: "FlashCellGemma: Single-Pass Logit Readout and Conformal Calibration for Autoregressive Virtual-Cell Models"
title_zh: FlashCellGemma：面向自回归虚拟细胞模型的单遍 Logit 读出与共形校准
authors: "Rocha-Gomes, J."
date: 2026-12-09
pdf: "https://www.biorxiv.org/content/10.64898/2026.12.06.771728v1.full.pdf"
tags: ["query:virtual-cell"]
score: 10.0
evidence: 基于虚拟细胞模型的扰动响应预测
tldr: CellGemma仅输出稀疏top基因，未生成基因零变化致全基因组排序崩塌；多次rollout昂贵，专用解码器跨深度失效。FlashCellGemma以免训练两次KV缓存前向替代采样，配轻量解码器与Mondrian-CRC校准。在200个训练不相交条件上，全基因组ROC-AUC由0.448升至0.651，获最高1400倍加速且峰值显存7.39 GiB；将全基因组读出与不确定性校准带到消费级8 GB GPU，但细微化学筛选灵敏度有限。
source: biorxiv
selection_source: fresh_fetch
motivation: 自回归模型CellGemma仅输出稀疏top基因，未生成基因零变化致全基因组排序崩塌；10次rollout昂贵，专用解码器跨测序深度失效。
method: 以免训练Flash-2P在上下调门控做两次KV缓存前向并剪枝18层，配轻量UnifiedAssayDecoder与全基因Mondrian-CRC校准。
result: "未见全基因组ROC-AUC由0.448升至0.651，获最高1400倍加速、峰值显存7.39 GiB，Top-100真DEG覆盖95.82%。"
conclusion: 该框架把全基因组扰动读出与不确定性校准带到消费级8 GB GPU，但细微化学筛选灵敏度仍有限，需改进。
---

## 摘要
诸如 CellGemma 的自回归转录组基础模型将扰动响应预测转化为在单 token 基因词表上的文本生成，但面临三部分结构性瓶颈：仅生成稀疏的 top 基因列表会将约 19,000 个未生成基因的变化精确赋为零，导致全局排序指标崩塌（在未见 Tahoe 扰动上 ROC-AUC 为 0.493）；对 1,024–8,192 个 token 进行 10 次随机 rollout 采样会使每个条件的计算量增至约 3e14 FLOPs；以及 13 个孤立的数据集特定解码器在不同测序深度下失效（R^2 <= -2.0）。我们提出 FlashCellGemma，一个无需训练的推理、解码与不确定性框架，在 200 个与训练不相交的条件上评估（72 个校准条件和 128 个测试条件，与完整 10-rollout 生成配对 = 1,280 条序列），将跨 Tahoe A549、Replogle K562/RPE1 和 Norman CRISPRa 的 84 个严格未见零样本活跃扰动，与 12 个语料内 SciPlex 3 检测参考药物和 32 个真实零 DEG 惰性对照区分开。首先，用在上调和下调方向门处的两次 KV 缓存前向传播替代自回归采样（Flash-2P），去除冗余的基因间 tokenizer 间隔符，将 Gemma 4 的 6.07 GB 逐层嵌入表固定在主机 RAM 中，并剪枝 18 个 KV 共享的上层，在未见面板上实现 741.1 倍至 1,400.4 倍的挂钟时间加速（未压缩 1.63 s；压缩后 0.86 s，对比 10 细胞批处理 1,209.38 s / 顺序 10-rollout AR 946.87 s），且在消费级 8 GB 显卡上峰值 GPU 显存为 7.39 GiB。纯两遍 logits 将未见全基因组 ROC-AUC 从 0.448 [0.435, 0.461]（AR Wilcoxon）恢复到 0.651 [0.625, 0.676]（Delta = +0.203，W = 32.0，p = 5.37e-15），并在加入 0.25 先验秩混合后达到 0.667 [0.640, 0.693]（全部 96 个活跃测试筛选中为 0.655 和 0.669），与 10-rollout PR-AUC 相当（0.389 vs. 0.397，p = 0.354），并超过 1-rollout Pearson Delta（0.274 vs. 0.260，p = 1.03e-2）。其次，一个仅含 22,982 个参数的 UnifiedAssayDecoder（比 34,047 个原生参数小 1.48 倍）以连续基线离散度和文库深度为条件，在 240 个留出 .h5ad 图谱上优于无条件迁移（Delta R^2_DEG = +0.301，相对于合并无协变量，p = 1.75e-4；相对于同模态迁移为 +0.438，p = 2.61e-7）。第三，全基因 Mondrian 共形风险控制（Mondrian-CRC）在 90% 名义目标下达到 95.82% 的经验 Top-100 真 DEG 覆盖率（全基因 99.93%）（相比之下，合并拆分共形为 35.94%，10-rollout 高斯区间为 12.50%），而分层单遍 logit 集中度可将活跃 K562 基因敲低与真实惰性扰动区分开（ROC-AUC = 0.7232，PR-AUC = 0.8475，对比 10-rollout Z 分数的 0.5357），但在细微 A549 化学筛选中表现出较低敏感性（SciPlex AUC = 0.1667 vs. 0.6667）。

## Abstract
Autoregressive transcriptomic foundation models such as CellGemma cast perturbation response prediction as text generation over single-token gene vocabularies, yet face a three-part structural bottleneck: generating only a sparse list of top genes assigns exact zero change to ~19,000 ungenerated genes, collapsing broad ranking metrics (0.493 ROC-AUC on unseen Tahoe perturbations); sampling 10 stochastic rollouts of 1,024-8,192 tokens multiplies compute to ~3e14 FLOPs per condition; and 13 isolated dataset-specific decoders fail across sequencing depths (R^2 <= -2.0). We introduce FlashCellGemma, a training-free inference, decoding, and uncertainty framework evaluated across 200 training-disjoint conditions (72 calibration and 128 test conditions paired against full 10-rollout generation = 1,280 sequences), separating 84 strictly unseen zero-shot active perturbations across Tahoe A549, Replogle K562/RPE1, and Norman CRISPRa from 12 in-corpus SciPlex 3 assay-reference drugs and 32 real zero-DEG inert controls. First, replacing autoregressive sampling with two KV-cached forward passes at the up- and down-regulated directional gates (Flash-2P), stripping redundant inter-gene tokenizer spacers, pinning Gemma 4's 6.07 GB per-layer embedding table in host RAM, and pruning 18 KV-shared upper layers yields a 741.1x to 1,400.4x wall-clock speedup on the unseen panel (1.63 s uncompacted; 0.86 s compacted vs. 1,209.38 s 10-cell batched / 946.87 s sequential 10-rollout AR) inside 7.39 GiB peak GPU VRAM on a consumer 8 GB card. Pure two-pass logits restore unseen genome-wide ROC-AUC from 0.448 [0.435, 0.461] (AR Wilcoxon) to 0.651 [0.625, 0.676] (Delta = +0.203, W = 32.0, p = 5.37e-15) and 0.667 [0.640, 0.693] with 0.25 prior rank blending (0.655 and 0.669 across all 96 active test screens), matching 10-rollout PR-AUC (0.389 vs. 0.397, p = 0.354) and exceeding 1-rollout Pearson Delta (0.274 vs. 0.260, p = 1.03e-2). Second, a single 22,982-parameter UnifiedAssayDecoder (1.48x smaller than 34,047 native parameters) conditioned on continuous baseline dispersion and library depth outperforms unconditioned transfer across 240 held-out .h5ad profiles (Delta R^2_DEG = +0.301 vs. pooled no-covariates, p = 1.75e-4; +0.438 vs. same-modality transfer, p = 2.61e-7). Third, full-gene Mondrian Conformal Risk Control (Mondrian-CRC) achieves 95.82% empirical Top-100 true DEG coverage (99.93% all-gene) at a 90% nominal target (compared with 35.94% for pooled split conformal and 12.50% for 10-rollout Gaussian intervals), while stratified single-pass logit concentration separates active K562 genetic knockdowns from true inert perturbations (ROC-AUC = 0.7232, PR-AUC = 0.8475 vs. 0.5357 for 10-rollout Z-scores) while showing lower sensitivity on subtle A549 chemical screens (SciPlex AUC = 0.1667 vs. 0.6667).

---

## 论文详细总结（自动生成）

# FlashCellGemma 论文结构化总结

## 1. 核心问题与整体含义（研究动机与背景）

- **研究对象**：以 CellGemma 为代表的自回归转录组基础模型（虚拟细胞模型），将扰动响应预测建模为在单 token 基因词表上的文本生成。
- **三大结构性瓶颈**：
  - **全基因组排序崩塌**：模型仅生成稀疏的 top 基因列表，约 19,000 个未生成基因被赋为精确零变化，形成巨大并列块，导致 Wilcoxon 等全局排序指标崩塌（未见 Tahoe 扰动 ROC-AUC 仅 0.493，接近随机）。
  - **多 rollout 采样昂贵且冗余**：每条件需 10 次随机 rollout、1,024–8,192 token，计算量约 3×10¹⁴ FLOPs；tokenizer 在几乎每个基因名前插入独立空白 spacer token，使提示长度近乎翻倍。
  - **解码器脆弱、不确定性过度自信**：13 个数据集专用 MLP 解码器在跨测序深度迁移时出现负迁移（R² ≤ −2.0）；10-rollout 高斯区间对 Top-100 真 DEG 的覆盖率仅约 12.5%。
- **整体含义**：作者主张 CellGemma 在广谱基准上的失败主要源于**解码与评估瓶颈**，而非模型内部完全缺乏信号；目标是在**不修改预训练权重**的前提下，同时解决推理延迟、排序崩塌、跨 assay 解码与有限样本不确定性量化四个问题。

## 2. 方法论：核心思想与关键技术

- **总体思想**：利用 Gemma 4 E4B 词表中 20,044 个人类基因均为单 token 的结构特性，用**两次 KV 缓存前向传播**直接读出全转录组 logits，替代自回归采样，并配套轻量统一解码器与共形校准。
- **Flash-2P 两遍有符号 Logit 读出**：
  - **Pass 1（+ 方向门）**：在 `Target:` 后追加 `+`，绕过 `final_logit_softcapping=30.0`，读取原始线性 logits，得到上调分支概率。
  - **Pass 2（− 条件门）**：以 Pass 1 预测的 top 上调基因为条件，追加 `'_-'`，读取下调分支 logits，防止朴素单遍探测的排序崩塌。
  - **融合**：两分支贝叶斯混合得到 `q_g = w₊P(g|prompt,'+') + w₋P(g|prompt,g⁺₁,'-')`，再以 Plackett–Luce 秩分数 `S_g = log(q_g+ε)` 排序；可选控制均值先验混合 `S_g(β)=(1−β)Z(S_g)+βZ(|Δg|)`，默认 β=0。
- **Token 空白压缩**：所有 19,881 个扩展 HGNC token 的 SentencePiece 设为 `lstrip:false`，去除基因间 spacer token（ID 236743），提示从 4,465 降至 2,467 token（约 1.89× prefill 加速），且不改变基因 token 身份。
- **8 GB 消费级 GPU 执行优化**：
  - 将 6.07 GB 的 `embed_tokens_per_layer` 表固定在主机 RAM，仅流式读取索引向量（21.5 KB/token，O(L) 传输）。
  - `logits_to_keep=1` 使完整序列状态只经过 0–23 层，跳过 18 个 KV 共享上层。
  - 4-bit NF4 双量化，GPU 权重仅 3.26 GiB，峰值显存 7.39 GiB。
- **UnifiedAssayDecoder（统一 assay 条件化解码器）**：
  - 单模型 22,982 参数（比 13 个原生 MLP 合计 34,047 参数小 1.48×），替换全部数据集专用解码器。
  - 每基因 18 维特征（10 个尺度不变描述符 + 8 维任务 one-hot），经 FiLM 超网络（7→32→385）以 7 个连续 assay 物理协变量（文库深度、基线零比例、基线离散度、先验位移离散度、逆变异系数、q95/σ 等）调制。
  - 物理残差缩放与非负约束 `x̂_post = max(0, x_base + δ̂_g)`。
- **全基因 Mondrian 共形风险控制（Mondrian-CRC）**：
  - 使用完整表达基因 ragged 数组（零子采样），floor=0.02 异方差噪声尺度，12 个可观测秩分箱。
  - 采用固定先验单调分箱乘数（1.35 至 0.85，不拟合校准真值），在扰动级 Top-100 真 DEG 误覆盖损失 `L_i(λ)∈[0,1]` 上求解共形风险控制。
  - 配套 **Mondrian-Obs** 与**匹配零校准**（对均匀基因概率的 KL 散度，用 24 个细胞系/剂量匹配的真实零 DEG 惰性对照标准化；最小共形 p 值 = 1/(n_null+1) = 0.07692）。

## 3. 实验设计：数据集、Benchmark 与对比方法

- **评估划分（200 个训练不相交条件）**：
  - 72 个校准条件：24 化学活性、12 化学惰性、24 遗传活性、12 遗传惰性。
  - 128 个测试条件：48 化学活性（36 个未见 Tahoe-100M A549 药物 + 12 个 SciPlex 3 A549 参考药物）、16 化学惰性、48 遗传活性（20 Replogle K562 + 20 RPE1 + 8 Norman 双基因）、16 遗传惰性。
  - 严格未见零样本面板：**84 个活跃扰动**；全部活跃测试筛：**96 个**。
- **数据集/场景**：Tahoe-100M A549、SciPlex 3、Replogle K562/RPE1、Norman CRISPRa、L1000、VCC、EmeraldBay、TISCH2、Dong、Parse、HepG2、Jurkat 等 13 个平台/检测。
- **Benchmark**：扩展 PIE 扰动泛化基准；划分检查确认校准/测试/SFT 之间无化合物 SMILES 或基因重叠。
- **对比方法**：
  - **排序/相关性**：CellGemma AR M=10（Wilcoxon / Mean LFC）、AR M=1、零计算 Mean-Shift 先验基线、Flash-1P、Flash-2P softcapped、Flash-2P+lstrip（500/1,000 源基因）、纯 Flash-2P（β=0）、混合 β=0.25。
  - **解码器**：Naive Cross-Assay、Same-Modality、Pooled No-Covariates、Native 域内、Unified LODO（留一数据集）、Unified LPO（留一平台）。
  - **校准**：Pooled split conformal、AR M=10 高斯区间、Mondrian-Obs、Mondrian-CRC。
  - **命中发现**：Flash logit 集中度 vs. 10-rollout Eq. M.15 Z 分数。
- **统计方法**：双侧配对 Wilcoxon 符号秩检验、Benjamini–Hochberg FDR 校正、1,000 次 bootstrap 95% CI；128 个测试条件均与完整 10-rollout 生成配对（共 1,280 条序列）。

## 4. 资源与算力

- **GPU**：单张消费级 **8 GB RTX 5060 Laptop GPU**。
- **显存**：峰值 GPU VRAM **7.39 GiB**；4-bit NF4 量化权重 3.26 GiB；主机 RAM 31.6 GB 用于固定 6.07 GB PLE 表。
- **推理延迟**：未见面板上 1.63 s（未压缩）/ 0.86 s（压缩后）每条件，对比 10-rollout AR 的 946.87 s（顺序）/ 1,209.38 s（10 细胞批处理）。
- **训练时长**：论文为**免训练推理框架**，未报告模型预训练或解码器训练的 GPU 数量与时长；UnifiedAssayDecoder 的具体训练成本亦未明确说明。

## 5. 实验数量与充分性

- **实验规模**：
  - 200 个条件的主评估；84 个严格未见零样本 + 96 个活跃筛选的排序/相关性/延迟对比。
  - 消融实验：Flash-1P vs. Flash-2P、softcap 绕过、lstrip 压缩、源基因数（500/1,000）、β 混合（0/0.25）。
  - 解码器：Part A 13 域教师蒸馏（520 个探针 profile）+ Part B 240 个真实 held-out `.h5ad` 条件（6 个数据集）。
  - 校准：7 个名义覆盖率水平（0.50–0.99）× 多种方法。
  - 命中发现：K562 n=44、A549 SciPlex n=28、全部 A549 n=64、合并 n=108。
- **充分性**：整体较充分，覆盖排序、幅度、校准、命中发现四个层面，并做了组件消融与跨平台迁移。
