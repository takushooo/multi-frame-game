import time
import threading
from concurrent.futures import ThreadPoolExecutor


def spam():
    for i in range(3):
        time.sleep(1)
        print("thread: {}, value: {}".format(threading.get_ident(), i))

tpool = ThreadPoolExecutor(max_workers=3)
for i in range(6):
    print("Threads: {}".format(len(tpool._threads)))  # スレッド数を表示
    tpool.submit(spam)
print("main thread exit.")