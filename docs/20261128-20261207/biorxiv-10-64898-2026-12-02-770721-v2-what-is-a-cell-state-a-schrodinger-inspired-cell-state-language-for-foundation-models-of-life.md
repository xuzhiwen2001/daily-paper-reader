---
title: What is a cell state? A Schrödinger-inspired cell state language for foundation models of life
title_zh: 什么是细胞状态？一种受薛定谔启发的、面向生命基础模型的细胞状态语言
authors: "Liu, L., Yan, J."
date: 2026-12-06
pdf: "https://www.biorxiv.org/content/10.64898/2026.12.02.770721v2.full.pdf"
tags: ["query:virtual-cell"]
score: 7.0
evidence: 面向预测扰动响应的基础模型细胞状态语言
tldr: "针对基因表达模型难以测量和解释扰动响应的问题，作者借鉴薛定谔关于涨落与遗传秩序的思想，提出细胞状态语言CSL，用稀疏调控程序活动描述细胞群体状态。在K562 Perturb-seq中检验三项预测：程序读出的分半信度达0.77/0.87，远高于单基因的0.07；在674个CRISPRi扰动中，程序可重建中位57%的效应平方幅度，优于最佳主成分的30%。这表明程序级测量与压缩可行，并为与基因token的匹配比较提供框架。"
source: biorxiv
selection_source: fresh_fetch
motivation: 基因表达模型能预测扰动响应，但缺少可测量、可解释的细胞状态单元；作者追问调控程序词表能否提升测量与解释。
method: 提出CSL：每个细胞由稀疏调控程序活动表示，并在特定语境用程序分布刻画群体变异；在K562 Perturb-seq检验三项预测。
result: "单基因信度仅0.07，程序读出达0.77/0.87；CRISPRi中程序重建57%效应平方幅度，优于主成分30%，双CRISPRa亦降低非加性份额。"
conclusion: 结果支持K562中程序级测量与压缩，但尚不能判定其预测优势；需与基因token做匹配比较以检验未见响应预测。
---

## 摘要
什么才是描述细胞的有用单元？基于基因的模型可以预测对扰动的转录响应。我们追问，一个明确的调控程序词汇表是否也能使这些响应更易于测量和解释。借鉴薛定谔关于涨落、遗传和秩序维持的论述，我们提出一种细胞状态语言（CSL）。每个细胞具有一组稀疏的程序活动，其在特定情境中的分布描述了群体变异性。我们提出八项预测，并在公开的 K562 Perturb-seq 数据中检验其中三项。单基因计数拆分可靠性的中位数为 0.07。程序读出在 64 个和 128 个基因时分别具有 0.77 和 0.87 的分半可靠性，而 128 个表达匹配的随机基因的分半可靠性为 0.77。在 674 个选定的 CRISPRi 扰动中，在观察到留出效应后选择的一个程序重建了其平方幅度的中位数 57%，而最佳单一主成分仅为 30%。对于 128 个双重 CRISPRa 扰动，相对于随机基因集，程序降低了非加性份额。与单基因和主成分的比较尚无定论。这些结果支持在 K562 中进行程序水平的测量和压缩。我们提出与基因 token 进行匹配比较，以检验这些优势是否能扩展到预测未见响应。

## Abstract
What makes a useful unit for describing a cell? Gene-based models can predict transcriptional responses to perturbations. We ask whether an explicit vocabulary of regulatory programs can also make those responses easier to measure and interpret. Drawing on Schrodinger's arguments about fluctuations, heredity and the maintenance of order, we propose a cell state language (CSL). Each cell has a sparse set of program activities, and their distribution in a defined context describes population variability. We formulate eight predictions and examine three in public K562 Perturb-seq data. Median single-gene count-split reliability was 0.07. Program readouts had split-half reliabilities of 0.77 and 0.87 at 64 and 128 genes, respectively, compared with 0.77 for 128 expression-matched random genes. Among 674 selected CRISPRi perturbations, one program chosen after observing a held-out effect reconstructed a median 57% of its squared magnitude, versus 30% for the best single principal component. For 128 double CRISPRa perturbations, programs reduced the non-additive share relative to random gene sets. Comparisons with single genes and principal components were inconclusive. These results support program-level measurement and compression in K562. We propose a matched comparison with gene tokens to test whether these advantages extend to predicting unseen responses.