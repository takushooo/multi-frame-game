from concurrent.futures import ThreadPoolExecutor
import time
import random
import game

executor = ThreadPoolExecutor(max_workers=6)
games=[]
for i in range(10):
    tmp = game.Breakout(width=600, height=480).start()
    games.append()