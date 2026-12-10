---
title: "{title}"
domain: "medical-imaging"        # 例：medical-imaging / general-cv / ml
task: ""                          # 例：CT 低剂量去噪 / 小病灶分割
target_venues: [CVPR, ICCV, ECCV, NeurIPS, ICLR, AAAI, MICCAI]
floor_venue: MICCAI               # 底线（低于此档的不作为投稿目标；Workshop/C 类一律不投）
contribution_type: method         # method / dataset / benchmark / analysis —— 越早定越好（AURORA 教训）
research_questions: []            # 最多 2 条，可证伪、可被实验回答；其余问题应是子问题/消融
datasets: []                      # 例：[{name: LIDC-IDRI, version: v1, split: official}]
metrics: []                       # 主指标 + 临床相关指标
compute: ""                       # 例：4×A100 80G，单次实验 ≤ 12h
constraints: []                   # 临床约束（窗宽窗位、细微结构过平滑等）
language: zh-CN
status: chartering                # chartering → baselining → diagnosing → probing → designing → experimenting → writing
---

## 一段话说明课题（给一个外行审稿人看）

## 为什么现在值得做（真实痛点从哪里来）

## 不做什么（边界）

## 成功标准（什么结果出来算“这篇论文成立”）
