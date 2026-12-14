#!/bin/bash
# Register a selected T027 item after the preceding item's compute is complete.
set -euo pipefail
export RH_AGENT=codex_coder
mode=$1
devices=$2
shift 2
budget=$(bash scripts/dense_probe/run.sh - "$@" <<'PY'
import json,sys,math
from pathlib import Path
runs=[]
for name in sys.argv[1:]:
    if not (name.startswith('EXP-') and name[4:].isdigit()):raise ValueError(name)
    root,=Path('experiments').glob(name+'-*')
    assert (root/'exit_code').read_text().strip()=='0'
    runs.append(json.loads((root/'budget.json').read_text()))
limit=json.loads(Path('configs/dense_probe/probe.json').read_text())['wall_budget_s']
print(math.floor(limit-sum(r['used'] for r in runs)))
PY
)
test "$budget" -gt 0
if [[ $mode == fov ]]; then
    title='全视野骨髓与密集血细胞分割及跨库 0/1/5 张迁移'
    lens=lens.pixel-vs-instance
    why='从单颗细胞换成一整幅视野，领域模型还能找准细胞和不同谱系吗？'
    how='八个模型在骨髓标注前景、六个谱系及密集红白细胞上分别训练线性头，另把骨髓前景头直接用在外部白细胞图上。'
    g1='骨髓按官方患者折隔离。BBBC 是红白混合前景，按原图分组。'
    g2='UNIVALI 缺可核实的增强母图链，只作直接迁移描述。Backes 缺明确许可。'
    exp='血液模型在骨髓谱系上可能保留优势。RedDino 的涂片预训练也可能让它在多细胞场景更稳。'
    label=BM
elif [[ $mode == depth ]]; then
    title='批归一化与第 6、9、12 层对分割差距的影响'
    lens=lens.probe-with-control
    why='换一种读出方式之后，领域模型与通用模型的差距会改变吗？'
    how='各自从原图提取五个层的特征，在两种裁图和两个全视野任务上比较末层、有无批归一化、末四层拼接和中间单层，并检查跨库直测。'
    g1='本项单独提取特征和选源学习率。主头与第 12 层单层是同一对照。'
    g2='去掉批归一化同时改变优化，四层拼接也改变宽度。偏移和空间统计不能单独证明因果关系。'
    exp='中间单层或取消头部批归一化可能缩小部分跨库差距，域内与跨库的变化可能不同。'
    label=WB到Raabin
else
    exit 2
fi
echo "Allocated remaining time $budget seconds on devices $devices"
rh exp new --kind explore --task T027 --question N0030 --title "$title" --purpose "$why" \
    --why-human "$why" --how-brief "$how" --guardrail "$g1" --guardrail "$g2" \
    --expect "$exp" --lens "$lens" --config configs/dense_probe/probe.json \
    --headline-metric "${label}_DinoBloom-B_差值" --headline-metric "${label}_RedDino-B_差值" \
    -- env "CUDA_VISIBLE_DEVICES=$devices" "BUDGET_S=$budget" bash scripts/dense_probe/run.sh scripts/dense_probe/run.py "$mode"
