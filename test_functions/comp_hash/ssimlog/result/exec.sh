#!/bin/sh

dir_path='./'
dirs=`find $dir_path -type f -name '*.txt'`
rm ssim.csv

for dir in $dirs; do
    tile=`echo $dir | cut -c 8`
    qp=`echo \`echo $dir | cut -c 15-\` | rev | cut -c 7- | rev`
    echo -n $tile
    echo -n ','
    echo -n $qp
    python3 avg.py $dir
done > ssim.csv