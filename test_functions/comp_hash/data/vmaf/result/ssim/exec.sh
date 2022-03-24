for i in {1..10}; do
    echo ${i}
    python3 avg.py ssim${i}.txt
done