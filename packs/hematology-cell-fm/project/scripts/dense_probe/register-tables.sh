#!/bin/bash
set -euo pipefail
id=$1
mode=$2
export RH_AGENT=codex_coder
folder=(experiments/"$id"-*)
test -e "${folder[0]}/budget.json"
rh exp new --title "$id 分数汇总和本地错例排版" --kind other --category infra --task T027 --question N0030 \
  --purpose "按 $id 已有逐图计数做配对分组重抽样、核对固定种子和原图顺序，生成可复核的附件。" \
  --why-human '需要把训练输出还原成可逐图核对的差值和区间。' \
  --how-brief '只读取这项实验的固定计数和已存预测，按原图或可追溯组计算并排版。' \
  --guardrail '仅做 CPU 汇总，不增加模型训练或实验条件。' \
  --config configs/dense_probe/probe.json -- env CUDA_VISIBLE_DEVICES= bash scripts/dense_probe/run.sh scripts/dense_probe/summarize.py "${folder[0]}" "$mode"
