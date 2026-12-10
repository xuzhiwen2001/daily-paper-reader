---
title: Single-cell prime editing for high-resolution phenotyping of variant effects
title_zh: 单细胞先导编辑用于变异效应的高分辨率表型分析
authors: "Gouley, M., Hugi, F., Mallona, I., Meijs, A., Farouni, R., Strano, A., Platt, R. J."
date: 2026-12-09
pdf: "https://www.biorxiv.org/content/10.64898/2026.12.09.771837v1.full.pdf"
tags: ["query:virtual-cell"]
score: 7.0
evidence: 单细胞prime editing Perturb-seq关联变异与转录后果
tldr: 现有Perturb-seq多局限于不能代表疾病变异多样性的扰动类型，而prime editing虽可引入任意变异，却因效率低难以与单细胞RNA测序筛选结合。作者通过细胞工程开发scPE-seq，将单个遗传变异与其转录后果直接关联。在SF3B1中分析86个变异，识别出功能丧失、类似K700E的功能改变及具新表型的未表征变异。该工作扩展了可系统研究的变异表型范围，并揭示疾病变异影响蛋白功能与细胞状态的多条路径。
source: biorxiv
selection_source: fresh_fetch
figures_json: "[{\"url\": \"assets/figures/biorxiv/biorxiv-10-64898-2026-12-09-771837-v1/fig-001.webp\", \"caption\": \"\", \"page\": 23, \"index\": 1, \"width\": 363, \"height\": 363}]"
motivation: Perturb-seq难以覆盖疾病相关变异的多样性，prime editing与单细胞筛选结合受限于低编辑效率。
method: 开发scPE-seq，通过细胞工程提升prime editing效率，并将单个遗传变异与scRNA-seq转录后果关联。
result: 在SF3B1中分析86个变异，解析出功能丧失、类似K700E的功能改变及具新表型的未表征变异。
conclusion: scPE-seq可捕获适应性筛选遗漏的变异效应，扩展变异表型系统研究范围并揭示致病机制多样性。
---

## 摘要
将功能基因组筛选与单细胞RNA测序（scRNA-seq）偶联的Perturb-seq等方法，能够在多种细胞背景下对基因功能进行丰富描述。然而，这些方法大多局限于某些扰动类型，无法反映数百万已知疾病相关遗传变异的多样性。先导编辑（PE）几乎可以引入任何类型的变异，但由于编辑效率低等技术限制，尚未被用于与scRNA-seq偶联的筛选。在此，我们开发了单细胞PE Perturb-seq（scPE-seq），该方法通过细胞工程克服PE效率低的问题，并将单个遗传变异与其转录后果联系起来。我们将其应用于分析SF3B1中的86个变异；SF3B1是一个必需的剪接体基因，在多种癌症和神经发育综合征中反复发生突变。改变转录组的变异可解析为功能丧失、类似于已被充分研究的K700E突变的功能改变，以及具有不同表型的既往未表征变异。因此，利用scPE-seq进行变异扫描可捕获适应性筛选遗漏的效应，拓展了可供系统研究的变异表型多样性，并揭示了疾病变异改变蛋白功能和细胞状态的多条途径。

## Abstract
Methods such as Perturb-seq that couple functional genomics screens to single-cell RNA sequencing (scRNA-seq) generate rich descriptions of gene function across cellular contexts. However, they are mostly confined to perturbation types that do not reflect the diversity of the millions of known disease-associated genetic variants. Prime editing (PE) can introduce virtually any type of variant, but has not been exploited for scRNA-seq-coupled screens due to technical limitations, such as low editing efficiency. Here we develop single-cell PE Perturb-seq (scPE-seq), a method that overcomes low PE efficiency through cellular engineering and links individual genetic variants to their transcriptional consequences. We apply this to profile 86 variants in SF3B1, an essential spliceosomal gene recurrently mutated in multiple types of cancers and neurodevelopmental syndromes. Transcriptome-altering variants resolved into loss of function, change of function similar to the well-studied K700E mutation, and previously uncharacterized variants with distinct phenotypes. Variant scanning with scPE-seq thus captures effects missed by fitness screens, expanding the diversity of variant phenotypes open to systematic study and uncovering the multiple routes by which disease variants alter protein function and cell state.