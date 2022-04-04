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

M = np.loadtxt("throughput.csv", delimiter = ",")
x1 = M[:, 0]
y1 = 10*3**M[:, 0]
y2 = y1*(1-M[:, 1]/100)

fig = plt.figure()
ax = fig.add_subplot(111)
#ax.set_xscale("log")
ax.set_yscale("log")

#plt.xlim(0, 100)
#plt.ylim(0, 100)

#plt.xticks(np.arange(0, 12, step=2))
#plt.yticks(np.arange(1, 6, step=1))

plt.xlabel('Number of frames')
plt.ylabel('traffic [Mbps]')

plt.plot(x1, y1, linestyle='dotted', marker='o', fillstyle='none', label='legacy')
plt.plot(x1, y2, linestyle='dotted', marker='^', fillstyle='none', label='proposed')

plt.legend(loc='upper left')
plt.grid()

#plt.show()
plt.savefig('figure.png')
plt.savefig('figure.eps')