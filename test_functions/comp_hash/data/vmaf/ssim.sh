#!/bin/sh

test="../../test/*"
testary=()
dst="../../dst/*"
dstary=()

for filepath in $test; do
  testary+=($filepath)
done
for filepath in $dst; do
  dstary+=($filepath)
done

for j in 1 4 9 16 25 ; do
ssim="./ssimlog/$j.txt"
psnr="./psnrlog/$j.txt"
ffmpeg -i ${testary[j]} -i ${dstary[j]} -filter_complex scale2ref,"ssim=f=$ssim" -an -f null -
ffmpeg -i ${testary[j]} -i ${dstary[j]} -filter_complex scale2ref,"psnr=f=$psnr" -an -f null -
done