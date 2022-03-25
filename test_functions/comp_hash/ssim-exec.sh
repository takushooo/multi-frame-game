#!/bin/sh

#for i in {4..461}; do
for i in {100..200}; do
    cp ../../dst/${i}/sub* ./test
    for j in 1 2 4 8 16 32; do
        python3 multiprocessed-tiled.py ${j}
        python3 join.py ${j}
        cd data/vmaf/
        bash ssim.sh
        cat ssimlog/* >> result/ssim/ssim${j}.txt
        cd ../../
    done
done