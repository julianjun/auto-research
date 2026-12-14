---
id: "CARD:jiang2025-vision-transformers-don-t"
title: Vision Transformers Don't Need Trained Registers
authors: [Nicholas Jiang, Amil Dravid, Alexei Efros, Yossi Gandelsman]
year: 2025
venue: Advances in Neural Information Processing Systems 38
doi: 10.52202/085713-1891
arxiv_id: "2506.08010"
url: "https://proceedings.neurips.cc/paper_files/paper/2025/hash/51bae6441380c4c4cab87f430be89ac2-Abstract-Conference.html"
code_url: "https://github.com/nickjiang2378/test-time-registers"
tags: []
abstraction_tags: []
verified: verified
source: web WR-035
projects: [.]
status: draft
created: "2026-12-13T12:12:41+08:00"
updated: "2026-12-13T12:12:41+08:00"
author: codex_coder
card_scope: algo_full
read_depth: full-text+code
evidence_loc: WR-035 P22，网页端记录。选读 §3–5、算法1–2、表2–5、13、图30–31。shared/hook_fn.py 13–25 和 utils.py 120–123
depth_gap: null
---

# Vision Transformers Don't Need Trained Registers

## 痛点
<!-- 它解决的具体失败/限制是什么（用现象描述，而不是“性能不好”） -->
已部署骨干需恢复发现能力且避免全量重训

## 被挑战的隐含假设
<!-- 前人默认成立、但它指出不成立的那个假设 -->
（待填写）

## 核心机制的数学抽象
<!-- 去掉领域术语后的数学/结构描述：优化目标、先验、约束或统计量 -->
定位异常神经元，前向把激活转移到额外 token，无梯度

## 适用边界与失效条件
<!-- 什么数据/设定下它会失效（作者承认的 + 你推断的） -->
要校准神经元和搜索层，不是零开销。代码取极值范围需按实际调用确认

## 可迁移模块
<!-- 哪个部件可以搬到别的问题上；搬过去需要满足什么前提 -->
定位异常神经元，前向把激活转移到额外 token，无梯度

## 源码可复现性评分
<!-- 0–5 分并写理由：代码是否开源、是否能跑、默认配置是否与论文一致 -->
https://github.com/nickjiang2378/test-time-registers
DINOv2-L/14，OpenCLIP-B/16，VOC07/12、COCO20k、ADE20K、NYUd 和 ImageNet，探针有监督
表5 原/训练/推理 DINOv2 VOC07 32.2/56.2/53.8，附表13 ADE 原48.27±0.15、推理49.13±0.11（三种子95% CI）
WR-035 网页端报告所引代码或说明文件，未在本地复跑。选读 §3–5、算法1–2、表2–5、13、图30–31。shared/hook_fn.py 13–25 和 utils.py 120–123

## 与我们课题的关系
<!-- 可选：它和我们哪个 OBS/H/I 相关 -->
none

## 笔记


[来源: WR-035 · 阅读深度: full-text+code · 依据: WR-035 P22，网页端记录。选读 §3–5、算法1–2、表2–5、13、图30–31。shared/hook_fn.py 13–25 和 utils.py 120–123]
