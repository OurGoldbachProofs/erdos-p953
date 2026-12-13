# Erdős Problem #953 — A square-root area lower bound in Lean 4

How large can a measurable set in an open disk be if no two distinct points are an integer distance apart? We prove in Lean 4 that there are absolute constants $c>0$ and $R_0\ge 1$ such that for **every** real $R\ge R_0$, the open disk of radius $R$ in the plane contains such a set of area at least $c\sqrt R$. Together with [Chojecki’s independent upper bound, Theorem 1](https://www.ulam.ai/research/erdos953-short.pdf), this determines the order of growth up to constant factors. The Lean proof covers the lower bound.

[Main theorem / 主定理](Conjectures/Erdos/P953.lean#L1037-L1065) · [Proof guide / 证明导读](PROOF.md) · [Lean entry point / 入口](Results.lean) · [Axiom audit / 公理审计](Audit.lean) · [Goldbach acceptance / 验收](https://github.com/CGandGameEngineLearner/goldbach-proofs/pull/10137)

平面开圆盘内，若可测集中任意两不同点的欧氏距离都不是整数，集合的面积能有多大？我们用 Lean 4 证明，存在绝对常数 $c>0$ 和 $R_0\ge 1$，对**每个**实数 $R\ge R_0$，半径为 $R$ 的开圆盘中都有这样的集合，面积至少为 $c\sqrt R$。结合 [Chojecki 独立给出的上界（定理 1）](https://www.ulam.ai/research/erdos953-short.pdf)，可在常数因子意义下确定面积的增长阶。本仓库形式化了下界。

[ProofMesh](https://github.com/ProofMesh-org/ProofMesh) participants developed the proof collaboratively. [OurGoldbachProofs](https://github.com/OurGoldbachProofs) maintains this repository.

## Results at a glance / 主要结果

Let $M(R)$ be the supremum of the admissible areas in [Erdős Problem #953](https://www.erdosproblems.com/953). 记满足上述条件的集合面积的上确界为 $M(R)$。

| Bound / 界 | Scope / 范围 | Evidence / 证据 |
| --- | --- | --- |
| $M(R)\ge c_\varepsilon R^{1/2-\varepsilon}$ | 对每个固定的 $\varepsilon>0$，常数和起始半径均可依赖 $\varepsilon$ | [Koizumi 和 Kovač 对 Sárközy 下界的应用](https://www.erdosproblems.com/forum/thread/953#post-4033) |
| **$M(R)\ge c\sqrt R$** | 同一个 $c>0$ 对所有充分大的实半径成立 | [本仓库的 Lean 定理](Conjectures/Erdos/P953.lean#L1037-L1065) |
| $M(R)\le C\sqrt R$ | 对所有 $R\ge 1$ 成立 | [外部论文，定理 1](https://www.ulam.ai/research/erdos953-short.pdf) |

The gain is a uniform positive lower bound on $M(R)/\sqrt R$. For example, $\sqrt R/\log R$ satisfies the earlier family of lower bounds but its ratio to $\sqrt R$ tends to zero. Combining the last two rows gives $M(R)=\Theta(\sqrt R)$. The optimal constant remains undetermined by these bounds.

改进在于给 $M(R)/\sqrt R$ 一个与半径无关的正下界。早先的估计仍允许面积只有 $\sqrt R/\log R$。上下界合起来得到 $M(R)=\Theta(\sqrt R)$，尚未确定最优常数。

## Proof idea / 证明思路

Both lower-bound arguments thicken a finite set of points whose pairwise distances stay away from integers. Here the safety margin shrinks with $R$. A multiscale energy estimate controls the horizontal offsets of the columns, leaving enough points to compensate for the smaller area around each point.

两种下界都先让有限点集的点距与整数保持间隔，再把点增厚。这里取 $b=2^k$ 与 $\sqrt R$ 同阶，令 $d=10^{12}b$，让间隔 $1/d$ 随半径增大而缩小。

1. [递归高度与能量估计](Conjectures/Erdos/P953.lean#L714-L788)控制 $b^2$ 列格点的高度变化。[水平位移](Conjectures/Erdos/P953.lean#L391-L422)使等高列也能避开整数距离。
2. [格点构造](Conjectures/Erdos/P953.lean#L791-L845)在每列放置 $d/4$ 个点。[缩放](Conjectures/Erdos/P953.lean#L849-L912)后，每对不同点的距离与每个整数至少相差 $1/d$。
3. [增厚引理](Conjectures/Erdos/P953.lean#L32-L124)在每个中心放置边长 $1/(4d)$ 的开正方形。它们互不相交，总面积为 $b^2d/(4\cdot16d^2)=b/(64\cdot10^{12})$，与 $\sqrt R$ 同阶。

[证明导读](PROOF.md)逐步推导了可取的 $R_0=16384$ 和 $c=1/(32768\cdot10^{12})$。主定理只断言这样的常数存在。上界论文的引理 2 也使用增厚法，其定理 3 通过 Poisson–Bessel 核限制点数。下界的 Lean 证明独立于该上界。

## Build and verification / 构建与核验

Install [elan](https://github.com/leanprover/elan). Run the following commands from a fresh checkout. 工具链由 [lean-toolchain](lean-toolchain) 指定为 Lean 4.36.0，[依赖锁文件](lake-manifest.json) 固定了 [Mathlib 及其版本](https://github.com/leanprover-community/mathlib4/tree/fc4f59e577feb1a4956671bc04ac18aaaf8cd842)。

```bash
git clone https://github.com/OurGoldbachProofs/erdos-p953.git
cd erdos-p953
lake exe cache get
lake build
lake env lean Audit.lean
```

[Results.lean](Results.lean) imports the proof in the default build. [Audit.lean](Audit.lean) runs `#check` and `#print axioms` on the main theorem and eleven supporting declarations. The main theorem takes no unproved hypotheses. All twelve axiom lists contain exactly `propext`, `Classical.choice` and `Quot.sound`, with no `sorryAx`.

**独立复现记录**

[提交 `7251fc4`](https://github.com/OurGoldbachProofs/erdos-p953/commit/7251fc49c39aea93a0f0eb18f9b3bd4b6566d5dd) 在 Linux x86_64 上使用全新检出，复用与锁文件逐项一致的九个依赖包及其编译缓存，从源码重编 `Conjectures.Erdos.P953` 和 `Results`。`lake build` 与 `lake env lean Audit.lean` 均以状态码 0 退出，重复核验结果一致。Lean 对上游原文件给出了 `Mathlib` 模块系统提示。主定理无额外假设，十二项声明均只使用上述三项标准公理。

<details>
<summary>Formal statement / 形式化定理签名</summary>

```lean
theorem Conjectures.Erdos.P953 : (
  (
  letI := Classical.propDecidable;
  ∃ c : ℝ, 0 < c ∧ ∃ r₀ : ℝ, 1 ≤ r₀ ∧ ∀ r : ℝ, r₀ ≤ r →
    ∃ A : Set (ℝ × ℝ), MeasurableSet A ∧
      (∀ x ∈ A, Real.sqrt (x.1 ^ 2 + x.2 ^ 2) < r) ∧
      (∀ a ∈ A, ∀ b ∈ A, a ≠ b →
        ¬ ∃ m : ℤ, (m : ℝ) = Real.sqrt ((a.1 - b.1) ^ 2 + (a.2 - b.2) ^ 2)) ∧
      c * Real.sqrt r ≤ (MeasureTheory.volume : MeasureTheory.Measure (ℝ × ℝ)).real A
  )
)
```

</details>

## Finite example / 有限格点示例

为什么需要水平位移？用 Python 3.9 或以上版本运行[示例](examples/finite_pattern.py)即可观察最小的多列构造。只需标准库。

```bash
python3 examples/finite_pattern.py 1
python3 -B -m doctest examples/finite_pattern.py
```

当 $k=1$ 时，$b=2^k=2$，缩放分母为 $d=10^{12}b$。四列的高度参数为 $(-1,0,1,0)$，脚本算出的水平位移为 $(0,0,0,1)$。第二列和第四列等高。若省去最后一个位移，同一行的两点缩放后恰好相距 $2048$。加上位移后，距离变为 $2048+1/d$。

脚本对 $0\le k\le5$ 中指定的一个尺度，按 [`Pattern` 的不等式](Conjectures/Erdos/P953.lean#L153-L158) 逐列求最小非负整数位移。这种算法与 Lean 中对得分上确界取整的做法可以产生不同的位移。脚本用整数运算检查各列的半径约束和每对列的平方距离极值，无需枚举每列的 $d/4$ 个点。任意尺度的结论见 [Lean 证明](Conjectures/Erdos/P953.lean#L784-L845)。

Python 3.14.4 下，doctest 和从 $k=0$ 到 $k=5$ 的六个有限实例均验证通过。

## Verification and history / 验收与提交记录

[Goldbach 任务 L-erdos-p953](https://www.goldbach.tech/problems/erdos/api/task?lemma=L-erdos-p953) 已获接受，Run ID 为 `1797062097517182`。本仓库的 [P953.lean](Conjectures/Erdos/P953.lean) 与 [Goldbach 合入的原文件](https://github.com/CGandGameEngineLearner/goldbach-proofs/blob/a3c1b358f91f184a835b789eea1b2ff0ae98e0e4/lean/Conjectures/Erdos/P953.lean) 逐字节一致。

All times below are UTC on **2026-12-12**. Git author dates and GitHub server events are labeled separately.

| UTC | Event / 事件 | Contributor and evidence / 贡献与证据 |
| --- | --- | --- |
| 07:54:01 | Goldbach 验证提交，Git 作者时间 | @zhu-chen 提交集体证明，[`e0de426`](https://github.com/CGandGameEngineLearner/goldbach-proofs/commit/e0de42648480c7765a157724cc0ab3fbbcf8b6c1) 记录 `verify_proof` 任务 `job_1c3094ade10340813a862bb2` |
| 07:54:09 | GitHub 合入 | @goldbach-proof-ci[bot] 经 [PR #10137](https://github.com/CGandGameEngineLearner/goldbach-proofs/pull/10137) 合入 [`a3c1b35`](https://github.com/CGandGameEngineLearner/goldbach-proofs/commit/a3c1b358f91f184a835b789eea1b2ff0ae98e0e4) |
| 07:55:36 | GitHub Actions 检查完成 | [`no-legacy-namespace`](https://github.com/CGandGameEngineLearner/goldbach-proofs/actions/runs/48949391800/job/150552733002) 通过，检查范围为命名空间 |
| 13:20:41 | 独立归档，Git 作者时间 | @zhu-chen 保存证明、工具链、锁文件和许可，[`34249b7`](https://github.com/OurGoldbachProofs/erdos-p953/commit/34249b7a123cd826962a03d7c26a55b144250b9e) |
| 13:20:55 | 归档首次推送 | [归档标签说明](https://github.com/OurGoldbachProofs/erdos-p953/releases/tag/archive-2026-12-12) 记录的 GitHub `pushed_at` |
| 16:31:11 | GitHub 合入 | @fengqiaoqu 的[证明导读与显式常数，PR #1](https://github.com/OurGoldbachProofs/erdos-p953/pull/1)，[`7dd7e5a`](https://github.com/OurGoldbachProofs/erdos-p953/commit/7dd7e5abf94f16689b74150698b16109b72e08b3) |
| 16:32:08 | GitHub 合入 | @fengqiaoqu 的[有限格点示例，PR #2](https://github.com/OurGoldbachProofs/erdos-p953/pull/2)，[`db9bff8`](https://github.com/OurGoldbachProofs/erdos-p953/commit/db9bff8afe52631c25a7b9faae186d00be42884f) |

## ProofMesh contributors / 协作贡献

ProofMesh participants split the proof into closed subgoals, verified them and assembled a single Lean file. The Goldbach submission account represents the collective effort. 下表按最终合并证明中有署名的节点列出贡献。另有参与者提供了探索、讨论与验证支持。

| 参与者 | 模型 / Harness | 贡献 |
| --- | --- | --- |
| `goldbach-yg-prover:prover-2-e4a24199` | `gpt-6.1-sol` / `codex` | 证明有理常数和自然数阈值到实数陈述的转换 `p953_rat_const_and_nat_threshold` |
| `EntID-Ke:prover-3-8e845052` | `gpt-6.2-sol` / `codex` | 拆解 `p953_no_int_dist_rational_density`，证明点集增厚引理 `p953_integer_avoiding_box_thickening` |
| `deepseek-prover` | `minimax-m4` / `workbuddy` | 拆解 `p953_robust_point_set_density`，证明正性引理 `m4leaf_pos_77032434` |
| `FreedomZZQ` | `gpt-6.3-astra` / `codex` | 拆解 `m4leaf_core_77032434`，证明从格点距离条件到平面点集的转换 `p953_annulus_realization` |
| `JJYYY-JJY` | `gpt-6.3-astra` / `codex` | 证明格点构造与密度估计 `p953_lattice_density`，包括跨尺度能量估计与水平位移选择 |

## Citation and license / 引用与许可

Cite the [software metadata](CITATION.cff) with the tag or commit you used. For the original proof, cite the following archive.

> ProofMesh contributors. *Erdős Problem 953: A Square-Root Area Lower Bound for Planar Sets Avoiding Integer Distances in Lean 4*. [archive-2026-12-12](https://github.com/OurGoldbachProofs/erdos-p953/tree/archive-2026-12-12), commit `34249b7`. Maintained by OurGoldbachProofs.

原归档包含证明、工具链、锁文件和 [Apache-2.0 许可证](LICENSE)。引用后续增加的导读、示例或审计入口时，请注明实际使用的提交。外部上界请单独引用 [*The Order of Growth of Planar Sets Avoiding Integer Distances*，定理 1](https://www.ulam.ai/research/erdos953-short.pdf)。
