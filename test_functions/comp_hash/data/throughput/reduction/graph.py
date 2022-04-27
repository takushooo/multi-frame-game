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
x1 = M[:, 0]*M[:, 0]
y1 = M[:, 1]
x2 = M[:, 2]*M[:, 2]
y2 = M[:, 3]
x3 = M[:, 4]*M[:, 4]
y3 = M[:, 5]
x4 = M[:, 6]*M[:, 6]
y4 = M[:, 7]
x5 = M[:, 8]*M[:, 8]
y5 = M[:, 9]

fig = plt.figure()
ax = fig.add_subplot(111)
#ax.set_xscale("log")
#ax.set_yscale("log")

#plt.xlim(0, 25)
#plt.ylim(0, 100)

#plt.xticks(np.arange(0, 12, step=2))
#plt.yticks(np.arange(1, 6, step=1))

plt.xlabel(r'Number of tiles')
plt.ylabel('Reduction [\%]')

plt.plot(x1[:5:], y1[:5:], linestyle='dotted', linewidth=0, marker='o', fillstyle='none', label='1 frame')
plt.plot(x2[:5:], y2[:5:], linestyle='dashed', linewidth=0, marker='v', fillstyle='none', label='2 frame')
plt.plot(x3[:5:], y3[:5:], linestyle='dashdot', linewidth=0, marker='^', fillstyle='none', label='3 frame')
#plt.plot(x4, y4, linestyle='dotted', marker='s', fillstyle='none', label='4 frame')
#plt.plot(x5, y5, linestyle='dotted', marker='D', fillstyle='none', label='5 frame')

plt.legend(loc='lower right')
plt.grid()

#plt.show()
plt.savefig('figure.png')
plt.savefig('figure.eps')