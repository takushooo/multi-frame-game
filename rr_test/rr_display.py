import tkinter as tk
from PIL import Image, ImageTk
import os

def display():
    global img
    global count
    try:
        filename='./dst/tmp'+str(count)+'.png'
        img = ImageTk.PhotoImage(Image.open(filename))
        print(count)
        count+=1
        canvas.itemconfig(canvas_im, image=img, anchor = tk.NW)
        os.remove(filename)
        root.after(20, display)
    except:
        print('not rendered')


if __name__ == "__main__":
    TICK = 20

    root = tk.Tk()
    root.title("display")
    canvas = tk.Canvas(root, width=600, height=480, bg="white")
    canvas.pack()

    count=0
    flag=0
    while flag==0:
        try:
            img = Image.open('./dst/tmp'+str(count)+'.png')
            flag=1
        except:
            pass

    tkimg = ImageTk.PhotoImage(img)
    canvas_im = canvas.create_image(0, 0, image=tkimg, anchor = tk.NW)
    root.after(20, display)
    root.mainloop()