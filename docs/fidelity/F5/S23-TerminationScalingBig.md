# F5 round trip of S23 `TerminationScalingBig`

- Lean name: `MinimalModel.TerminationScalingBig`, in `MinimalModel/Statements/Termination.lean` of tamnd/mmp-lean. It is S23, the termination of the program with scaling for a big boundary.
- Round trip: made on 2026-12-02 at mmp-lean commit 74dfc68 by a fresh model instance, which read only a copy of `MinimalModel/Statements/Termination.lean` and `Basic.lean` of `MinimalModel/Statements`, with every docstring and every comment removed.
- F5 in `records/fidelity.json`: no. A person must compare and sign, see `README.md`.

## The round trip

Lean reading: over an algebraically closed field of characteristic zero, take a sequence of models `(Xᵢ, Δᵢ)` (projective normal varieties with a canonical divisor `K = div(ω)`, an effective `ℝ`-boundary with `K + Δ` `ℝ`-Cartier, and intersection data) and `ℝ`-divisors `Cᵢ` on `Xᵢ`. Assume that `X₀` is `ℚ`-factorial, `(X₀, Δ₀)` is klt, `Δ₀` is big (`ℝ`-linearly equivalent to an ample divisor plus an effective one), `C₀ ≥ 0`, `(X₀, Δ₀ + C₀)` is a klt pair with the same canonical divisor, and `K + Δ₀ + C₀` is nef. Then it is not the case that each `i` gives a step with scaling from model `i` to model `i + 1` with respect to `Cᵢ` and `Cᵢ₊₁`. A step with scaling is a step of the program (a birational extremal contraction `f : Xᵢ → Z` with `-(K + Δᵢ)` ample over `Z`, and a small contraction `g : Xᵢ₊₁ → Z` with `K + Δᵢ₊₁` ample over `Z` and `Δᵢ₊₁` the strict transform of `Δᵢ`; so a divisorial contraction or a flip), with `Cᵢ₊₁` the strict transform of `Cᵢ`, such that, with `λᵢ = inf {t ≥ 0 : K + Δᵢ + t Cᵢ nef}` (`scalingThreshold`), `K + Δᵢ + λᵢ Cᵢ` is nef and has degree zero on each contracted curve. So each `(K + Δ)`-program with scaling of `C` from a `ℚ`-factorial klt pair with a big boundary terminates.

Literature: the round trip named the termination part of Birkar, Cascini, Hacon and McKernan, Existence of minimal models for varieties of log general type, J. Amer. Math. Soc. 23 (2010), Corollary 1.4.2 (it was fairly but not fully sure of the number): for `(X, Δ)` `ℚ`-factorial klt, projective over `U`, with `Δ` big over `U`, and `C ≥ 0` with `K + Δ + C` klt and nef over `U`, one may run the `(K + Δ)`-program over `U` with scaling of `C`, and it terminates.

Comparison: the `ℚ`-factorial klt pair with a big boundary, the divisor `C` and the termination of the program with scaling agree. Caveats: (1) the statement is absolute, the case `U = Spec k` of BCHM; (2) it is the termination half only: it does not say that the flips exist, only that no infinite sequence of steps with scaling exists; (3) `k` is any algebraically closed field of characteristic zero, not `ℂ`; (4) the later models are not asked to be `ℚ`-factorial or klt, which follows, and matters only because the intersection data are fixed on `ℝ`-Cartier divisors; (5) Mori fibre spaces are not steps, which matches termination; (6) "each contracted curve has degree zero for `K + Δ + λC`" stands for "the extremal ray is `(K + Δ + λC)`-trivial", the same with the extremality condition, and the value `sInf ∅ = 0` of `scalingThreshold` does no harm since the nefness at `λ` is also asked; (7) the canonical divisors of the models are chosen with no link, which changes nothing up to linear equivalence; (8) the strict transforms match the images of the generic points in `Z`, which is right since `g` is small and `f` is birational.

