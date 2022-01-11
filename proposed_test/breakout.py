import tkinter as tk
from PIL import Image, ImageDraw, ImageFont, ImageTk
import time
import multiprocessing
import threading
import random
import copy
import os
import shutil
import tracemalloc
import itertools

import hashlib
import imagehash

from socket import *
import io
from memory_profiler import profile


class Shape:
    def __init__(self, x, y, width, height, center=False):
        if center:
            x -= width // 2
            y -= height // 2
        self.x1 = x
        self.y1 = y
        self.x2 = x + width
        self.y2 = y + height
    def intersect(self, target):
        hit_x = max(self.x1, target.x1) <= min(self.x2, target.x2)
        hit_y = max(self.y1, target.y1) <= min(self.y2, target.y2)
        return hit_x and hit_y

class Paddle(Shape):
    def __init__(self, x, y, width=45, height=8, speed=12, color='blue'):
        super().__init__(x, y, width, height, center=True)
        self.speed = speed
        self.color = color
        self.name = 'paddle'
    def right(self, event):
        self.x1 += self.speed
        self.x2 += self.speed
    def left(self, event):
        self.x1 -= self.speed
        self.x2 -= self.speed
    # 自動 ##
    def _right(self):
        self.x1 += self.speed
        self.x2 += self.speed
    def _left(self):
        self.x1 -= self.speed
        self.x2 -= self.speed
    ########
    def move(self):
        pass
    def limit(self, area):
        adjust = (max(self.x1, area.x1) - self.x1 or
                  min(self.x2, area.x2) - self.x2)
        self.x1 += adjust
        self.x2 += adjust

class Ball(Shape):
    def __init__(self, x, y, size=10, dx=4, dy=4, color='red'):
        super().__init__(x, y, size, size, center=True)
        self.dx = dx
        self.dy = dy
        self.color = color
        self.name = 'ball'
    def move(self):
        self.x1 += self.dx
        self.y1 += self.dy
        self.x2 += self.dx
        self.y2 += self.dy
    def limit(self, area):
        if self.x1 <= area.x1 or area.x2 <= self.x2:
            self.dx *= -1
        if self.y1 <= area.y1 or area.y2 <= self.y2:
            self.dy *= -1
    def bound(self, target):
        if not self.intersect(target):
            return False
        center_x = (self.x1 + self.x2) // 2
        center_y = (self.y1 + self.y2) // 2
        if (self.dx > 0 and center_x <= target.x1 or
            self.dx < 0 and target.x2 <= center_x):
                self.dx *= -1
        if (self.dy > 0 and center_y <= target.y1 or
            self.dy < 0 and target.y2 <= center_y):
                self.dy *= -1
        return True

class Block(Shape):
    def __init__(self, x, y, width, height, gap_x=0, gap_y=0, center=False,
                 color='orange', point=1):
        super().__init__(x + gap_x, y + gap_y,
                         width - gap_x * 2, height - gap_y * 2, center=center)
        self.point = point
        self.color = color
        self.name = f'block{x}.{y}'
        self.exists = True
    def break_and_bound(self, target):
        if self.exists and target.bound(self):
            self.exists = False
            return self.point
        else:
            return 0
    def is_broken(self):
        return not self.exists

class BlockRow:
    def __init__(self, color, point):
        self.color = color
        self.point = point

class Blocks:
    #ROWS = [BlockRow('orange', 1)] * 3
    ROWS = BlockRow('cyan', 10), BlockRow('yellow', 20), BlockRow('orange', 30)
    def __init__(self, x, y, width, height, columns=12, rows=None):
        rows = (rows or self.ROWS)[::-1]
        w = width // columns
        h = height // len(rows)
        self.blocks = [Block(x + dx, y + dy, w, h, gap_x=6, gap_y=12,
                             color=row.color, point=row.point)
                       for dy, row in zip(range(0, h * len(rows) + 1, h), rows)
                       for dx in range(0, w * columns + 1, w)]
    def __iter__(self):
        return iter(self.blocks)
    def break_and_bound(self, target):
        return sum(block.break_and_bound(target) for block in self.blocks)
    def are_wiped(self):
        return all(block.is_broken() for block in self.blocks)

