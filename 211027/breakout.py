import tkinter as tk
import time
import threading
import random
import copy
import os
import shutil
import tracemalloc

from PIL import Image
from pyvirtualdisplay import Display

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
    def __init__(self, x, y, width=45, height=8, speed=6, color="blue", name='paddle'):
        super().__init__(x, y, width, height, center=True)
        self.speed = speed
        self.color = color
        self.name = name
    def right(self, event):
        print('f')
        self.x1 += self.speed
        self.x2 += self.speed
    def left(self, event):
        print('s')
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
        print('d')
        pass
    def limit(self, area):
        adjust = (max(self.x1, area.x1) - self.x1 or
                  min(self.x2, area.x2) - self.x2)
        self.x1 += adjust
        self.x2 += adjust

class Ball(Shape):
    def __init__(self, x, y, size=10, dx=8, dy=8, color="red", name='ball'):
        super().__init__(x, y, size, size, center=True)
        self.dx = dx
        self.dy = dy
        self.color = color
        self.name = name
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
                 color="orange", point=1):
        super().__init__(x + gap_x, y + gap_y,
                         width - gap_x * 2, height - gap_y * 2, center=center)
        self.point = point
        self.color = color
        self.name = f"block{x}.{y}"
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
    #ROWS = [BlockRow("orange", 1)] * 3
    ROWS = BlockRow("cyan", 10), BlockRow("yellow", 20), BlockRow("orange", 30)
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
        self.name = "score"
    def __str__(self):
        return str(self.score)
    def add(self, point):
        self.score += point

