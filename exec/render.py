import time
import threading
from PIL import Image
import os
import glob
import shutil

import tracemalloc

import breakout

def get_ps(num):
    global current_frame
    #print("I'm a get_ps %d" % (num))
    i = 1
    while True:
        pathlist = glob.glob("./cached_frame/*")
        if len(pathlist) > 0:
            try:
                #print(len(pathlist))
                render(pathlist[num-1])
            except:
                pass

def render(path):
    log_memory()
    src = shutil.move(path, './rendered_frame/'+str(time.monotonic_ns())+'.ps')
    dest='./rendered_frame/'+str(time.monotonic_ns())+'.png'
    img = Image.open(src)
    img.save(dest)
    os.remove(src)

def main(window, _window):
    global current_frame
    breakout.Game(window, _window,width=600, height=480).start()

def format_bytes(self, size): ## 使用メモリ計測
    power = 2 ** 10  # 2**10 = 1024
    n = 0
    power_labels = ['B', 'KB', 'MB', 'GB', 'TB']
    while size > power and n <= len(power_labels):
        size /= power
        n += 1
    return 'current used memory: {:.3f} {}'.format(size, power_labels[n])
    #return '{:.3f}'.format(size)
def log_memory():
    snapshot = tracemalloc.take_snapshot()
    size = sum([stat.size for stat in snapshot.statistics('filename')])
    print(format_bytes(size))


if __name__ == "__main__":
    try:
        shutil.rmtree('cached_frame')
    except:
        pass
    os.mkdir('cached_frame')
    try:
        shutil.rmtree('rendered_frame')
    except:
        pass
    os.mkdir('rendered_frame')
    try:
        shutil.rmtree('dst')
    except:
        pass
    os.mkdir('dst')

    tracemalloc.start()
    window1 = threading.Thread(target=main,args=('window', '_window'))
    thread1 = threading.Thread(target=get_ps,args=(1,))
    thread2 = threading.Thread(target=get_ps,args=(2,))
    thread3 = threading.Thread(target=get_ps,args=(3,))
    thread4 = threading.Thread(target=get_ps,args=(4,))
    #thread5 = threading.Thread(target=get_ps,args=(5,))
    #thread6 = threading.Thread(target=get_ps,args=(6,))
    #thread7 = threading.Thread(target=get_ps,args=(7,))
    #thread8 = threading.Thread(target=get_ps,args=(8,))
    #thread9 = threading.Thread(target=get_ps,args=(9,))

    window1.start()
    thread1.start()
    thread2.start()
    thread3.start()
    thread4.start()
    #thread5.start()
    #thread6.start()
    #thread7.start()
    #thread8.start()
    #thread9.start()

    window1.join()
    print("ending")