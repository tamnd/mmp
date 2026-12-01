# F5 round trip of S04 `ConeTheoremKlt`

- Lean name: `MinimalModel.ConeTheoremKlt`, in `MinimalModel/Statements/Foundations.lean` of tamnd/mmp-lean.
- Round trip: the first round trip of the S0 statements, before tamnd/mmp-lean#101. The statement did not change after it, up to mmp-lean commit c20dd75. The definitions that it uses changed only as the section "Changes after the first round trip" of `README.md` says.
- F5 in `records/fidelity.json`: no. A person must compare and sign, see `README.md`.

## The round trip

The heading of the first round trip was "1. ConeTheoremKlt (Statements/Foundations.lean:24)". Its line numbers are of a copy with the file headers removed.

Lean reading: every projective klt pair (X,Δ) (R-boundary, no Q-factoriality) satisfies ConeDecomposition.

Literature: Cone Theorem for klt pairs (Kollár-Mori 3.7).

Comparison: the decomposition, extremality and local finiteness parts match. The rationality and length bound on the C_i (rational curves with 0 < −(K+Δ)·C_i ≤ 2n) are omitted here; they are stated separately as LengthOfExtremalRays.

Verdict: faithful, as the main part of the cone theorem.

## The intended statement

The docstring at mmp-lean commit c20dd75. The model that wrote the round trip did not see it.

> S04, the cone theorem for projective klt pairs (KM98 Theorem 3.7, parts 1 and 2, without the rationality and the length of the curves). For each projective klt pair `(X, Δ)` over `k`, the closed cone of curves is `NE(X)_{K+Δ ≥ 0}` plus countably many extremal rays spanned by `(K + Δ)`-negative curves, and these rays are discrete away from `K + Δ = 0`.

The Lean statement at mmp-lean commit c20dd75:

```lean
def ConeTheoremKlt [IsAlgClosed k] [CharZero k] : Prop :=
  ∀ A : PairModel k, IsKlt A.P → ConeDecomposition A
```

## Checklist for the person who compares

Compare the round trip with the docstring above and with the source. Each item is a place where they could differ. Check each item, and write the answer next to it.

- [ ] Scope: the Lean statement has parts 1 and 2 of KM98 Theorem 3.7 only. The curves `C_i` are not said to be rational, and the bound `0 < -(K + Δ) · C_i ≤ 2 dim X` is not in it (that is S09, `LengthOfExtremalRays`). The docstring says so. Confirm that this is the intended scope.
- [ ] The cone: `NE(X)` is the closure of the cone of the classes of curves in the space of curve classes of `IntersectionData`. Confirm that the round trip's "closure of the cone spanned by curve classes" is the closed cone of curves of KM98 1.17, and not the cone without closure.
- [ ] Part 1: in Lean, each element of `NE(X)` is an element `y` of `NE(X)` with `(K + Δ) · y ≥ 0` plus a finite nonnegative combination of the classes `[C_i]`. KM98 3.7(1) writes `NE(X) = NE(X)_{K+Δ≥0} + Σ ℝ≥0 [C_i]`. Confirm that the sum of the rays means the set of finite sums, so the two agree.
- [ ] Part 3: in Lean, for each ample `H` and each `ε > 0`, only finitely many of the rays have `(K + Δ + ε H) · C_i < 0`. Compare with KM98 3.7(2), `NE(X) = NE(X)_{K+Δ+εH≥0} + Σ_finite ℝ≥0 [C_i]`, and with "discrete away from `K + Δ = 0`" of the docstring.
- [ ] The class of pairs: klt, with an `ℝ`-boundary, `K + Δ` `ℝ`-Cartier, and no `ℚ`-factoriality. KM98 works mostly with `ℚ`-divisors. Confirm that the `ℝ`-boundary is intended and that a source covers it.
- [ ] Absolute, not relative: `X` is projective over `k`. Confirm that the docstring means the absolute case.
- [ ] The index type of the countable family is in the universe of `k`. Confirm that this does not restrict the statement (F4 says it does not).
- [ ] The shared conventions of `README.md` hold for this statement.

## Sign-off

When each item is checked and the round trip means the intended statement, record F5 with your name and the date of the comparison:

```
mmp fidelity set -content . -comparer "NAME|YYYY-MM-DD" MinimalModel.ConeTheoremKlt F5=true
```
