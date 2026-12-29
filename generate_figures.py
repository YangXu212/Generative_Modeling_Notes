"""Recreate the thirteen external figures. All trajectories are analytic or simulated."""
from pathlib import Path
import runpy
import numpy as np
import matplotlib
matplotlib.use("Agg")
from matplotlib import pyplot as plt
from matplotlib import font_manager as fm
from matplotlib.colors import LinearSegmentedColormap

OUT = Path(__file__).resolve().parent / "figures"
OUT.mkdir(exist_ok=True)
BLUE, GOLD, TEAL = "#1E4571", "#B55823", "#107975"
MUTED, GRID = "#4C6272", "#D4DFE4"
DENSITY = LinearSegmentedColormap.from_list("density", ["#FAFCFD","#DDEEF2","#96CAD4","#5296AD"])
fonts = {f.name for f in fm.fontManager.ttflist}
CJK = next((f for f in ("Microsoft YaHei", "Noto Sans CJK SC", "Noto Sans SC",
                         "Source Han Sans SC", "PingFang SC", "Hiragino Sans GB",
                         "WenQuanYi Zen Hei", "SimHei", "Noto Sans CJK JP") if f in fonts), None)

def label(zh, en):
    return zh if CJK else en

plt.rcParams.update({
    "font.family": ["DejaVu Sans"] + ([CJK] if CJK else []),
    "mathtext.fontset": "stix", "font.size": 10.3, "axes.titlesize": 11.4,
    "axes.titlepad": 10, "lines.linewidth": 1.8, "axes.labelsize": 10.5,
    "axes.unicode_minus": False, "axes.linewidth": .7, "axes.edgecolor": MUTED,
    "axes.spines.top": False, "axes.spines.right": False, "text.color": BLUE,
    "axes.labelcolor": MUTED, "xtick.color": MUTED, "ytick.color": MUTED,
    "xtick.labelsize": 9.3, "ytick.labelsize": 9.3, "legend.fontsize": 9.5,
    "legend.frameon": False, "legend.handlelength": 1.85, "legend.columnspacing": 1.1,
    "pdf.fonttype": 42, "pdf.compression": 9,
})

def panels(grid=True):
    fig, axes = plt.subplots(1, 2, figsize=(7.9, 3.15))
    fig.subplots_adjust(left=.085, right=.978, wspace=.30, top=.84, bottom=.27)
    for ax in axes:
        ax.tick_params(length=3, width=.65)
        if grid:
            ax.grid(axis="y", color=GRID, linewidth=.65)
            ax.set_axisbelow(True)
            ax.set_xlim(0, 1)
            ax.set_xticks(np.linspace(0, 1, 6))
    return fig, axes

def legend(ax, n=2):
    ax.legend(loc="upper center", ncol=n, bbox_to_anchor=(.5, -.34), borderaxespad=0)

def save(fig, name):
    fig.savefig(OUT / (name + ".pdf"), bbox_inches="tight", pad_inches=.055,
                metadata={"CreationDate": None, "ModDate": None})
    plt.close(fig)

def reverse_mixture():
    """Exact q(x1|x2=0) and its Gaussian moment projection, beta_1 fixed."""
    fig,axes = panels(False)
    x = np.linspace(-1.6,1.6,900)
    for ax,beta in zip(axes,(.2,.02)):
        b1 = .2
        b2 = b1 + (1-b1)*beta
        var = beta*b1/b2
        m = np.sqrt(1-b1)*beta/b2
        def normal(loc, variance):
            return np.exp(-.5*(x-loc)**2/variance) / np.sqrt(2*np.pi*variance)
        ax.plot(x,.5*(normal(m,var)+normal(-m,var)),color=BLUE,label=label("真实逆转移","True reverse kernel"))
        ax.plot(x,normal(0,var+m*m),"--",color=GOLD,label=label("匹配均值与方差的高斯分布","Moment-matched Gaussian"))
        ax.set(title=rf"$\beta_1=0.2,\quad\beta_2={beta:g}$",xlabel=r"$x_1$",ylabel=r"$q(x_1\mid x_2=0)$",
               xlim=(-1.6,1.6),ylim=(0,None))
        ax.grid(axis="y", color=GRID, linewidth=.65)
        ax.set_axisbelow(True)
    fig.legend(*axes[0].get_legend_handles_labels(),loc="lower center",ncol=2,bbox_to_anchor=(.53,-.025))
    save(fig, "fig_l1_reverse_mixture")

