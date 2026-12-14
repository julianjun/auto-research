#!/bin/bash
set -euo pipefail
export RH_AGENT=codex_coder
run=$1
report=$2
path=(experiments/"$report"-*)
p=${path[0]}
test "$(cat "$p/exit_code")" -eq 0
mode=$(python -c "import json,glob;print(json.load(open(glob.glob('experiments/$run-*/budget.json')[0]))['mode'])")
args=(--file "$p/headlines.json")
for name in scores paired change sources support missing diagnostics bn strata lr seeds denominators examples; do
    if [[ -f "$p/$name.csv" ]] && [[ $(stat -c%s "$p/$name.csv") -lt 2097152 ]]; then
        args+=(--table "$p/$name.csv")
    fi
done
for name in DINOv2 DINOv3; do
    f="$p/gaps-$name.png"
    if [[ -s $f ]];then args+=(--figure "$f");fi
done
case $mode in
    crop) keys=(wb-wb-0 wb-rb-0 wb-ssl1-0 wb-seg-0 wb-krd-0 rb-wb-0 wb-rb-5) ;;
    fov) keys=(bm-bm-0 bm6-bm6-0 bb-bb-0 bm-uni-0) ;;
    depth) keys=(wb-rb-0 rb-wb-0 bm-bm-0 bb-bb-0) ;;
esac
for token in "${keys[@]}"; do
    for family in DinoBloom RedDino; do
        f="$p/cases/$token-last-$family-B.jpg"
        if [[ -s $f ]];then args+=(--badcase "$f");fi
    done
done
rh exp metrics "$run" "${args[@]}"
rh exp digest "$run" --display "$p/panel.json"
