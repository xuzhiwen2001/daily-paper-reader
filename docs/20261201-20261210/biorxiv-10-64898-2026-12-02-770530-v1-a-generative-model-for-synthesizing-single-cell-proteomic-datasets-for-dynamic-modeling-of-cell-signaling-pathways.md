---
title: A Generative Model for Synthesizing Single-Cell Proteomic Datasets for Dynamic Modeling of Cell Signaling Pathways
title_zh: 一种用于合成单细胞蛋白质组数据集以进行细胞信号通路动态建模的生成模型
authors: "Ribeiro, C. M., Campos, C. G. d. S., Reis, M. d. S."
date: 2026-12-03
pdf: "https://www.biorxiv.org/content/10.64898/2026.12.02.770530v1.full.pdf"
tags: ["query:virtual-cell"]
score: 6.0
evidence: 生成单细胞蛋白质组扰动数据以支持信号通路动态建模
tldr: 单细胞蛋白组学时序数据稀缺且测量具破坏性，限制信号通路动态建模与算法评估。作者提出可复用生成流程，基于ODE生化模型并随机化初始条件和参数，模拟细胞系与处理变异。利用EGFR、IL-6、Insulin和MAPK模型生成的合成数据统计性质接近DREAM，KS通常≤0.2；Ridge和随机森林在静态、时序及泛化任务上难度相当或更高，RMSE为0.79-0.99。该流程为生成逼真scProteomic时序数据和系统基准评测提供了开源工具。
source: biorxiv
selection_source: fresh_fetch
figures_json: "[{\"url\": \"assets/figures/biorxiv/biorxiv-10-64898-2026-12-02-770530-v1/fig-001.webp\", \"caption\": \"\", \"page\": 3, \"index\": 1, \"width\": 1580, \"height\": 403}, {\"url\": \"assets/figures/biorxiv/biorxiv-10-64898-2026-12-02-770530-v1/fig-002.webp\", \"caption\": \"\", \"page\": 6, \"index\": 2, \"width\": 2086, \"height\": 2551}]"
motivation: 单细胞蛋白组学数据稀缺且测量具破坏性，限制信号通路动态建模与算法稳健评估。
method: 构建基于ODE生化模型的可复用流程，随机化初始条件和参数，模拟细胞系与处理下的单细胞蛋白组学时序。
result: 四类ODE模型数据统计接近DREAM，KS≤0.2；Ridge与随机森林任务难度相当或更高，RMSE 0.79-0.99。
conclusion: 该流程可生成逼真scProteomic时序数据，为信号通路动态建模和算法系统评测提供可复用开源基准。
---

## 摘要
动机：生物过程是动态的，时间分辨的细胞分析对于理解分化、刺激响应和疾病进展过程中细胞状态、信号通路和调控机制的变化至关重要。尽管时间序列基因表达数据为这些动态提供了丰富见解，但全面的蛋白质水平扰动数据的稀缺限制了系统级建模。特别是，单细胞蛋白质组测量通常是破坏性的，并且在深度和覆盖度上受到限制，阻碍了时间重建以及用于稳健算法评估的纵向真值数据集的可用性。结果：我们引入了一个可重复使用的流程，用于从基于ODE的生化模型生成合成单细胞蛋白质组（scProteomic）数据集。该流程提供模块化组件，通过数值积分模拟信号动态，并通过随机初始条件和参数实现跨细胞系和处理条件的可控变异性。使用四个基于ODE的信号模型（EGFR、IL-6、Insulin和MAPK），我们生成了基准数据集，其全局统计特性（包括均值、标准差、变异系数、偏度和峰度）与DREAM实验数据集密切匹配，Kolmogorov-Smirnov统计量较低（通常≤0.2），Wasserstein距离适中（0.2-0.6）。在静态、时间和泛化设置下，使用岭回归和随机森林模型进行评估，包括未见过的细胞系和处理条件。合成数据集产生的预测任务难度与DREAM数据集相当或更高，各模型的RMSE值范围为0.79至0.99。与已知真值轨迹的比较证明了该框架在模拟真实scProteomic时间序列和系统基准测试建模策略方面的实用性。可用性与实现：该流程可在 https://github.com/cristiano-campos/scProteomics-GenerativeModel_app/releases/tag/v1.0.0 免费获取。联系方式：c184298@dac.unicamp.br，msreis@unicamp.br。

## Abstract
Motivation: Biological processes are dynamic and time-resolved cellular profiling is essential for understanding changes in cell states, signaling pathways and regulatory mechanisms during differentiation, stimulus response, and disease progression. While time-series gene expression data provide rich insights into these dynamics, the scarcity of comprehensive protein-level perturbation data limits systems-level modeling. In particular, single-cell proteomic measurements are often destructive and constrained in depth and coverage, hindering temporal reconstruction and the availability of longitudinal ground-truth datasets for robust algorithm evaluation. Results: We introduce a reusable pipeline for generating synthetic single-cell proteomic (scProteomic) datasets from ODE-based biochemical models. The pipeline provides modular components for simulating signaling dynamics through numerical integration, enabling controlled variability across cell lines and treatments through randomized initial conditions and parameters. Using four ODE-based signaling models (EGFR, IL-6, Insulin, and MAPK), we generated benchmark datasets whose global statistical properties, including mean, standard deviation, coefficient of variation, skewness, and kurtosis, closely matched those of the DREAM experimental dataset, with low Kolmogorov-Smirnov statistics (generally [&le;] 0.2) and moderate Wasserstein distances (0.2-0.6). Evaluation was performed using Ridge regression and Random Forest models under static, temporal, and generalization settings, including unseen cell lines and treatment conditions. The synthetic datasets produced prediction tasks of comparable or greater difficulty than the DREAM dataset, with RMSE values ranging from 0.79 to 0.99 across models. Comparison against known ground-truth trajectories demonstrates the utility of the framework for simulating realistic scProteomic time series and systematically benchmarking modeling strategies. Availability and Implementation: The pipeline is freely available at https://github.com/cristiano-campos/scProteomics-GenerativeModel_app/releases/tag/v1.0.0. Contact: c184298@dac.unicamp.br, msreis@unicamp.br.