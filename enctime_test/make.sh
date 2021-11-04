#!/bin/sh
for i in {1..24}
do
    width=`expr 160 "*" ${i}`
    height=`expr 90 "*" ${i}`
    width_zfill=`printf %04d ${width}`
    height_zfill=`printf %04d ${height}`
    convert -size ${width}x${height} main.png ./src/${width_zfill}.png
    echo ${width_zfill}
done