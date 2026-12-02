# F5 round trip of S21 `TerminationPseffLc4`

- Lean name: `MinimalModel.TerminationPseffLc4`, in `MinimalModel/Statements/Termination.lean` of tamnd/mmp-lean. It is S21, the termination of flips for pseudo-effective lc 4-folds.
- Round trip: made on 2026-12-02 at mmp-lean commit 74dfc68 by a fresh model instance, which read only a copy of `MinimalModel/Statements/Termination.lean` and `Basic.lean` of `MinimalModel/Statements`, with every docstring and every comment removed.
- F5 in `records/fidelity.json`: no. A person must compare and sign, see `README.md`.

## The round trip

Lean reading: over an algebraically closed field of characteristic zero, let `A` be a `PairModel` (a projective normal variety `X`, a canonical divisor `K = div(ω)` of a nonzero top form, an effective `ℝ`-divisor `Δ` with `K + Δ` `ℝ`-Cartier, and intersection data `I`, which agree with the degree on Cartier divisors and are linear on `ℝ`-Cartier divisors) with `dim X = 4`, `(X, Δ)` lc (each coefficient of `Δ` at most one and each log discrepancy over a divisorial valuation at least zero), and `K + Δ` pseudo-effective: there is an ample `H` with `K + Δ + εH` big for each `ε > 0`, where big means `ℝ`-linearly equivalent to an ample divisor plus an effective one. Then there is no infinite sequence `A = A₀, A₁, A₂, …` with a flip `Aᵢ → Aᵢ₊₁` for each `i`. A flip is a normal `Z` with a small birational contraction `f : Xᵢ → Z` that contracts a curve and only curves whose classes are positive multiples of its class, with `-(K + Δᵢ)` ample over `Z`, and a small contraction `g : Xᵢ₊₁ → Z` with `K + Δᵢ₊₁` ample over `Z`, where `Δᵢ₊₁` is the strict transform of `Δᵢ`.

Literature: the round trip named the termination of flips for pseudo-effective lc 4-folds, Moraga, Termination of pseudo-effective 4-fold flips (arXiv:1802.10202), main theorem, and said it was fairly sure of the attribution but not of the exact hypotheses (relative setting, `ℚ`-factoriality, lc or klt). It listed as precursors Alexeev, Hacon and Kawamata (Invent. Math. 2007), Birkar (Math. Ann. 2010) for lc pairs with `K + Δ` numerically equivalent to an effective divisor, and Shokurov.

Comparison: the lc pair of dimension 4, the pseudo-effective `K + Δ` and the finiteness of the flips agree. Caveats: (1) the statement is absolute, with `X` projective over `k` and the flips over `Spec k`, where the literature works over a base `U`; a special case; (2) only extremal flips, whose contracted curves have proportional classes, are covered, where some papers allow any `(K + Δ)`-negative small contraction; a special case; (3) `ℚ`-factoriality is not asked, which is at least as general and matches the conventions for lc flips; (4) `k` is any algebraically closed field of characteristic zero, not `ℂ`, which is harmless; (5) each model has its own intersection data, fixed on `ℝ`-Cartier divisors, which is harmless; (6) each model has its own canonical divisor, which changes `K + Δ` only up to linear equivalence; (7) the strict transform goes one way, which is enough since `f` and `g` are small.

Verdict: Faithful with caveats: the absolute, projective, extremal-flip case of the termination of flips for pseudo-effective lc 4-folds.

The round trip also listed definitions that it found suspicious, and said that none changes the meaning of the target under the expected conventions: `PrimeDivisor` (coheight 1) and `Curve` (height 1) (`Basic.lean`) depend on the order on the points of a scheme, which it could not check from these files (see point 4 of the first round trip above: Mathlib settles it); `IntersectionData` would make the target vacuous if `IsIntersectionNumber` could not be met, but it found the definition right; `LogDiscrepancyIs` is a relation, and the local presentations exist since `K + Δ` is `ℝ`-Cartier; `IsDivisorial` is the Abhyankar condition; `IsFlip` rules out steps that are isomorphisms; `NormalVariety.dim` has a default value that does not matter for varieties.

## The intended statement

The docstring at mmp-lean commit 74dfc68. The model that wrote the round trip did not see it.

> S21, the termination of flips for pseudo-effective lc 4-folds (Moraga; Chen and Tsakanikas). For each projective lc pair of dimension 4 such that `K + Δ` is pseudo-effective, each sequence of `(K + Δ)`-flips is finite.

The Lean statement at mmp-lean commit 74dfc68:

```lean
def TerminationPseffLc4 [IsAlgClosed k] [CharZero k] : Prop :=
  ∀ A : PairModel k, A.X.dim = 4 → IsLc A.P → IsPseudoEffective A.P.KΔ → ¬ HasInfiniteFlips A
```

## Checklist for the person who compares

Compare the round trip with the docstring above and with the sources. Each item is a place where they could differ. Check each item, and write the answer next to it.

- [ ] Confirm with Moraga (arXiv:1802.10202) and with Chen and Tsakanikas, whom the docstring names, the form of the theorem: lc pairs of dimension 4, `K + Δ` pseudo-effective, each sequence of flips finite. Name the theorem and check whether it needs `ℚ`-factoriality (caveat (3)).
- [ ] Caveat (1): the statement is the absolute case over `k`. Confirm that this is the case that the docstring means.
- [ ] Caveat (2): `IsFlip` (`Basic.lean`) asks for an extremal contraction. Confirm that the source is about these flips, or that it covers them.
- [ ] `IsPseudoEffective` (`Basic.lean`) is the limit of big divisors `K + Δ + εH`. Confirm that this is the pseudo-effectivity of the source.
- [ ] Check the shared conventions of `README.md` for this statement.

## Sign-off

When each item is checked and the round trip means the intended statement, record F5 with your name and the date of the comparison:

```
mmp fidelity set -content . -comparer "NAME|YYYY-MM-DD" MinimalModel.TerminationPseffLc4 F5=true
```
