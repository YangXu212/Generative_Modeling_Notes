import os
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import matplotlib.font_manager as fm
from matplotlib.patches import FancyArrowPatch, Circle

os.makedirs("figures", exist_ok=True)

# Register Noto Sans CJK for clean Chinese rendering
CJK_FONT_PATH = "/usr/share/fonts/opentype/noto/NotoSansCJK-Regular.ttc"
fm.fontManager.addfont(CJK_FONT_PATH)
cjk_prop = fm.FontProperties(fname=CJK_FONT_PATH)
CJK_NAME = cjk_prop.get_name()

plt.rcParams.update({
    "font.family": "sans-serif",
    "font.sans-serif": [CJK_NAME, "DejaVu Sans"],
    "mathtext.fontset": "stix",
    "axes.unicode_minus": False,
    "axes.edgecolor": "#475569",
    "axes.linewidth": 0.8,
    "xtick.color": "#334155",
    "ytick.color": "#334155",
    "text.color": "#111827",
    "axes.labelcolor": "#111827",
    "axes.titlesize": 10.5,
    "axes.labelsize": 9.5,
    "xtick.labelsize": 8.5,
    "ytick.labelsize": 8.5,
    "legend.fontsize": 8.5,
    "pdf.fonttype": 42,
})

INK = "#111827"
SLATE = "#1E3A5F"
TEAL = "#2E6F8E"
AMBER = "#B45309"
MUTED = "#64748B"
LIGHT = "#CBD5E1"


def style_ax(ax, grid=True):
    ax.spines["top"].set_visible(False)
    ax.spines["right"].set_visible(False)
    if grid:
        ax.grid(True, linestyle="--", linewidth=0.5, color=LIGHT, alpha=0.8)
        ax.set_axisbelow(True)


# ====================================================================
# Figure 1 (L2): Linear vs Cosine Noise Schedule & log-SNR
# ====================================================================
def make_fig_l2():
    T = 1000
    t = np.arange(1, T + 1)
    u = t / T

    # Linear schedule (Ho et al., 2020)
    betas_lin = np.linspace(1e-4, 0.02, T)
    abar_lin = np.cumprod(1.0 - betas_lin)

    # Cosine schedule (Nichol & Dhariwal, 2021)
    s = 0.008
    f_t = np.cos(((u + s) / (1 + s)) * np.pi / 2) ** 2
    f_0 = np.cos((s / (1 + s)) * np.pi / 2) ** 2
    abar_cos = np.clip(f_t / f_0, 1e-6, 1.0 - 1e-6)

    log_snr_lin = np.log(np.clip(abar_lin, 1e-7, 1 - 1e-7) / np.clip(1 - abar_lin, 1e-7, 1))
    log_snr_cos = np.log(np.clip(abar_cos, 1e-7, 1 - 1e-7) / np.clip(1 - abar_cos, 1e-7, 1))

    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(8.4, 3.15), dpi=180)
    fig.subplots_adjust(wspace=0.28)

    # Left: alpha_bar
    ax1.plot(u, abar_lin, color=AMBER, lw=2.0, linestyle="--", label="Linear 调度")
    ax1.plot(u, abar_cos, color=SLATE, lw=2.1, label="Cosine 调度")
    ax1.axvspan(0.65, 1.0, color=AMBER, alpha=0.07)
    ax1.annotate("Linear 过早进入\n纯噪声平台区", xy=(0.76, 0.03), xytext=(0.08, 0.14),
                 fontsize=8.2, color=AMBER,
                 arrowprops=dict(arrowstyle="->", color=AMBER, lw=0.9))
    ax1.set_title(r"累积信号保留率 $\bar{\alpha}_t$")
    ax1.set_xlabel(r"归一化扩散时刻 $t/T$")
    ax1.set_ylabel(r"$\bar{\alpha}_t$")
    ax1.set_xlim(0, 1)
    ax1.set_ylim(-0.03, 1.05)
    ax1.legend(frameon=False, loc="upper right")
    style_ax(ax1)

    # Right: log SNR
    ax2.plot(u, log_snr_lin, color=AMBER, lw=2.0, linestyle="--", label="Linear 调度")
    ax2.plot(u, log_snr_cos, color=SLATE, lw=2.1, label="Cosine 调度")
    ax2.axhline(0, color=MUTED, lw=0.9, linestyle=":")
    ax2.text(0.64, 0.65, r"$\mathrm{SNR}=1\ (\bar{\alpha}_t=0.5)$", fontsize=8.0, color=MUTED)
    ax2.set_title(r"对数信噪比 $\log\mathrm{SNR}(t)$")
    ax2.set_xlabel(r"归一化扩散时刻 $t/T$")
    ax2.set_ylabel(r"$\log(\bar{\alpha}_t / (1-\bar{\alpha}_t))$")
    ax2.set_xlim(0, 1)
    ax2.set_ylim(-11, 10)
    ax2.legend(frameon=False, loc="upper right")
    style_ax(ax2)

    fig.savefig("figures/fig_l2_schedules.pdf", bbox_inches="tight", pad_inches=0.06)
    fig.savefig("figures/fig_l2_schedules.png", bbox_inches="tight", pad_inches=0.06, dpi=150)
    plt.close(fig)


