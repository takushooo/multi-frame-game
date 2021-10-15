import tkinter as tk
import pyautogui
import random
from concurrent.futures import ThreadPoolExecutor

global manager
global threads
global orders
global key
global _paddle
global _ball

_paddle = []
_ball = []

threads = 100
manager = ThreadPoolExecutor(max_workers=threads)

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
    def __init__(self, x, y, width=45, height=8, speed=12, color="blue"):
        super().__init__(x, y, width, height, center=True)
        self.speed = speed
        self.color = color
        self.name = "paddle"
    def right(self, event):
        self.x1 += self.speed
        self.x2 += self.speed
    def left(self, event):
        self.x1 -= self.speed
        self.x2 -= self.speed
    def move(self):
        pass
    def limit(self, area):
        adjust = (max(self.x1, area.x1) - self.x1 or
                  min(self.x2, area.x2) - self.x2)
        self.x1 += adjust
        self.x2 += adjust

class Ball(Shape):
    def __init__(self, x, y, size=10, dx=4, dy=4, color="red"):
        super().__init__(x, y, size, size, center=True)
        self.dx = dx
        self.dy = dy
        self.color = color
        self.name = "ball"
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
        self.paddle = Paddle(width // 2, height - 30)
        self.ball = Ball(width // 3, height * 2 // 3)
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
        self.backup()
    def over(self):
        if self.wall.catch(self.ball):
            self.message = "GAME OVER(T_T)"
    def clear(self):
        if self.blocks.are_wiped():
            self.message = "GAME CLEAR(^0^)"
    def backup(self):
        _paddle.append([self.paddle.x1, self.paddle.x2])
        _ball.append([self.ball.x1, self.ball.y1, self.ball.x2, self.ball.y2])
        if len(_paddle) >= 25:
            confirmed = _paddle.pop(0)
            self.paddle.x1 == confirmed[0]
            self.paddle.x2 == confirmed[1]
        if len(_ball) >= 25:
            confirmed = _ball.pop(0)
            self.paddle.x1 == confirmed[0]
            self.paddle.y1 == confirmed[1]
            self.paddle.x2 == confirmed[2]
            self.paddle.y2 == confirmed[3]

class GameView:
    SCORE_FONT = ('FixedSys', 16)
    MESSAGE_FONT = ('FixedSys', 40)
    def __init__(self, window, width, height):
        self.canvas = tk.Canvas(window, width=width, height=height)
        self.center = (width // 2, height // 2)
        window.title("ブロック崩し")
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
        #print("%d, %d, %d, %d" % (paddle.x1, paddle.y1, paddle.x2, paddle.y2))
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
    FRAME = 50  # 更新間隔
    TICK = 2 # 入力検知
    def __init__(self, name, width, height):
        self.controller = name = tk.Tk()
        self.model = GameModel(width, height)
        self.view = GameView(name, width, height)
        self.view.update(self.model)
        self.readinput()
    def readinput(self):
        self.controller.bind("q", self.controller.quit)
        self.controller.bind("f", self.model.paddle.right)
        self.controller.bind("s", self.model.paddle.left)
    def start(self):
        self.update()
        try:
            self.controller.mainloop()
        except KeyboardInterrupt:
            self.controller.quit()
    def prophet(self, num, orders):
        KEYS = ['f', 's', 'e']
        key = []
        for i in range(int(self.FRAME/self.TICK)):
            key.append(random.choice(KEYS))
        orders.append(key)
        for i in range(int(self.FRAME/self.TICK)):
            pyautogui.press(key[i])
            print(key[i])
        #print('order:'+str(num)+str(key))
    def execute(self):
        orders = []
        futures = []
        for num in range(threads):
            future = manager.submit(self.prophet(num, orders))
            futures.append(future)
        while futures:
            for future in futures:
                if future.done():
                    futures.remove(future)
                else:
                    continue
        confirmed = random.randrange(threads)
        key = orders[confirmed][int(self.FRAME/self.TICK)-1]
        #print('picked_order: ('+str(confirmed)+','+str(key)+')')
        self.model.update()
    def update(self):
        try:
            if self.model.message:
                input("Hit return key to end")
                self.controller.quit()
            else:
                #self.model.update()
                self.view.update(self.model)
                self.execute
                self.controller.after(self.FRAME, self.update)
        except KeyboardInterrupt:
            self.controller.quit()

if __name__ == "__main__":
    name='window'
    Game(name, width=600, height=480).start()