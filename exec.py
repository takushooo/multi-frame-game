import game
import concurrent.futures
from multiprocessing import Value, Array, Process


def process1():
    game.Breakout(width=600, height=480).start()
def process2():
    game.Breakout(width=600, height=480).start()
def process3():
    game.Breakout(width=600, height=480).start()

if __name__ == "__main__":
    process1 = Process(target=process1, args=())
    process2 = Process(target=process2, args=())
    process3 = Process(target=process3, args=())
    process1.start()
    process2.start()
    process3.start()
    process1.join()
    process2.join()
    process3.join()