# ====================================================================
# Figure 2 (L3): Score Vector Field & Multi-scale Perturbation (NCSN)
# ====================================================================
def gmm2d_density_and_score(X, Y, sigma_add):
    # Two modes with unequal weights 0.72 and 0.28
    means = [np.array([-1.8, 0.0]), np.array([1.8, 0.0])]
    weights = [0.72, 0.28]
    base_std = 0.36
    var = base_std ** 2 + sigma_add ** 2

    p = np.zeros_like(X)
    gx = np.zeros_like(X)
    gy = np.zeros_like(Y)
    for w, m in zip(weights, means):
        dx = X - m[0]
        dy = Y - m[1]
        comp = w * np.exp(-(dx ** 2 + dy ** 2) / (2 * var)) / (2 * np.pi * var)
        p += comp
        gx += comp * (-dx / var)
        gy += comp * (-dy / var)
    eps = 1e-18
    sx = gx / (p + eps)
    sy = gy / (p + eps)
    return p, sx, sy


def make_fig_l3():
    xs = np.linspace(-3.4, 3.4, 140)
    ys = np.linspace(-2.1, 2.1, 90)
    X, Y = np.meshgrid(xs, ys)

    qx = np.linspace(-3.1, 3.1, 15)
    qy = np.linspace(-1.85, 1.85, 10)
    QX, QY = np.meshgrid(qx, qy)

    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(8.4, 3.25), dpi=180)
    fig.subplots_adjust(wspace=0.22)

    # Panel 1: small sigma -> low density valley
    p1, _, _ = gmm2d_density_and_score(X, Y, sigma_add=0.0)
    _, sx1, sy1 = gmm2d_density_and_score(QX, QY, sigma_add=0.0)
    norm1 = np.sqrt(sx1 ** 2 + sy1 ** 2) + 1e-8
    scale1 = np.minimum(norm1, 2.6) / norm1

    ax1.contourf(X, Y, p1, levels=12, cmap="Blues", alpha=0.65)
    ax1.contour(X, Y, p1, levels=6, colors=SLATE, linewidths=0.5, alpha=0.55)
    ax1.quiver(QX, QY, sx1 * scale1, sy1 * scale1, color=INK, alpha=0.72,
               scale=28, width=0.0045, headwidth=3.5)
    ax1.axvline(0.0, color=AMBER, linestyle="--", lw=1.1, alpha=0.85)
    ax1.text(0.0, -1.68, "低密度盲区（难以跨模态混合）", ha="center", va="center",
             fontsize=8.0, color=AMBER,
             bbox=dict(boxstyle="round,pad=0.2", fc="white", ec=AMBER, lw=0.7, alpha=0.92))
    ax1.set_title(r"原始分布（小噪声 $\sigma \approx 0$）")
    ax1.set_xlabel(r"$x^{(1)}$")
    ax1.set_ylabel(r"$x^{(2)}$")
    ax1.set_xlim(-3.4, 3.4)
    ax1.set_ylim(-2.1, 2.1)
    style_ax(ax1, grid=False)

    # Panel 2: large sigma -> bridged density + annealed trajectory
    p2, _, _ = gmm2d_density_and_score(X, Y, sigma_add=1.15)
    _, sx2, sy2 = gmm2d_density_and_score(QX, QY, sigma_add=1.15)
    norm2 = np.sqrt(sx2 ** 2 + sy2 ** 2) + 1e-8
    scale2 = np.minimum(norm2, 2.2) / norm2

    ax2.contourf(X, Y, p2, levels=12, cmap="Blues", alpha=0.65)
    ax2.contour(X, Y, p2, levels=6, colors=SLATE, linewidths=0.5, alpha=0.55)
    ax2.quiver(QX, QY, sx2 * scale2, sy2 * scale2, color=INK, alpha=0.72,
               scale=25, width=0.0045, headwidth=3.5)

    # Overlay a smooth schematic annealed trajectory crossing between modes
    rng = np.random.default_rng(7)
    traj_x = np.linspace(2.6, -1.8, 35)
    traj_y = 1.25 * np.exp(-0.5 * ((traj_x - 0.5) / 1.4) ** 2) * np.cos(0.7 * traj_x)
    traj_y += rng.normal(0, 0.08, size=traj_x.shape) * np.linspace(1.0, 0.15, len(traj_x))
    traj_y[-1] = 0.0
    ax2.plot(traj_x, traj_y, color=AMBER, lw=1.7, label="退火朗之万轨迹")
    ax2.scatter([traj_x[0]], [traj_y[0]], color=AMBER, s=24, zorder=5)
    ax2.scatter([traj_x[-1]], [traj_y[-1]], color=SLATE, s=30, marker="*", zorder=6)
    ax2.set_title(r"高噪声扰动（大 $\sigma_1$ 填平低密度区）")
    ax2.set_xlabel(r"$x^{(1)}$")
    ax2.set_xlim(-3.4, 3.4)
    ax2.set_ylim(-2.1, 2.1)
    ax2.legend(frameon=True, facecolor="white", edgecolor=LIGHT, loc="lower left", fontsize=8.0)
    style_ax(ax2, grid=False)

    fig.savefig("figures/fig_l3_score_langevin.pdf", bbox_inches="tight", pad_inches=0.06)
    fig.savefig("figures/fig_l3_score_langevin.png", bbox_inches="tight", pad_inches=0.06, dpi=150)
    plt.close(fig)


