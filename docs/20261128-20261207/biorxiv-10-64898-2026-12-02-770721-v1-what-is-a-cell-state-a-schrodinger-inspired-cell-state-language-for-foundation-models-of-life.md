---
title: What is a cell state? A Schrödinger-inspired cell state language for foundation models of life
title_zh: 什么是细胞状态？一种受薛定谔启发的、面向生命基础模型的细胞状态语言
authors: "Liu, L., Yan, J."
date: 2026-12-02
pdf: "https://www.biorxiv.org/content/10.64898/2026.12.02.770721v1.full.pdf"
tags: ["query:virtual-cell"]
score: 7.0
evidence: 用可解释的细胞状态词汇预测扰动引起的转录响应
tldr: 细胞状态需要可测量、可解释的基本单元，而基因级模型虽能预测扰动响应，却未必便于解释。作者受薛定谔思想启发提出细胞状态语言CSL，以稀疏调控程序活动刻画细胞状态与群体变异。在K562 Perturb-seq中，程序读数的分半可靠性远高于单基因，并更好重建CRISPRi效应、降低双CRISPRa非加性份额。结果支持程序级测量与压缩，后续需与基因token匹配比较以检验预测未见响应的优势。
source: biorxiv
selection_source: fresh_fetch
figures_json: "[{\"url\": \"assets/figures/biorxiv/biorxiv-10-64898-2026-12-02-770721-v1/fig-001.webp\", \"caption\": \"Figure 1. From Schrödinger’s questions to a cell state language. Left, four ideas from Schrödinger’s 1931 work on the most probable evolution of a diffusing population 29 , 30 and from What Is Life? 1 . Right, the design constraint each imposes on a basic unit of cellular description.\", \"page\": 0, \"index\": 1, \"width\": 1280, \"height\": 513, \"label\": \"Figure\"}]"
motivation: 基因级模型能预测扰动响应，但缺乏可测量、可解释的细胞状态单元；作者追问显式调控程序词汇是否更便于测量与解释。
method: 提出细胞状态语言CSL：以稀疏调控程序活动表示细胞，用程序分布描述群体变异；在K562 Perturb-seq中检验三个预测。
result: "单基因分半可靠性0.07，程序读数0.77/0.87；CRISPRi程序重建57%，优于最佳主成分30%，双CRISPRa降低非加性份额。"
conclusion: 结果支持K562中程序级测量与压缩，但尚不能判定其预测优势；需与基因token做匹配比较，检验对未见扰动响应的泛化。
---

## 摘要
什么使一个单元适合用于描述细胞？基于基因的模型能够预测对扰动的转录响应。我们追问，一个显式的调控程序词表是否也能使这些响应更易于测量和解释。借鉴薛定谔关于涨落、遗传与秩序维持的论述，我们提出一种细胞状态语言（CSL）。每个细胞具有一个稀疏的程序活动集合，而这些活动在特定背景下的分布描述了群体变异性。我们提出八项预测，并在公开的 K562 Perturb-seq 数据中检验其中三项。单基因计数拆分信度的中位数为 0.07。程序读出值在 64 个和 128 个基因时的分半信度分别为 0.77 和 0.87，而 128 个表达量匹配的随机基因对应为 0.77。在 674 个选定的 CRISPRi 扰动中，在观察到留出效应后选出的一个程序重建了其平方幅度的中位数 57%，而最佳单一主成分仅为 30%。对于 128 个双 CRISPRa 扰动，相较于随机基因集，程序降低了非加性份额。与单基因和主成分的比较尚无定论。这些结果支持在 K562 中进行程序水平的测量与压缩。我们提出与基因 token 进行匹配比较，以检验这些优势是否能扩展到预测未见响应。

## Abstract
What makes a useful unit for describing a cell? Gene-based models can predict transcriptional responses to perturbations. We ask whether an explicit vocabulary of regulatory programs can also make those responses easier to measure and interpret. Drawing on Schrodinger's arguments about fluctuations, heredity and the maintenance of order, we propose a cell state language (CSL). Each cell has a sparse set of program activities, and their distribution in a defined context describes population variability. We formulate eight predictions and examine three in public K562 Perturb-seq data. Median single-gene count-split reliability was 0.07. Program readouts had split-half reliabilities of 0.77 and 0.87 at 64 and 128 genes, respectively, compared with 0.77 for 128 expression-matched random genes. Among 674 selected CRISPRi perturbations, one program chosen after observing a held-out effect reconstructed a median 57% of its squared magnitude, versus 30% for the best single principal component. For 128 double CRISPRa perturbations, programs reduced the non-additive share relative to random gene sets. Comparisons with single genes and principal components were inconclusive. These results support program-level measurement and compression in K562. We propose a matched comparison with gene tokens to test whether these advantages extend to predicting unseen responses.