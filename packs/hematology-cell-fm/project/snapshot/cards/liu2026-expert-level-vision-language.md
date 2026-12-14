---
id: "CARD:liu2026-expert-level-vision-language"
title: An expert-level vision-language model for multitask diagnostic morphology in clinical laboratories
authors: [Han Liu, Yuhan Zhu, Shunbo Li, Qinli Pu, Liping Yang, Weixian Chen, Juan Hu]
year: 2026
venue: npj Digital Medicine
doi: 10.1038/s41746-026-02905-x
url: "https://doi.org/10.1038/s41746-026-02905-x"
code_url: "https://github.com/newfyu/EQA2021-2025"
tags: [collision, same-track]
abstraction_tags: []
verified: verified
source: web WR-001
projects: [.]
status: complete
created: "2026-12-11T22:34:19+08:00"
updated: "2026-12-11T22:36:55+08:00"
author: codex_coder
evidence: "full-text｜主文通读，核对 Fig. 3、Tables 1–6、Evaluation 与数据和代码声明，另核 GitHub 的 README、eval.py、score_results.py 及 https://huggingface.co/LingJianAI/Lingjian-1.0-Chat 模型卡。未通读补充文件或下载权重。 代码链接为 EQA 评测脚本。"
bibliography_evidence: ["https://doi.org/10.1038/s41746-026-02905-x"]
card_scope: algo_full
read_depth: full-text
evidence_loc: "full-text｜主文通读，核对 Fig. 3、Tables 1–6、Evaluation 与数据和代码声明，另核 GitHub 的 README、eval.py、score_results.py 及 https://huggingface.co/LingJianAI/Lingjian-1.0-Chat 模型卡。未通读补充文件或下载权重。 代码链接为 EQA 评测脚本。"
depth_gap: needs_code_check
---

# An expert-level vision-language model for multitask diagnostic morphology in clinical laboratories

## 痛点
<!-- 它解决的具体失败/限制是什么（用现象描述，而不是“性能不好”） -->
一个能读图、描述细胞和标出位置的模型，换到没用于训练的血液显微图像集后还有多准？

## 被挑战的隐含假设
<!-- 前人默认成立、但它指出不成立的那个假设 -->
【推断】给定各数据集的类别选项后，模型能把同一形态稳定对应到不同来源的标签。

## 核心机制的数学抽象
<!-- 去掉领域术语后的数学/结构描述：优化目标、先验、约束或统计量 -->
Lingjian 先用短图注对齐图像和术语，再联合学习长描述、专业文本和框坐标，最后训练问答。Class II 的三套数据完全留出，直接按各集标签做单选，作者声明未用其训练、调参或早停。

## 适用边界与失效条件
<!-- 什么数据/设定下它会失效（作者承认的 + 你推断的） -->
约 10 万张专有训练图，未公开完整训练流程。BMEC 涉及相邻成熟阶段、低分辨率、紧裁剪和染色差异。【核查】这些因素未被单独干预。仅确认作者后训练阶段整集留出，无法独立排除基座或网络搜集图像重合。论文基座写 Qwen3-VL-8B-Instruct，指定的 1.0-Chat 模型卡写 Qwen2.5-VL-7B-Instruct，公开权重与论文版本的对应关系待核。

## 可迁移模块
<!-- 哪个部件可以搬到别的问题上；搬过去需要满足什么前提 -->
在图文对齐之后联合学习长描述、位置与诊断问答。

## 源码可复现性评分
<!-- 0–5 分并写理由：代码是否开源、是否能跑、默认配置是否与论文一致 -->
https://github.com/newfyu/EQA2021-2025
【原文 Training implementation details】4×NVIDIA A800 80 GB，时长未报。
Class I 含 Raabin-WBC 局部细胞，Class II 为 LISC、WBC multiclass (Kaggle)、BMEC，Class III 含 PBC、Bone Marrow Cell Classification、Raabin-WBC 全视野等，另有 NCCL EQA、MRMC、MPB-394。
【原文 Table 2，整集留出】Accuracy/macro-F1，LISC 五类=0.755/0.791，WBC multiclass 四类=0.935/0.903，BMEC 红系四类=0.641/0.625。【Table 1，官方集内划分】Raabin-WBC 五类=0.9932/0.9788。【Table 3，图像级 9∶1】Raabin-WBC 全视野定位 F1@0.5=0.857。【Table 4】EQA 血细胞 Accuracy=0.913，全项目=0.930。

## 与我们课题的关系
<!-- 可选：它和我们哪个 OBS/H/I 相关 -->
封闭类别外测与开放问答采用不同标签与评分方式。

## 笔记


[来源: WR-001 · 阅读深度: full-text · 依据: full-text｜主文通读，核对 Fig. 3、Tables 1–6、Evaluation 与数据和代码声明，另核 GitHub 的 README、eval.py、score_results.py 及 https://huggingface.co/LingJianAI/Lingjian-1.0-Chat 模型卡。未通读补充文件或下载权重。 代码链接为 EQA 评测脚本。]
