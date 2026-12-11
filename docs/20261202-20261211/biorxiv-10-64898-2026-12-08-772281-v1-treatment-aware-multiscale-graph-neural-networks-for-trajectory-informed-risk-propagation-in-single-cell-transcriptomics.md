---
title: Treatment-aware multiscale graph neural networks for trajectory-informed risk propagation in single-cell transcriptomics
title_zh: 治疗感知的多尺度图神经网络用于单细胞转录组学中轨迹引导的风险传播
authors: "Igwezeke, F. O., Onyeto, C. A."
date: 2026-12-10
pdf: "https://www.biorxiv.org/content/10.64898/2026.12.08.772281v1.full.pdf"
tags: ["query:virtual-cell"]
score: 6.0
evidence: 单细胞层面对药物诱导肝细胞响应轨迹建模
tldr: 单细胞图谱可刻画肝细胞对乙酰氨基酚的损伤与恢复反应，但跨采样时间连接细胞状态仍困难。TrajRisk构建连续采样时间间的定向转移图，并用多尺度图神经网络整合基因表达，输出肝细胞在小鼠损伤-恢复参考上的位置评分。24小时识别高伪时间细胞优于仅表达模型，小鼠模型评分还能区分人类APAP相关急性肝衰竭供体与健康供体。该方法可优先定位恢复门户及候选基因程序，为肝修复实验提供依据。
source: biorxiv
selection_source: fresh_fetch
figures_json: "[{\"url\": \"assets/figures/biorxiv/biorxiv-10-64898-2026-12-08-772281-v1/fig-001.webp\", \"caption\": \"\", \"page\": 3, \"index\": 1, \"width\": 1581, \"height\": 995}, {\"url\": \"assets/figures/biorxiv/biorxiv-10-64898-2026-12-08-772281-v1/fig-002.webp\", \"caption\": \"\", \"page\": 3, \"index\": 2, \"width\": 1774, \"height\": 887}, {\"url\": \"assets/figures/biorxiv/biorxiv-10-64898-2026-12-08-772281-v1/fig-003.webp\", \"caption\": \"\", \"page\": 7, \"index\": 3, \"width\": 2172, \"height\": 724}, {\"url\": \"assets/figures/biorxiv/biorxiv-10-64898-2026-12-08-772281-v1/fig-004.webp\", \"caption\": \"\", \"page\": 7, \"index\": 4, \"width\": 1048, \"height\": 753}, {\"url\": \"assets/figures/biorxiv/biorxiv-10-64898-2026-12-08-772281-v1/fig-005.webp\", \"caption\": \"\", \"page\": 7, \"index\": 5, \"width\": 863, \"height\": 687}, {\"url\": \"assets/figures/biorxiv/biorxiv-10-64898-2026-12-08-772281-v1/fig-006.webp\", \"caption\": \"\", \"page\": 7, \"index\": 6, \"width\": 1536, \"height\": 1024}]"
motivation: 肝细胞损伤与恢复的单细胞状态难以跨采样时间关联，限制了修复机制研究。
method: TrajRisk学习相邻采样时间间的定向转移图，并用多尺度图神经网络整合基因表达，生成损伤-恢复参考评分。
result: 24 h识别高伪时间细胞的平均精度优于表达模型；跨小鼠队列性能有差异，且可区分人类APAP相关急性肝衰竭与健康供体。
conclusion: 图通量揭示24–48 h恢复门户，TrajRisk可优先筛选转移与基因程序，支持肝修复实验研究。
---

## 摘要
单细胞图谱可捕捉肝细胞对乙酰氨基酚的响应方式，但仍难以将损伤与恢复过程中观察到的状态联系起来。我们开发了 TrajRisk，用于学习连续采样时间点之间的有向转移图，并利用多尺度图神经网络在这些图上整合基因表达。所得评分可估计肝细胞在小鼠损伤-恢复参考轨迹上的位置。在 24 小时时，TrajRisk 在识别伪时间升高的细胞方面比仅基于表达的模型具有更高的平均精度。性能在外部小鼠队列之间存在差异。由小鼠数据训练得到的模型评分能够区分患有对乙酰氨基酚相关急性肝衰竭的人类供者与健康供者。相关基因特征在小鼠损伤边界处富集。图通量识别出一个候选的 24-48 小时恢复门户，其连接与持续代偿相关的状态和更接近恢复的状态。TrajRisk 可为肝脏修复的实验研究优先筛选状态转变和基因程序。

## Abstract
Single-cell profiles capture how hepatocytes respond to acetaminophen, but it remains difficult to connect the states observed during injury and recovery. We developed TrajRisk to learn directed transition graphs between successive sampling times and integrate gene expression across these graphs with a multiscale graph neural network. The resulting score estimates a hepatocyte's position along a mouse injury-recovery reference. At 24 h, TrajRisk had higher average precision for identifying cells with elevated pseudotime than an expression-only model. Performance varied across external mouse cohorts. Scores from a mouse-trained model distinguished human donors with acetaminophen-associated acute liver failure from healthy donors. The associated gene signature was enriched along mouse injury boundaries. Graph flux identified a candidate 24-48 h recovery gateway connecting states associated with persistent compensation to states closer to recovery. TrajRisk prioritizes transitions and gene programs for experimental studies of liver repair.