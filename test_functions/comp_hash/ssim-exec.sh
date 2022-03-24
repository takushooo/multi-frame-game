#!/bin/sh

for i in {1..10}; do
    python3 multiprocessed-tiled.py ${i}
    python3 join.py ${i}
    cd data/vmaf/
    bash ssim.sh
    cat ssimlog/* >> result/ssim/ssim${i}.txt
    cd ../../
done