Verdict: Faithful with caveats: the absolute termination part of BCHM Corollary 1.4.2, over an algebraically closed field of characteristic zero, without the existence of the flips, and with the `ℚ`-factoriality and the klt property of the later models left implicit.

The round trip also listed definitions that it found suspicious, and said that none changes the meaning of the target: `IntersectionData` is data, not fixed on divisors that are not `ℝ`-Cartier, which does not matter since the models are `ℚ`-factorial; `Curve` (height 1) and `PrimeDivisor` (coheight 1) depend on the order on the points of a scheme, which it could not check from these files (see point 4 of the first round trip above: Mathlib settles it); `LogDiscrepancyIs` and `IsKlt` quantify over local presentations, which exist; `IsStrictTransformOf` does not state that the prime divisor `P` is unique, which holds; `scalingThreshold` is `0` for an empty set, which the nef condition makes up for; `MMPStepData` does not ask that `f` be small, which allows the divisorial contractions.

## The intended statement

The docstring at mmp-lean commit 74dfc68. The model that wrote the round trip did not see it.

> S23, the termination of the program with scaling for a big boundary (BCHM Corollary 1.4.2, the absolute case). Let `(X, Δ)` be a projective `ℚ`-factorial klt pair with `Δ` big. Let `C ≥ 0` be a divisor such that `(X, Δ + C)` is klt and `K + Δ + C` is nef. Then each `(K + Δ)`-program with scaling of `C` is finite: no infinite sequence of steps with scaling starts at `(X, Δ)` and `C`. The divisor `C i` on the model `i` is the strict transform of `C`. This is about the programs with scaling only. BCHM say that they do not prove the termination of each program; that is S24 and S25 for a big boundary.

The Lean statement at mmp-lean commit 74dfc68:

```lean
def TerminationScalingBig [IsAlgClosed k] [CharZero k] : Prop :=
  ∀ (model : ℕ → PairModel k) (C : ∀ i, Divisor ℝ (model i).X),
    IsQFactorial (model 0).X → IsKlt (model 0).P → IsBig (model 0).P.Δ → 0 ≤ C 0 →
    (∃ P' : Pair (model 0).X, P'.K = (model 0).P.K ∧ P'.Δ = (model 0).P.Δ + C 0 ∧ IsKlt P') →
    IsNef (model 0).I ((model 0).P.KΔ + C 0) →
    ¬ ∀ i, IsScalingStep (model i) (model (i + 1)) (C i) (C (i + 1))
```

## Checklist for the person who compares

Compare the round trip with the docstring above and with the sources. Each item is a place where they could differ. Check each item, and write the answer next to it.

- [ ] Confirm with BCHM, Corollary 1.4.2, the hypotheses: `ℚ`-factorial klt, `Δ` big, `C ≥ 0` with `(X, Δ + C)` klt and `K + Δ + C` nef, and that the program with scaling of `C` terminates.
- [ ] Caveat (2): the statement asks only that no infinite sequence of steps with scaling exists. Confirm that this is the termination of the docstring, and that the existence of the flips is meant to be out of the statement.
- [ ] `IsScalingStep` and `scalingThreshold` (`Basic.lean`): the threshold is the infimum of the `t ≥ 0` with `K + Δ + tC` nef, and the step contracts curves that are `(K + Δ + λC)`-trivial. Confirm that this is a step of the program with scaling of the source, with `C i` the strict transform of `C`.
- [ ] Caveat (1): the statement is the absolute case over `k`, which the docstring says. Confirm that this is the case that the program means.
- [ ] Check the shared conventions of `README.md` for this statement.

## Sign-off

When each item is checked and the round trip means the intended statement, record F5 with your name and the date of the comparison:

```
mmp fidelity set -content . -comparer "NAME|YYYY-MM-DD" MinimalModel.TerminationScalingBig F5=true
```
