import tkinter as tk
from PIL import Image, ImageTk
import threading
import os
import shutil
import sys

from socket import *
import readchar
import threading
import io

def display():
    global imgs
    global count
    global threads
    global TICK
    flag = 0
    count+=1
    while flag == 0:
        filepath = './src/'
        try:
            filename = filepath+str(count)+'/sub0s.png'
            imgs[0] = ImageTk.PhotoImage(Image.open(filename))
            canvas.itemconfig(canvas_im0, image=imgs[0], anchor = tk.NW)
            flag = 1
        except:
            pass
        try:
            filename = filepath+str(count)+'/sub0d.png'
            imgs[1] = ImageTk.PhotoImage(Image.open(filename))
            canvas.itemconfig(canvas_im1, image=imgs[1], anchor = tk.NW)
            flag = 1
        except:
            pass
        try:
            filename = filepath+str(count)+'/sub0f.png'
            imgs[2] = ImageTk.PhotoImage(Image.open(filename))
            canvas.itemconfig(canvas_im2, image=imgs[2], anchor = tk.NW)
            flag = 1
        except:
            pass
            #shutil.rmtree(filepath)
    try:
        root.after(TICK, display)
    except KeyboardInterrupt:
        print('Ctrl-c received! Sending kill to threads...')
        for t in threads:
            t.kill_received= True
        sys.exit()

if __name__ == '__main__':
    global TICK
    global threads
    global count

    TICK = 20
    threads = []
    ## cacheフォルダ初期化
    try:
        shutil.rmtree('src')
    except:
        pass
    os.mkdir('src')

    root = tk.Tk()
    root.title('next frames')
    canvas = tk.Canvas(root, width=640*3, height=360, bg='white')
    canvas.pack()

    count=0
    flag=0
    imgs=[]
    while flag==0:
        filepath = './src/'
        filename = filepath+str(count)+'/sub0d.png'
        try:
            for i in range(3):
                img = ImageTk.PhotoImage(Image.open(filename))
                imgs.append(img)
            flag=1
        except:
            pass

    canvas_im0 = canvas.create_image(0, 0, image=imgs[0], anchor = tk.NW)
    canvas_im1 = canvas.create_image(640, 0, image=imgs[1], anchor = tk.NW)
    canvas_im2 = canvas.create_image(640*2, 0, image=imgs[2], anchor = tk.NW)

    for i in range(3):
        canvas.create_rectangle(640*i, 0, 640*(i+1), 360, width=5)

    l_left = tk.Label(root, text='left', font=('Menlo', 20),)
    l_left.place(x=640*0+300, y=0)
    l_stop = tk.Label(root, text='stop', font=('Menlo', 20),)
    l_stop.place(x=640*1+300, y=0)
    l_right = tk.Label(root, text='right', font=('Menlo', 20),)
    l_right.place(x=640*2+300, y=0)

    root.after(TICK, display)
    root.mainloop()