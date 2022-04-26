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

M = np.loadtxt("ssim.csv", delimiter = ",")
x1 = M[:, 0]*M[:, 0]
y1 = M[:, 1]
yerr = M[:, 2]

fig = plt.figure()
ax = fig.add_subplot(111)
#ax.set_xscale("log",basex=4)
#ax.set_yscale("log")

#plt.xlim(0, 100)
#plt.ylim(0.97, 1)

#plt.xticks(np.arange(0, 12, step=2))
plt.yticks(np.arange(0, 2, step=0.02))

plt.xlabel(r'Number of tiles')
plt.ylabel('SSIM')

plt.errorbar(x1, y1, yerr, linestyle='dotted', marker='o', fillstyle='none', capsize=3, label='average SSIM for each predicted frame')
#plt.legend(loc='lower right')
plt.grid()

#plt.show()
plt.savefig('figure.png')
plt.savefig('figure.eps')