class Wall(Shape):
    CATCH_LINES = 3
    def __init__(self, x, y, width, height):
        super().__init__(x, y, width, height)
        self.catch_line = self.y2 - self.CATCH_LINES
    def catch(self, target):
        return target.y2 >= self.catch_line

class Score:
    def __init__(self, x, y):
        self.x = x
        self.y = y
        self.score = 0
        self.name = 'score'
    def __str__(self):
        return str(self.score)
    def add(self, point):
        self.score += point

class GameModel:
    def __init__(self, width, height):
        self.paddle = Paddle(width // 2, height - 30)
        self.ball = Ball(width // 3, height * 2 // 3)
        self.blocks = Blocks(0, 40, width, 120)
        self.wall = Wall(0, 0, width, height)
        self.score = Score(width - 0, 20)
        self.message = None
    def update(self):
        self.paddle.move()
        self.paddle.limit(self.wall)
        self.ball.move()
        self.ball.limit(self.wall)
        self.ball.bound(self.paddle)
        point = self.blocks.break_and_bound(self.ball)
        self.score.add(point)
        self.over()
        self.clear()
    def over(self):
        if self.wall.catch(self.ball):
            self.message = 'GAME OVER(T_T)'
    def clear(self):
        if self.blocks.are_wiped():
            self.message = 'GAME CLEAR(^0^)'

class GameView:
    SCORE_FONT = ImageFont.truetype('arial.ttf', 16)
    MESSAGE_FONT = ImageFont.truetype('arial.ttf', 40)
    def __init__(self, window, width, height):
        self.canvas = tk.Canvas(window, width=width, height=height)
        self.center = (width // 2, height // 2)
        self.im = Image.new('RGB', (width, height), (128, 128, 128))
        self.draw = ImageDraw.Draw(self.im)
        window.title('controller')
        window.minsize(width, height)
        window.maxsize(width, height)
        self.rectangle = self.draw.rectangle
        self.ellipse = self.draw.ellipse
        self.text = self.draw.text
    def update(self, model):
        global main_count
        self.delete()
        self.ball(model.ball)
        self.paddle(model.paddle)
        self.blocks(model.blocks)
        self.score(model.score)
        self.message(model.message)
        filepath = './src/'+str(main_count)
        filename = filepath+'/main.png'
        try:
            os.mkdir(filepath)
        except:
            pass
        self.im.save(filename)
        #self.canvas.pack()
        #self.pil_to_tk(img)
    def delete(self):
        self.im = Image.new('RGB', (640, 360), (128, 128, 128))
        self.draw = ImageDraw.Draw(self.im)
        self.rectangle = self.draw.rectangle
        self.ellipse = self.draw.ellipse
        self.text = self.draw.text
    def paddle(self, paddle):
        self.rectangle((paddle.x1, paddle.y1, paddle.x2, paddle.y2),
                       fill=paddle.color)
    def ball(self, ball):
        self.ellipse((ball.x1, ball.y1, ball.x2, ball.y2),
                  fill=ball.color)
    def block(self, block):
        if block.exists:
            self.rectangle((block.x1, block.y1, block.x2, block.y2),
                           fill=block.color)
    def blocks(self, blocks):
        for block in blocks:
            self.block(block)
    def score(self, score):
        self.text((score.x, score.y), f'Score = {score}',
                  font=self.SCORE_FONT)
    def message(self, message):
        if message:
            self.text((130, 220), f'{message}', (0, 0, 0), self.MESSAGE_FONT)
    def pil_to_tk(self, pil_image):
        # Tkinter画像オブジェクトをPIL画像オブジェクトから生成
        tk_image = ImageTk.PhotoImage(pil_image)
        self.canvas.create_image(
            tk_image.width() // 2,
            tk_image.height() // 2,
            image=tk_image
        )

class SubGameView:
    SCORE_FONT = ImageFont.truetype('arial.ttf', 16)
    MESSAGE_FONT = ImageFont.truetype('arial.ttf', 40)
    def __init__(self, sub_window, width, height):
        self.canvas = tk.Canvas(sub_window, width=50, height=50)
        self.center = (width // 2, height // 2)
        self.im = Image.new('RGB', (width, height), (128, 128, 128))
        self.draw = ImageDraw.Draw(self.im)
        sub_window.title('sub')
        sub_window.minsize(width, height)
        sub_window.maxsize(width, height)
        self.rectangle = self.draw.rectangle
        self.ellipse = self.draw.ellipse
        self.text = self.draw.text
    def update(self, model, num, frame, key):
        global main_count
        self.delete()
        self.ball(model.ball)
        self.paddle(model.paddle)
        self.blocks(model.blocks)
        self.score(model.score)
        self.message(model.message)
        filepath = './src/'+str(main_count+frame)
        try:
            os.mkdir(filepath)
        except:
            pass
        filename=filepath+'/sub'+str(frame)+str(key)+'.png'
        self.im.save(filename)
    def delete(self):
        self.im = Image.new('RGB', (640, 360), (128, 128, 128))
        self.draw = ImageDraw.Draw(self.im)
        self.rectangle = self.draw.rectangle
        self.ellipse = self.draw.ellipse
        self.text = self.draw.text
    def paddle(self, paddle):
        self.rectangle((paddle.x1, paddle.y1, paddle.x2, paddle.y2),
                       fill=paddle.color)
    def ball(self, ball):
        self.ellipse((ball.x1, ball.y1, ball.x2, ball.y2),
                  fill=ball.color)
    def block(self, block):
        if block.exists:
            self.rectangle((block.x1, block.y1, block.x2, block.y2),
                           fill=block.color)
    def blocks(self, blocks):
        for block in blocks:
            self.block(block)
    def score(self, score):
        self.text((score.x, score.y), f'Score = {score}',
                  font=self.SCORE_FONT)
    def message(self, message):
        if message:
            self.text((130, 220), f'{message}', (0, 0, 0), self.MESSAGE_FONT)

class Game:
    global main_count
    KEYS = ['s', 'd', 'f']

    TICK = 50
    PREDICTS = 1
    THREADS = 3
    ### 重複あり全通り
    #THREADS = len(list(itertools.product(KEYS, repeat=PREDICTS)))
    ### 重複組み合わせ
    #THREADS = len(list(itertools.combinations_with_replacement(KEYS, PREDICTS)))
    threads = []
    cachemodels = []
    compensation = 0
    main_count=0

    def __init__(self, window, sub_window, width, height):
        ## main ###
        self.controller = window = tk.Tk()
        self.model = GameModel(width, height)
        self.view = GameView(window, width, height)
        self.view.update(self.model)
        ## sub ####
        self.subcontroller = sub_window = tk.Tk()
        self.submodel = GameModel(width, height)
        self.subview = SubGameView(sub_window, width, height)
        self.subview.update(self.submodel, 0, 0, 'd')
        ###########
        self.readinput()
    def readinput(self):
        ## main ###
        self.controller.bind('q', self.controller.quit)
        self.controller.bind('f', self.model.paddle.right)
        self.controller.bind('s', self.model.paddle.left)
        ## sub ####
        self.subcontroller.bind('q', self.controller.quit)
        self.subcontroller.bind('f', self.model.paddle.right)
        self.subcontroller.bind('s', self.model.paddle.left)
        ###########
    def start(self):
        operate = threading.Thread(target=self.operating)
        operate.start()
        stream = threading.Thread(target=self.streaming)
        stream.start()

        self.update()
        try:
            self.controller.mainloop()
            self.subcontroller.mainloop()
        except KeyboardInterrupt:
            self.controller.quit()
            self.subcontroller.quit()
    def update(self):
        global main_count
        self.threads = []
        self.cachemodels = []
        start = time.time()
        try:
            if self.model.message:
                self.controller.quit()
                self.subcontroller.quit()
            else:
                main_count+=1
                self.model.update()
                self.view.update(self.model)
                keys = self.input_manager()
                #print(keys)
                for i in range(self.THREADS):
                    thread = threading.Thread(target=self.prophet,args=(i, keys))
                    #thread = multiprocessing.Process(target=self.prophet,args=(i, keys))
                    self.threads.append(thread)
                for thread in self.threads:
                    thread.start()
                self.controller.after(self.TICK, self.log_memory)
                for thread in self.threads:
                    thread.join()
                ## 補正
                end = time.time()
                #self.compensation = end-check
                fps = 1/(end-start)
                #print(f'{fps:.1f} [fps]')
                self.controller.after(self.TICK, self.update)
        except KeyboardInterrupt:
            self.controller.quit()
    #@profile
    def prophet(self, num, keys):
        #print('現在のスレッドの数: ' + str(threading.activeCount()))
        tmpmodel = copy.deepcopy(self.model)
        #print(keys)
        key_order = keys[num]
        for frame in range(self.PREDICTS):
            key = key_order[frame]
            if key == 'f':
                tmpmodel.paddle._right()
            elif key == 's':
                tmpmodel.paddle._left()
            else:
                pass
            try:
                self.subview.update(tmpmodel, num, frame, key)
            except:
                pass

    def input_manager(self):
        keys=[]
        keys = list(itertools.product(self.KEYS, repeat=self.PREDICTS))
        #keys = list(itertools.combinations_with_replacement(self.KEYS, self.PREDICTS))
        #for i in range(self.THREADS):
        #    tmp = tuple(random.choices(self.KEYS, k=self.PREDICTS))
        #    keys.append(tmp)
        return keys

    def format_bytes(self, size): ## 使用メモリ計測
        power = 2 ** 10  # 2**10 = 1024
        n = 0
        power_labels = ['B', 'KB', 'MB', 'GB', 'TB']
        while size > power and n <= len(power_labels):
            size /= power
            n += 1
        return 'current used memory: {:.3f} {}'.format(size, power_labels[n])
    def log_memory(self):
        snapshot = tracemalloc.take_snapshot()
        size = sum([stat.size for stat in snapshot.statistics('filename')])
        #print(self.format_bytes(size))

    def operating(self):
        global input
        # 受信側アドレスの設定
        # 受信側IP
        SrcIP = "127.0.0.1"
        # 受信側ポート番号
        SrcPort = 11112
        # 受信側アドレスをtupleに格納
        SrcAddr = (SrcIP, SrcPort)
        # バッファサイズ指定
        BUFSIZE = 1024*2

        # ソケット作成
        udpServSock = socket(AF_INET, SOCK_DGRAM)
        # 受信側アドレスでソケットを設定
        udpServSock.bind(SrcAddr)

        print('----- game start -----')
        while True:
            # ソケットにデータを受信した場合の処理
            # 受信データを変数に設定
            data, addr = udpServSock.recvfrom(BUFSIZE)
            # 受信データと送信アドレスを出力
            if data == b'q':
                self.controller.quit
            elif data == b'f':
                input = 'f'
                self.model.paddle._right()
            elif data == b's':
                input = 's'
                self.model.paddle._left()
            else:
                input = 'd'

    def streaming(self):

        global main_count
        global input

        # 送信側アドレスの設定
        # 送信側IP
        SrcIP = "127.0.0.1"
        # 送信側ポート番号
        SrcPort = 11113
        # 送信側アドレスをtupleに格納
        SrcAddr = (SrcIP, SrcPort)

        # 受信側アドレスの設定
        # 受信側IP
        DstIP = "127.0.0.1"
        # 受信側ポート番号
        DstPort = 11114
        # 受信側アドレスをtupleに格納
        DstAddr = (DstIP, DstPort)

        # ソケット作成
        udpClntSock = socket(AF_INET, SOCK_DGRAM)
        # 送信側アドレスでソケットを設定
        udpClntSock.bind(SrcAddr)

        prev = ''
        while True:
            filepath = './src/'+str(main_count)
            if input == 'f':
                filename=filepath+'/sub0f.png'
                #input = 'd'
            elif input == 's':
                filename=filepath+'/sub0s.png'
                #input = 'd'
            else:
                filename=filepath+'/sub0d.png'
            if filename != prev:
                try:
                    #print(filename)
                    prev = filename
                    img = Image.open(filename)
                    tmp = str(imagehash.dhash(img))+str(input)
                    hs = hashlib.md5(tmp.encode()).hexdigest()
                    print(hs)
                    with io.BytesIO() as output:
                        img.save(output, format="PNG")
                        contents = output.getvalue()#バイナリ取得
                        udpClntSock.sendto(contents, DstAddr)
                    input = 'd'
                except:
                    pass
            time.sleep(0.05)

if __name__ == '__main__':
    #try:
    #    shutil.rmtree('src')
    #except:
    #    pass
    #os.mkdir('src')
    tracemalloc.start()
    Game('window', '_window',width=640, height=360).start()