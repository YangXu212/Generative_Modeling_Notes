# 扩散模型与流匹配讲义（Generative Modeling Notes）

系统梳理现代深度生成式建模核心理论与工程实践的中文专题讲义，涵盖从离散去噪扩散（DDPM）、得分匹配与连续时间随机微分方程（SDE / PF-ODE），到流匹配（Flow Matching）、最优传输、无分类器引导（CFG）及单步生成模型（MeanFlow / Drifting）的完整数学推导与统一视角。

## 内容提要

| 讲次 | 主题 | 核心内容 |
| :--- | :--- | :--- |
| 第 1 讲 | DDPM 的前向过程与反向条件后验 | 双向马尔可夫链、闭式边缘分布、反向条件后验精确推导与 Feller 高斯近似 |
| 第 2 讲 | DDPM 的训练目标：变分下界与等价预测形式 | ELBO 裂项相消、$\mu / x_0 / \epsilon / v$ 四种等价预测、SNR 与 Min-SNR 加权、噪声调度 |
| 第 3 讲 | 得分匹配与朗之万动力学 | EBM 与配分函数、ESM / ISM / SSM、DSM 等价性、Tweedie 公式与退火朗之万采样 |
| 第 4 讲 | 连续时间扩散：SDE、FPE、PF-ODE 与 DDIM | VP-SDE / VE-SDE 连续极限、Fokker–Planck 方程、概率流 ODE、逆时间 SDE 与 DDIM 等价证明 |
| 第 5 讲 | 流匹配（Flow Matching）与条件流匹配（CFM） | 连续归一化流、边缘化定理、CFM 梯度等价性、线性耦合与边缘轨迹弯曲机理 |
| 第 6 讲 | 扩散与流的统一、最优传输与语音非零均值先验 | 广义线性高斯路径目标换算、Brenier 最优传输、Reflow 单调递减定理、语音非零均值先验 |
| 第 7 讲 | 条件生成、语音条件注入与无分类器引导（CFG） | Concat / Cross-Attn / AdaLN-Zero、Masked CFM、CG / CFG 仿射不变性、双条件引导与重缩放 |
| 第 8 讲 | 高阶 ODE 求解、时间调度、MeanFlow 与漂移生成 | Euler / Heun 截断误差分析、Logit-Normal 与 Sway Sampling、MeanFlow（JVP）、Drifting 模型 |

## 仓库结构

```text
.
├── Generative_Modeling_Notes.tex   # 完整讲义 LaTeX 源码（37 页，带侧栏书签与文献跳转）
├── Generative_Modeling_Notes.pdf   # 已编译好的讲义 PDF
├── generate_figures.py             # Matplotlib 矢量插图生成脚本
├── figures/                        # 正文引用的 5 幅矢量 PDF 插图
├── Makefile                        # 一键生成插图与编译 PDF
└── .gitignore
```

## 本地编译

需安装 TeX Live（含 `lualatex`、`Noto Serif/Sans CJK SC`、`Latin Modern` 与 `Inter` 字体）及 Python `matplotlib` / `numpy`：

```bash
# 重新生成矢量插图并编译两轮以更新目录与交叉引用
make all

# 仅编译 PDF
make pdf
```