class GameModel:
    def __init__(self, width, height):
        self.paddle = Paddle(width // 2, height - 30, width=45, height=8, speed=6, color="blue")
        self.ball = Ball(width // 3, height * 2 // 3, size=10, dx=4, dy=4, color="red")
        self.blocks = Blocks(0, 40, width, 120)
        self.wall = Wall(0, 0, width, height)
        self.score = Score(width - 70, 20)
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
            self.message = "GAME OVER(T_T)"
    def clear(self):
        if self.blocks.are_wiped():
            self.message = "GAME CLEAR(^0^)"

class GameView:
    SCORE_FONT = ('FixedSys', 16)
    MESSAGE_FONT = ('FixedSys', 40)
    def __init__(self, window, width, height):
        self.canvas = tk.Canvas(window, width=width, height=height)
        self.center = (width // 2, height // 2)
        window.title('main')
        window.minsize(width, height)
        window.maxsize(width, height)
        self.rectangle = self.canvas.create_rectangle
        self.oval = self.canvas.create_oval
        self.text = self.canvas.create_text
    def update(self, model):
        self.ball(model.ball)
        self.paddle(model.paddle)
        self.blocks(model.blocks)
        self.score(model.score)
        self.message(model.message)
        self.canvas.pack()
    def delete(self, model):
        self.canvas.delete(model.name)
    def paddle(self, paddle):
        self.delete(paddle)
        self.rectangle(paddle.x1, paddle.y1, paddle.x2, paddle.y2,
                       fill=paddle.color, tag=paddle.name)
    def ball(self, ball):
        self.delete(ball)
        self.oval(ball.x1, ball.y1, ball.x2, ball.y2,
                  fill=ball.color, tag=ball.name)
    def block(self, block):
        self.delete(block)
        if block.exists:
            self.rectangle(block.x1, block.y1, block.x2, block.y2,
                           fill=block.color, tag=block.name)
    def blocks(self, blocks):
        for block in blocks:
            self.block(block)
    def score(self, score):
        self.delete(score)
        self.text(score.x, score.y, text=f"Score = {score}",
                  font=self.SCORE_FONT, tag=score.name)
    def message(self, message):
        if message:
            self.text(*self.center, text=message, font=self.MESSAGE_FONT)

class SubGameView: ## 一時描画用画面
    SCORE_FONT = ('FixedSys', 16)
    MESSAGE_FONT = ('FixedSys', 40)
    def __init__(self, sub_window, width, height):
        self.canvas = tk.Canvas(sub_window, width=width, height=height)
        self.center = (width // 2, height // 2)
        sub_window.title('sub')
        sub_window.minsize(width, height)
        sub_window.maxsize(width, height)
        self.rectangle = self.canvas.create_rectangle
        self.oval = self.canvas.create_oval
        self.text = self.canvas.create_text
    def update(self, model):
        self.ball(model.ball)
        self.paddle(model.paddle)
        self.blocks(model.blocks)
        self.score(model.score)
        self.message(model.message)
        self.canvas.pack()
    def delete(self, model):
        self.canvas.delete(model.name)
    def paddle(self, paddle):
        self.delete(paddle)
        self.rectangle(paddle.x1, paddle.y1, paddle.x2, paddle.y2,
                       fill=paddle.color, tag=paddle.name)
    def ball(self, ball):
        self.delete(ball)
        self.oval(ball.x1, ball.y1, ball.x2, ball.y2,
                  fill=ball.color, tag=ball.name)
    def block(self, block):
        self.delete(block)
        if block.exists:
            self.rectangle(block.x1, block.y1, block.x2, block.y2,
                           fill=block.color, tag=block.name)
    def blocks(self, blocks):
        for block in blocks:
            self.block(block)
    def score(self, score):
        self.delete(score)
        self.text(score.x, score.y, text=f"Score = {score}",
                  font=self.SCORE_FONT, tag=score.name)
    def message(self, message):
        if message:
            self.text(*self.center, text=message, font=self.MESSAGE_FONT)

class Game:
    TICK = 50
    THREADS= 10
    PREDICTS = 10
    threads = []
    cachemodels = []
    compensation = 0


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
        self.subview.update(self.submodel)
        ###########
        self.readinput()
    def readinput(self):
        ## main ###
        self.controller.bind("q", self.controller.quit)
        self.controller.bind("f", self.model.paddle.right)
        self.controller.bind("s", self.model.paddle.left)
        ## sub ####
        self.subcontroller.bind("q", self.controller.quit)
        self.subcontroller.bind("f", self.model.paddle.right)
        self.subcontroller.bind("s", self.model.paddle.left)
        ###########
    def start(self):
        self.update()
        try:
            self.controller.mainloop()
            self.subcontroller.mainloop()
        except KeyboardInterrupt:
            self.controller.quit()
            self.subcontroller.quit()
    def update(self):
        self.threads = []
        self.cachemodels = []
        start = time.time()
        try:
            if self.model.message:
                input("Hit return key to end")
                self.controller.quit()
                self.subcontroller.quit()
            else:
                self.model.update()
                self.view.update(self.model)
                for i in range(self.THREADS):
                    thread = threading.Thread(target=self.prophet,args=(i, ))
                    self.threads.append(thread)
                for thread in self.threads:
                    thread.start()
                for thread in self.threads:
                    thread.join()
                self.cachemodels = sorted(self.cachemodels,key=lambda x:(x[2])) # フレーム順
                for model in self.cachemodels:
                    # thread内でviewを更新するとRunTimeErorrが発生するので退避中
                    # スレッド数を増やすと処理待ちのキャッシュデータが増えて重くなる
                    # 50msで13枚(再描画->保存)くらいが限界
                    src='./cached_frame/'+str(model[1]).zfill(2)+'_'+str(model[2]).zfill(2)+'.ps'
                    self.subview.update(model[3])
                    self.subview.canvas.postscript(file=src, colormode='color')
                    check = time.time()
                    if check-start>self.TICK/1000-self.compensation: ## 20fpsで保存切り上げ
                        break
                ## 補正
                end = time.time()
                self.compensation = end-check
                fps = 1/(end-start)
                #print(f'{fps:.1f} [fps]')
                self.controller.after(self.TICK, self.update)
        except KeyboardInterrupt:
            self.controller.quit()
    def prophet(self, num):
        #print("現在のスレッドの数: " + str(threading.activeCount()))
        KEYS = ['s', 'd', 'f']
        keys = []
        tmpmodel = copy.deepcopy(self.model)
        for frame in range(self.PREDICTS):
            #if num == 9 and frame == 9:
            #    self.log_memory()
            #print(num)
            key = random.choice(KEYS)
            keys.append(key)
            if key == 'f':
                tmpmodel.paddle._right()
            elif key == 's':
                tmpmodel.paddle._left()
            else:
                pass
            try: ## 本来はここで画面の保存まで行きたい
                self.cachemodels.append([key, num, frame, tmpmodel])
                #self.subview.update(self.submodel)
                src='./cached_frame/'+str(num).zfill(2)+'_'+str(frame).zfill(2)+'.ps'
                #print(src)
                #self.subview.canvas.postscript(file=src, colormode='color')
                #dest='./rendered_frame/'+str(num).zfill(2)+'_'+str(frame)+'.png'
                #img = Image.open(src)
                #img.save(dest)
            except:
                pass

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
        print(self.format_bytes(size))

if __name__ == "__main__":
    try:
        shutil.rmtree('cached_frame')
    except:
        pass
    os.mkdir('cached_frame')
    tracemalloc.start()
    Game('window', '_window',width=600, height=480).start()