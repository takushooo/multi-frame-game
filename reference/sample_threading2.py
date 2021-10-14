from concurrent.futures import ThreadPoolExecutor
import time
import random

def make_udon(kind):
    wait = int(random.randint(1, 6))
    print('%d で %sうどんを作ります。' % (wait, kind))
    time.sleep(wait)
    return kind + 'うどん'

kinds = ['たぬき', 'かけ', 'ざる', 'きつね', '天ぷら', '肉']
executor = ThreadPoolExecutor(max_workers=6)
futures = []

for kind in kinds:
    print('%sうどん オーダー入りました。' % kind)
    future = executor.submit(make_udon, kind)
    futures.append(future)

#for future in futures:
#    print('%sお待たせしました。' % future.result())

while futures:
    for future in futures:
        if future.done():
            print('%sお待たせしました。' % future.result())
            futures.remove(future)
        else:
            continue
executor.shutdown()