# ====================================================================
# Figure 3 (L4): Marginal Density + PF-ODE vs Reverse-Time SDE
# ====================================================================
def vp_params(t, b0=0.1, b1=10.0):
    beta_t = b0 + (b1 - b0) * t
    int_beta = b0 * t + 0.5 * (b1 - b0) * (t ** 2)
    alpha_bar = np.exp(-int_beta)
    return beta_t, alpha_bar


def vp_1d_marginal_and_score(x, t):
    # Data distribution: 0.55 N(-2.0, 0.25^2) + 0.45 N(1.8, 0.30^2)
    _, abar = vp_params(t)
    s_a = np.sqrt(abar)
    means = [-2.0, 1.8]
    stds = [0.25, 0.30]
    ws = [0.55, 0.45]

    p = np.zeros_like(x, dtype=float)
    dp = np.zeros_like(x, dtype=float)
    for w, m, sd in zip(ws, means, stds):
        mt = s_a * m
        vt = abar * (sd ** 2) + (1.0 - abar)
        comp = w * np.exp(-0.5 * ((x - mt) ** 2) / vt) / np.sqrt(2 * np.pi * vt)
        p += comp
        dp += comp * (-(x - mt) / vt)
    score = dp / (p + 1e-18)
    return p, score


def make_fig_l4():
    ts = np.linspace(0.0, 1.0, 160)
    xs = np.linspace(-3.6, 3.6, 200)
    T_grid, X_grid = np.meshgrid(ts, xs)
    P_grid = np.zeros_like(T_grid)
    for j, tv in enumerate(ts):
        P_grid[:, j], _ = vp_1d_marginal_and_score(xs, tv)

    fig, ax = plt.subplots(figsize=(8.2, 3.3), dpi=180)
    ax.contourf(T_grid, X_grid, P_grid, levels=16, cmap="Blues", alpha=0.55)

    # Integrate PF-ODE backward from t=1 to t=0 for several initial points
    dt = -1.0 / 300
    t_steps = np.linspace(1.0, 0.0, 301)
    init_ode = [-1.8, -0.9, -0.15, 0.35, 1.05, 1.85]
    for idx, x0 in enumerate(init_ode):
        x_cur = x0
        path = [x_cur]
        for tv in t_steps[:-1]:
            bt, _ = vp_params(tv)
            _, sc = vp_1d_marginal_and_score(np.array([x_cur]), tv)
            drift = -0.5 * bt * x_cur - 0.5 * bt * sc[0]
            x_cur = x_cur + drift * dt
            path.append(x_cur)
        ax.plot(t_steps, path, color=SLATE, lw=1.6, alpha=0.92,
                label="概率流 ODE（确定性无交叉）" if idx == 0 else None)

    # Integrate Reverse-Time SDE backward from t=1 to t=0 for 2 sample paths
    rng = np.random.default_rng(14)
    init_sde = [-0.55, 0.85]
    for idx, x0 in enumerate(init_sde):
        x_cur = x0
        path = [x_cur]
        for tv in t_steps[:-1]:
            bt, _ = vp_params(tv)
            _, sc = vp_1d_marginal_and_score(np.array([x_cur]), tv)
            drift = -0.5 * bt * x_cur - bt * sc[0]
            x_cur = x_cur + drift * dt + np.sqrt(bt * abs(dt)) * rng.normal()
            path.append(x_cur)
        ax.plot(t_steps, path, color=AMBER, lw=1.25, alpha=0.88,
                label="逆时间 SDE（随机布朗路径）" if idx == 0 else None)

    ax.annotate("共享同一边缘密度 $p_t(x)$", xy=(0.52, 0.05), xytext=(0.45, 2.55),
                fontsize=8.6, color=INK, ha="center",
                bbox=dict(boxstyle="round,pad=0.25", fc="white", ec=LIGHT, lw=0.8))
    ax.text(0.02, -3.2, r"数据分布 $p_0(x)$", fontsize=8.5, color=SLATE, fontweight="bold")
    ax.text(0.84, -3.2, r"先验 $\mathcal{N}(0, 1)$", fontsize=8.5, color=SLATE, fontweight="bold")
    ax.set_xlabel(r"扩散时间 $t$（逆向采样方向：$t = 1 \to 0$）")
    ax.set_ylabel(r"状态 $x_t$")
    ax.set_xlim(0.0, 1.0)
    ax.set_ylim(-3.55, 3.55)
    ax.legend(frameon=True, facecolor="white", edgecolor=LIGHT, loc="upper left", fontsize=8.3)
    style_ax(ax, grid=False)

    fig.savefig("figures/fig_l4_sde_ode.pdf", bbox_inches="tight", pad_inches=0.06)
    fig.savefig("figures/fig_l4_sde_ode.png", bbox_inches="tight", pad_inches=0.06, dpi=150)
    plt.close(fig)


