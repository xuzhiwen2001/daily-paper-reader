---
title: "LeukoFlux: Zero-Shot Perturbation Modeling for Drug Sensitivity and CAR-T Priming in AML"
title_zh: LeukoFlux：用于AML药物敏感性和CAR-T预激活的零样本扰动建模
authors: "Bayindir, Y."
date: 2026-12-11
pdf: "https://www.biorxiv.org/content/10.64898/2026.12.09.772087v1.full.pdf"
tags: ["query:virtual-cell"]
score: 9.0
evidence: 面向药物敏感性与CAR-T预处理的零样本单细胞扰动基础模型
tldr: AML遗传异质性与抗原密度波动导致CAR-T/ADC易复发，亟需可迁移的扰动预测工具。LeukoFlux以自回归转录基础模型CellGemma-E4B和校准连续表达解码器实现零样本扰动建模，并迁移至原代患者转录组。在BeatAML 2.0中，其预测的白血病特征逆转可分层venetoclax、sorafenib等药物敏感性，且对阴性对照保持校准。进一步筛选233种FDA药物，优先出低毒免疫致敏的BTK/HDAC抑制剂及基因型选择性抗原诱导剂。
source: biorxiv
selection_source: fresh_fetch
motivation: AML抗原密度异质和复发限制CAR-T/ADC持久疗效，而单细胞扰动基础模型能否零样本迁移至原代患者仍不明确。
method: 基于CellGemma-E4B与校准连续表达解码器构建LeukoFlux，在Perturb-seq基准验证后零样本投射BeatAML原代RNA-seq并虚拟筛选药物。
result: 预测特征逆转可分层venetoclax与sorafenib敏感性（NPM1突变r=-0.72），阴性对照无关联；233药筛选优先出低毒BTK/HDAC抑制剂及抗原诱导剂。
conclusion: LeukoFlux证明扰动基础模型可零样本服务原代AML药物敏感性预测与CAR-T/ADC抗原致敏策略筛选，为免疫治疗联合用药提供计算依据。
paper_media_checked: true
reading_section: deep
---

## 摘要
急性髓系白血病（AML）表现出广泛的遗传异质性，并因细胞表面抗原密度可变而频繁复发，限制了嵌合抗原受体T细胞（CAR-T）和抗体偶联药物（ADC）疗法的持久性。尽管单细胞扰动基础模型能够捕捉永生化细胞系中的基因调控响应，但其向原代患者转录组和合理的免疫治疗预激活的零样本迁移能力仍很大程度上尚未确立。我们提出LeukoFlux，一个零样本计算框架，构建于自回归转录基础模型CellGemma-E4B和经log(1 + CP10K)校准的连续表达解码器之上。我们首先在两级单细胞Perturb-seq层级上对转录残差预测进行基准测试，确立了在K562细胞中的谱系内髓系准确性和向多能H1人胚胎干细胞的跨谱系泛化能力。将该框架零样本投射到BeatAML 2.0队列（n = 707）的原代患者RNA-seq图谱上，预测的白血病特征逆转可对临床活性药物的离体药物敏感性（AUC）进行分层，包括venetoclax（r = -0.49，p = 0.030，在NPM1突变原始细胞中增强至r = -0.72）和sorafenib（r = -0.37；合并标准化r = -0.42，p = 0.0042），同时在无活性AML对照palbociclib上保持零校准（r = 0.03，p = 0.90）。最后，我们在五种经分位数校准的髓系背景（K562、bulk BeatAML参考、TP53突变、FLT3-ITD和NPM1突变；1,165次模拟）中筛选了233种FDA批准的抗肿瘤和表观遗传化合物，以识别CD33、IL3RA（CD123）、CLEC12A和FLT3的选择性诱导剂，并针对管家基因扰动和急性细胞毒性施加惩罚。LeukoFlux优先筛选出低毒性免疫预激活BTK抑制剂（tirabrutinib、ibrutinib）、pan-HDAC抑制剂belinostat，以及基因型选择性抗原诱导剂，包括rucaparib（IL3RA log2FC = +0.022）和trifarotene，并通过预排序基因集富集分析证实，在不同敏感性截断值下趋化因子和干扰素-γ信号通路均得到稳健激活（FDR < 0.05）。

