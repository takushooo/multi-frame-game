import tkinter as tk
from PIL import Image, ImageTk
import threading
import os
import shutil
import sys

def display():
    global img
    global count
    global threads
    global TICK
    while True:
        try:
            filepath = './dst/'+str(count)
            filename = filepath+'/main.png'
            img = ImageTk.PhotoImage(Image.open(filename))
            count+=1
            canvas.itemconfig(canvas_im, image=img, anchor = tk.NW)
            #shutil.rmtree(filepath)
        except KeyboardInterrupt:
            print("停止")
            sys.exit()
        except:
            break
    root.after(TICK, display)


if __name__ == '__main__':
    global TICK
    TICK = 50
    ## cacheフォルダ初期化
    try:
        shutil.rmtree('dst')
    except:
        pass
    os.mkdir('dst')

    root = tk.Tk()
    root.title('display')
    canvas = tk.Canvas(root, width=640, height=360, bg='white')
    canvas.pack()

    count=0
    flag=0
    while flag==0:
        filepath = './dst/'+str(count)
        filename = filepath+'/main.png'
        try:
            img = ImageTk.PhotoImage(Image.open(filename))
            flag=1
        except:
            pass

    canvas_im = canvas.create_image(0, 0, image=img, anchor = tk.NW)
    root.after(TICK, display)
    root.mainloop()