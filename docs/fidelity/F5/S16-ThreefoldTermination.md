# F5 round trip of S16 `ThreefoldTermination`

- Lean name: `MinimalModel.ThreefoldTermination`, in `MinimalModel/Statements/LowDim.lean` of tamnd/mmp-lean. It is S16, the termination of 3-fold lc flips, `T(3)`.
- Round trip: made on 2026-12-02 at mmp-lean commit 9dff84e by a fresh model instance, which read only a copy of `MinimalModel/Statements/LowDim.lean` and `Basic.lean` of `MinimalModel/Statements`, with every docstring and every comment removed.
- F5 in `records/fidelity.json`: no. A person must compare and sign, see `README.md`.

## The round trip

Lean reading: over an algebraically closed field of characteristic zero, let `A` be a `PairModel` (a projective normal variety `X`, a canonical divisor `K = div(ω)` of a nonzero top form, an effective `ℝ`-divisor `Δ` with `K + Δ` `ℝ`-Cartier, and intersection data `I`, which agree with the degree on Cartier divisors and so are fixed on `ℝ`-Cartier divisors) with `dim X = 3` and `(X, Δ)` lc (each coefficient of `Δ` at most one and each log discrepancy over a divisorial valuation at least zero). Then there is no sequence `A = A₀, A₁, A₂, …` of `PairModel`s with a flip `Aᵢ → Aᵢ₊₁` for each `i`. A flip `A → B` is a normal variety `Z` with a small birational contraction `f : X_A → Z` that contracts a curve `C₀` and only curves whose classes are positive multiples of `[C₀]`, with `-(K_A + Δ_A)` ample over `Z`, and a small contraction `g : X_B → Z` with `K_B + Δ_B` ample over `Z`, where `Δ_B` is the strict transform of `Δ_A`. So each sequence of `(K + Δ)`-flips from a projective lc 3-fold pair is finite.

Literature: the round trip named the termination of 3-fold log flips: Shokurov (1985) for the terminal `ℚ`-factorial case, Kawamata, Termination of log flips for algebraic 3-folds, Internat. J. Math. 3 (1992), for the log terminal case, Kollár and Mori (1998), Theorem 6.17 (it was not sure of the number or of the hypotheses), and Shokurov, 3-fold log models (1996), and Fujino's chapter on special termination in Flips for 3-folds and 4-folds (ed. Corti, 2007) for the lc case with an `ℝ`-boundary and without `ℚ`-factoriality, which it said is the form that matches. It was fairly but not fully sure of these attributions.

Comparison: the lc pair of dimension three, the flips and the finiteness agree. Caveats: (i) `X` and each model of the sequence are projective over `k`, where the literature allows a quasi-projective `X` or a base `S`; this is the absolute case, and the flips of a projective variety stay projective; (ii) `k` is algebraically closed of characteristic zero, the usual generality; (iii) `ℚ`-factoriality is not asked and `Δ` has real coefficients, which is the strongest form (Shokurov, Fujino), stronger than KM98 or Kawamata; (iv) extremal means that the contracted curves have proportional classes, the usual notion for a flipping contraction; (v) the lc condition is asked only of `A₀`, which is enough since flips do not decrease discrepancies; (vi) the strict transform goes one way, from `B` to `A`, which is enough since `f` and `g` are small; (vii) each model has its own canonical divisor and intersection data, which does not matter, since the conditions use `K + Δ` only up to `ℝ`-linear equivalence; (viii) the sequences have flips only, no divisorial contractions, and any flips, not only those of a fixed program, which is "each sequence of flips terminates".

Verdict: Faithful with caveats: for projective `X` over an algebraically closed field of characteristic zero, the termination of 3-fold log flips for lc pairs with an `ℝ`-boundary and without `ℚ`-factoriality.

The round trip also listed definitions that it found suspicious, and said that none changes the meaning of the target: `PrimeDivisor` (coheight 1) and `Curve` (height 1) (`Basic.lean`) depend on the order on the points of a scheme, which it could not check from these files (see point 4 of the first round trip above: Mathlib settles it); `IntersectionData` (`Basic.lean`) is data, which would make the target vacuous if `IsIntersectionNumber` could not be met, but it found the definition right; `LogDiscrepancyIs` (`Basic.lean`) is a relation, and a missing value would make the target stronger, not trivial; `IsStrictTransform` (`Basic.lean`) goes one way; `NormalVariety.dim` has a default value that does not matter for varieties; `IsFlip` does not say that `f` or `g` is not an isomorphism, which follows since `f` contracts a curve and by the signs of `K + Δ`; `PairModel.projective` restricts to projective varieties (caveat (i)).

## The intended statement

The docstring at mmp-lean commit 9dff84e. The model that wrote the round trip did not see it.

> S16, the termination of 3-fold lc flips, `T(3)` (Shokurov; Kawamata 1992). For each projective lc pair of dimension 3, each sequence of `(K + Δ)`-flips is finite. This is the statement `Termination 3` of family C, written out so that this file does not depend on family C.

The Lean statement at mmp-lean commit 9dff84e:

```lean
def ThreefoldTermination [IsAlgClosed k] [CharZero k] : Prop :=
  ∀ A : PairModel k, A.X.dim = 3 → IsLc A.P → ¬ HasInfiniteFlips A
```

## Checklist for the person who compares

Compare the round trip with the docstring above and with the sources. Each item is a place where they could differ. Check each item, and write the answer next to it.

- [ ] Confirm with Kawamata (1992), Kollár and Mori (1998), Theorem 6.17, or Fujino (2007) the termination of 3-fold log flips for lc pairs with an `ℝ`-boundary and without `ℚ`-factoriality, and name the theorem that gives this form.
- [ ] Caveat (i): `X` and each model of the sequence are projective over `k`. Confirm that this is the case that the program and the docstring mean.
- [ ] Caveat (iii): `X` need not be `ℚ`-factorial. Confirm that the source covers lc pairs that are not `ℚ`-factorial, or record the reduction.
- [ ] `HasInfiniteFlips` and `IsFlip` (`Basic.lean`) ask for a sequence of small extremal contractions with the flip at each step. Confirm that this is "each sequence of `(K + Δ)`-flips" of the docstring, and that S16 is `Termination 3` of S20 (`threefoldTermination_iff` in tamnd/mmp-lean).
- [ ] Check the shared conventions of `README.md` for this statement.

## Sign-off

When each item is checked and the round trip means the intended statement, record F5 with your name and the date of the comparison:

```
mmp fidelity set -content . -comparer "NAME|YYYY-MM-DD" MinimalModel.ThreefoldTermination F5=true
```
