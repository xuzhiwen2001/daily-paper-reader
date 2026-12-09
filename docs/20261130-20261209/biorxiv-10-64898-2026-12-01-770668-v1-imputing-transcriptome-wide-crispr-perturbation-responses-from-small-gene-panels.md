---
title: Imputing transcriptome-wide CRISPR perturbation responses from small gene panels
title_zh: 利用小型基因组合推断全转录组CRISPR扰动响应
authors: "Tran, T. H. L., Nguyen, T. V., Le, T. V., Nguyen, C. K., Duong-Tran, D."
date: 2026-12-02
pdf: "https://www.biorxiv.org/content/10.64898/2026.12.01.770668v1.full.pdf"
tags: ["query:virtual-cell"]
score: 9.0
evidence: 从小基因面板推断全转录组单细胞CRISPR扰动响应
tldr: 单细胞CRISPR扰动筛选常用小基因面板降低成本，却需预测全转录组响应；跨细胞类型直接迁移参考屏幕又受共调控差异限制。作者在每个扰动中测量800个参考筛选基因，并对约100个面板响应最强扰动做全转录组测序，以校准收缩协方差至新细胞类型。在10种细胞类型13个数据集上，预测与留出重复的一致性中位数达实测重复间的1.05倍，未校准仅0.57，且优于近邻回归、稀疏回归和矩阵补全，复现12/12通路响应。该方案以低成本实现跨细胞类型全转录组扰动响应插补，并在26例免疫治疗患者血液中验证。
source: biorxiv
selection_source: fresh_fetch
motivation: 靶向读出降低单细胞CRISPR筛选成本，但多数基因响应需预测；跨细胞类型参考屏幕因共调控差异而迁移受限。
method: 每扰动测800个参考筛选基因，并对约100个面板响应最强扰动做全转录组测序，校准收缩协方差至新细胞类型。
result: 13个数据集、10种细胞类型中，预测与留出重复一致性中位数达实测重复间1.05倍（未校准0.57），优于近邻回归、稀疏回归和矩阵补全，复现12/12通路响应。
conclusion: 该设计用少量全转录组测序校准小面板，实现跨细胞类型全转录组扰动响应插补，并在26例免疫治疗患者血液中验证。
---

## 摘要
靶向读出使单细胞扰动筛选成本更低，但大多数基因仍需要预测。利用其他细胞类型的参考筛选进行预测存在局限，因为基因共调控在不同细胞类型间存在差异。本文提出的设计中，每次扰动均测量一个基于参考筛选选出的800个基因的组合，并对面板响应最大的约100个扰动进行全转录组测序，以将收缩协方差适配到新细胞类型。在涵盖十种细胞类型的13个测试数据集中，预测谱与留出重复样本的一致性中位数达到两个实测重复样本之间一致性的1.05倍，而未校准时为0.57；并且在每个数据集中均优于最近邻回归、稀疏回归和矩阵补全。预测重现了留出重复样本中检测到的12/12个已发表通路响应。在26名患者免疫治疗前后的血液中，该设计达到1.1，而未校准时为0.2。

## Abstract
Targeted readouts make single-cell perturbation screens cheaper but leave most genes to be predicted. Prediction from reference screens of other cell types is limited because gene co-regulation differs between cell types. In the design presented here, a panel of 800 genes selected on reference screens is measured in every perturbation, and about 100 perturbations with the largest panel response are sequenced across the transcriptome to adapt a shrinkage covariance to the new cell type. In 13 test datasets of ten cell types, the agreement of predicted profiles with a held-out replicate reached a median of 1.05 times that between two measured replicates, compared with 0.57 without calibration, and exceeded nearest-neighbour regression, sparse regression and matrix completion in every dataset. Predictions reproduced 12 of 12 published pathway responses detected in the held-out replicate. In blood of 26 patients before and after immunotherapy, the design reached 1.1, compared with 0.2 without calibration.

---

## 论文详细总结（自动生成）

# 论文总结：Imputing transcriptome-wide CRISPR perturbation responses from small gene panels

## 1. 核心问题与整体含义

- **背景**：单细胞 CRISPR 筛选（Perturb-seq / CRISPRi）将 guide RNA 与细胞全转录组表达谱关联，已用于构建基因组尺度扰动图谱（K562、RPE1、HepG2、Jurkat、HCT116、HEK293T 等，单图谱可达数百万细胞）。但每个细胞都要测全转录组，**测序成本而非细胞捕获成为筛选规模的主要瓶颈**。
- **现实矛盾**：靶向读出（杂交富集、探针面板、Perturb-FISH/MERFISH 等）可将测序成本降低 4–50 倍，但只测几百个基因，**面板外绝大多数基因的扰动响应未被测量**。
- **已有方案的不足**：
  - L1000 的 978 个 landmark 基因是为**跨组织基线表达**选的，不是为扰动响应选的；
  - 空间转录组面板选择方法面向细胞类型/状态保留；
  - 压缩感知、Compressed Perturb-seq、主动学习等方法分别压缩基因轴或扰动轴，或只做分类而不重建未测基因；
  - 现有方法**不报告哪些插补基因/扰动可信**，用户无法区分实测与插补谱。
- **核心问题**：从参考扰动图谱中选出的几百个基因，能插补出多少全转录组扰动响应？在什么测序预算下，靶向面板优于全转录组测序？
- **整体含义**：作者把该问题类比于 GWAS 的**基因型插补**——用参考面板 + 质量分（INFO）插补未测变异。由于扰动响应沿少量共享转录程序变化，参考图谱可充当“参考面板”。研究给出了面板设计、插补、可靠性评分与测序预算的**可操作决策框架**，并发布工具 `perturb-impute`。

