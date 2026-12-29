"""Analytic one-dimensional example in Lesson 7, evaluated at t = 1/2."""
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np


def main():
    plt.rcParams.update({
        "font.size": 9, "pdf.fonttype": 42, "axes.spines.top": False,
        "axes.spines.right": False, "axes.linewidth": 0.7,
        "axes.edgecolor": "#798988", "text.color": "#203746",
        "axes.labelcolor": "#203746", "legend.frameon": False,
    })
    fig, (density, velocity) = plt.subplots(1, 2, figsize=(6.15, 2.05))
    fig.subplots_adjust(left=.075, right=.99, bottom=.21, top=.94, wspace=.29)
    z = np.linspace(-2.5, 2.5, 501)
    ink, teal, sienna = "#304859", "#00695E", "#A34728"
    for c, color, linestyle in [(-1, ink, "--"), (1, teal, "-")]:
        density.plot(z, np.exp(-(z-c/2)**2)/np.sqrt(np.pi), color=color,
                     ls=linestyle, lw=1.6, label=rf"$c={c:+d}$")
    density.axvline(0, color="#9BA8A7", lw=.7, ls=":")
    density.set(xlabel="$z$", ylabel=r"$p_{1/2}(z\mid c)$", ylim=(0,.75),
                yticks=[0,.2,.4,.6], xlim=(-2.5,2.5), xticks=[-2,0,2])
    density.legend(loc="upper center", ncol=2, borderpad=0, handlelength=1.6)
    velocity.axvline(0, color="#9BA8A7", lw=.7, ls=":")
    for gamma, color, linestyle in [(0, ink, "--"), (1, teal, "-"), (2, sienna, "-.")]:
        field = (1-gamma)*np.tanh(z) + gamma
        velocity.plot(z, field, color=color, lw=1.7, ls=linestyle, label=rf"$\gamma={gamma}$")
        velocity.plot(0, gamma, "o", markerfacecolor="white", markeredgecolor=color, ms=4)
    velocity.set(xlabel="$z$", ylabel=r"$u_\gamma(z,1/2)$",
                 xlim=(-2.5,2.5), ylim=(-1.15,3.75), xticks=[-2,0,2], yticks=[-1,0,1,2,3])
    velocity.legend(loc="upper center", ncol=3, fontsize=8, columnspacing=.7,
                    handlelength=1.4, borderpad=0)
    fig.savefig(Path(__file__).with_suffix(".pdf"), metadata={"Title":"Conditional guidance at a fixed time"})
    plt.close(fig)


if __name__ == "__main__":
    main()

