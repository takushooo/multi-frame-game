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
x1 = M1[:, 0]
y1 = M1[:, 1]

M2 = np.loadtxt("ssim.csv", delimiter = ",")
x2 = M2[:, 0]
y2 = M2[:, 1]
yerr = M2[:, 2]

fig = plt.figure()
ax1 = fig.add_subplot(111)
ax2 = ax1.twinx()
#ax1.set_xscale("log",basex=4)
#ax2.set_xscale("log",basex=4)
#ax.set_yscale("log")

ax1.set_xlim(0, 26)
ax1.set_ylim(40, 100)
ax2.set_ylim(0.9700, 1.000)
#plt.ylim(0, 100)
ax1.set_yticks(np.arange(40, 110, step=10))
ax2.set_yticks(np.arange(0.94, 1, step=0.01))

ax1.set_xlabel('Number of tiles')
ax1.set_ylabel('Bitrate reduction [\%]')
ax2.set_ylabel('SSIM')
#plt.ylabel('Reduction [\%]')

ax1.plot(x1, y1, linestyle='dotted', marker='o', fillstyle='none', color='red', label='Bitrate reduction [\%]')
#ax2.plot(x2, y2, linestyle='dashed', marker='o', fillstyle='none', color='blue', label='average SSIM')
ax2.errorbar(x2, y2, yerr, linestyle='dashed', marker='o', fillstyle='none', color='blue', capsize=5, label='Average SSIM')

# label1と2には、凡例用に各labelのリスト情報が入る
handler1, label1 = ax1.get_legend_handles_labels()
handler2, label2 = ax2.get_legend_handles_labels()
# 凡例をまとめて出力する
ax1.legend(handler1 + handler2, label1 + label2, loc='lower right')
ax1.grid()

#plt.legend(loc='lower right')
#plt.grid()

#plt.show()
plt.savefig('figure.png', bbox_inches='tight')
plt.savefig('figure.eps', bbox_inches='tight')