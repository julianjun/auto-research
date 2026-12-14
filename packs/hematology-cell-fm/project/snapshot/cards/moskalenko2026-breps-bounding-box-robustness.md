---
id: "CARD:moskalenko2026-breps-bounding-box-robustness"
title: "BREPS: Bounding-Box Robustness Evaluation of Promptable Segmentation"
authors:
- Andrey Moskalenko
- Danil Kuznetsov
- Irina Dudko
- Anastasiia Iasakova
- Nikita Boldyrev
- Denis Shepelev
- Andrei Spiridonov
- "Андрей Владимирович Кузнецов"
year: 2026
venue: AAAI
doi: 10.1609/aaai.v40i10.37757
arxiv_id: "2601.15123"
url: "https://ojs.aaai.org/index.php/AAAI/article/view/37757"
code_url: "https://github.com/emb-ai/BREPS"
tags: []
abstraction_tags: []
verified: verified
source: web WR-035
projects: [.]
status: draft
created: "2026-12-13T12:14:37+08:00"
updated: "2026-12-13T12:14:37+08:00"
author: codex_coder
card_scope: algo_full
read_depth: full-text+code
evidence_loc: WR-035 P33，网页端记录。选读 §3–4 表1–3、图3、5，evaluate_model_user.py 第338、444、564行。AAAI卷40第10期 Computer Vision VII
depth_gap: null
---

# BREPS: Bounding-Box Robustness Evaluation of Promptable Segmentation

## 痛点
<!-- 它解决的具体失败/限制是什么（用现象描述，而不是“性能不好”） -->
标注者对同一对象一次画框所得质量分散

## 被挑战的隐含假设
<!-- 前人默认成立、但它指出不成立的那个假设 -->
（待填写）

## 核心机制的数学抽象
<!-- 去掉领域术语后的数学/结构描述：优化目标、先验、约束或统计量 -->
不更新模型，既收人画框又单独优化框，分别报告

## 适用边界与失效条件
<!-- 什么数据/设定下它会失效（作者承认的 + 你推断的） -->
众包预先指定对象，不能代表自由寻找或专家交互时间

## 可迁移模块
<!-- 哪个部件可以搬到别的问题上；搬过去需要满足什么前提 -->
不更新模型，既收人画框又单独优化框，分别报告

## 源码可复现性评分
<!-- 0–5 分并写理由：代码是否开源、是否能跑、默认配置是否与论文一致 -->
https://github.com/emb-ai/BREPS
十集500图，2500人各批次共25000框，每图50。对照真值紧框
表1和3 ADE20K SAM-B 人框62.17±15.73、紧框79.93 IoU（百分制），±为逐图用户SD的均值
WR-035 网页端报告所引代码或说明文件，未在本地复跑。选读 §3–4 表1–3、图3、5，evaluate_model_user.py 第338、444、564行。AAAI卷40第10期 Computer Vision VII

## 与我们课题的关系
<!-- 可选：它和我们哪个 OBS/H/I 相关 -->
none

## 笔记


[来源: WR-035 · 阅读深度: full-text+code · 依据: WR-035 P33，网页端记录。选读 §3–4 表1–3、图3、5，evaluate_model_user.py 第338、444、564行。AAAI卷40第10期 Computer Vision VII]
