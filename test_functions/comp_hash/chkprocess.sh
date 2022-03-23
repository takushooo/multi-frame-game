#!/bin/sh

for i in {1..10} ; do
    echo ${i}
    python3 tiled.py ${i}
done