def schedules():
    n, s = 1000, .008
    u = np.arange(n + 1) / n
    f = np.cos(.5 * np.pi * (u + s) / (1 + s))**2
    beta_cos = np.minimum(1 - f[1:] / f[:-1], .999)
    fig, (a, b) = panels()
    for beta, color, style, name in [
        (np.linspace(.0001,.02,n), GOLD, "--", label("线性","Linear")),
        (beta_cos, BLUE, "-", label("余弦","Cosine"))]:
        abar = np.cumprod(1 - beta)
        a.plot(u[1:], abar, style, color=color, label=name)
        b.plot(u[1:], np.log(abar) - np.log1p(-abar), style, color=color)
        assert np.all(np.diff(abar) < 0) and 0 < abar[-1] < 5.e-5
    a.set(title=label("累计信号保留率","Signal retention"), ylabel=r"$\bar{\alpha}_k$", ylim=(-.025,1.025))
    b.set(title=label("对数信噪比","Log signal-to-noise ratio"), ylabel=r"$\log\,\mathrm{SNR}(k)$", ylim=(-21,11))
    b.axhline(0, color=MUTED, ls=":", lw=.8)
    for ax in (a,b):
        ax.set_xlabel(r"$k/K$")
    fig.legend(*a.get_legend_handles_labels(), loc="lower center", ncol=2, bbox_to_anchor=(.53,-.015))
    save(fig, "fig_l2_schedules")

def score2d(x, y, sigma):
    # Equal covariance makes the posterior component weights a logistic function.
    var = .36**2 + sigma**2
    left = .72 * np.exp(-((x+1.8)**2 + y**2)/(2*var))
    right = .28 * np.exp(-((x-1.8)**2 + y**2)/(2*var))
    prob_right = 1 / (1 + (.72/.28) * np.exp(-3.6*x/var))
    return (left+right)/(2*np.pi*var), (3.6*prob_right-1.8-x)/var, -y/var

def langevin():
    fig, axes = panels(False)
    x, y = np.meshgrid(np.linspace(-3.6,3.6,200),np.linspace(-2.25,2.25,140))
    qx, qy = np.meshgrid(np.linspace(-3.25,3.25,15), np.linspace(-1.95,1.95,9))
    for ax, noise in zip(axes, (0,1.2)):
        density = score2d(x,y,noise)[0]
        _, sx, sy = score2d(qx,qy,noise)
        scale = np.maximum(np.hypot(sx,sy), 1.4)
        ax.contourf(x, y, density, levels=15, cmap=DENSITY)
        ax.quiver(qx,qy,sx/scale,sy/scale,color=BLUE,alpha=.78,
                  angles='xy',scale_units='xy',scale=3.3,width=.004,pivot="mid")
        ax.set(aspect="equal", xlabel=r"$x^{(1)}$", ylabel=r"$x^{(2)}$",
               title=(label("原始分布","Data density") if not noise else
                      label("平滑分布","Smoothed density")) + f"  σ = {noise:g}")
    rng = np.random.default_rng(7)
    z = np.array([2.45, .85])
    path = [z]
    for sigma in np.geomspace(1.2, .02, 12):
        eta = .07 * (sigma**2 + .36**2)
        for _ in range(10):
            grad = np.array(score2d(*z, sigma)[1:])
            z = z + .5 * eta * grad + np.sqrt(eta) * rng.normal(size=2)
            path.append(z)
    path = np.array(path)
    ax = axes[1]
    ax.plot(*path.T, color=GOLD, lw=1.15, label=label("退火轨迹","Annealed path"))
    ax.plot(*path[0], "o", ms=5.5, mec=GOLD, mfc="white", mew=1.4, label=label("起点","Start"))
    ax.plot(*path[-1], "o", ms=5.5, color=GOLD, label=label("终点","End"))
    for axis in axes:
        w,h = np.maximum(np.max(np.abs(path),axis=0)+.15,[3.6,2.25])
        axis.set(xlim=(-w,w),ylim=(-h,h))
    fig.legend(*ax.get_legend_handles_labels(), ncol=3, loc="lower center", bbox_to_anchor=(.53,-.025))
    save(fig, "fig_l3_score_langevin")
