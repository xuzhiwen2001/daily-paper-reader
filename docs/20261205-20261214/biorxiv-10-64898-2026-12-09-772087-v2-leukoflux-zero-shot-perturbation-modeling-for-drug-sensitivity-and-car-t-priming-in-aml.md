---
title: "LeukoFlux: Zero-Shot Perturbation Modeling for Drug Sensitivity and CAR-T Priming in AML"
title_zh: LeukoFlux：面向AML药物敏感性与CAR-T预激活的零样本扰动建模
authors: "Bayindir, Y."
date: 2026-12-13
pdf: "https://www.biorxiv.org/content/10.64898/2026.12.09.772087v2.full.pdf"
tags: ["query:virtual-cell"]
score: 9.0
evidence: 零样本扰动建模预测AML药物敏感性与CAR-T预激活反应
tldr: 急性髓系白血病具有高度遗传异质性和抗原密度波动，常导致CAR-T与ADC治疗复发。LeukoFlux以自回归转录基础模型CellGemma-E4B和连续表达解码器为核心，实现零样本扰动建模并迁移到原代患者转录组。在BeatAML队列中，预测的白血病特征逆转可分层venetoclax、sorafenib等药物敏感性，同时保持非活性药物零校准。进一步筛选233种肿瘤与表观遗传药物，优先出低毒免疫致敏BTK/HDAC抑制剂及基因型选择性抗原诱导剂，为AML免疫治疗理性致敏提供计算框架。
source: biorxiv
selection_source: fresh_fetch
motivation: 单细胞扰动基础模型多局限于永生化细胞系，向原代患者转录组的零样本迁移及免疫治疗致敏设计尚不明确。
method: 构建基于CellGemma-E4B和连续表达解码器的零样本框架，先在Perturb-seq两级体系验证，再迁移至BeatAML原代患者RNA-seq并筛选233种药物。
result: 预测的白血病特征逆转可分层venetoclax、sorafenib敏感性，非活性药保持零校准；筛出tirabrutinib、belinostat及rucaparib等低毒抗原诱导剂。
conclusion: LeukoFlux证明零样本扰动建模可连接细胞系与患者转录组，支持AML的CAR-T/ADC理性免疫致敏与药物重定位。
---

## 摘要
急性髓系白血病（AML）表现出广泛的遗传异质性，并因细胞表面抗原密度多变而频繁复发，限制了嵌合抗原受体T细胞（CAR-T）和抗体偶联药物（ADC）疗法的持久性。尽管单细胞扰动基础模型能够捕捉永生化细胞系中的基因调控反应，但其向原代患者转录组的零样本迁移以及对免疫治疗合理预激活的能力仍很大程度上尚未确立。我们提出LeukoFlux，一个零样本计算框架，构建于自回归转录基础模型CellGemma-E4B和经log(1 + CP10K)校准的连续表达解码器之上。我们首先在两级单细胞Perturb-seq层级体系中基准测试了转录残差预测，既在K562细胞中建立了髓系同谱系准确性，也实现了向多能H1人胚胎干细胞的跨谱系泛化。将该框架零样本投射到BeatAML 2.0队列（n = 707）的原代患者RNA-seq图谱上，预测的白血病特征逆转可对临床活性药物的离体药物敏感性（AUC）进行分层，包括维奈克拉（r = -0.49，p = 0.030；在NPM1突变原始细胞中增强至r = -0.72）和索拉非尼（r = -0.37；汇总标准化r = -0.42，p = 0.0042），同时在非活性AML对照帕博西尼上保持零效应校准（r = 0.03，p = 0.90）。最后，我们在五个经分位数校准的髓系背景（K562、BeatAML整体参考、TP53突变、FLT3-ITD和NPM1突变；1,165次模拟）中筛选了233种FDA批准的抗肿瘤及表观遗传化合物，以识别CD33、IL3RA（CD123）、CLEC12A和FLT3的选择性诱导剂，并针对管家基因扰动和急性细胞毒性进行惩罚。LeukoFlux优先识别出低毒性免疫预激活BTK抑制剂（tirabrutinib、ibrutinib）、泛HDAC抑制剂belinostat，以及基因型选择性抗原诱导剂，包括rucaparib（IL3RA log2FC = +0.022）和trifarotene；预排序基因集富集分析证实，在不同敏感性截断值下趋化因子和干扰素-γ信号通路均被稳健激活（FDR < 0.05）。