## Abstract
Acute myeloid leukemia (AML) exhibits extensive genetic heterogeneity and frequent relapse driven by variable cell-surface antigen density, limiting the durability of chimeric antigen receptor T-cell (CAR-T) and antibody-drug conjugate (ADC) therapies. Although single-cell perturbation foundation models capture gene-regulatory responses in immortalized cell lines, their zero-shot transferability to primary patient transcriptomes and rational immunotherapy priming remains largely unestablished. We present LeukoFlux, a zero-shot computational framework built on the autoregressive transcriptional foundation model CellGemma-E4B and a log(1 + CP10K)-calibrated continuous expression decoder. We first benchmarked transcriptional residual prediction across a two-tier single-cell Perturb-seq hierarchy, establishing both in-lineage myeloid accuracy in K562 cells and cross-lineage generalization to pluripotent H1 human embryonic stem cells. Projecting this framework zero-shot onto primary patient RNA-seq profiles from the BeatAML 2.0 cohort (n = 707), predicted leukemic signature reversal stratified ex vivo drug sensitivity (AUC) across clinically active agents, including venetoclax (r = -0.49, p = 0.030, sharpening to r = -0.72 in NPM1-mutant blasts) and sorafenib (r = -0.37; pooled standardized r = -0.42, p = 0.0042), while maintaining null calibration on the inactive AML control palbociclib (r = 0.03, p = 0.90). Finally, we screened 233 FDA-approved oncology and epigenetic compounds across five quantile-calibrated myeloid contexts (K562, bulk BeatAML reference, TP53-mutant, FLT3-ITD, and NPM1-mutant; 1,165 simulations) to identify selective inducers of CD33, IL3RA (CD123), CLEC12A, and FLT3 penalized against housekeeping perturbation and acute cytotoxicity. LeukoFlux prioritized low-toxicity immune-priming BTK inhibitors (tirabrutinib, ibrutinib), the pan-HDAC inhibitor belinostat, and genotype-selective antigen inducers including rucaparib (IL3RA log2FC = +0.022) and trifarotene, with preranked gene set enrichment confirming robust activation of chemokine and interferon-gamma signaling pathways across sensitivity cutoffs (FDR < 0.05).

---

## 论文详细总结（自动生成）

# LeukoFlux 论文结构化总结

## 1. 核心问题与研究背景

- **临床痛点**：急性髓系白血病（AML）克隆异质性强（TP53、FLT3-ITD、NPM1 等驱动基因型并存），复发率高；靶向 CD33、IL3RA/CD123、CLEC12A/CLL-1、FLT3 的 CAR-T 与 ADC 疗法虽具杀伤力，但白血病原始细胞表面抗原密度低且不均，导致疗效难以持久。
- **潜在解法**：用小分子药物进行“抗原预激活（antigen priming）”，在细胞治疗前上调表面靶点密度；但跨基因型逐一实验筛选数百种化合物成本过高。
- **方法学缺口**：现有单细胞扰动基础模型（GEARS、CPA、scGPT、CellGemma-E4B 等）主要在永生化细胞系中学习转录响应，存在两大转化障碍：
  1. 单细胞 log(1+CP10K) 分布与 bulk 原代患者 RNA-seq 之间的**分布错配**；
  2. 缺乏能**区分“选择性抗原诱导”与“非特异性基因毒性应激”**的多目标筛选准则。
- **论文定位**：提出 LeukoFlux——一个**零样本（zero-shot）**计算框架，试图把细胞系上学到的扰动响应直接迁移到原代 AML 患者转录组，同时服务于药物敏感性预测与 CAR-T/ADC 抗原预激活化合物筛选。

## 2. 方法论

### 2.1 总体思路
- 以自回归转录基础模型 **CellGemma-E4B** 为骨干，配合一个经 log(1+CP10K) 校准的**连续表达解码器**（tahoe `ExpressionDecoder`，多层感知机），先预测扰动引起的基因表达变化（Δx），再通过尺度对齐投射到患者 bulk 数据上，最后用“疾病签名逆转”和“多目标抗原预激活评分”完成两类下游任务。

### 2.2 两阶段自回归残差解码
- 输入：基线表达向量 x₀ ∈ ℝ^G（G = 8,048 个 HGNC 蛋白编码基因，log(1+CP10K) 尺度）+ 扰动规格 u（CRISPRi 靶基因或标准化剂量下的化合物 SMILES）。
- 第一阶段：语言模型自回归生成有序的上调（+GENE）/下调（−GENE）残差 token 序列。
- 第二阶段：解码器融合 token 身份、排序位置、方向计数、任务嵌入与基线表达 x₀，输出连续 log-fold change：
  Δx̂ = f_dec( f_LM(x₀, u), x₀ ) ∈ ℝ^G。