def vp(t, x):
    """VP diffusion with beta = 0.1+9.9t."""
    abar = np.exp(-.1*t - 4.95*t**2)
    p, dp = 0., 0.
    for weight, mean, sd in ((.55,-2.,.25),(.45,1.8,.30)):
        delta, var = x - np.sqrt(abar)*mean, 1 - abar + abar*sd**2
        part = weight*np.exp(-.5*delta**2/var) / np.sqrt(2*np.pi*var)
        p = p + part
        dp = dp - part*delta/var
    return p, dp/p

def reverse_paths():
    fig, axes = panels(False)
    t,x = np.meshgrid(np.linspace(0,1,180),np.linspace(-3.8,3.8,250))
    p = vp(t,x)[0]
    rng = np.random.default_rng(28)
    n = 600
    times = np.linspace(1,0,n+1)
    for i, ax in enumerate(axes):
        ax.contourf(t,x,p,levels=18,cmap=DENSITY)
        z = np.array([-1.45,-.42,.55,1.5])
        path = [z]
        for now in times[:-1]:
            beta = .1 + 9.9*now
            sc = vp(now,z)[1]
            z = z + beta*(.5*z + (.5 if i==0 else 1)*sc)/n
            if i:
                z = z + np.sqrt(beta/n)*rng.normal(size=z.shape)
            path.append(z)
        path = np.array(path)
        assert np.max(abs(path))<3.8
        ax.plot(times, path, lw=1.55 if i==0 else .85, color=BLUE if i==0 else GOLD, alpha=.92)
        ax.set(xlim=(1,0),ylim=(-3.8,3.8),xlabel=r"$t$",ylabel=r"$x_t$",
               title=[label("概率流 ODE","Probability flow ODE"),label("逆时间 SDE","Reverse-time SDE")][i])
    save(fig,"fig_l4_sde_ode")

def reflow():
    fig,(a,b) = panels()
    t = np.linspace(0,1,201)
    h = np.sqrt((1-t)**2+t**2)
    for j,z in enumerate([-1.5,-.55,.55,1.5]):
        a.plot(t,z*h,color=GOLD,ls="--",label=label("独立配对","Independent") if not j else None)
        a.plot(t,z*np.ones_like(t),color=BLUE,label="Reflow" if not j else None)
    a.set(xlabel=r"$\tau$",ylabel=r"$z_\tau$",ylim=(-1.72,1.72),title=label("相同端点分布下的精确轨迹","Exact paths for identical marginals"))
    for e,color,style in zip([.04,.36,1.], [BLUE,GOLD,TEAL],["-","--",":"]):
        b.plot(t,e+t*t,ls=style,color=color,label=f"{e:g}")
    b.set(xlabel=r"$\sigma_0$",ylabel=r"$\mathbb{E}\,\|x_0-y\|^2/d$",ylim=(0,2.05),
          title=label("不同残差能量下的平均平方距离","Expected cost by residual energy"))
    legend(a)
    legend(b,3)
    save(fig,"fig_l6_reflow_prior")

