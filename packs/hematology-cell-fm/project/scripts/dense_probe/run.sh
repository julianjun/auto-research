#!/bin/bash
set -euo pipefail
umask 077
export OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 NUMEXPR_NUM_THREADS=1
export PYTHONDONTWRITEBYTECODE=1 PYTHONUNBUFFERED=1 HF_HUB_OFFLINE=1 XFORMERS_DISABLED=1
export CUDA_DEVICE_ORDER=PCI_BUS_ID
export PYTHONPATH="$PWD/src:$HOME/home/hema-foundation/artifacts/hema_ssl_r2_20261127/deps:$HOME/models/dinobloom/source/facebookresearch-dinov2-7764ea0"
export MPLCONFIGDIR="$PWD/scratch/dense-fm-plan/mpl"
exec /memory/julian_jun/conda_envs/DL/bin/python "$@"
