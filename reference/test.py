import time
import threading

def prophet(num):
    global current_frame
    print("I'm a prophet %d" % (num))
    i = 1
    while True:
        target_frame = current_frame + 10
        while i < target_frame:
            print("frame %d @ %d" % (i, num))
            time.sleep(0.05)
            i += 1

def main():
    global current_frame
    i = 0
    while True:
        print("gaming loop frame %d @ main" % (i))
        i += 1
        current_frame=i
        time.sleep(0.1)


if __name__ == "__main__":
    thread1 = threading.Thread(target=main)
    thread2 = threading.Thread(target=prophet,args=(1,))
    thread3 = threading.Thread(target=prophet,args=(2,))
    thread4 = threading.Thread(target=prophet,args=(3,))
    thread5 = threading.Thread(target=prophet,args=(4,))

    thread1.start()
    thread2.start()
    thread3.start()
    thread4.start()
    thread5.start()

    thread1.join()
    print("ending")