# ====================================================================
# Figure 4 (L6): Reflow Straightening & Non-zero Mean Conditional Prior
# ====================================================================
def make_fig_l6():
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(8.4, 3.25), dpi=180)
    fig.subplots_adjust(wspace=0.26)

    # Left panel: 1-RF curved marginal vs 2-RF straightened trajectories
    t = np.linspace(0, 1, 120)
    # 1-RF: independent coupling produces curved S-like trajectories near crossing
    y0_list = [-1.6, -0.7, 0.7, 1.6]
    y1_list = [-1.5, -0.5, 0.5, 1.5]
    for idx, (y0, y1) in enumerate(zip(y0_list, y1_list)):
        # 1-RF curved marginal trajectory (pulled inward at t=0.5 due to crossing average)
        curve = (1 - t) * y0 + t * y1 - 0.36 * np.sign(y0) * np.sin(np.pi * t) ** 1.2 * (1.15 if abs(y0) < 1 else 0.75)
        ax1.plot(t, curve, color=AMBER, lw=1.45, linestyle="--", alpha=0.88,
                 label="1-Rectified Flow（轨迹弯曲）" if idx == 0 else None)
        # 2-RF (Reflow): nearly straight, non-crossing
        straight = (1 - t) * y0 + t * y1
        ax1.plot(t, straight, color=SLATE, lw=1.8, alpha=0.95,
                 label="2-Rectified Flow / Reflow（近似直线）" if idx == 0 else None)

    ax1.scatter(np.zeros(4), y0_list, color=MUTED, s=22, zorder=5)
    ax1.scatter(np.ones(4), y1_list, color=SLATE, s=24, zorder=5)
    ax1.set_title("Reflow 重配对拉直 ODE 轨迹")
    ax1.set_xlabel(r"流时间 $t$（$t=0 \to 1$）")
    ax1.set_ylabel(r"状态 $x_t$")
    ax1.set_xlim(-0.06, 1.06)
    ax1.set_ylim(-2.1, 2.35)
    ax1.legend(frameon=True, facecolor="white", edgecolor=LIGHT, loc="upper center", fontsize=7.8)
    style_ax(ax1)

    # Right panel: Zero-mean prior N(0, I) vs Non-zero mean prior N(y, sigma_0^2 I)
    c0 = Circle((0.0, 0.0), 1.0, facecolor=LIGHT, edgecolor=MUTED, alpha=0.35, lw=1.0, linestyle="--")
    ax2.add_patch(c0)
    ax2.text(0.0, -1.35, r"标准先验 $\mathcal{N}(0,\mathbf{I})$", ha="center", fontsize=8.0, color=MUTED)

    # Target clean speech x1 at top-right, degraded speech y separated cleanly below-left of x1
    y_pt = np.array([2.65, -0.15])
    x1_pt = np.array([3.35, 1.35])
    cy = Circle(tuple(y_pt), 0.56, facecolor="#DBEAFE", edgecolor=SLATE, alpha=0.55, lw=1.1)
    ax2.add_patch(cy)
    ax2.text(y_pt[0], y_pt[1] - 0.90, r"条件先验 $\mathcal{N}(y,\sigma_0^2\mathbf{I})$",
             ha="center", fontsize=8.0, color=SLATE)

    # Long transport arrows from N(0,I) to x1 (staying well above y_pt)
    pts0 = [np.array([-0.45, 0.45]), np.array([0.15, 0.65]), np.array([0.45, 0.10])]
    for p0 in pts0:
        ax2.annotate("", xy=x1_pt, xytext=p0,
                     arrowprops=dict(arrowstyle="->", color=AMBER, lw=1.25, linestyle="--", alpha=0.80))
    ax2.text(1.15, 1.48, "长距离传输\n（高步数）", fontsize=7.8, color=AMBER, ha="center")

    # Short transport arrows from N(y, sigma_0^2 I) to x1
    ptsy = [y_pt + np.array([-0.22, 0.18]), y_pt + np.array([0.05, 0.22]), y_pt + np.array([0.28, -0.05])]
    for py in ptsy:
        ax2.annotate("", xy=x1_pt, xytext=py,
                     arrowprops=dict(arrowstyle="->", color=SLATE, lw=1.55, alpha=0.92))
    ax2.text(3.65, 0.52, "短距离修复\n（1–5 步）", fontsize=7.8, color=SLATE, ha="center")

    ax2.scatter([y_pt[0]], [y_pt[1]], color=TEAL, s=36, zorder=6)
    ax2.text(y_pt[0] - 0.24, y_pt[1] - 0.20, r"$y$", fontsize=9.0, color=TEAL, fontweight="bold")
    ax2.scatter([x1_pt[0]], [x1_pt[1]], color=INK, s=48, marker="*", zorder=7)
    ax2.text(x1_pt[0] + 0.14, x1_pt[1] + 0.04, r"$x_1$", fontsize=9.5, color=INK, fontweight="bold")

    ax2.set_title("语音增强中的非零均值条件先验")
    ax2.set_xlabel("声学特征空间（示意）")
    ax2.set_aspect("equal", adjustable="box")
    ax2.set_xlim(-1.45, 4.45)
    ax2.set_ylim(-1.65, 2.25)
    ax2.set_xticks([])
    ax2.set_yticks([])
    style_ax(ax2, grid=False)

    fig.savefig("figures/fig_l6_reflow_prior.pdf", bbox_inches="tight", pad_inches=0.06)
    fig.savefig("figures/fig_l6_reflow_prior.png", bbox_inches="tight", pad_inches=0.06, dpi=150)
    plt.close(fig)