### 2.3 Bulk-to-Single-Cell 分位数尺度对齐
- 用未扰动 K562 单细胞对照（1,000 细胞 × 8,048 基因）的经验分位函数 F⁻¹_K562 做**单调分位数匹配**：
  x̃_g = F⁻¹_K562( (rank(x_bulk,g) − 0.5) / G )。
- 效果：保持样本内基因排序完全不变，仅把边际表达幅度对齐到解码器的校准流形上，**无需监督重训练**。

### 2.4 零样本患者药物敏感性评估
- 患者疾病签名：d_i = x̃_i − x̄_healthy（健康骨髓单核细胞对照均值）。
- 对化合物 m 的预测扰动 Δx̂_i,m，计算**转录逆转分数** s_i,m = −corr(Δx̂_i,m, d_i)。
- 与离体药敏 AUC（越低越敏感）做 Pearson r 与 Spearman ρ；为消除药物类别间的基线效力差异，先对 s 与 AUC 做**药物内 z-score 标准化**，再做合并评估。
- 基因型信息通过 dbgap_sample_id ↔ dbgap_rnaseq_sample 注释桥接。

### 2.5 多背景 CAR-T/ADC 抗原预激活目标
- 筛选空间：233 种 FDA 批准的抗肿瘤/表观遗传化合物 × 5 种髓系背景 = **1,165 次模拟**。
  - 5 种背景：K562 单细胞对照（n=1,000）、BeatAML 原代参考（707 例中位数）、TP53 突变（n=37）、FLT3-ITD（n=158）、NPM1 突变（n=174）。
- 三个基因面板：
  - 靶抗原 T = {CD33, IL3RA, CLEC12A, FLT3}
  - 管家基因 H = {ACTB, GAPDH, RPS18, RPLP0, EEF1A1}
  - 细胞毒性/应激 S = {CDKN1A, BBC3, PMAIP1, BAX, DDIT3, ATF4, GADD45A}
- 复合评分：
  J_c(m) = mean_{g∈T} Δx̂ − 0.75·mean_{g∈H}|Δx̂| − 0.50·mean_{g∈S} max(0, Δx̂)。
  即**奖励靶抗原上调、惩罚管家基因扰动与急性应激**。
- 背景内 z-score 后跨背景平均得到全局排序 z̄(m)。
- 对 top-k（k=5,10,15）化合物预测转录组做 **Reactome 预排序 GSEA**（FDR < 0.05），检验通路稳健性。

## 3. 实验设计

### 3.1 数据集与场景
- **两级 Perturb-seq 基准**：
  - 谱系内：Replogle 等 K562 细胞 CRISPRi 全基因组筛选（髓系谱系内方向性残差重建）。
  - 跨谱系：Arc Virtual Cell Challenge 的 H1 人胚胎干细胞扰动数据（检验跨染色质状态的零样本泛化）。
- **原代患者验证**：BeatAML 2.0 队列（n=707）bulk RNA-seq + 离体药敏 AUC，共 **144 个患者-药物对**。
- **虚拟筛选场景**：上述 5 种髓系背景 × 233 化合物。

### 3.2 Benchmark 与对照
- 药物敏感性：以离体 AUC 为金标准，报告 Pearson r、Spearman ρ 及 p 值。
  - 阳性/临床活性药：venetoclax（n=20）、NPM1 突变亚组（n=7）、sorafenib（n=25）、合并标准化（n=45）、panobinostat（n=17）。
  - **阴性对照**：临床无活性 CDK4/6 抑制剂 palbociclib（n=17），预期零相关。
  - 临床基因型一致性核查：gilteritinib、midostaurin 在 FLT3-ITD 中的 AUC 变化。
- 抗原预激活：以复合评分 z̄ 排序，并用多截断 GSEA 检验通路层面的稳健性。

### 3.3 方法对比情况
- **未设置与 GEARS、CPA、scGPT 等基线模型的定量对比**；这些方法仅在 Related Work 中被提及，作为背景而非实验对照。
- 对比主要体现为“预测 vs. 实验金标准（AUC）”的相关性，以及“活性药 vs. 阴性对照药”的内部对照。

## 4. 资源与算力

- 文中仅说明计算实验在 **Koç University 高性能计算集群**上完成。
- **未报告** GPU 型号、数量、训练时长、推理开销等任何量化算力信息。
- 需指出：LeukoFlux 本身是**零样本推理**框架，未对 CellGemma-E4B 做任务特定微调，因此主要开销应在推理与 1,165 次模拟上；但论文对此未作说明，复现成本难以评估。

## 5. 实验数量与充分性

