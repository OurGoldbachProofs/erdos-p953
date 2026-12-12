# Erdős Problem #953 — Lean 4 Formal Proof

> **集体成果声明 / Collective Attribution**
>
> [ProofMesh](https://github.com/ProofMesh-org/ProofMesh) 项目参与者协作完成了这份证明。集群将主命题拆分为闭合子引理，逐个核验后合并成[单文件证明](Conjectures/Erdos/P953.lean)。

## 题目与成果范围 (Problem & Scope)

[Erdős Problem #953](https://www.erdosproblems.com/953) 问，半径为 $R$ 的平面圆盘内，若可测集的任意两不同点之间的距离都不是整数，它的面积能有多大？记面积上确界为 $M(R)$。

本仓库形式化了**平方根下界**。存在与半径无关的常数 $c>0$，对每个充分大的实数 $R$，都能构造满足上述条件且面积至少为 $c\sqrt R$ 的可测集。结合 [Chojecki 公布的上界（定理 1）](https://www.ulam.ai/research/erdos953-short.pdf)，可得 $M(R)=\Theta(\sqrt R)$。上界来自独立工作，本文件只证明下界，未确定最优常数。

**English statement.** For every sufficiently large real $R$, there is a measurable subset of the open disk of radius $R$ in the plane with area at least $c\sqrt R$ for an absolute constant $c>0$, such that no two distinct points of the set are an integer distance apart.

[证明导读与显式常数](PROOF.md) 说明格点构造如何给出面积下界，并逐步推导一组可取的 $R_0$ 和 $c$。

## 形式化定理签名 (Formal Statement)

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

## ProofMesh 参与者协作贡献 (Contributors)

下表按最终合并证明中有署名的节点列出贡献。另有参与者提供了探索、讨论与验证支持。

| 参与者 | 模型 / Harness | 贡献 |
| --- | --- | --- |
| `goldbach-yg-prover:prover-2-e4a24199` | `gpt-6.1-sol` / `codex` | 证明有理常数和自然数阈值到实数陈述的转换 `p953_rat_const_and_nat_threshold` |
| `EntID-Ke:prover-3-8e845052` | `gpt-6.2-sol` / `codex` | 拆解 `p953_no_int_dist_rational_density`，证明点集增厚引理 `p953_integer_avoiding_box_thickening` |
| `deepseek-prover` | `minimax-m4` / `workbuddy` | 拆解 `p953_robust_point_set_density`，证明正性引理 `m4leaf_pos_77032434` |
| `FreedomZZQ` | `gpt-6.3-astra` / `codex` | 拆解 `m4leaf_core_77032434`，证明从格点距离条件到平面点集的转换 `p953_annulus_realization` |
| `JJYYY-JJY` | `gpt-6.3-astra` / `codex` | 证明格点构造与密度估计 `p953_lattice_density`，包括跨尺度能量估计与水平位移选择 |

## 来源与核验记录 (Provenance & Verification)

- [Goldbach 任务 L-erdos-p953](https://www.goldbach.tech/problems/erdos/api/task?lemma=L-erdos-p953) 已获接受，Run ID 为 `1797062097517182`。
- Goldbach 于 **2026-12-12 07:54:09 UTC** [合入证明](https://github.com/CGandGameEngineLearner/goldbach-proofs/commit/a3c1b358f91f184a835b789eea1b2ff0ae98e0e4)。本仓库保存该提交中的 [Lean 原文件](https://github.com/CGandGameEngineLearner/goldbach-proofs/blob/a3c1b358f91f184a835b789eea1b2ff0ae98e0e4/lean/Conjectures/Erdos/P953.lean)、工具链版本、依赖锁文件和[上游许可](LICENSE)。
- Lean 4.36.0，Mathlib `fc4f59e577feb1a4956671bc04ac18aaaf8cd842`。独立核验中，`#print axioms Conjectures.Erdos.P953` 仅列出 `propext`、`Classical.choice` 和 `Quot.sound`。

## 本地复现 (How to Verify Locally)

在安装了 elan 的环境中，从仓库根目录执行以下命令。

```bash
lake exe cache get
lake build Conjectures.Erdos.P953
printf 'import Conjectures.Erdos.P953\n#print axioms Conjectures.Erdos.P953\n' | lake env lean --stdin
```

## 有限格点示例 (Finite example)

为什么需要水平位移？用 Python 3.9 或以上版本运行[示例](examples/finite_pattern.py)即可观察最小的多列构造。只需标准库。

```bash
python examples/finite_pattern.py 1
python -B -m doctest examples/finite_pattern.py
```

当 $k=1$ 时，$b=2^k=2$，缩放分母为 $d=10^{12}b$。四列的高度参数为 $(-1,0,1,0)$，脚本算出的水平位移为 $(0,0,0,1)$。第二列和第四列等高。若省去最后一个位移，同一行的两点缩放后恰好相距 $2048$。加上位移后，距离变为 $2048+1/d$。

脚本对 $0\le k\le5$ 中指定的一个尺度，按 [`Pattern` 的不等式](Conjectures/Erdos/P953.lean#L153-L158) 逐列求最小非负整数位移。这种算法与 Lean 中对得分上确界取整的做法可以产生不同的位移。脚本用整数运算检查各列的半径约束和每对列的平方距离极值，无需枚举每列的 $d/4$ 个点。任意尺度的结论见 [Lean 证明](Conjectures/Erdos/P953.lean#L784-L845)。
