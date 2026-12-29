"""Compare one Euler step, one Heun step, and the exact flow for y' = t y."""
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np


def main():
    ink, teal, ochre = "#203746", "#00695E", "#A34728"
    plt.rcParams.update({
        "font.size": 9, "font.family": "sans-serif", "pdf.fonttype": 42,
        "axes.spines.top": False, "axes.spines.right": False, "axes.linewidth": .7,
        "axes.edgecolor": "#849291", "text.color": ink, "axes.labelcolor": ink,
        "xtick.color": ink, "ytick.color": ink, "legend.frameon": False,
    })
    t = np.linspace(0, 1, 401)
    y = np.exp(t**2 / 2)
    fig, (position, slope) = plt.subplots(1, 2, figsize=(6.2, 2.38))
    fig.subplots_adjust(left=.083, right=.975, bottom=.20, top=.965, wspace=.36)
    position.plot(t, y, lw=2, color=ink, label=r"$y(t)$")
    position.plot(t, 1 + (y[-1]-1)*t, color=teal, ls="--", lw=1.4,
                  label="Secant")
    position.plot(t, np.ones_like(t), color=ochre, ls=":", lw=1.4)
    for val, label, col in [(1., "Euler", ochre), (1.5, "Heun", teal)]:
        position.plot(1, val, marker="o", color=col, ms=4, mfc="white")
        position.annotate(label, (1, val), xytext=(-5, -8 if val == 1.5 else 4),
                          textcoords="offset points", ha="right", color=col, fontsize=8)
    position.set(xlabel=r"$t$", ylabel=r"$y$", xlim=(-.025, 1.04), ylim=(.94,1.72),
                 yticks=[1,1.2,1.4,1.6])
    position.legend(loc="upper left", labelspacing=.3)
    slope.fill_between(t, t, t*y, color="#CDE3DE")
    slope.plot(t, t*y, color=ink, lw=2, label=r"$t\,y(t)$")
    slope.plot(t, t, color=teal, lw=1.5, ls="--", label="Heun")
    slope.plot([0,1],[0,1], ls="none", marker="o", color=teal, mfc="white", ms=4)
    slope.set(xlabel=r"$t$", ylabel=r"$\mathrm{d}y/\mathrm{d}t$", xlim=(-.025,1.04),
              ylim=(-.06,1.74), yticks=[0,.5,1,1.5])
    slope.legend(loc="upper left", labelspacing=.3)
    for ax in [position, slope]:
        ax.set_xticks([0,.25,.5,.75,1], labels=["0",".25",".50",".75","1"])
    fig.savefig(Path(__file__).with_suffix(".pdf"), metadata={"Title":"Tangent, secant, and Heun quadrature"})
    plt.close(fig)


if __name__ == "__main__":
    main()
