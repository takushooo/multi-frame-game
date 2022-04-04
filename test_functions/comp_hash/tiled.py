import os
import sys
import cv2
import numpy as np

from PIL import Image
import hashlib
import imagehash
import shutil
import glob
import time

from hwcounter import Timer, count, count_end

try:
    shutil.rmtree('key')
except:
    pass
os.mkdir('key')

try:
    shutil.rmtree('sub')
except:
    pass
os.mkdir('sub')

## keyframe
base = './test/sub3ddd.png'
patterns = 3
predicts = 3

keyframe = cv2.imread(base)
w, h = keyframe.shape[:2]
n = int(sys.argv[1])  # n*n sepalation
x0 = int(w/n)
y0 = int(h/n)
c = [keyframe[x0*x:x0*(x+1), y0*y:y0*(y+1)] for x in range(n) for y in range(n)]
for i, img in enumerate(c):
    cv2.imwrite(os.path.join('./key/', '{}.png'.format(i)), img)

## subframe
files = glob.glob('./test/*')
for file in files:
    tmp = './sub/'+str(os.path.basename(file).split('.', 1)[0])[3:]
    try:
        shutil.rmtree(tmp)
    except:
        pass
    os.mkdir(tmp)

    subframe = cv2.imread(file)
    c = [subframe[x0*x:x0*(x+1), y0*y:y0*(y+1)] for x in range(n) for y in range(n)]
    for i, img in enumerate(c):
        cv2.imwrite(os.path.join(tmp, '{}.png'.format(i)), img)

## hash
tiles_count = n*n # all tiles of key-frame are unique
start = count()
for i in range(n*n):
    keyhash = imagehash.phash(Image.open('./key/{}.png'.format(i)))
    for file in files:
        tmp = './sub/'+str(os.path.basename(file).split('.', 1)[0])[3:]
        subhash = imagehash.phash(Image.open(os.path.join(tmp, '{}.png'.format(i))))
        if keyhash == subhash:
            #pass
            os.remove(os.path.join(tmp, '{}.png'.format(i)))
        else:
            #print(os.path.join(tmp, '{}.png'.format(i))+' is unique.')
            tiles_count = tiles_count + 1
elapsed = count_end() - start
print(f'elapsed cycles: {elapsed}')
#print(str(count) + '/' + str(n*n*patterns**predicts) + ' tiles are unique.')
percentile = (1 - tiles_count / (n*n*patterns**predicts)) * 100
print(','+'{:.2f}'.format(percentile)+',')