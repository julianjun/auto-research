---
id: protocol.entry-78a7738d53a4
title: 涂片复核时分开记录未核区域和分类计数分母
kind: protocol
tags: [标注范围, 分母, 涂片, 复核]
applies_to: []
cost: ""
sources:
- ref: LVIS, CVPR 2019 §2 及 lvis-api eval.py
- ref: Machine-based detection and classification for bone marrow aspirate differential counts, Laboratory Investigation 2020，区域与标注
- ref: Overview of TREC 2004，Terabyte track。未判对象与负例的类比
status: needs_check
scope: project
added_by: codex_coder
added: 2026-12-14
---

## 什么时候用

同一涂片里的细胞在专病轮廓、候选复核和分类计数中扮演不同角色。希望知道漏掉某类细胞时，复核负担和计数构成会往哪边偏。

## 最小做法

把视野、用途、类别和是否核完分开登记。先标出明确有、经核实没有、未核全与范围外，未核全不直接算错。另取不依赖预测的随机小视野，遮住预测和原标独立点完。对同一候选清单，在同一用途下保留两份判定，用一对一匹配区别补回的对象、多报的碎片与重复。另报命中对象中的目标比例和原有可计数对象中的目标比例。后者只在分母可核对时计算。

## 看什么信号

仅改变评分时检查同一候选的得失，以及另组视野上选择是否稳定。仅改变检出时，分别看目标和其他可计数细胞保留率，保留率相等时不预期出现系统性构成偏移。阴性核查不足时给上下界。这个诊断尚未在本课题验证。
