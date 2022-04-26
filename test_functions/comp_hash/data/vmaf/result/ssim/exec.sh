#for i in {1..10}; do
for i in 1 4 9 16 25; do
    echo ${i}
    python3 avg.py ${i}.txt
done