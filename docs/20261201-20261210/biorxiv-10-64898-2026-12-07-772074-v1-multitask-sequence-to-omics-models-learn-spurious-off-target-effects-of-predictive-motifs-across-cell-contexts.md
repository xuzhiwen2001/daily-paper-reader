---
title: Multitask sequence-to-omics models learn spurious off-target effects of predictive motifs across cell contexts
title_zh: 多任务序列到组学模型会学习预测基序在不同细胞背景中的虚假脱靶效应
authors: "Obbad, K., Nair, S., Min, A., Daniels, K., Noble, W. S., Schreiber, J., Kundaje, A."
date: 2026-12-08
pdf: "https://www.biorxiv.org/content/10.64898/2026.12.07.772074v1.full.pdf"
tags: ["query:virtual-cell"]
score: 6.0
evidence: 反事实扰动检验揭示序列到组学模型的脱靶预测
tldr: 序列到组学模型常被用来解释调控逻辑和预测变异效应，但默认其序列特征响应在目标细胞环境中具有因果性。作者用序列归因与反事实扰动检验染色质可及性模型，发现多任务模型会在非目标细胞环境给已知 motif 赋予不合理效应。这种伪关联由跨环境差异位点选择诱发，多任务训练会放大并在微调后残留。单任务模型配合匹配背景可避免该问题，并能指导多任务模型反事实微调以消除伪 motif 响应而不损预测性能。
source: biorxiv
selection_source: fresh_fetch
figures_json: "[{\"url\": \"assets/figures/biorxiv/biorxiv-10-64898-2026-12-07-772074-v1/fig-001.webp\", \"caption\": \"\", \"page\": 44, \"index\": 1, \"width\": 734, \"height\": 556}, {\"url\": \"assets/figures/biorxiv/biorxiv-10-64898-2026-12-07-772074-v1/fig-002.webp\", \"caption\": \"\", \"page\": 46, \"index\": 2, \"width\": 1367, \"height\": 2269}]"
motivation: 序列到组学模型被寄望于反映序列特征的因果调控效应，但其在跨细胞环境中的可靠性尚未被系统检验。
method: 采用序列归因与反事实扰动，系统比较单任务和多任务染色质可及性模型，并分析训练位点选择与表征纠缠的影响。
result: 多任务模型在非目标细胞环境给已知 motif 分配生物学上不合理的效应，标准评估漏检，且可被模型引导序列设计利用。
conclusion: 单任务模型配合组成匹配背景可避免伪 motif 响应，并能通过反事实微调抑制多任务模型的伪关联而不降低预测性能。
---

## 摘要
监督式深度学习序列到组学模型被用于解析调控序列逻辑、预测变异效应以及设计合成序列。这些应用隐含地假设，模型对改变某一序列特征的预测响应反映了该特征在目标细胞背景中的因果生物学效应。我们使用互补的序列归因和反事实扰动方法检验当代单任务和多任务染色质可及性模型，发现所有受评估的多任务模型都会在脱靶细胞背景中为充分理解的序列基序赋予生物学上不合理的影响。选择在细胞背景间表现出差异信号且富集不同序列基序的训练位点，足以诱导这些虚假关联；多任务训练会放大这些关联，并且由于表征重叠且相互纠缠，它们在对单任务数据微调后仍然存在。标准模型评估会遗漏这些伪影，而这些伪影会显著扭曲对基序效应的反事实预测，并可在模型引导的序列设计中被利用。相比之下，使用组成匹配背景训练的单任务模型不受影响，并且我们证明这些模型可以指导多任务模型的反事实微调，以在不降低预测性能的情况下抑制虚假基序响应。

## Abstract
Supervised deep learning sequence-to-omics models are used to decipher regulatory sequence logic, predict variant effects, and design synthetic sequences. These applications implicitly assume that a model's predicted response to changing a sequence feature reflects that feature's causal biological effect in the target cell context. Testing contemporary single-task and multitask chromatin accessibility models with complementary sequence attribution and counterfactual perturbation methods, we find that all evaluated multitask models assign biologically implausible effects to well-understood sequence motifs in off-target cell contexts. Selecting training loci that exhibit differential signal across cell contexts and are enriched for distinct sequence motifs is sufficient to induce these spurious associations; multitask training amplifies them, and they persist after fine-tuning on single-task data due to overlapping, entangled representations. Standard model evaluations miss these artifacts, which substantially distort counterfactual predictions of motif effects and can be exploited during model-guided sequence design. By contrast, single-task models trained with compositionally matched backgrounds are unaffected, and we demonstrate that these models can guide counterfactual fine-tuning of multitask models to suppress spurious motif responses without degrading predictive performance.