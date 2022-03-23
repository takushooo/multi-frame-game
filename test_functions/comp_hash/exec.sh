#!/bin/sh

python3 multiprocessed-tiled.py $1
python3 join.py $1