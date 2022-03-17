import os
import sys
import glob
import shutil
import cv2

## make src
try:
    shutil.rmtree('./src')
except:
    pass
os.mkdir('./src')

files = glob.glob('./test/*')
num = 0
for file in files:
    base = cv2.imread(file)
    w, h = base.shape[:2]
    tmp = './src/'+str(num).zfill(3)+'.png'
    src = cv2.imwrite(tmp, base)
    num += 1