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

M = np.loadtxt("processing.csv", delimiter = ",")
x1 = M[:, 0]*M[:, 0]
y1 = M[:, 1]*1000

#plt.xlim(0, 10)
#plt.ylim(0, 100)

#plt.xticks(np.arange(0, 12, step=2))
#plt.yticks(np.arange(1, 6, step=1))

plt.xlabel('Number of tiles')
plt.ylabel('Processing time [ms]')

plt.plot(x1, y1, linestyle='None', marker='o', fillstyle='none', label='3frame')

plt.legend(loc='lower right')
plt.grid()

#plt.show()
plt.savefig('figure.png')
plt.savefig('figure.eps')