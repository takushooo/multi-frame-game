import numpy as np
import matplotlib.pyplot as plt

plt.rcParams.update({
    "font.family": "Times New Roman",  # use serif/main font for text elements
    "font.size": "14",
    "text.usetex": True,     # use inline math for ticks
    "pgf.rcfonts": False,    # don't setup fonts from rc parameters
    "pgf.preamble": "\n".join([
         r"\usepackage{url}",            # load additional packages
         r"\usepackage{unicode-math}",   # unicode math setup
         r"\setmainfont{DejaVu Serif}",  # serif font via preamble
    ])
})


log = np.loadtxt("log.csv", delimiter = ",")
x1 = log[:, 0]
y1 = log[:, 1]
x2 = log[:, 2]
y2 = log[:, 3]

plt.xlim(0, 10)
plt.ylim(0, 100)

plt.xticks(np.arange(0, 12, step=2))
plt.yticks(np.arange(0, 120, step=20))

plt.xlabel('depth of pre-encoding frames')
plt.ylabel('framerate [fps]')

plt.plot(x1, y1, color='blue', linestyle="dashed", marker="o", label="product")
plt.plot(x2, y2, color='red', linestyle="dotted", marker="D",  label="combinations")

plt.legend(loc='upper right')
plt.grid()

#plt.show()
plt.savefig('figure.png')