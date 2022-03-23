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

for j in {0..26} ; do
vm="./vmaflog/${j}.json"

ffmpeg -i ${testary[j]} \
       -i ${dstary[j]} \
       -filter_complex \
       scale2ref,"libvmaf=vmaf_v0.6.1.json:model_path=./vmaf-2.1.1/model/vmaf_v0.6.1.json:log_path=$vm:log_fmt=json:n_threads=2" \
       -an \
       -f null -
done