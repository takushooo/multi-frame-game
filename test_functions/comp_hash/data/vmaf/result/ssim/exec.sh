#for i in {1..10}; do
for i in 1 2 4 8 16 32; do
    echo ${i}
    python3 avg.py ssim${i}.txt
done