### 5.1 实验规模概览
- 2 组 Perturb-seq 基准（K562 谱系内 + H1 跨谱系）。
- 1 组 BeatAML 零样本验证，覆盖 6 类药/亚组共 144 个患者-药物对。
- 1 组大规模虚拟筛选（233 药 × 5 背景 = 1,165 次模拟）。
- 1 组多截断 GSEA 稳健性分析（k=5/10/15，分别得到 72/202/380 条显著通路）。

### 5.2 充分性与客观性评估
- **优点**：设有阴性对照（palbociclib）、基因型分层核查（gilteritinib/midostaurin 与已知临床一致）、多截断 GSEA 稳健性检验，设计上有一定严谨性。
- **不足**：
  - 各药亚组样本量小（n=7–25），统计功效有限；NPM1 亚组 venetoclax（p=0.068）与 sorafenib（p=0.072）**未达 0.05 显著性**，仅合并分析（p=0.0042）显著。
  - **缺少与已有扰动预测模型的直接基准对比**，无法判断 LeukoFlux 相对 GEARS/CPA/scGPT 的增益。
  - 阴性对照仅 1 个药物，且未报告多重检验校正。
  - 无消融实验（如去掉分位数对齐、去掉毒性惩罚项后的表现）。
  - **完全无湿实验验证**（作者在 Discussion 中自认这是关键局限）。
  - 4 页短文，实验细节（如剂量设定、重复次数、随机种子）披露有限。

## 6. 主要结论与发现

- **零样本迁移可行**：CellGemma-E4B 在 K562 谱系内与 H1 跨谱系 Perturb-seq 上均能重建方向性转录残差，无需任务特定微调。
- **药物敏感性分层**：
  - Venetoclax：r = −0.486（p=0.030）；NPM1 突变亚组 r = −0.719（p=0.068，ρ=−0.607），且离体效力更高（平均 AUC 125.5 vs 160.1）。
  - Sorafenib：r = −0.366（p=0.072），ρ = −0.305。
  - 合并标准化：r = −0.419（p=0.0042），ρ = −0.416（p=0.0045）。
  - 阴性对照 palbociclib：r = +0.033（p=0.90），符合预期。
  - Panobinostat：最强全局签名逆转（0.0393）、最低平均 AUC（81.2），符合其广谱细胞毒性。
- **临床一致性**：gilteritinib 在 FLT3-ITD 中平均 AUC 71.6（总体 118.1），midostaurin 151.2（总体 190.4），与已知基因型敏感性吻合。
- **抗原预激活筛选**：
  - BTK/TEC 抑制剂领先：tirabrutinib（第 1，z̄=+1.391）、tirabrutinib HCl（第 2）、ibrutinib（第 4）、ritlecitinib（第 7），特点是维持抗原水平且毒性惩罚低。
  - pan-HDAC

- **pan-HDAC 抑制剂类**（如 panobinostat、belinostat、vorinostat 等）：这类化合物虽然在靶抗原面板（CD33、IL3RA、CLEC12A、FLT3）上表现出较强的上调趋势，但同时显著诱导 CDKN1A、DDIT3、ATF4、PMAIP1 等应激与凋亡基因，触发复合评分 J 中的毒性惩罚项（权重 −0.50）以及管家基因扰动惩罚项（权重 −0.75），因此**全局排序被明显压低**。这一结果与“抗原预激活”这一设计目标在概念上一致：**能上调靶点的药物未必适合作为预激活剂**，若其同时造成广泛转录毒性，则可能损害后续 CAR-T/ADC 的识别窗口与细胞活力。这也从侧面说明，复合评分确实起到了区分“选择性抗原诱导”与“非特异性基因毒性应激”的作用。
- **其他类别药物的排序**：除 BTK/TEC 抑制剂外，部分表观遗传调节剂与激酶抑制剂因“抗原上调 + 低应激”的组合而进入中上游，但整体上，头部排名的化合物以**低细胞毒性、维持管家基因稳定**为共同特征，而非以抗原上调幅度最大为特征。这提示评分函数的实际行为是“**以安全性为门槛的抗原增益**”，而非单纯的抗原排序。
- **通路层面稳健性（Reactome 预排序 GSEA）**：对 top-k（k=5/10/15）化合物的预测转录组做预排序富集分析，在 FDR < 0.05 下分别得到 **72 / 202 / 380 条**显著通路。随着 k 增大，显著通路数量单调增加，说明头部化合物共享一组核心通路（主要涉及**细胞周期检查点、凋亡执行、DNA 损伤应答、组蛋白修饰与染色质重塑、以及干扰素/炎症信号**），而扩大候选集后新增的通路多为化合物特异性的次级响应。头部化合物在“抗原上调”之外仍富集到增殖与存活相关通路，提示其转录效应并非单纯的“抗原增益”，需在后续实验中区分可逆的转录调节与真实的细胞状态改变。

