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

M1 = np.loadtxt("throughput.csv", delimiter = ",")
x1 = M1[:, 0]*M1[:, 0]
y1 = M1[:, 1]

M2 = np.loadtxt("ssim.csv", delimiter = ",")
x2 = M2[:, 0]*M2[:, 0]
y2 = M2[:, 1]
yerr = M2[:, 2]

fig = plt.figure()
ax1 = fig.add_subplot(111)
ax2 = ax1.twinx()
ax1.set_xscale("log",basex=4)
ax2.set_xscale("log",basex=4)
#ax.set_yscale("log")

#plt.xlim(0, 100)
#plt.ylim(0, 100)

#plt.xticks(np.arange(0, 12, step=2))
#plt.yticks(np.arange(1, 6, step=1))

plt.xlabel(r'Numbe of tiles')
#plt.ylabel('Reduction [\%]')

ax1.plot(x1, y1, linestyle='dotted', marker='o', fillstyle='none', color='red', label='reduction [\%]')
ax2.errorbar(x2, y2, yerr, linestyle='dashed', marker='o', fillstyle='none', color='blue', capsize=3, label='average SSIM')

# label1と2には、凡例用に各labelのリスト情報が入る
handler1, label1 = ax1.get_legend_handles_labels()
handler2, label2 = ax2.get_legend_handles_labels()
# 凡例をまとめて出力する
ax1.legend(handler1 + handler2, label1 + label2, loc='lower left')

#plt.legend(loc='lower right')
plt.grid()

#plt.show()
plt.savefig('figure.png')
plt.savefig('figure.eps')