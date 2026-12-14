#!/bin/bash
set -euo pipefail
umask 077
export PYTHONPATH="$PWD/src:$PWD/scratch/dense-transfer/packages:$PWD/scratch/transfer-plan/lib:$HOME/models/dinobloom/source/facebookresearch-dinov2-7764ea0"
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 NUMEXPR_NUM_THREADS=1
export HF_HUB_OFFLINE=1 XFORMERS_DISABLED=1 PYTHONDONTWRITEBYTECODE=1 PYTHONUNBUFFERED=1 CUDA_DEVICE_ORDER=PCI_BUS_ID
export MPLCONFIGDIR="$PWD/scratch/bloom-audit/work/mpl"
test -n "${RH_EXP_DIR:-}"
p=/memory/julian_jun/conda_envs/DL/bin/python
s=$1; shift
if [[ "$s" = paired ]]; then
  script=$1; shift
  CUDA_VISIBLE_DEVICES=2 "$p" scripts/bloom-audit/"$script".py bloom "$@" & first=$!
  CUDA_VISIBLE_DEVICES=3 "$p" scripts/bloom-audit/"$script".py dino "$@" & second=$!
  ret=0; wait "$first" || ret=1; wait "$second" || ret=1; exit "$ret"
fi
exec "$p" scripts/bloom-audit/"$s".py "$@"
