import os
import sys
import game

pid = os.fork()
if pid == 0:
    game.Breakout(width=600, height=480, flag=1).start()
    sys.exit()
else:
    print(pid)
    game.Breakout(width=600, height=480, flag=0).start()
    os.wait()