## 2. 方法论

### 2.1 核心思想

1. 在参考图谱的扰动响应矩阵上选择“信息量最大、彼此不冗余”的基因组成面板；
2. 在新筛选中只测面板基因，用**岭回归**从参考图谱学到的基因间协方差插补其余基因；
3. 为每个基因给出 **INFO 质量分**、为每个扰动给出 **out-of-reference 分数**，并做逐基因校准与错误符号率估计；
4. 将实测面板基因与插补基因合并为 **hybrid profile**，用于 DE 调用、复合物分组、通路评分。

### 2.2 关键技术细节

- **扰动谱构建**：对每个扰动计算各基因平均表达（CP10K）与对照均值之差，标准误由“将细胞交替分为两半、跨扰动合并估计的零假设方差”给出，得到 z-score。以扰动为单位而非单细胞，避免伪重复导致假阳性膨胀。
- **共享程序**：对未中心化的扰动谱做 PCA，K562 中 **172 个成分**超过 Marchenko–Pastur 噪声边缘（HCT116 170、HEK293T 142），说明响应沿有限共享程序变化。
- **面板选择器**（仅用参考扰动）：
  - **Greedy MMSE**（主方法）：以参考谱信号协方差 \(S = GG^\top/N - I\) 为起点（减去单位测量噪声），每步加入使**全基因剩余方差下降最大**的基因，并更新残差协方差；
  - Pivoted QR：对参考谱矩阵做列主元 QR，取前若干主元；
  - Response variance：取跨扰动 z-score 方差最大的基因；
  - Program modules：对基因在前 160 个程序上的载荷做 k-means，取每个簇中心最近的基因；
  - 基线表达类：对照细胞高变基因（Scanpy seurat_v3）、geneBasis；
  - 对照：L1000 landmark、随机面板。
- **插补**：岭回归。系数由参考谱 Gram 矩阵求得，惩罚项 = 面板块对角线均值的倍数（0.001–10），倍数在**内层 holdout**（用输入半面板基因预测留出半谱）上按平均每扰动相关最大化选择。
- **可靠性评分**：
  - **INFO 分**：基因在内层 holdout 扰动上“插补响应 vs 实测响应”的相关系数，类比基因型插补质量分；
  - **Out-of-reference 分**：\(1 - \|P z_{\text{panel}}\|^2 / \|z_{\text{panel}}\|^2\)，即实测面板谱有多少平方范数落在参考前导程序张成空间之外（程序数 160 或面板规模一半取小）。
- **评估量**：
  - specific response = 投影掉前 10 个参考程序后的谱；
  - denoised profile = 输入半全基因投影到 160 个前导程序；
  - **Recovery** = 插补谱与留出半的 specific 相关 ÷ denoised 全谱与留出半的 specific 相关（=1 表示达到去噪全转录组水平）；
  - responding perturbation：两半 specific 相关 ≥ 0.2。
- **防泄漏交叉验证**：按 CORUM 复合物（≤50 亚基）或 specific 谱相关 >0.4 将扰动分组，同一功能相关扰动不跨折；8,888 个扰动组成 8,305 组、5 折；每折参考中留 10% 组作内层 holdout。
- **DE 与校准**：|z|>4 为 DE（预先固定）；各读出按直接测量的调用数等量调用；统计正确符号比例与相反符号比例；逐基因校准斜率（过原点回归）与误差方差给出 **local false sign rate**。
- **Hybrid profile**：面板基因向“由其他面板基因预测的值”收缩，权重 \(s/(s+1)\)（s 为参考信号方差）；插补基因按绝对值排序。
- **Guide-target prior**（可选）：被敲低靶基因本身及其 TSS 2 kb 内基因的响应无法由面板测得，用参考中同表达十分位 knockdown 的中位 z 替代；该先验把 K562 五折平均 rank correlation 从 0.073 提升到 0.139。
- **测序预算模拟**：对 UMI 做二项稀疏化到 2%–100%；靶向读出把同等 UMI 集中到面板基因并按面板 UMI 归一化；对照为“全转录组投影到 160 程序”（同样享受参考去噪）。另设计 **UMI-cost panel**：greedy 增益除以 \((u_g+10^{-4})^\alpha\)（\(u_g\) 为对照 UMI 占比，α=0.5），并做**噪声加权插补**（把靶向深度下的计数方差加入岭回归对角）。
- **内部参考**：用同屏幕中细胞数 ≥ 中位数的扰动估计程序，供少细胞扰动投影；并做按细胞数收缩 \(w_n = cn/(cn+1)\)。
- **软件**：Rust 实现，支持面板选择、参考模型拟合、插补、投影、INFO/校准/out-of-reference 输出。

## 3. 实验设计

### 3.1 数据集 / 场景

| 用途 | 数据 |
|---|---|
| 主参考 | Replogle K562 全基因组 CRISPRi（9,866 扰动，7,094 基因） |
| 跨细胞系迁移 | RPE1（2,393 扰动）、HepG2（2,393）、Jurkat（2,392）essential-gene 筛选 |
| 预算模拟 | K562 essential-gene 筛选单细胞（310,385 细胞） |
| 真实靶向读出 | 同一 K562 细胞的全转录组 + L1000 landmark 杂交富集配对文库（112,511 细胞，104 靶点，74 可测） |
| 独立图谱复现 | X-Atlas/Orion HCT116（3.41M 细胞）、HEK293T（4.53M 细胞），不同固定/建库协议 |
| 合并参考 | K562 + HCT116 + HEK293T
