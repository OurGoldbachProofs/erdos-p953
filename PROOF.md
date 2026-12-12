# 平方根下界从哪里来？

沿着 [P953.lean](Conjectures/Erdos/P953.lean) 中的构造，可以取

$$
R_0=16384,\qquad c=\frac{1}{32\,768\,000\,000\,000\,000}.
$$

[主定理](Conjectures/Erdos/P953.lean#L1037-L1065) 的类型只断言存在这样的常数。这里把证明内部的取值代入，方便读者核算，未对常数作优化。

## 先数点，再算面积

给定 $R\ge R_0$，取 $t=\lfloor\sqrt R/2\rfloor$。选择最大的非负整数 $k$ 使得 $64\cdot 2^k\le t$，令 $b=2^k$，$d=10^{12}b$。于是

$$
64b\le t<128b,\qquad \sqrt R\le 4t.
$$

关键是构造 $b^2$ 列格点，每列有 $d/4$ 个点。把坐标除以 $d$ 后，每个点周围都能放一个边长 $1/(4d)$ 的开正方形。这些正方形互不相交，面积之和为

$$
\frac{b^2d}{4}\cdot\frac{1}{16d^2}
=\frac{b}{64\cdot10^{12}}.
$$

点数随 $b^3$ 增长，单个正方形的面积随 $b^{-2}$ 缩小。两者相乘恰好留下一个 $b$，而 $b$ 与 $\sqrt R$ 同阶。下面解释为什么这些正方形可以同时放下。

## 怎样让所有点对都避开整数距离？

第 $i$ 列的高度由 $z_i$ 决定，水平方向有一个小位移 $p_i$。在缩放之前，[格点坐标](Conjectures/Erdos/P953.lean#L149-L160) 为

$$
X_{i,u}=(1024di+p_i,\, dz_i+u),\qquad 0\le i<b^2,\quad 0\le u<d/4
$$

其中 $i,u$ 为整数。目标是把每对不同格点的距离夹在 $dm+1$ 与 $d(m+1)-1$ 之间，某个非负整数 $m$ 可随点对变化。

- 同一列中取 $m=0$ 即可。两点间距至少为 $1$，至多为 $d/4-1$。
- 对两列 $i<j$，令 $g=j-i$，$w=z_j-z_i$，$h=p_j-p_i$。两点的坐标差为 $(1024dg+h,dw+v)$，其中 $|v|<d/4$。此时取 $m=1024g$。

第二种情形需要同时控制距离的上下界。除了 $|z_i|\le b$ 及 $0\le p_i\le d/8$，[Pattern](Conjectures/Erdos/P953.lean#L153-L158) 要求

$$
w^2\le128g,\qquad g(1-h)\le 10^7 b\,w^2.
$$

第一个不等式限制竖向差对距离的贡献。第二个不等式保证水平位移不足时，有足够的竖向差来补偿。特别地，当两列高度相同时，它强制 $p_j\ge p_i+1$。[near](Conjectures/Erdos/P953.lean#L161-L192) 用平方距离验证两个界，[separate](Conjectures/Erdos/P953.lean#L204-L247) 处理列的次序和同列情形。

## 如何同时满足所有列对的约束？

**高度。** 从 $z^{(0)}=(0)$ 出发，每一步把长度 $b^2$ 的序列拼成长度 $(2b)^2$ 的序列。对每一项分别作平移或取负，保持各段内部的顺序。

$$
z^{(k+1)}=(z^{(k)}-b,\ z^{(k)},\ z^{(k)}+b,\ -z^{(k)}),\qquad b=2^k.
$$

例如第一步得到 $(-1,0,1,0)$。[curve、edges 和 gentle](Conjectures/Erdos/P953.lean#L426-L544) 给出递归、端点控制及 $w^2\le128g$。

**水平位移。** 若直接令 $p_i=i$，位移的范围会随 $b^2$ 增长。证明需要一个随 $b$ 线性增长的界。[scores](Conjectures/Erdos/P953.lean#L276-L335) 为第 $i$ 列定义一组得分，记其上确界为 $S_i$。从 $i$ 延伸到 $j$ 可以增加一分，但要扣掉与高度差有关的代价。[append_score 和 pay](Conjectures/Erdos/P953.lean#L333-L422) 因而得到

$$
S_j\ge S_i+1-10^6 b\,\frac{(z_j-z_i)^2}{j-i}.
$$

单点得分给出 $S_i\ge1$，能量估计给出 $S_i\le17b$。取 $p_i=\lfloor 2S_i\rfloor$，则 $0\le p_i\le34b$。先乘二再取整给舍入留出余量，得到 $g(1-h)\le 2\cdot10^6 b\,w^2$，足以满足第二个约束。

**能量估计。** 设 $H$ 每步至多增加 $1$，$W$ 非递减。若 $i<j$ 都是 $H$ 严格上升的位置，则要求 $(z_j-z_i)^2\le(j-i)(W_j-W_i)$。[curve_energy](Conjectures/Erdos/P953.lean#L760-L788) 证明

$$
H_{b^2}-H_0\le 17b+10^6 b(W_{b^2}-W_0).
$$

对第 $i$ 列的得分，要求 $H_{i+1}>H_i$，随后 $H$ 和 $W$ 分别保持在 $H_{i+1}$ 和 $W_i$。因此上式直接给出 [得分上界](Conjectures/Erdos/P953.lean#L315-L324) $H_{i+1}-H_0-10^6 b(W_i-W_0)\le17b$。

要看常数为何不随递归层数累加，可以从 [est_step](Conjectures/Erdos/P953.lean#L714-L759) 往回读。对四个子块，[osc](Conjectures/Erdos/P953.lean#L577-L604) 控制上升位置之间的高度差。[局部估计](Conjectures/Erdos/P953.lean#L678-L698) 将各子块的估计移到同一参考高度。记 $T_b(x)=\max(0,b-|x|)$，四段对应的主项满足

$$
T_b(x+b)+2T_b(x)+T_b(x-b)=T_{2b}(x).
$$

其中系数 $2$ 来自中心相同的第二和第四段。[shift953、tents953 和 collect](Conjectures/Erdos/P953.lean#L605-L677) 控制平移误差并合并四个界。最后在整块上取估计参数 $r=10^6b$，主项至多贡献 $b$，二次项至多贡献 $16b$。

## 缩放、增厚与常数核算

1. [inside](Conjectures/Erdos/P953.lean#L248-L275) 把所有格点限制在半径 $dt^2$ 内。[缩放引理](Conjectures/Erdos/P953.lean#L849-L912) 将坐标除以 $d$。中心到原点的距离至多为 $t^2\le R/4$，任意两个不同中心的距离与每个整数相差至少 $\delta=1/d$。
2. [增厚引理](Conjectures/Erdos/P953.lean#L32-L124) 在每个中心的两条坐标轴方向各取半边长 $\delta/8$。每个点离中心小于 $\delta/4$，所以正方形仍在开圆盘内。不同中心相距至少 $\delta$，故正方形两两不交。跨正方形的距离变化小于 $\delta/2$，同一正方形中不同点的距离严格介于 $0$ 与 $1$ 之间。有限个开正方形的并是可测集。
3. [格点计数](Conjectures/Erdos/P953.lean#L791-L845) 取 $T=64$ 和 $C=512\cdot10^{12}$。格点数 $N=b^2d/4$ 满足 $td^2\le CN$。[实半径归约](Conjectures/Erdos/P953.lean#L943-L977) 取 $R_0=(2T)^2$，于是

$$
M(R)\ge\frac{N}{16d^2}\ge\frac{t}{16C}\ge\frac{\sqrt R}{64C}.
$$

这里 $t$ 取整数部分，$b$ 取满足约束的最大尺度。同一个下界适用于每个 $R\ge R_0$，包括相邻两个构造尺度之间的半径。
