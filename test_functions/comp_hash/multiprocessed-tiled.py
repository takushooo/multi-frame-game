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

import threading
import multiprocessing

import ffmpeg

## keyframe
def keyframe(file, dst, num):
    base = file
    tmp = './keyenc'

    frame = cv2.imread(base)
    w, h = frame.shape[:2]
    n = int(num)  # n*n sepalation
    x0 = int(w/n)
    y0 = int(h/n)
    c = [frame[x0*x:x0*(x+1), y0*y:y0*(y+1)] for x in range(n) for y in range(n)]
    for i, img in enumerate(c):
        cv2.imwrite(os.path.join(dst, '{}.png'.format(i)), img)
        stream = ffmpeg.input(os.path.join(dst, '{}.png'.format(i)))
        stream = ffmpeg.output(stream, os.path.join(tmp, '{}encoded.jpg'.format(i)), qp=sys.argv[2])
        ffmpeg.run(stream, overwrite_output=True)

## subframe
def subframe(path, num):
    files = glob.glob(path)
    for file in files:
        tmp = './sub/'+str(os.path.basename(file).split('.', 1)[0])[3:]
        try:
            shutil.rmtree(tmp)
        except:
            pass
        os.mkdir(tmp)

        frame = cv2.imread(file)
        n = int(num)  # n*n sepalation
        w, h = frame.shape[:2]
        x0 = int(w/n)
        y0 = int(h/n)
        c = [frame[x0*x:x0*(x+1), y0*y:y0*(y+1)] for x in range(n) for y in range(n)]
        for i, img in enumerate(c):
            cv2.imwrite(os.path.join(tmp, '{}.png'.format(i)), img)

## hash
def chkhash(file, src, num):
    n = int(num)
    for i in range(n*n):
        keyhash = imagehash.phash(Image.open(os.path.join(src, '{}.png'.format(i))))
        tmp = './sub/'+str(os.path.basename(file).split('.', 1)[0])
        start_time = time.perf_counter()
        subhash = imagehash.phash(Image.open(os.path.join(tmp, '{}.png'.format(i))))
        execution_time = time.perf_counter() - start_time
        #print(execution_time)
        if keyhash == subhash:
            #print('Duplicate-Tile is detected.')
            os.remove(os.path.join(tmp, '{}.png'.format(i)))
            #pass
        else:
            stream = ffmpeg.input(os.path.join(tmp, '{}.png'.format(i)))
            stream = ffmpeg.output(stream, os.path.join(tmp, '{}encoded.jpg'.format(i)), qp=sys.argv[2])
            ffmpeg.run(stream, overwrite_output=True)

def chkhash_wrapper(args):
    return chkhash(*args)

def poolhash(path, src, num):
    files = glob.glob(path)
    values = []
    for file in files:
        value = [file, src, num]
        values.append(value)
    with multiprocessing.Pool(processes=8) as pool:
        pool.map(chkhash_wrapper, values)

if __name__ == '__main__':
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
    try:
        shutil.rmtree('keyenc')
    except:
        pass
    os.mkdir('keyenc')

    num = sys.argv[1]
    operations = 3
    predicts = 3
    keyframe('./test/sub3ddd.png', './key/', num)
    subframe('./test/*', num)
    poolhash('./sub/*', './key/', num)