def conditional_prediction():
    """One-dimensional conditional FM. Quantile paths are exact for 0 <= t < 1."""
    from math import erf, sqrt
    fig, (a, b) = panels()
    t = np.linspace(0, .999, 410)
    # S = +1 or -1, with equal probability; independent N(0,1) start.
    phi = np.vectorize(lambda x: .5*(1 + erf(x/sqrt(2.0))))
    def cdf(z):
        return .5*(phi((z-t)/(1-t)) + phi((z+t)/(1-t)))
    for q, col, style in [(.1, BLUE, '-'), (.4, TEAL, '--'),
                          (.6, GOLD, '--'), (.9, '#943B53', '-')]:
        lo = np.full_like(t,-3.)
        hi = np.full_like(t,3.)
        for _ in range(52):
            mid = .5*(hi + lo)
            below = cdf(mid) < q
            lo, hi = np.where(below, mid, lo), np.where(below, hi, mid)
        z = .5*(lo+hi)
        pred = np.tanh(t*z/(1-t)**2)
        assert np.max(np.abs(cdf(z) - q)) < 1e-9
        assert np.isclose(pred[0], 0.) and np.isclose(pred[-1],np.sign(q-.5))
        # Along these characteristics, dz/dt = (D*(z,t)-z)/(1-t).
        err = np.gradient(z,t) - (pred-z)/(1-t)
        assert np.max(np.abs(err[2:-2])) < 1e-3
        for ax, values in [(a,z),(b,pred)]:
            ax.plot(np.r_[t,1],np.r_[values,np.sign(q-.5)],color=col,ls=style,
                    label=rf'$q={q:.1f}$')
    a.set(title=label('采样器中的当前状态','Sampler state'),ylabel=r'$z_\tau$')
    b.set(title=label('同一时刻的目标估计','Target estimate'),
          ylabel=r'$D^*_\tau(z_\tau,c)$')
    for ax in (a,b):
        ax.set(xlabel=r'$\tau$', ylim=(-1.47,1.47),yticks=[-1,-.5,0,.5,1])
    fig.legend(*a.get_legend_handles_labels(), loc='lower center',
               ncol=4, bbox_to_anchor=(.53,-.018))
    save(fig, 'fig_l6_conditioning')


