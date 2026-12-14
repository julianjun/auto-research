#!/bin/bash
set -euo pipefail
for module in pixels ce; do
    /usr/local/cuda/bin/nvcc -std=c++17 -O3 -arch=sm_86 --shared -Xcompiler -fPIC "src/dense_probe/${module}.cu" -o "scratch/dense-fm-plan/${module}.so"
done
