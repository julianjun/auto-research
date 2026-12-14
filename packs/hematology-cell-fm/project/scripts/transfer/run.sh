#!/usr/bin/env bash
set -euo pipefail
umask 077
export PYTHONPATH="$PWD/src:$PWD/scratch/transfer-plan/lib:$HOME/models/dinobloom/source/facebookresearch-dinov2-7764ea0"
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 NUMEXPR_NUM_THREADS=1
export HF_HUB_OFFLINE=1 XFORMERS_DISABLED=1 PYTHONDONTWRITEBYTECODE=1 PYTHONUNBUFFERED=1
exec /memory/julian_jun/conda_envs/DL/bin/python "$@"
