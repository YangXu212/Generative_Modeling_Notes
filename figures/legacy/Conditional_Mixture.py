"""Plot the forward mixture and the clean-branch posterior in Lesson 1."""

from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np


def main():
    a, b = 0.8, 0.6
    mean = 2 * a
    x = np.linspace(-3.5, 3.5, 1801)

    def density(values, center):
        return np.exp(-0.5 * ((values - center) / b) ** 2) / (b * np.sqrt(2 * np.pi))

    negative = density(x, -mean)
    positive = density(x, mean)
    marginal = (negative + positive) / 2
    posterior = positive / (negative + positive)
    np.testing.assert_allclose(posterior, 1 / (1 + np.exp(-2 * mean * x / b ** 2)))

    ink, teal, orange = "#162D3B", "#00675F", "#A34D2E"
    plt.rcParams.update({
        "font.family": "sans-serif",
        "font.sans-serif": ["Arial", "DejaVu Sans"],
        "font.size": 8.4,
        "pdf.fonttype": 42,
        "axes.labelcolor": ink,
        "text.color": ink,
        "xtick.color": ink,
        "ytick.color": ink,
        "axes.edgecolor": "#73818A",
        "axes.linewidth": 0.65,
        "axes.spines.top": False,
        "axes.spines.right": False,
        "xtick.major.size": 3,
        "ytick.major.size": 3,
        "xtick.major.width": 0.65,
        "ytick.major.width": 0.65,
    })
    fig, (left, right) = plt.subplots(1, 2, figsize=(145 / 25.4, 62 / 25.4))
    fig.subplots_adjust(left=0.088, right=0.985, bottom=0.209, top=0.956, wspace=0.40)
    for axis in (left, right):
        axis.set_xlim(-3.45, 3.45)
        axis.set_xticks([-3, -2, -1, 0, 1, 2, 3])
        axis.set_xlabel(r"Noisy observation $x$")
        axis.tick_params(pad=3)

    left.set_ylim(0, 0.825)
    left.set_yticks([0, 0.2, 0.4, 0.6, 0.8])
    left.set_ylabel("Density")
    left.plot(x, negative, linestyle=(0, (1.2, 1.8)), color=orange, linewidth=1.55)
    left.plot(x, positive, linestyle=(0, (4.0, 2.0)), color=teal, linewidth=1.5)
    left.plot(x, marginal, color=ink, linewidth=1.7)
    for center, label, color in [
        (-mean, r"$q(x\mid -2)$", orange), (mean, r"$q(x\mid +2)$", teal)
    ]:
        left.text(center, 0.704, label, color=color, ha="center", va="bottom")
    left.annotate(
        r"$q(x)$", xy=(1.5, 0.326), xytext=(0.02, 0.45), ha="center",
        arrowprops={"arrowstyle": "-", "lw": 0.75, "color": ink, "shrinkB": 2},
    )

    right.set_ylim(-0.045, 1.055)
    right.set_yticks([0, 0.25, 0.5, 0.75, 1], labels=["0", ".25", ".50", ".75", "1"])
    right.set_ylabel(r"$P(X_0 = +2\mid X_k = x)$")
    right.hlines(0.5, -3.45, 0, color="#9BA7A9", linestyle=(0, (2, 2)), linewidth=0.75)
    right.vlines(0, -0.045, 0.5, color="#9BA7A9", linestyle=(0, (2, 2)), linewidth=0.75)
    right.plot(x, posterior, color=teal, linewidth=1.85)
    right.plot(0, 0.5, marker="o", markersize=4, markerfacecolor="white",
               markeredgecolor=teal, markeredgewidth=1.15)
    right.annotate(
        r"$(0,\,1/2)$", xy=(0, 0.5), xytext=(0.48, 0.35),
        arrowprops={"arrowstyle": "-", "lw": 0.75, "color": ink, "shrinkB": 3},
    )
    fig.savefig(Path(__file__).with_suffix(".pdf"), dpi=300,
                metadata={"Title": "Conditional density, marginal density, and branch probability"})
    plt.close(fig)


if __name__ == "__main__":
    main()
