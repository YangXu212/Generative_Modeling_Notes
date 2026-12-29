"""Plot the VP diffusion rotation in the coefficient plane."""
from pathlib import Path
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np


def draw_angle(ax, degrees):
    theta = np.deg2rad(degrees)
    angle = np.linspace(0., np.pi / 2, 180)
    point = np.array([np.cos(theta), np.sin(theta)])
    tangent = np.array([-np.sin(theta), np.cos(theta)])
    ax.plot(np.cos(angle), np.sin(angle), color="#BAC9CC", lw=1.1)
    ax.axhline(0., color="#92A4A7", lw=0.65)
    ax.axvline(0., color="#92A4A7", lw=0.65)
    ax.plot([point[0], point[0]], [0., point[1]], ":", color="#879B9B", lw=0.75)
    ax.plot([0., point[0]], [point[1], point[1]], ":", color="#879B9B", lw=0.75)
    arrow = dict(arrowstyle="-|>", mutation_scale=11., shrinkA=0, shrinkB=0, linewidth=1.5)
    ax.annotate("", point, (0., 0.), arrowprops=dict(arrow, color="#233C4A"))
    head = point + 0.52 * tangent
    ax.annotate("", head, point, arrowprops=dict(arrow, color="#097367"))
    arc = np.linspace(0., theta, 35)
    ax.plot(0.22*np.cos(arc), 0.22*np.sin(arc), color="#50666A", lw=0.75)
    ax.text(0.32*np.cos(theta/2), 0.32*np.sin(theta/2)-0.025,
            r"$\phi$", ha="center", va="center", fontsize=9)
    ax.annotate(r"$x(\phi)$", point, xytext=(5, -3), textcoords="offset points",
                fontsize=9, color="#233C4A", va="top")
    label_left = degrees > 45
    ax.annotate(r"$v(\phi)$", head, xytext=(-2 if label_left else 2, 1),
                textcoords="offset points", ha="right" if label_left else "left",
                fontsize=9, color="#097367", va="bottom")
    ax.text(1.29, -0.115, r"$c_0$", ha="right", va="center", fontsize=9)
    ax.text(-0.04, 1.28, r"$c_\epsilon$", ha="right", va="center", fontsize=9)
    ax.text(-0.03, -0.02, r"$0$", ha="right", va="top", fontsize=7)
    ax.text(0.96, 1.19, rf"$\phi={degrees}^\circ$", ha="center", va="center", fontsize=9)
    ax.set(xlim=(-0.40, 1.35), ylim=(-0.18, 1.38), aspect="equal")
    ax.axis("off")


def main():
    plt.rcParams.update({"font.family": "DejaVu Sans", "pdf.fonttype": 42})
    fig, axes = plt.subplots(1, 2, figsize=(104/25.4, 43/25.4))
    fig.subplots_adjust(left=0.005, right=0.995, bottom=0.025, top=0.97, wspace=0.07)
    for ax, angle in zip(axes, (20, 70)):
        draw_angle(ax, angle)
    fig.savefig(Path(__file__).with_suffix(".pdf"),
                metadata={"Title": "Angular velocity in the signal-noise coefficient plane"})
    plt.close(fig)


if __name__ == "__main__":
    main()
