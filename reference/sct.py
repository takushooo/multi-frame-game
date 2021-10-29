import tkinter as tk

from const import (BACKGROUND_COLOR, FIELD_HEIGHT, FIELD_WIDTH, LISTBOX_WIDTH)

from PIL import Image
import numpy as np
import mss
import time
import os
import threading

from pyvirtualdisplay import Display


class Main():
    displays = []
    def main(self):
        # ウィンドウを作成
        self.window = tk.Tk()

        # スクリーンショット用のウインドウを作成
        t = threading.Thread(target=self.get_ss_window, daemon=True)
        t.start()
        # ss_windowの準備ができるまで待機
        time.sleep(1)

        view = View(self.window, self.ss_window)

    def on_finish(self):
        # 終了時に一応行うこと
        self.window.quit()
        self.ss_window.quit()
        for d in self.displays:
            d.stop()

    
    def get_ss_window(self, *args):
        # pyvirtualdisplayを利用して仮想画面を作成し、その画面にスクリーンショット用のウインドウを作成
        display = Display(visible=0, size=(1024, 768))
        display.start()
        self.displays.append(display)

        os.environ["DISPLAY"] = ":" + str(display.display)
        self.ss_window = tk.Tcl()
        self.ss_window.loadtk()
        self.ss_window.mainloop()


class View:
    def __init__(self, window, ss_window):
        # ウィンドウの設定
        self.window = window
        self.ss_window = ss_window

        # スクショライブラリの初期化
        self.mss_grabber = mss.mss()

        self.error = 0
        self.before_im = None

        self.window.resizable(width=False, height=False)
        self.window.title(f'Shooting Simulator(Learning)')
        self.window.geometry(f'{FIELD_WIDTH + LISTBOX_WIDTH}x{FIELD_HEIGHT}')
        # 描画領域を作成
        self.canvas = tk.Canvas(
            self.window, width=FIELD_WIDTH, height=FIELD_HEIGHT)
        self.canvas.create_rectangle(
            0, 0, FIELD_WIDTH, FIELD_HEIGHT, fill=BACKGROUND_COLOR)
        self.canvas.pack(side=tk.LEFT)

        self.ss_window.geometry(f'{FIELD_WIDTH}x{FIELD_HEIGHT}')
        # 描画領域を作成
        self.ss_canvas = tk.Canvas(
            self.ss_window, width=FIELD_WIDTH, height=FIELD_HEIGHT)
        self.ss_canvas.create_rectangle(
            0, 0, FIELD_WIDTH, FIELD_HEIGHT, fill=BACKGROUND_COLOR)
        self.ss_canvas.pack(side=tk.LEFT)

    def create_screen_shot(self, t=time.time()):
        while True:
            # スクリーンショットをとる
            sct_img = self.mss_grabber.grab({
                "top": self.ss_canvas.winfo_rooty(),
                "left": self.ss_canvas.winfo_rootx(),
                "width": FIELD_WIDTH,
                "height": FIELD_HEIGHT
            })

            # グレースケール、リサイズ
            origin_im = Image.frombytes("RGB", sct_img.size, sct_img.bgra, "raw", "BGRX")
            im = origin_im.resize((84, 84), resample=2).convert('L')

            # たまに真っ白のスクショが取れるエラーがおこるのでピクセルの値の平均をとってエラーを検知
            im_a = np.array(im)
            if im_a.mean() > 5:
                self.error += 1
                t = time.time()
                # print(f'screenshot error {self.error}')
                # im.save(f'images/{self.error}.png', "PNG")
            else:
                # エラーがない場合、前回の画像と変わっているかチェック
                if self.before_im is not None and time.time() - t < 0.05:
                    diff = im_a - self.before_im
                    if diff.mean() > 0:
                        # print('mean', diff.mean())
                        # print('time',time.time() - t)
                        self.before_im = im_a
                        break
                else:
                    self.before_im = im_a
                    # print('timeout')
                    break
        return im_a, origin_im
