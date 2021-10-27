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

plt.xlim(0, 500)
plt.ylim(0, 400)

plt.xticks(np.arange(0, 600, step=100))
plt.yticks(np.arange(0, 500, step=100))

plt.xlabel('frame')
plt.ylabel('memory usage [KB]')

plt.plot(x1, y1, color='blue', linestyle="dashdot", label="original")
plt.plot(x2, y2, color='red', linestyle="dashed", label="proposed")

plt.legend(loc='lower right')
plt.grid()

#plt.show()
plt.savefig('figure.png')