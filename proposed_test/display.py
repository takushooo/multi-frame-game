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
    global img
    global count
    global threads
    global TICK
    while True:
        try:
            filepath = './dst/'
            filename = filepath+'tmp'+str(count)+'.png'
            img = ImageTk.PhotoImage(Image.open(filename))
            count+=1
            canvas.itemconfig(canvas_im, image=img, anchor = tk.NW)
            #shutil.rmtree(filepath)
        except:
            break
    try:
        root.after(TICK, display)
    except KeyboardInterrupt:
        print('Ctrl-c received! Sending kill to threads...')
        for t in threads:
            t.kill_received= True
        sys.exit()

def operating():
    # 送信側アドレスの設定
    # 送信側IP
    SrcIP = "127.0.0.1"
    # 送信側ポート番号
    SrcPort = 11111
    # 送信側アドレスをtupleに格納count
    SrcAddr = (SrcIP, SrcPort)

    # 受信側アドレスの設定
    # 受信側IP
    DstIP = "127.0.0.1"
    # 受信側ポート番号
    DstPort = 11112
    # 受信側アドレスをtupleに格納
    DstAddr = (DstIP, DstPort)

    BUFSIZE = 1024

    # ソケット作成
    udpClntSock = socket(AF_INET, SOCK_DGRAM)
    # 送信側アドレスでソケットを設定
    udpClntSock.bind(SrcAddr)

    print('------- controller -------')
    print('press Q to exit controller')
    print('--------------------------')
    while True:
        try:
            c = readchar.readkey()
            if c == 'q':
                print('press Ctrl-c to send kill to threads...')
                exit()
            else:
                udpClntSock.sendto(c.encode(), DstAddr)
        except:
            pass

def streaming():
    global recv_count
    # 受信側アドレスの設定
    # 受信側IP
    SrcIP = "127.0.0.1"
    # 受信側ポート番号
    SrcPort = 11114
    # 受信側アドレスをtupleに格納
    SrcAddr = (SrcIP, SrcPort)
    # バッファサイズ指定
    BUFSIZE = 1024*2

    # ソケット作成
    udpServSock = socket(AF_INET, SOCK_DGRAM)
    # 受信側アドレスでソケットを設定
    udpServSock.bind(SrcAddr)

    recv_count=0

    # While文を使用して常に受信待ちのループを実行
    while True:
        # ソケットにデータを受信した場合の処理
        # 受信データを変数に設定
        data, addr = udpServSock.recvfrom(BUFSIZE)
        # 受信データと送信アドレスを出力
        try:
            with io.BytesIO(data) as output:
                tmpimg = Image.open(output)#バイナリから画像に変換
                filepath = './dst/'
                filename = filepath+'tmp'+str(recv_count)+'.png'
                tmpimg.save(filename)
                recv_count+=1
        except:
            pass


if __name__ == '__main__':
    global TICK
    global threads
    TICK = 50
    threads = []
    ## cacheフォルダ初期化
    try:
        shutil.rmtree('dst')
    except:
        pass
    os.mkdir('dst')

    operate = threading.Thread(target=operating)
    threads.append(operate)
    operate.start()
    stream = threading.Thread(target=streaming)
    threads.append(stream)
    stream.start()

    root = tk.Tk()
    root.title('display')
    canvas = tk.Canvas(root, width=640, height=360, bg='white')
    canvas.pack()

    count=0
    flag=0
    while flag==0:
        filepath = './dst/'
        filename = filepath+'tmp'+str(count)+'.png'
        try:
            img = ImageTk.PhotoImage(Image.open(filename))
            flag=1
        except:
            pass

    canvas_im = canvas.create_image(0, 0, image=img, anchor = tk.NW)
    root.after(TICK, display)
    root.mainloop()