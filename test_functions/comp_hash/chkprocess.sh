#!/bin/sh

#for i in {1..10} ; do
for i in {100..200}; do
    cp ../../dst/${i}/sub* ./test
    for j in 1 2 4 8 16 32; do
        echo ${j}
        python3 tiled.py ${j}
    done
done