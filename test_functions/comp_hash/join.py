import os
import sys
import cv2
import glob
import numpy as np
from PIL import Image
from natsort import natsorted
import shutil
import time

files = glob.glob('./key/*')

try:
    shutil.rmtree('dst')
except:
    pass
os.mkdir('dst')

files = glob.glob('./test/*')
start_time = time.perf_counter()
for file in files:
    tiles = []
    keys = glob.glob('./keyenc/*')
    for key in natsorted(keys):
        #tmp = './sub/'+str(os.path.basename(file).split('.', 1)[0])[3:]+'/'+str(os.path.basename(key).split('.', 1)[0])+'.png'
        tmp = './sub/'+str(os.path.basename(file).split('.', 1)[0])[3:]+'/'+str(os.path.basename(key).split('.', 1)[0])+'.jpg'
        #print(tmp)
        if os.path.isfile(tmp):
            img = Image.open(tmp)
            #print(tmp)
        else:
            img = Image.open(key)
            #print(key)
        img = np.asarray(img)  # img -> ndarray
        tiles.append(img)

    # join
    n = int(sys.argv[1])
    arrays = []
    for i in range(n):
        arrays.append(np.hstack(tiles[n*i:n*(i+1)]))
    img_x = np.vstack(arrays)
    img_x = cv2.cvtColor(img_x, cv2.COLOR_BGR2RGB) # BGR -> RGB
    cv2.imwrite(os.path.join('./dst/{}.jpg'.format(str(os.path.basename(file).split('.', 1)[0])[3:])), img_x)
execution_time = time.perf_counter() - start_time
print(execution_time)