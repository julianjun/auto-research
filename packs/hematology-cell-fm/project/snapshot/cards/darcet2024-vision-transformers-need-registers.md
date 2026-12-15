---
id: "CARD:darcet2024-vision-transformers-need-registers"
title: Vision Transformers Need Registers
authors: [Timothée Darcet, Maxime Oquab, Julien Mairal, Piotr Bojanowski]
year: 2024
venue: ICLR
arxiv_id: "2309.16588"
url: "https://proceedings.iclr.cc/paper_files/paper/2024/hash/0b408293619f725fd30162af057e531a-Abstract-Conference.html"
code_url: "https://github.com/facebookresearch/dinov2"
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
evidence_loc: WR-035 P21，网页端记录。正文选读 §2–3，图3–8，表1–3，附录图12–15、表5。dinov2/models/vision_transformer.py 225–250。WR-043 核图 3–4。
depth_gap: needs_fulltext
---

# Vision Transformers Need Registers

## 痛点
<!-- 它解决的具体失败/限制是什么（用现象描述，而不是“性能不好”） -->
背景异常令冻结模型目标发现退化

## 被挑战的隐含假设
<!-- 前人默认成立、但它指出不成立的那个假设 -->
（待填写）

## 核心机制的数学抽象
<!-- 去掉领域术语后的数学/结构描述：优化目标、先验、约束或统计量 -->
新训练加入可学额外 token，输出分离，比较无此项配方

## 适用边界与失效条件
<!-- 什么数据/设定下它会失效（作者承认的 + 你推断的） -->
干预与诊断规模不同，读出投影和偏置要选 阈值与时点受模型和训练过程限制，没有覆盖 DinoBloom 各规格。

## 可迁移模块
<!-- 哪个部件可以搬到别的问题上；搬过去需要满足什么前提 -->
新训练加入可学额外 token，输出分离，比较无此项配方

## 源码可复现性评分
<!-- 0–5 分并写理由：代码是否开源、是否能跑、默认配置是否与论文一致 -->
https://github.com/facebookresearch/dinov2
诊断 g/14，干预用 IN22k ViT-L 和 B，图文另用 Shutterstock。VOC07/12 与 COCO20k
表3 DINOv2 VOC07 35.3→55.4，OpenCLIP 38.8→37.1 CorLoc，无逐图 CI 图 3 在所测 DINOv2-g/14 中，2.37% 的图块范数大于 150。图 4 的同类异常主要见于三个大规格。
WR-035 网页端报告所引代码或说明文件，未在本地复跑。正文选读 §2–3，图3–8，表1–3，附录图12–15、表5。dinov2/models/vision_transformer.py 225–250

## 与我们课题的关系
<!-- 可选：它和我们哪个 OBS/H/I 相关 -->
none

## 笔记


[来源: WR-035 · 阅读深度: full-text+code · 依据: WR-035 P21，网页端记录。正文选读 §2–3，图3–8，表1–3，附录图12–15、表5。dinov2/models/vision_transformer.py 225–250。WR-043 核图 3–4。]
