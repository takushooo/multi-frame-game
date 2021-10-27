import time
import threading
import os
import shutil

from PIL import Image, ImageDraw

def prophet(num):
    global current_frame
    print("I'm a prophet %d" % (num))
    i = 1
    while True:
        target_frame = current_frame + 10
        while i < target_frame:
            print("frame %d @ %d" % (i, num))
            render(str(num)+str(i))
            time.sleep(0.05)
            i += 1

def render(name):
    im = Image.new('RGB', (500, 300), (128, 128, 128))
    draw = ImageDraw.Draw(im)

    draw.ellipse((100, 100, 120, 120), fill=(255, 0, 0), outline=(0, 0, 0))
    draw.rectangle((200, 100, 300, 200), fill=(0, 192, 192), outline=(255, 255, 255))
    draw.line((350, 200, 450, 100), fill=(255, 255, 0), width=10)
    draw.text((25, 160), 'Test Message\nExample', fill='red', spacing=10, align='right')

    #im.show()
    im.save('./dst/pillow'+str(name)+'.png', quality=95)

def main():
    global current_frame
    i = 0
    while True:
        print("gaming loop frame %d @ main" % (i))
        i += 1
        current_frame=i
        time.sleep(0.1)


if __name__ == "__main__":
    try:
        shutil.rmtree('dst')
    except:
        pass
    os.mkdir('dst')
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