# ====================================================================
# Figure 5 (L8): Logit-Normal Training Density & Sway Sampling Grid
# ====================================================================
def make_fig_l8():
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(8.4, 3.15), dpi=180)
    fig.subplots_adjust(wspace=0.28)

    # Left: Logit-Normal PDF
    t = np.linspace(0.002, 0.998, 400)
    logit_t = np.log(t / (1 - t))

    def logit_normal_pdf(t_arr, m, s):
        z = np.log(t_arr / (1 - t_arr))
        return np.exp(-0.5 * ((z - m) / s) ** 2) / (s * np.sqrt(2 * np.pi) * t_arr * (1 - t_arr))

    ax1.plot(t, np.ones_like(t), color=MUTED, lw=1.4, linestyle=":", label=r"均匀采样 $U(0, 1)$")
    ax1.plot(t, logit_normal_pdf(t, 0.0, 1.0), color=SLATE, lw=2.0, label=r"Logit-Normal ($m=0, s=1$)")
    ax1.plot(t, logit_normal_pdf(t, 0.5, 1.0), color=AMBER, lw=1.8, linestyle="--", label=r"Logit-Normal ($m=0.5, s=1$)")
    ax1.fill_between(t, 0, logit_normal_pdf(t, 0.0, 1.0), color=SLATE, alpha=0.08)
    ax1.set_title("训练期 Logit-Normal 时间采样密度")
    ax1.set_xlabel(r"时刻 $t$")
    ax1.set_ylabel(r"概率密度 $\pi_{\mathrm{ln}}(t)$")
    ax1.set_xlim(0, 1)
    ax1.set_ylim(0, 2.48)
    ax1.legend(frameon=False, loc="upper right", fontsize=8.0)
    style_ax(ax1)

    # Right: Sway Sampling mapping f_sway(u)
    u = np.linspace(0, 1, 300)
    u_pts = np.linspace(0, 1, 9)

    def f_sway(u_arr, s):
        return u_arr + s * (np.cos(0.5 * np.pi * u_arr) - 1.0 + u_arr)

    ax2.plot(u, f_sway(u, 0.0), color=MUTED, lw=1.4, linestyle=":", label=r"均匀网格 ($s = 0$)")
    ax2.plot(u, f_sway(u, -0.5), color=TEAL, lw=1.8, linestyle="--", label=r"Sway ($s = -0.5$)")
    ax2.plot(u, f_sway(u, -1.0), color=SLATE, lw=2.1, label=r"Sway ($s = -1.0$)")
    # Show mapped grid points for s=-1.0 along right/left or directly on curve
    t_pts = f_sway(u_pts, -1.0)
    ax2.scatter(u_pts, t_pts, color=SLATE, s=18, zorder=5)
    ax2.annotate("步长在 $t\\to 0$ 更密\n（精细构图）", xy=(0.25, f_sway(0.25, -1.0)),
                 xytext=(0.48, 0.14), fontsize=8.0, color=SLATE,
                 arrowprops=dict(arrowstyle="->", color=SLATE, lw=0.9))
    ax2.set_title("推理期 Sway Sampling 时间重映射")
    ax2.set_xlabel(r"均匀索引 $u \in [0, 1]$")
    ax2.set_ylabel(r"重映射时刻 $t = f_{\mathrm{sway}}(u)$")
    ax2.set_xlim(0, 1)
    ax2.set_ylim(-0.02, 1.03)
    ax2.legend(frameon=False, loc="upper left", fontsize=8.0)
    style_ax(ax2)

    fig.savefig("figures/fig_l8_time_sampling.pdf", bbox_inches="tight", pad_inches=0.06)
    fig.savefig("figures/fig_l8_time_sampling.png", bbox_inches="tight", pad_inches=0.06, dpi=150)
    plt.close(fig)


if __name__ == "__main__":
    make_fig_l2()
    make_fig_l3()
    make_fig_l4()
    make_fig_l6()
    make_fig_l8()
    print("All 5 vector PDF figures generated successfully.")
