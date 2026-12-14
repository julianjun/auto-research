#!/bin/bash
set -eu
export nnUNet_raw="$PWD/scratch/dense-transfer/work/nnUNet_raw"
export nnUNet_preprocessed="$PWD/scratch/dense-transfer/work/nnUNet_preprocessed"
export nnUNet_results="$RH_EXP_DIR/results" nnUNet_n_proc_DA=6
mkdir -p "$nnUNet_preprocessed" "$nnUNet_results"
if [ "$1" = plan ]; then
  bash scripts/dense-transfer/run.sh -m nnunetv2.experiment_planning.plan_and_preprocess_entrypoints -d 122 -c 2d -npfp 6 -np 6 --verify_dataset_integrity
else
  bash scripts/dense-transfer/run.sh scripts/dense-transfer/nn-timing.py
fi
