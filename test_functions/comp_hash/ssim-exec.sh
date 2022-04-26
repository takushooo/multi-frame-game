#!/bin/sh

for j in `seq 1 5`; do
    for k in `seq 0 51`; do
        python3 multiprocessed-tiled.py ${j} ${k}
        python3 join.py ${j}
        bash ssimpsnr.sh
        cat ./ssimlog/*.txt >> ./ssimlog/result/ssim-${j}tiles-${k}qp.txt
        cat ./psnrlog/*.txt >> ./psnrlog/result/psnr-${j}tiles-${k}qp.txt
    done
done