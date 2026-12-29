# 扩散模型与流匹配讲义

[阅读全文](Generative_Modeling_Notes.pdf) · [预备知识](lessons/preliminaries.tex) · [LaTeX 主文件](Generative_Modeling_Notes.tex) · [绘图脚本](generate_figures.py) · [手稿逐页对照](Manuscript_Map.md)

给样本逐步加上噪声，便能把复杂的数据分布变成近似的标准正态分布。讲义从这个过程出发，推导逆向生成所需的去噪估计，再讨论如何用速度场生成样本。前八讲以手写笔记为主线，第九、十讲讨论随机桥和离散状态下的生成。最后一讲按顺序回顾前十讲的要点，并列出常用生成方法的采样公式。

## 阅读顺序

预备知识占第 4 至 12 页，每页一个模块。九个模块依次为线性代数、概率论、期望与方差、正态分布、分布变换与抽样、数理统计与信息论、多元微积分、常微分方程与数值方法、随机过程。可用 PDF 书签查找具体条目。

[第一讲](Generative_Modeling_Notes.pdf#page=13) 从第 13 页开始。前四讲的扩散时间 $t$ 随着加噪推进而增大，后面各讲的生成时间 $\tau$ 从起点走向数据端。两种约定下 $x_0$ 都表示干净样本。

## 正文与手稿索引

[逐页对照表](Manuscript_Map.md) 按原稿顺序列出 31 页的主要内容和相应的公式、图表及 PDF 页码。跨讲页按上下部分别归入两讲。表中批次与页码依手稿的阅读顺序排列，编译讲义无需原始照片。

| 分讲源码 | 主要内容 | 手写页 |
| --- | --- | --- |
| [第一讲](lessons/lesson01.tex) | 累计加噪、条件后验、真实反向转移与高斯近似 | 第一批 01–03 上 |
| [第二讲](lessons/lesson02.tex) | 变分界、三种预测量、重构项、训练和采样 | 第一批 03 下–08 上 |
| [第三讲](lessons/lesson03.tex) | 得分匹配、去噪估计、后验协方差与朗之万动力学 | 第一批 08 下、第二批 01–04 上 |
| [第四讲](lessons/lesson04.tex) | 连续时间扩散、反向方程、概率流与确定性跳步 | 第二批 04 下–09 上 |
| [第五讲](lessons/lesson05.tex) | 条件通量、边缘速度、条件流匹配与采样 | 第二批 09 下–12 上 |
| [第六讲](lessons/lesson06.tex) | 输出换算、最优传输、轨迹整流与条件先验 | 第二批 12 下–15 |
| [第七讲](lessons/lesson07.tex) | 条件输入、掩码补全、无分类器引导与分布演化 | 第二批 16–19 上 |
| [第八讲](lessons/lesson08.tex) | 数值积分、时间调度、平均速度与漂移模型 | 第二批 19 下–21、第三批 01–02 |
| [第九讲](lessons/lesson09.tex) | 条件布朗桥、桥混合、路径相对熵与薛定谔势 | 文献拓展 |
| [第十讲](lessons/lesson10.tex) | 马尔可夫跳转、掩码路径、离散流匹配与表征对齐 | 文献拓展 |
| [第十一讲](lessons/lesson11.tex) | 总结 | 综合整理 |

## 配套演示

可用浏览器直接打开 [得分、速度与积分误差](recap-demo.html) 或 [随机桥与离散掩码](bridges-and-masks.html)。演示中的时间记号以各图说明为准。

## 编译与修改

正文使用 11 幅外部矢量图。角速度、引导速度和数值积分三幅图的独立脚本保存在 `figures/legacy/`。其余插图由 TikZ 随正文编译。在项目根目录执行以下命令之一。Tectonic 自动处理多轮编译。若使用 XeLaTeX，需安装中文支持和 Fandol 字体，重复编译直至引用稳定。

```sh
tectonic Generative_Modeling_Notes.tex
```

```sh
xelatex -interaction=nonstopmode -halt-on-error Generative_Modeling_Notes.tex
xelatex -interaction=nonstopmode -halt-on-error Generative_Modeling_Notes.tex
```

重画外部插图时运行下列命令。`generate_figures.py` 会同时运行四个独立脚本。含有中文标注的图优先使用系统中文字体，缺少相应字体时使用英文图例。

```sh
python -m pip install numpy "matplotlib>=3.6"
python generate_figures.py
```

主文件管理符号、目录、数学环境和参考文献。后续增补时，在对应分讲源码中使用定义、定理、命题、推论与证明环境。涉及时间方向、噪声系数或条件分布的改动，需同时核对预备知识、符号表、后续引用、插图和总结中的对应公式。