def bridge_paths():
    """Processes agree at 1/2 pathwise, and at each fixed t in law."""
    fig, axes = panels()
    fig.subplots_adjust(bottom=.23,top=.83)
    n=512
    t=np.linspace(0.,1.,n+1)
    rng=np.random.default_rng(517)
    w=np.column_stack((np.zeros(60),rng.normal(size=(60,n)).cumsum(axis=1)/np.sqrt(n)))
    bridge=w-t*w[:,[-1]]
    sd=np.sqrt(t*(1-t))
    eps=2*bridge[:,n//2]
    # Illustrate three paths with well separated values at the midpoint.
    inds=[np.argmin(np.abs(eps-x)) for x in (-1.42,.17,1.40)]
    assert len(set(inds))==3
    for i,col in zip(inds,(BLUE,TEAL,GOLD)):
        paths=(t+bridge[i],t+sd*eps[i])
        assert abs(paths[0][n//2]-paths[1][n//2])<1e-10
        assert np.min(paths)>-1.15 and np.max(paths)<1.82
        for j,ax in enumerate(axes):
            ax.plot(t,paths[j],lw=1.05 if j==0 else 1.6,color=col)
            ax.scatter([.5],[paths[j][n//2]],color=col,edgecolors='white',linewidths=.8,s=28,zorder=9)
    titles=[label('条件布朗桥','Conditional Brownian bridge'),
            label('共享高斯噪声的插值','Shared Gaussian noise')]
    for ax,title in zip(axes,titles):
        ax.axvline(.5,ls=':',lw=1,color=MUTED,zorder=1)
        ax.plot(t,t,ls='--',color=MUTED,lw=1,zorder=1)
        ax.set(title=title,xlabel=r'$\tau$',ylabel=r'$z_\tau$',ylim=(-1.15,1.82),yticks=[-1,-.5,0,.5,1,1.5])
        ax.scatter([0,1],[0,1],s=26,c=BLUE,zorder=10,clip_on=False)
    save(fig,'fig_l9_bridge')

def mask_paths():
    """Conditional sampling versus independent simultaneous marginals."""
    fig,axes=plt.subplots(1,2,figsize=(7.9,2.97))
    fig.subplots_adjust(left=.02,right=.98,wspace=.12,bottom=.02,top=.86)
    def node(ax,x,y,st,color=BLUE):
        ax.text(x,y,'$'+st+'$',fontsize=12,ha='center',va='center',color=color,
                bbox=dict(boxstyle="round,pad=.29",facecolor="#f7fafb",lw=1.1,ec=color),zorder=3)
    def branch(ax,xx,yy,x,y,labeltext):
        ax.annotate("",xy=(x,y+.085),xytext=(xx,yy-.08),
            arrowprops=dict(arrowstyle="-|>",lw=1,color=MUTED,shrinkA=2,shrinkB=3,mutation_scale=9))
        ax.text((xx+x)/2,(yy+y)/2,labeltext,va="center",ha="center",fontsize=10.5,
                color=MUTED,bbox=dict(pad=1.8,fc='white',ec='none'))
    left,right=axes
    for ax,title in zip(axes,(label("依次揭示，更新条件分布","Sequential, updated conditionals"),
                              label("同时揭示，独立抽样","Parallel, independent draws"))):
        ax.set(xlim=(0,1),ylim=(-.09,1.05),title=title)
        ax.axis("off")
        node(ax,.5,.9,'mm')
    for x,a in [(.245,'0'),(.755,'1')]:
        branch(left,.5,.9,x,.50,r'$1/2$')
        node(left,x,.50,a+'m')
        branch(left,x,.50,x,.10,r'$1$')
        node(left,x,.10,a+a,TEAL)
    for x,ab in zip([.104,.368,.632,.896],['00','01','10','11']):
        branch(right,.5,.9,x,.10,r'$1/4$')
        node(right,x,.10,ab,TEAL if ab[0]==ab[1] else GOLD)
    save(fig,'fig_l10_mask')

def time_sampling():
    fig,(a,b) = panels()
    t = np.linspace(.0001,.9999,501)
    logit = np.log(t) - np.log1p(-t)
    a.axhline(1,color=MUTED,ls=":",lw=1.4,label=label("均匀","Uniform"))
    for m,color,style in [(0,BLUE,"-"),(.5,GOLD,"--")]:
        pdf = np.exp(-.5*(logit-m)**2)/(np.sqrt(2*np.pi)*t*(1-t))
        a.plot(t,pdf,style,color=color,label=rf"$m={m}$")
    a.set(xlabel=r"$\tau$",ylabel=r"$\pi(\tau)$",ylim=(0,2.15),
          title=label("训练时刻的概率密度","Training time density")+"  (s = 1)")
    u = np.linspace(0,1,401)
    for s,color,style in [(0,MUTED,":"),(-.5,GOLD,"--"),(-1,BLUE,"-")]:
        f = u+s*(np.cos(np.pi*u/2) - 1 + u)
        assert np.all(np.diff(f)>0)
        b.plot(u,f,ls=style,color=color,label=rf"$s={s}$")
        if s==-1:
            b.scatter(u[::50], f[::50],color=BLUE,s=16,zorder=3,clip_on=False)
    b.set(xlabel=r"$u$",ylabel=r"$\tau=f_{\rm sway}(u)$",ylim=(0,1.02),
          title=label("推理时刻的非均匀网格","Nonuniform sampling grid"))
    for ax in (a,b):
        legend(ax,3)
    save(fig,"fig_l8_time_sampling")

if __name__ == "__main__":
    reverse_mixture()
    schedules()
    langevin()
    reverse_paths()
    reflow()
    conditional_prediction()
    time_sampling()
    bridge_paths()
    mask_paths()

    # Each standalone plot keeps its own fonts, sizes and axis defaults.
    for name in ("Angular_Velocity", "Conditional_Mixture", "Guided_Velocity", "Solver_Trajectory"):
        with matplotlib.rc_context():
            matplotlib.rcdefaults()
            runpy.run_path(str(OUT / "legacy" / (name + ".py")), run_name="__main__")
