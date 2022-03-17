import os
import cv2
import glob
import numpy as np
from PIL import Image
from natsort import natsorted
import shutil

# 所定のフォルダ内にある jpg ファイルを連続で読み込んでリスト化する
files = glob.glob('./key/*')

try:
    shutil.rmtree('dst')
except:
    pass
os.mkdir('dst')

# 空のリストを準備
files = glob.glob('./test/*')
for file in files:
    d = []
    keys = glob.glob('./key/*')
    for key in natsorted(keys):
        tmp = './sub/'+str(os.path.basename(file).split('.', 1)[0])[3:]+'/'+str(os.path.basename(key).split('.', 1)[0])+'.png'
        if os.path.isfile(tmp):
            img = Image.open(tmp)
            print(tmp)
        else:
            img = Image.open(key)    # img は'JpegImageFile' object
            print(key)
        img = np.asarray(img)  # np.asarrayで img を ndarray に変換
        d.append(img)          # d にappend で img を追加

    # 画像の高さ方向と幅方向を結合 (todo n対応)
    img_x = np.vstack((np.hstack(d[0:4]),
                       np.hstack(d[4:8]),
                       np.hstack(d[8:12]),
                       np.hstack(d[12:16])
                      ))
    # 色をBGR から RGB に変更
    img_x = cv2.cvtColor(img_x, cv2.COLOR_BGR2RGB)
    cv2.imwrite(os.path.join('./dst/{}.png'.format(str(os.path.basename(file).split('.', 1)[0])[3:])), img_x)