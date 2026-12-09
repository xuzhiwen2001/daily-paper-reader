---
title: Multimodal Learning for Survival Prediction in Lung Adenocarcinoma
title_zh: 肺腺癌生存预测的多模态学习
authors: "Nandi, T., Wu, J. Z., Farrell, A., Hanson, H., Madduri, R."
date: 2026-12-07
pdf: "https://www.biorxiv.org/content/10.64898/2026.12.03.771179v1.full.pdf"
tags: ["query:spatial-gene"]
score: 6.0
evidence: 融合全切片组织学与bulk RNA测序预测生存
tldr: "肺腺癌预后依赖H&E全切片图像与RNA-Seq，但单模态生存预测仍具挑战。研究构建多模态学习框架，用深度学习编码两模态表征，并以Cox损失梯度提升树和自定义生存目标的多模态模型预测生存。结果显示融合WSI与RNA-Seq显著优于单模态，并能通过积分梯度识别通路。该工作表明互补预后信息可提升LUAD生存预测并增强通路级可解释性。"
source: biorxiv
selection_source: fresh_fetch
figures_json: "[{\"url\": \"assets/figures/biorxiv/biorxiv-10-64898-2026-12-03-771179-v1/fig-001.webp\", \"caption\": \"\", \"page\": 6, \"index\": 1, \"width\": 2415, \"height\": 1740}, {\"url\": \"assets/figures/biorxiv/biorxiv-10-64898-2026-12-03-771179-v1/fig-002.webp\", \"caption\": \"\", \"page\": 6, \"index\": 2, \"width\": 3563, \"height\": 1369}, {\"url\": \"assets/figures/biorxiv/biorxiv-10-64898-2026-12-03-771179-v1/fig-003.webp\", \"caption\": \"\", \"page\": 11, \"index\": 3, \"width\": 3485, \"height\": 2665}, {\"url\": \"assets/figures/biorxiv/biorxiv-10-64898-2026-12-03-771179-v1/fig-004.webp\", \"caption\": \"\", \"page\": 14, \"index\": 4, \"width\": 5434, \"height\": 3034}, {\"url\": \"assets/figures/biorxiv/biorxiv-10-64898-2026-12-03-771179-v1/fig-005.webp\", \"caption\": \"\", \"page\": 14, \"index\": 5, \"width\": 2559, \"height\": 1642}, {\"url\": \"assets/figures/biorxiv/biorxiv-10-64898-2026-12-03-771179-v1/fig-006.webp\", \"caption\": \"\", \"page\": 15, \"index\": 6, \"width\": 3061, \"height\": 2172}, {\"url\": \"assets/figures/biorxiv/biorxiv-10-64898-2026-12-03-771179-v1/fig-007.webp\", \"caption\": \"\", \"page\": 17, \"index\": 7, \"width\": 2700, \"height\": 3000}, {\"url\": \"assets/figures/biorxiv/biorxiv-10-64898-2026-12-03-771179-v1/fig-008.webp\", \"caption\": \"\", \"page\": 18, \"index\": 8, \"width\": 2250, \"height\": 1860}]"
motivation: 单用WSI或RNA-Seq难以充分捕捉LUAD预后信息，需融合互补模态提升生存预测。
method: 用深度学习编码WSI与bulk RNA-Seq，结合Cox损失梯度提升树和自定义生存目标多模态模型，并用积分梯度做通路解释。
result: 融合两模态的生存预测显著优于任一单模态，且模型突出与LUAD进展相关的经典致癌通路。
conclusion: 多模态学习可提升肺腺癌生存预测并增强通路级可解释性，显示互补信息整合价值。
---

## 摘要
肺癌是全球癌症相关死亡的主要原因，而腺癌是最常见的亚型。肺腺癌（LUAD）诊断与预后的标准方法包括分析苏木精-伊红（H&E）染色的全切片图像（WSIs）以及RNA测序（RNA-Seq）数据。然而，单独使用这些数据模态预测患者生存仍是一项重大挑战。本研究开发了一个多模态学习框架，整合WSI与bulk RNA-Seq数据的信息，从而改善了生存预测。我们采用深度学习编码器生成两种模态数据的表征，采用以Cox比例风险损失训练的梯度提升回归树预测生存结局，并采用带有自定义生存目标的多模态深度学习，通过积分梯度实现通路水平解释以获取特征归因。我们证明，与单独使用任一模态相比，整合两种模态可显著改善生存预测，凸显了多模态学习在捕捉互补预后信息方面的优势。此外，利用两种模态进行我们的多模态深度学习方法，我们成功突出了与LUAD进展相关的经典致癌过程相一致的通路。

## Abstract
Lung cancer is the leading cause of cancer-related mortality worldwide, and adenocarcinoma is the most prevalent subtype. The standard approach for the diagnosis and prognosis of lung adenocarcinoma (LUAD) involves analyzing hematoxylin and eosin (H\&E) stained whole slide images (WSIs), alongside RNA sequencing (RNA-Seq) data. However, predicting patient survival remains a significant challenge when using these data modalities individually. In this study, we develop a multimodal learning framework that integrates information from WSI and bulk RNA-Seq data, which leads to improved survival prediction. We employ deep learning encoders to create representations of the data from the two modalities, gradient-boosted regression trees trained with the Cox proportional hazards loss to predict survival outcomes, and multimodal deep learning with a custom survival objective to enable pathway level interpretation via integrated gradients to obtain feature attributions. We demonstrate that incorporating both modalities improves survival prediction substantially compared to using either modality alone, highlighting the benefits of multimodal learning in capturing complementary prognostic information. Furthermore, utilizing both modalities for our multimodal deep learning approach, we successfully highlighted pathways consistent with canonical oncogenic processes relevant to LUAD progression.