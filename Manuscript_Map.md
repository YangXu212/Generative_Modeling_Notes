# 手稿逐页对照

三批共 31 页，按原稿的阅读顺序排列。每一行列出该页对应的公式或图表，跨讲页同时列出前后两讲的位置。页码以本版 [讲义 PDF](Generative_Modeling_Notes.pdf) 为准。原始照片单独保存，编译时无需照片。

原稿中的加噪时间和生成时间在讲义中分别记为 $t$ 和 $\tau$。第八讲将区间平均速度的当前时刻记为 $\tau$，目标时刻记为 $r$，沿生成方向取 $r\geq\tau$。

## 第一批

| 原稿页 | 手稿内容 | 对照位置 |
| --- | --- | --- |
| 01 | 单步高斯转移、前向与反向链、任意时刻的条件边缘。区分逐步注入的噪声与一次构造训练样本所用的总噪声。 | [式 1.1 · 第 13 页](Generative_Modeling_Notes.pdf#page=13)、[式 1.4 · 第 14 页](Generative_Modeling_Notes.pdf#page=14)、[式 1.5 · 第 14 页](Generative_Modeling_Notes.pdf#page=14) |
| 02 | 展开各步噪声、用乘积之差求和，得到累计协方差。将关于上一状态的两个二次项配方，得到后验均值和方差。 | [式 1.5 · 第 14 页](Generative_Modeling_Notes.pdf#page=14)、[式 1.7 · 第 14 页](Generative_Modeling_Notes.pdf#page=14)、[式 1.8 · 第 15 页](Generative_Modeling_Notes.pdf#page=15) |
| 03 | 上部说明给定干净起点的高斯后验如何混合成真实反向核。下部转入第二讲，从极大似然引出变分界、终端项、中间项与首步重构项。 | [式 1.9 · 第 15 页](Generative_Modeling_Notes.pdf#page=15)、[式 1.10 · 第 15 页](Generative_Modeling_Notes.pdf#page=15)、[式 2.1 · 第 16 页](Generative_Modeling_Notes.pdf#page=16)、[式 2.2 · 第 16 页](Generative_Modeling_Notes.pdf#page=16) |
| 04 | 对负对数用 Jensen 不等式。按前向、反向分别展开路径密度，用贝叶斯公式重排中间项，逐步相消。单列数据端的重构似然。 | [式 2.1 · 第 16 页](Generative_Modeling_Notes.pdf#page=16)、[式 2.2 · 第 16 页](Generative_Modeling_Notes.pdf#page=16)、[式 2.3 · 第 17 页](Generative_Modeling_Notes.pdf#page=17) |
| 05 | 各向同性高斯之间的相对熵、固定方差时的均值回归。依次代入干净数据预测与噪声预测，保留损失系数。 | [式 2.3 · 第 17 页](Generative_Modeling_Notes.pdf#page=17)、[式 2.5 · 第 18 页](Generative_Modeling_Notes.pdf#page=18)、[式 2.7 · 第 18 页](Generative_Modeling_Notes.pdf#page=18) |
| 06 | 噪声预测的时间权重、简化目标、对角度求导及其逆变换。数据端的高斯重构损失与采样器末步返回均值的约定。 | [式 2.7 · 第 18 页](Generative_Modeling_Notes.pdf#page=18)、[式 2.8 · 第 19 页](Generative_Modeling_Notes.pdf#page=19)、[图 2.1 · 第 18 页](Generative_Modeling_Notes.pdf#page=18)、[式 2.9 · 第 19 页](Generative_Modeling_Notes.pdf#page=19)、[式 2.11 · 第 21 页](Generative_Modeling_Notes.pdf#page=21) |
| 07 | 线性噪声调度的数值、变分权重与均匀时间步、三种输出在两端的误差放大，以及一次训练更新。 | [表 2.1 · 第 19 页](Generative_Modeling_Notes.pdf#page=19)、[表 2.2 · 第 20 页](Generative_Modeling_Notes.pdf#page=20)、[式 2.10 · 第 20 页](Generative_Modeling_Notes.pdf#page=20)、[式 2.11 · 第 21 页](Generative_Modeling_Notes.pdf#page=21) |
| 08 | 上部从高斯先验开始，倒序采样并区分末步。下部起第三讲，由能量模型对数据求梯度，推出得分并写出显式匹配目标。 | [式 2.11 · 第 21 页](Generative_Modeling_Notes.pdf#page=21)、[式 3.1 · 第 22 页](Generative_Modeling_Notes.pdf#page=22)、[式 3.2 · 第 22 页](Generative_Modeling_Notes.pdf#page=22) |

## 第二批

| 原稿页 | 手稿内容 | 对照位置 |
| --- | --- | --- |
| 01 | 显式匹配的交叉项用分部积分移走对数据密度的导数。写出散度、边界项和隐式目标，并引入扰动样本。 | [式 3.2 · 第 22 页](Generative_Modeling_Notes.pdf#page=22)、[式 3.3 · 第 23 页](Generative_Modeling_Notes.pdf#page=23) |
| 02 | 条件高斯得分与带噪边缘得分。把条件标签投影到当前观测，得到两种损失相同的参数梯度。 | [式 3.3 · 第 23 页](Generative_Modeling_Notes.pdf#page=23)、[式 3.4 · 第 23 页](Generative_Modeling_Notes.pdf#page=23)、[式 3.5 · 第 23 页](Generative_Modeling_Notes.pdf#page=23) |
| 03 | Tweedie 公式、最小均方误差估计、噪声预测的尺度换算，以及朗之万更新的随机项。 | [式 3.6 · 第 24 页](Generative_Modeling_Notes.pdf#page=24)、[式 3.8 · 第 24 页](Generative_Modeling_Notes.pdf#page=24)、[式 3.9 · 第 25 页](Generative_Modeling_Notes.pdf#page=25) |
| 04 | 上部是朗之万迭代、多个噪声水平和退火采样，接第三讲。下部以常微分方程和随机微分方程引入第四讲。 | [图 3.1 · 第 25 页](Generative_Modeling_Notes.pdf#page=25)、[式 4.1 · 第 27 页](Generative_Modeling_Notes.pdf#page=27) |
| 05 | 布朗增量的尺度、漂移与扩散，以及方差保持和方差增长两种离散加噪链如何取连续极限。 | [式 4.1 · 第 27 页](Generative_Modeling_Notes.pdf#page=27)、[式 4.2 · 第 27 页](Generative_Modeling_Notes.pdf#page=27)、[式 4.4 · 第 28 页](Generative_Modeling_Notes.pdf#page=28) |
| 06 | 方差增长过程的系数。从连续性方程和 Fokker–Planck 方程识别概率通量，得到确定性的概率流速度。 | [式 4.4 · 第 28 页](Generative_Modeling_Notes.pdf#page=28)、[式 4.6 · 第 28 页](Generative_Modeling_Notes.pdf#page=28)、[式 4.7 · 第 29 页](Generative_Modeling_Notes.pdf#page=29) |
| 07 | 概率流方程和逆时间随机方程中得分项的系数分别为一半和一倍。写出反向步长与预测更新。 | [式 4.7 · 第 29 页](Generative_Modeling_Notes.pdf#page=29)、[式 4.8 · 第 29 页](Generative_Modeling_Notes.pdf#page=29)、[图 4.1 · 第 30 页](Generative_Modeling_Notes.pdf#page=30) |
| 08 | 预测器先跨时间、校正器在新时刻做朗之万迭代。确定性隐式扩散更新与连续概率流的联系。 | [图 4.1 · 第 30 页](Generative_Modeling_Notes.pdf#page=30)、[式 4.9 · 第 31 页](Generative_Modeling_Notes.pdf#page=31)、[式 4.10 · 第 31 页](Generative_Modeling_Notes.pdf#page=31) |
| 09 | 上部完成归一化状态和噪声尺度下的确定性跳步。下部从流映射、速度和连续性方程进入第五讲，并改用噪声到数据的时钟。 | [式 4.10 · 第 31 页](Generative_Modeling_Notes.pdf#page=31)、[式 5.1 · 第 32 页](Generative_Modeling_Notes.pdf#page=32)、[式 5.2 · 第 32 页](Generative_Modeling_Notes.pdf#page=32) |
| 10 | 边缘速度匹配。条件路径按端点概率混合，先合并通量，再除以边缘密度取后验加权的速度。 | [式 5.4 · 第 33 页](Generative_Modeling_Notes.pdf#page=33)、[式 5.5 · 第 33 页](Generative_Modeling_Notes.pdf#page=33)、[图 5.1 · 第 34 页](Generative_Modeling_Notes.pdf#page=34) |
| 11 | 条件损失与边缘损失的梯度等价。条件高斯插值及独立配对的直线特例。 | [式 5.6 · 第 34 页](Generative_Modeling_Notes.pdf#page=34)、[式 5.8 · 第 34 页](Generative_Modeling_Notes.pdf#page=34)、[式 5.9 · 第 35 页](Generative_Modeling_Notes.pdf#page=35) |
| 12 | 上部写出直线标签、训练与沿边缘速度作数值积分的采样流程。下部起第六讲，定义四类预测目标。 | [式 5.9 · 第 35 页](Generative_Modeling_Notes.pdf#page=35)、[图 5.2 · 第 35 页](Generative_Modeling_Notes.pdf#page=35)、[式 6.1 · 第 36 页](Generative_Modeling_Notes.pdf#page=36) |
| 13 | 从位置、切向量的条件期望换算干净样本、噪声、速度和得分。线性插值的分母、靠近数据端的误差放大及转为随机采样的用途。页末引入端点配对。 | [式 6.4 · 第 36 页](Generative_Modeling_Notes.pdf#page=36)、[式 6.7 · 第 37 页](Generative_Modeling_Notes.pdf#page=37)、[图 6.1 · 第 38 页](Generative_Modeling_Notes.pdf#page=38)、[式 6.10 · 第 38 页](Generative_Modeling_Notes.pdf#page=38) |
| 14 | 批内距离矩阵与指派、最优配对的几何性质、按重配对端点训练。随后以第一代速度场积分产生第二轮训练用的端点。 | [式 6.11 · 第 39 页](Generative_Modeling_Notes.pdf#page=39)、[式 6.12 · 第 40 页](Generative_Modeling_Notes.pdf#page=40) |
| 15 | 重新配对的凸代价界及其条件。再由文本决定噪声起点的均值，推导条件路径与回归标签。 | [式 6.12 · 第 40 页](Generative_Modeling_Notes.pdf#page=40)、[式 6.13 · 第 40 页](Generative_Modeling_Notes.pdf#page=40)、[式 6.14 · 第 41 页](Generative_Modeling_Notes.pdf#page=41) |
| 16 | 干净语音与条件成对抽样、条件边缘、得分及速度。三类语音输入分别是逐帧拼接、通道调制或交叉注意力、掩码补全。末行给出网络输入。 | [式 7.1 · 第 42 页](Generative_Modeling_Notes.pdf#page=42)、[式 7.3 · 第 42 页](Generative_Modeling_Notes.pdf#page=42)、[表 7.1 · 第 43 页](Generative_Modeling_Notes.pdf#page=43)、[式 7.5 · 第 43 页](Generative_Modeling_Notes.pdf#page=43) |
| 17 | 上部完成掩码损失的归一化和参考片段的截取。下部先写显式带噪分类器引导，再将分类器梯度换成两个得分之差，辨明两种强度参数的零点。 | [式 7.5 · 第 43 页](Generative_Modeling_Notes.pdf#page=43)、[式 7.6 · 第 44 页](Generative_Modeling_Notes.pdf#page=44)、[式 7.7 · 第 44 页](Generative_Modeling_Notes.pdf#page=44) |
| 18 | 逐行证明同一线性外推也作用于速度。分别列出随机条件丢弃的单次训练、同一点双分支采样和多条件链式分解，并引出幅度重缩放。 | [式 7.8 · 第 44 页](Generative_Modeling_Notes.pdf#page=44)、[式 7.9 · 第 45 页](Generative_Modeling_Notes.pdf#page=45)、[式 7.10 · 第 46 页](Generative_Modeling_Notes.pdf#page=46)、[式 7.11 · 第 46 页](Generative_Modeling_Notes.pdf#page=46) |
| 19 | 上部的重缩放比值以有条件速度标准差为分子。下部进入第八讲，从总导数和二阶展开说明 Euler 与 Heun 的局部误差。 | [图 7.2 · 第 46 页](Generative_Modeling_Notes.pdf#page=46)、[式 8.1 · 第 47 页](Generative_Modeling_Notes.pdf#page=47)、[式 8.2 · 第 47 页](Generative_Modeling_Notes.pdf#page=47) |
| 20 | Heun 二阶修正收尾。分开讨论训练时刻的对数几率正态分布与推断时的 Sway 网格，再由流线位移引入区间平均速度。 | [式 8.3 · 第 47 页](Generative_Modeling_Notes.pdf#page=47)、[图 8.1 · 第 48 页](Generative_Modeling_Notes.pdf#page=48)、[式 8.4 · 第 48 页](Generative_Modeling_Notes.pdf#page=48)、[式 8.5 · 第 49 页](Generative_Modeling_Notes.pdf#page=49)、[式 8.6 · 第 49 页](Generative_Modeling_Notes.pdf#page=49) |
| 21 | 边界极限与一步生成。对区间位移求导得到 MeanFlow 恒等式，规定雅可比向量积的方向，最后取单样本标签并停止其梯度。本页末行为训练损失。 | [式 8.6 · 第 49 页](Generative_Modeling_Notes.pdf#page=49)、[式 8.7 · 第 50 页](Generative_Modeling_Notes.pdf#page=50)、[式 8.8 · 第 50 页](Generative_Modeling_Notes.pdf#page=50)、[式 8.9 · 第 50 页](Generative_Modeling_Notes.pdf#page=50)、[式 8.10 · 第 51 页](Generative_Modeling_Notes.pdf#page=51) |

## 第三批

| 原稿页 | 手稿内容 | 对照位置 |
| --- | --- | --- |
| 01 | 首行以 $r=\tau$ 将区间平均速度的损失还原为普通流匹配。随后由一次生成得到当前分布，给出核归一化、吸引与排斥两个局部质心。作差后展开为正负样本对的期望。 | [式 8.9 · 第 50 页](Generative_Modeling_Notes.pdf#page=50)、[式 8.11 · 第 51 页](Generative_Modeling_Notes.pdf#page=51)、[式 8.12 · 第 51 页](Generative_Modeling_Notes.pdf#page=51)、[式 8.13 · 第 51 页](Generative_Modeling_Notes.pdf#page=51) |
| 02 | 解释漂移方向与分布匹配时的平衡。对高斯核求导，得到两个平滑得分之差和带宽系数。冻结整项位移目标，对生成器参数求导。 | [图 8.3 · 第 52 页](Generative_Modeling_Notes.pdf#page=52)、[式 8.14 · 第 52 页](Generative_Modeling_Notes.pdf#page=52)、[式 8.15 · 第 52 页](Generative_Modeling_Notes.pdf#page=52)、[式 8.16 · 第 52 页](Generative_Modeling_Notes.pdf#page=52) |

## 后续章节

以下各讲由前八讲的推导和参考文献展开，未另计手写页。

- [第 9 讲 · 第 53 页](Generative_Modeling_Notes.pdf#page=53)　从第一讲的高斯后验推到布朗桥的转移，再用相对熵的链式分解区分桥混合和薛定谔桥。
- [第 10 讲 · 第 59 页](Generative_Modeling_Notes.pdf#page=59)　从第五讲的概率通量推到离散跳转，比较逐位与并行采样，最后讨论表征对齐。
- [第 11 讲 · 第 64 页](Generative_Modeling_Notes.pdf#page=64)　按讲次回顾前十讲的主要结论，末表对照常用生成方法的网络输出与采样公式。