## Abstract
Acute myeloid leukemia (AML) exhibits extensive genetic heterogeneity and frequent relapse driven by variable cell-surface antigen density, limiting the durability of chimeric antigen receptor T-cell (CAR-T) and antibody-drug conjugate (ADC) therapies. Although single-cell perturbation foundation models capture gene-regulatory responses in immortalized cell lines, their zero-shot transferability to primary patient transcriptomes and rational immunotherapy priming remains largely unestablished. We present LeukoFlux, a zero-shot computational framework built on the autoregressive transcriptional foundation model CellGemma-E4B and a log(1 + CP10K)-calibrated continuous expression decoder. We first benchmarked transcriptional residual prediction across a two-tier single-cell Perturb-seq hierarchy, establishing both in-lineage myeloid accuracy in K562 cells and cross-lineage generalization to pluripotent H1 human embryonic stem cells. Projecting this framework zero-shot onto primary patient RNA-seq profiles from the BeatAML 2.0 cohort (n = 707), predicted leukemic signature reversal stratified ex vivo drug sensitivity (AUC) across clinically active agents, including venetoclax (r = -0.49, p = 0.030, sharpening to r = -0.72 in NPM1-mutant blasts) and sorafenib (r = -0.37; pooled standardized r = -0.42, p = 0.0042), while maintaining null calibration on the inactive AML control palbociclib (r = 0.03, p = 0.90). Finally, we screened 233 FDA-approved oncology and epigenetic compounds across five quantile-calibrated myeloid contexts (K562, bulk BeatAML reference, TP53-mutant, FLT3-ITD, and NPM1-mutant; 1,165 simulations) to identify selective inducers of CD33, IL3RA (CD123), CLEC12A, and FLT3 penalized against housekeeping perturbation and acute cytotoxicity. LeukoFlux prioritized low-toxicity immune-priming BTK inhibitors (tirabrutinib, ibrutinib), the pan-HDAC inhibitor belinostat, and genotype-selective antigen inducers including rucaparib (IL3RA log2FC = +0.022) and trifarotene, with preranked gene set enrichment confirming robust activation of chemokine and interferon-gamma signaling pathways across sensitivity cutoffs (FDR < 0.05).

---

## 论文详细总结（自动生成）

## 1. 核心问题与整体含义

- **研究背景**：急性髓系白血病（AML）具有显著克隆异质性，常见驱动基因型包括 *TP53* 突变、*FLT3*-ITD 和 *NPM1* 突变；化疗或靶向治疗后复发率高。
- **免疫治疗瓶颈**：CAR-T 和 ADC 可靶向髓系表面抗原（CD33、IL3RA/CD123、CLEC12A、FLT3），但白血病原始细胞表面抗原密度低且异质，导致疗效持久性受限。
- **药物“抗原预激活”思路**：用小分子药物在 CAR-T/ADC 治疗前上调表面靶抗原，但跨多种 AML 基因型实验筛选数百种化合物成本高。
- **计算缺口**：单细胞扰动基础模型多在同源永生化细胞系中学习，向原代患者 bulk RNA-seq 的零样本迁移尚不明确；同时缺少能区分“选择性抗原诱导”与“非特异性细胞毒性/管家基因扰动”的多目标筛选标准。
- **整体含义**：LeukoFlux 试图把自回归单细胞扰动模型零样本投射到原代 AML 患者转录组，一方面验证预测的“特征逆转”能否分层离体药物敏感性，另一方面在多个髓系分子背景下筛选低毒性 CAR-T/ADC 抗原预激活候选药物。

## 2. 方法论

- **核心框架**：LeukoFlux 基于自回归转录基础模型 **CellGemma-E4B** 和校准的连续表达解码器 **ExpressionDecoder**，将扰动预测表述为两阶段残差生成。
- **输入与输出**：
  - 基线转录状态 \(x_0 \in \mathbb{R}^G\)，覆盖 \(G=8{,}048\) 个 HGNC 蛋白编码基因，表达尺度为 \(\log(1+\mathrm{CP10K})\)。
  - 扰动 specification \(u\)：CRISPRi 靶基因或标准化剂量下的化合物 SMILES。
  - 模型自回归生成上调/下调残差 token（`+GENE`/`-GENE`），条件为基线表达和全局均值偏移。
  - 解码器将 token 身份、rank 位置、方向计数、任务嵌入和基线表达映射为连续 log-fold change：
    \[
    \hat{\Delta x}=f_{\mathrm{dec}}(f_{\mathrm{LM}}(x_0,u),x_0)\in\mathbb{R}^G
    \]
- **Bulk-to-single-cell 分位数尺度对齐**：
  - 用未扰动 K562 单细胞对照（1,000 个细胞、8,048 基因）的经验分位数函数 \(F^{-1}_{\mathrm{K562}}\)，对 bulk 亚型 centroid 做单调分位数匹配：
    \[
    \tilde{x}_g=F^{-1}_{\mathrm{K562}}\left(\frac{\mathrm{rank}(x_{\mathrm{bulk},g})-0.5}{G}\right)
    \]
  - 目的：保持样本内基因秩不变，同时将边际表达幅度对齐到 ExpressionDecoder 的校准流形。
  - 该对齐用于四个 BeatAML 亚型 centroid 的多上下文筛选；K562 本身已在单细胞尺度。患者敏感性评估则使用 BeatAML 原生 `norm exp` 尺度。
- **零样本患者敏感性评估**：
  - 对 BeatAML 患者 \(i\)，定义患者特异转录签名 \(d_i=x_i-\bar{x}_{\mathrm{cohort}}\)，其中 \(\bar{x}_{\mathrm{cohort
