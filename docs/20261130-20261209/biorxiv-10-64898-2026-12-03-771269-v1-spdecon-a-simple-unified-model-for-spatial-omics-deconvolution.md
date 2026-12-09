---
title: "spDecon: a simple, unified model for spatial omics deconvolution"
title_zh: spDecon：一个用于空间组学去卷积的简单统一模型
authors: "Xu, S., Li, S., Song, D."
date: 2026-12-05
pdf: "https://www.biorxiv.org/content/10.64898/2026.12.03.771269v1.full.pdf"
tags: ["query:spatial-gene"]
score: 6.0
evidence: 组织学引导的空间组学解卷积，连接组织图像与分子谱
tldr: 空间分子测量常混合多种细胞信号，参考可得性、组织组成和检测属性差异使解卷积困难。spDecon用非负混合模型与广义KL目标，统一无参考、有参考、组织学信息、多样本及配对多组学解卷积。七套RNA伪点数据中总体最优，蛋白/染色质及12例结直肠肝转移联合分析恢复共享肝、免疫和基质程序。贡献是提供连接空间混合估计与组织结构和跨样本分子变异的灵活框架。
source: biorxiv
selection_source: fresh_fetch
figures_json: "[{\"url\": \"assets/figures/biorxiv/biorxiv-10-64898-2026-12-03-771269-v1/fig-001.webp\", \"caption\": \"\", \"page\": 9, \"index\": 1, \"width\": 3757, \"height\": 4300}, {\"url\": \"assets/figures/biorxiv/biorxiv-10-64898-2026-12-03-771269-v1/fig-002.webp\", \"caption\": \"\", \"page\": 11, \"index\": 2, \"width\": 4211, \"height\": 3651}, {\"url\": \"assets/figures/biorxiv/biorxiv-10-64898-2026-12-03-771269-v1/fig-003.webp\", \"caption\": \"\", \"page\": 12, \"index\": 3, \"width\": 4193, \"height\": 4178}, {\"url\": \"assets/figures/biorxiv/biorxiv-10-64898-2026-12-03-771269-v1/fig-004.webp\", \"caption\": \"\", \"page\": 13, \"index\": 4, \"width\": 4204, \"height\": 3865}, {\"url\": \"assets/figures/biorxiv/biorxiv-10-64898-2026-12-03-771269-v1/fig-005.webp\", \"caption\": \"\", \"page\": 14, \"index\": 5, \"width\": 4208, \"height\": 4651}, {\"url\": \"assets/figures/biorxiv/biorxiv-10-64898-2026-12-03-771269-v1/fig-006.webp\", \"caption\": \"\", \"page\": 16, \"index\": 6, \"width\": 4194, \"height\": 4412}]"
motivation: 空间组学每个位点常混合多种细胞信号，参考可得性、组织组成和检测属性差异使组成解析困难。
method: 提出spDecon统一框架，基于非负混合模型与广义KL目标，支持无参考/有参考、组织学信息、多样本和配对多组学解卷积。
result: 在七套RNA伪点数据中总体优于七种无参考方法；有参考基准具竞争力，组织学与配对蛋白/ATAC分析可恢复组织结构和已知细胞混合。
conclusion: spDecon可灵活整合参考、空间正则和多模态信息，将空间混合估计与组织结构及跨样本分子变异联系起来。
---

## 摘要
空间分子测量通常混合了多个细胞群体的信号，而参考数据可及性、组织组成和检测属性的差异使这些混合信号难以解析。在此，我们介绍 spDecon，一个用于无参考、基于参考、组织学信息引导、多样本以及配对多组学去卷积的统一框架。spDecon 使用具有广义 Kullback-Leibler 目标的非负混合模型来考虑每个空间位点的总信号。分子图谱可以从数据中估计、使用参考数据固定，或在样本和模态之间建立联系，并由空间正则化引导无参考推断。在七个 RNA 伪位点数据集中，spDecon 在恢复细胞类型组成和表达谱方面，在七种无参考方法中总体表现最佳。基于参考的基准测试也显示，在使用提供的细胞类型图谱时具有有竞争力的准确性。加入组织学信息改善了对注释组织区域的恢复，其对边界划分的影响因切片而异。独立的蛋白质去卷积恢复了与配对 RNA 测量和病理注释一致的空间结构，而染色质可及性基准测试显示可恢复已知的细胞类型混合物。对来自五名患者的 12 个结直肠癌肝转移切片的 102,544 个位点进行联合分析，恢复了共享的肝脏、免疫和基质程序，并允许跨条件比较其表达谱。联合 RNA-蛋白质和 RNA-ATAC 分析还解析了仅在蛋白质或仅在 ATAC 分析中不太明显的组织结构。总之，这些结果支持 spDecon 作为一个灵活框架，将空间混合估计与组织结构及跨样本、跨模态的分子变异联系起来。

## Abstract
Spatial molecular measurements often combine signals from multiple cell populations, and differences in reference availability, tissue composition and assay properties make these mixtures difficult to resolve. Here, we introduce spDecon, a unified framework for reference-free, reference-based, histology-informed, multi-sample and paired multi-omics deconvolution. spDecon accounts for the total signal at each spot using a non-negative mixture model with a generalized Kullback-Leibler objective. Molecular profiles can be estimated from the data, fixed using references or linked across samples and modalities, with spatial regularization guiding reference-free inference. Across seven RNA pseudo-spot datasets, spDecon performed best overall among seven reference-free methods in recovering cell-type composition and expression profiles. Reference-based benchmarks also showed competitive accuracy using supplied cell-type profiles. Adding histology improved recovery of annotated tissue compartments, with effects on boundary delineation varying across sections. Independent protein deconvolution recovered spatial structures consistent with paired RNA measurements and pathology annotations, while chromatin-accessibility benchmarks showed recovery of known cell-type mixtures. Joint analysis of 102,544 spots from 12 colorectal liver metastasis sections across five patients recovered shared hepatic, immune and stromal programs and allowed their expression profiles to be compared across conditions. Joint RNA-protein and RNA-ATAC analyses also resolved tissue structures that were less apparent in protein-only or ATAC-only analyses. Together, these results support spDecon as a flexible framework for linking spatial mixture estimation to tissue organization and molecular variation across samples and modalities.