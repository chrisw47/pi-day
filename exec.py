from funcs import *
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle, Circle

plt.rcParams.update({
    'savefig.dpi': 350,
    'text.usetex': True,
    'font.size': 14,
    'legend.fontsize': 10
})

# 2026: Converging to pi via monte carlo estimation.

samples = [10, 100, 1000, 10000, 100000, 1000000]

fig, axs = plt.subplots(1, 2, figsize=(17,8))

for sample in samples:
    errors = []
    for trial in range(30):
        coords, p, z = pi_montecarlo(sample)
        errors.append(np.abs(p - np.pi / 4))
        if sample == 10000 and trial == 0:
            x, y = coords[:, 0], coords[:, 1]
            inside = z <= 1
            axs[0].scatter(x[inside], y[inside], c='red', label='Inside circle', s=10)
            axs[0].scatter(x[~inside], y[~inside], c='blue', label='Outside circle', s=10)
    avg_error = np.mean(errors)
    axs[1].scatter(sample, avg_error, color='b')

axs[0].add_patch(Rectangle((-1, -1), 2, 2, linewidth=2, edgecolor='black', facecolor='none'))
axs[0].add_patch(Circle((0, 0), 1, linewidth=2, edgecolor='black', facecolor='none', alpha=0.5))
axs[1].set_ylim((1e-4,1)) # not 0 because for some reason the plot just dies otherwise
axs[1].set_xscale('log')
axs[1].set_yscale('log')
axs[1].grid(True, alpha=0.3, linestyle='--', color='gray')
axs[0].set_xlim((-1.25, 1.25))
axs[0].set_ylim((-1.25, 1.25))
axs[0].set_xlabel('$x$')
axs[0].set_ylabel('$y$')
axs[0].set_title('Monte Carlo Sampling (10,000 samples)')
axs[0].legend()

axs[1].set_xlabel('Number of Random Samples')
axs[1].set_ylabel('Absolute Error Compared to $\pi/4$')
axs[1].set_title('Convergence of $\pi$ Estimation from Monte Carlo')

plt.savefig('illustrations/montecarlo pi.png')
plt.show()