# F5 round trip of S48 `ACCLct`

- Lean name: `MinimalModel.ACCLct`, in `MinimalModel/Statements/Boundedness.lean` of tamnd/mmp-lean. It is S48, the ACC for log canonical thresholds.
- Round trip: made on 2026-12-02 at mmp-lean commit 907aee7 by a fresh model instance, which read only a copy of `MinimalModel/Statements/Boundedness.lean` and `Basic.lean` of `MinimalModel/Statements`, with every docstring and every comment removed.
- F5 in `records/fidelity.json`: no. A person must compare and sign, see `README.md`.

## The round trip

Lean reading: over an algebraically closed field of characteristic zero, fix `n`, a set `I ⊆ [0, 1]` and a set `J ⊆ [0, ∞)` that satisfy the DCC (`Set.IsWF`: no infinite strictly decreasing sequence). Let `a` be a real sequence such that each `aᵢ` is `lct(X, Δ; M)` for a normal variety `X` of dimension `n` (an integral, separated scheme of finite type over `k` with integrally closed stalks, of Krull dimension `n`), a pair `(X, Δ)` (a canonical divisor `K = div(ω)` of a nonzero top form, an effective `ℝ`-divisor `Δ` with `K + Δ` `ℝ`-Cartier) that is lc, with each coefficient of `Δ` in `I`, and an effective `ℝ`-Cartier divisor `M` with each coefficient in `J`. Here `lct(X, Δ; M)` is the supremum of the `t ≥ 0` such that `(X, Δ + t M)` is lc with the same `K`. Then `a` is not strictly increasing: the set of these thresholds satisfies the ACC.

Literature: the round trip read the statement as the ACC conjecture for log canonical thresholds of Shokurov, proved by Hacon, McKernan and Xu, ACC for log canonical thresholds, Ann. of Math. 180 (2014), Theorem 1.1: fix `n`, `I ⊆ [0, 1]` and `J ⊆ ℝ_{>0}` with the DCC; then `LCT_n(I, J)` satisfies the ACC. It named earlier cases: dimension 3 (Alexeev) and smooth `X` (de Fernex, Ein and Mustaţă).

Comparison: the dimension `n`, the DCC sets `I` and `J`, the lc pair with coefficients in `I`, the effective `ℝ`-Cartier `M` with coefficients in `J` and the ACC agree with the reading of the docstring. Caveats: (1) `CoeffsIn` asks the condition at each prime divisor, also where the coefficient is zero, so for `n ≥ 1` the hypothesis can hold only if `0 ∈ I` and `0 ∈ J`; HMX ask it of the nonzero coefficients, and since the statement is for each DCC set and adding `0` keeps the DCC, the two are equivalent, as the docstring says; (2) `J ⊆ [0, ∞)` in place of `ℝ_{>0}` matters only through (1); (3) `M = 0` is allowed, and then `lct` is the `sSup` of an unbounded set, which is `0` in Lean where the usual convention gives `+∞`; this adds the value `0` at most, which does not affect the ACC, and for `M ≠ 0` the supremum is the usual threshold; (4) the field is any algebraically closed field of characteristic zero, as in HMX; (5) `X` need not be quasi-projective, but the threshold is local, so each value is in the set of HMX; (6) lc is defined with divisorial valuations, not with a log resolution, and the round trip checked that this is the usual definition; (7) `n = 0` is included, which is trivial.

Verdict: Faithful with caveats: the differences are conventions only (the coefficient conditions at zero coefficients, `0 ∈ J`, and `lct(X, Δ; 0) = 0` in place of `∞`). Since `I` and `J` range over all DCC sets, the statement is equivalent to Hacon, McKernan and Xu, Theorem 1.1.

The round trip also listed definitions that it found suspicious, and said that none changes the meaning of the target: `Divisor.CoeffsIn` applies to each prime divisor and makes the hypothesis empty when `0 ∉ I` or `0 ∉ J`, which the quantifier over `I` and `J` repairs (caveat (1)); `lct` by `sSup` gives `0` for `M = 0` (caveat (3)); `IsDivisorial`, `LogDiscrepancyIs` and `FormOrd` would make `IsLc` collapse to "coefficients at most one" if they could never hold, and the statement would become an easy fact, which it named the place where a hidden error would matter most, but it checked that they hold and are single-valued; `Pair` stores a chosen `K = div(ω)` and `lct` keeps it, which is the usual convention; `NormalVariety` puts `k` and `X` in one universe, which does not matter.

## The intended statement

The docstring at mmp-lean commit 907aee7. The model that wrote the round trip did not see it.

> S48, the ACC for log canonical thresholds (Hacon, McKernan and Xu; Theorem 3.15 of spec 03). Fix `n`, a set `I ⊆ [0, 1]` and a set `J ⊆ [0, ∞)` that satisfy the DCC. Take the thresholds `lct(X, Δ; M)`, where `(X, Δ)` is an lc pair of dimension `n` with coefficients in `I`, and `M` is an effective `ℝ`-Cartier divisor with coefficients in `J`. The set of these thresholds satisfies the ACC. The coefficient of a prime divisor outside the support is `0`, so here `I` and `J` contain `0`. A set that satisfies the DCC still does when `0` is added, so this is no loss.

The Lean statement at mmp-lean commit 907aee7:

```lean
def ACCLct [IsAlgClosed k] [CharZero k] : Prop :=
  ∀ n : ℕ, ∀ I J : Set ℝ, I ⊆ Set.Icc 0 1 → J ⊆ Set.Ici 0 → I.IsWF → J.IsWF →
    ∀ a : ℕ → ℝ, (∀ i, ∃ (X : NormalVariety k) (P : Pair X) (M : Divisor ℝ X), X.dim = n ∧
      IsLc P ∧ P.Δ.CoeffsIn I ∧ 0 ≤ M ∧ IsRCartier M ∧ M.CoeffsIn J ∧ lct P M = a i) →
    ¬ StrictMono a
```

## Checklist for the person who compares

Compare the round trip with the docstring above and with the sources. Each item is a place where they could differ. Check each item, and write the answer next to it.

- [ ] Confirm with Hacon, McKernan and Xu, Ann. of Math. 180 (2014), Theorem 1.1, the hypotheses on `I` and `J` and the dimension, and that the statement for each DCC set with `0` added is equivalent to it (caveat (1)).
- [ ] Caveat (3): `lct P 0 = 0` in Lean. Confirm that this junk value does not change the statement.
- [ ] Caveat (5): `X` need not be quasi-projective. Confirm that the source allows this, or that each threshold of such an `X` is a threshold of the source.
- [ ] Check the shared conventions of `README.md` for this statement.

## Sign-off

When each item is checked and the round trip means the intended statement, record F5 with your name and the date of the comparison:

```
mmp fidelity set -content . -comparer "NAME|YYYY-MM-DD" MinimalModel.ACCLct F5=true
```