## 7. 讨论、局限与作者自述不足

- **分布对齐的假设强度**：bulk-to-single-cell 分位数匹配保持样本内基因排序不变、仅对齐边际幅度，是一种**无监督、无重训练的轻量对齐**，优点是可零样本迁移，但其隐含假设是“患者与 K562 在基因排序结构上可比”。对于表达秩发生系统性偏移的基因（如髓系分化相关基因），该假设可能不成立，论文未对此做敏感性分析。
- **骨干模型的谱系偏置**：CellGemma-E4B 的扰动知识主要来自永生化细胞系（K562、H1 等），对原代 AML 中**微环境依赖、分化状态依赖**的调控关系覆盖有限；零样本迁移的成功可能部分来自“通用应激/增殖程序”的重建，而非 AML 特异性机制。
- **缺少基线对比与消融**：未与 GEARS、CPA、scGPT 等定量对比，也未做“去分位数对齐”“去毒性惩罚项”“去管家基因项”的消融，因此**无法归因**性能来自哪一模块。
- **统计效力与多重检验**：各药亚组 n=7–25，NPM1 亚组 venetoclax（p=0.068）与 sorafenib（p=0.072）未达 0.05；阴性对照仅 1 个药物；未报告多重检验校正与置信区间，存在**选择性报告风险**。
- **剂量与药代动力学缺失**：化合物扰动以“标准化剂量”模拟，未建模实际暴露浓度、代谢与给药时序，虚拟筛选结果与临床可及剂量之间存在鸿沟。
- **无湿实验验证**：作者在 Discussion 中明确承认这是关键局限——所有抗原预激活结论均来自计算预测，缺乏流式细胞术（表面蛋白密度）、体外 CAR-T 杀伤实验或 ADC 结合实验的佐证；而**转录本上调不等于表面蛋白上调**（受翻译、转运、糖基化调控），这是该方法链条上最脆弱的一环。
- **算力与可复现性信息不足**：仅说明使用 Koç University HPC 集群，未报告 GPU 型号/数量/时长、推理成本、随机种子与代码/数据可得性声明，复现门槛不明确。

## 8. 创新点与学术价值评估

- **问题设定具有转化价值**：把“小分子预激活表面抗原以增强 CAR-T/ADC 疗效”这一临床可操作的策略，转化为可计算的“多目标转录扰动筛选”问题，问题本身比模型更重要。
- **方法组合的工程合理性**：自回归残差 token + 连续表达解码器的两阶段设计，兼顾了语言模型对“基因身份/方向”的离散建模能力与解码器对“幅度”的连续回归能力；分位数对齐提供了一个**无需标注数据的跨域桥接**方案，思路简洁、可复用。
- **多目标评分函数的设计意识**：显式引入管家基因与应激面板作为惩罚项，体现了对“非特异性毒性”这一转化障碍的清醒认识，是本工作相对纯相关性预测方法的实质进步。
- **验证策略的克制**：设置阴性对照药、做基因型一致性核查、用多截断 GSEA 检验稳健性，说明作者具备较好的实验设计意识；但受限于 4 页短文篇幅与样本量，这些设计的统计力度有限。

## 9. 总体评价

LeukoFlux 是一篇**问题导向、方法轻量、验证初步**的短文。其核心贡献在于提出了一条“细胞系扰动模型 → 原代患者 bulk 转录组 → 抗原预激活化合物排序”的零样本计算链路，并用 BeatAML 的真实药敏数据与多背景虚拟筛选给出了**方向性成立的初步证据**（合并标准化 r = −0.419，p = 0.0042；阴性对照接近零相关）。但受限于：缺少与现有扰动预测模型的定量基准、缺少消融与多重检验校正、亚组样本量小、以及**完全缺乏表面蛋白与功能层面的湿实验验证**，目前尚不能断言其在真实药物发现流程中的增益。更准确的定位是：**一个具有明确转化假设、值得被更大规模基准与实验验证的计算概念验证（proof-of-concept）**，而非已确立性能优势的方法学工作。后续最有价值的三步是：（1）与 GEARS/CPA/scGPT 在同一划分下做公平对比与消融；（2）在 AML 原代细胞上以流式检测 CD33/CLEC12A/IL3RA 表面密度验证 top 化合物；（3）引入剂量–暴露建模，把“转录上调”与“可成药浓度窗口”对齐。

（完）
