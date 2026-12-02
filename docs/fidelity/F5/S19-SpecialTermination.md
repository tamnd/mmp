# F5 round trip of S19 `SpecialTermination`

- Lean name: `MinimalModel.SpecialTermination`, in `MinimalModel/Statements/Termination.lean` of tamnd/mmp-lean. It is S19, special termination, a reduction.
- Round trip: made on 2026-12-02 at mmp-lean commit 9dff84e by a fresh model instance, which read only a copy of `MinimalModel/Statements/Termination.lean` and `Basic.lean` of `MinimalModel/Statements`, with every docstring and every comment removed.
- F5 in `records/fidelity.json`: no. A person must compare and sign, see `README.md`.

## The round trip

Lean reading: over an algebraically closed field of characteristic zero, fix `n`. Assume `Termination m` for each `m < n`: no projective lc pair of dimension `m` has an infinite sequence of flips. Let `model : ℕ → PairModel` be a sequence of models `(Xᵢ, Δᵢ)` with `dim X₀ = n`, `X₀` `ℚ`-factorial (each Weil divisor has a positive multiple that is Cartier), `(X₀, Δ₀)` dlt (lc, and snc outside a closed set `Z'` such that each divisorial valuation with centre in `Z'` has a positive log discrepancy, the definition of Szabó), and a step `Xᵢ → Xᵢ₊₁` for each `i`. A step is a normal variety `Z` with a birational contraction `f : Xᵢ → Z` that contracts a curve `C₀` and only curves whose classes are positive multiples of `[C₀]`, with `-(K + Δᵢ)` ample over `Z`, and a small contraction `g : Xᵢ₊₁ → Z` with `K + Δᵢ₊₁` ample over `Z` and `Δᵢ₊₁` the strict transform of `Δᵢ`; so a step is a divisorial contraction or a flip. Then there is `N` such that for each `i ≥ N` some step data `s` from `Xᵢ` to `Xᵢ₊₁` have an open set `V` of `Z` that contains `f(⌊Δᵢ⌋)` over which `f` and `g` are isomorphisms. `⌊Δᵢ⌋` is the support of the components with coefficient at least one. So if lc flips terminate in each dimension below `n`, each dlt program from a `ℚ`-factorial pair of dimension `n` is disjoint from `⌊Δ⌋` after finitely many steps.

Literature: the round trip named Shokurov's special termination, as in Fujino, Special termination and reduction to pl flips, Chapter 4 of Flips for 3-folds and 4-folds (ed. Corti, Oxford 2007), Theorem 4.2.1 (it was fairly but not fully sure of the number), and Shokurov, Prelimiting flips (2003), with its use in Birkar, Cascini, Hacon and McKernan and in Hacon and McKernan: assume the termination of log flips for dlt pairs of dimension at most `n - 1`; then each sequence of log flips from a `ℚ`-factorial dlt pair of dimension `n` is disjoint from `⌊Δᵢ⌋` after finitely many steps.

Comparison: the `ℚ`-factorial dlt pair, the sequence of steps and the conclusion near `⌊Δ⌋` agree. Caveats: (i) the varieties are projective over `k`, where the literature allows a base `S`; (ii) the hypothesis is the termination for lc pairs, not only dlt or `ℚ`-factorial ones, in each dimension below `n`, which is a stronger hypothesis and so a weaker statement, and convenient since the strata of `⌊Δ⌋` need not be `ℚ`-factorial; (iii) the main caveat: `Termination` is about extremal flips of projective varieties over `k` (all contracted curves proportional in the variety itself), while the proof in the literature applies the hypothesis to the maps that the steps induce on the strata of `⌊Δ⌋`, which are flips over a base, need not be extremal on the stratum, and may need a normalisation of the image; so the hypothesis of the statement may not feed the known proof directly, and the statement may be formally stronger than the published theorem, though still very plausibly true; it was not sure whether Fujino's log flips there are extremal; (iv) the steps may be divisorial contractions as well as flips, which is harmless since the Picard number drops at each of them, and Mori fibre spaces are excluded since `f` is birational; (v) `ℚ`-factoriality and dlt are asked only of the first model, as in the literature, where they are kept; (vi) the conclusion asks for some step data `s`, not the given step, which is harmless since `Z` is fixed by the two models; (vii) `f` and `g` isomorphisms over a neighbourhood of `f(⌊Δᵢ⌋)` is that the flipping and flipped loci are disjoint from `⌊Δᵢ⌋` and `⌊Δᵢ₊₁⌋`; (viii) the boundaries have real coefficients, where Fujino's chapter may take `ℚ`-divisors.

Verdict: Faithful with caveats: special termination for projective varieties over `k`, with the hypothesis "extremal lc flips of projective varieties terminate in each dimension below `n`", which is not exactly the hypothesis that the known proof uses on the strata, so the implication is not literally the published theorem.

The round trip also listed definitions that it found suspicious: `MMPStepData.IsIsoNear` (`Basic.lean`) with some step data `s` is slightly weaker than the given step, with no effect; `IsStrictTransform` (`Basic.lean`) goes one way, which fixes `Δᵢ₊₁` since `g` is small; `IsExtremalContraction` (`Basic.lean`) asks for proportional classes, which is the relative Picard number one, and which makes `Termination` a hypothesis on extremal flips only (caveat (iii)); `IntersectionData` (`Basic.lean`) is data, fixed on Cartier divisors by `IsIntersectionNumber`; `IsDlt` (`Basic.lean`) asks for a positive log discrepancy for each divisorial valuation with centre in `Z'`, which it found to be the usual definition; `LogDiscrepancyIs` (`Basic.lean`) is a relation, and it checked the sign of the log discrepancy; `PrimeDivisor` (coheight 1) and `Curve` (height 1) depend on the order on the points of a scheme, which it could not check from these files (see point 4 of the first round trip above: Mathlib settles it). It found no definition that makes the target trivial or vacuous, and noted that the case `⌊Δ⌋ = ∅` is trivially true, as it should be.

## The intended statement

The docstring at mmp-lean commit 9dff84e. The model that wrote the round trip did not see it.

> S19, special termination (Fujino for dlt pairs; Lazić, Moraga and Tsakanikas for lc pairs). Assume `T(m)` for each `m < n`. Let `(X, Δ)` be a projective `ℚ`-factorial dlt pair of dimension `n`. Then each infinite sequence of steps from `(X, Δ)` is an isomorphism near `⌊Δ⌋` after finitely many steps: from some step on, the contraction and the small map of each step are isomorphisms over an open set of the base that contains the image of `⌊Δ⌋`. The class is reduction. The spec writes the hypothesis as `T(n - 1)`; this statement asks for termination in each dimension below `n`, as the proof uses it on the strata of `⌊Δ⌋`. The `reader` role checks this form against the source before F5.

The Lean statement at mmp-lean commit 9dff84e:

```lean
def SpecialTermination [IsAlgClosed k] [CharZero k] (n : ℕ) : Prop :=
  (∀ m < n, Termination k m) →
    ∀ model : ℕ → PairModel k, (model 0).X.dim = n → IsQFactorial (model 0).X →
      IsDlt (model 0).P → (∀ i, IsMMPStep (model i) (model (i + 1))) →
      ∃ N : ℕ, ∀ i, N ≤ i →
        ∃ s : MMPStepData (model i) (model (i + 1)), s.IsIsoNear (model i).P.reducedSupp
```

## Check of caveat (iii) against the source

Caveat (iii) was checked on 2026-12-02 against Lazić, Moraga and Tsakanikas, Special termination for log canonical pairs (arXiv:2007.06458 v2): Theorems 1.1 and 5.1 and Lemma 2.14. The gap is not real, and the statement and its docstring stay as they are.

- The proof of Theorem 5.1 (pp. 16 to 18) does not apply the termination hypothesis to the maps that the steps induce on the strata of `⌊Δ⌋`. It uses those maps only for the set-up. It applies the hypothesis to a genuine program of a dlt blowup of a stratum (Lemma 3.2), which is projective over the same base as the program and whose steps contract extremal rays, so each contracted curve has a class proportional to the others. This is the extremal flip of `Termination`, and an infinite sequence of such flips is what `HasInfiniteFlips` rules out.
- The source assumes the termination for `ℚ`-factorial dlt pairs (Theorem 5.1, after Fujino) or klt pairs (Theorem 1.1) in each dimension at most `n - 1`. By Lemma 2.14 this gives the termination for lc pairs in the same dimensions, so the hypothesis "`T(m)` for each `m < n`" with lc pairs is the hypothesis of the source. This also settles the form `T(m)` for each `m < n` that the docstring leaves to the `reader` role.
- The source is relative over a quasi-projective base `Z`. S19 is its case `Z = Spec k`: absolute hypothesis and absolute conclusion.
- Fujino, Special termination and reduction to pl flips, Chapter 4 of Flips for 3-folds and 4-folds (Oxford, 2007), Theorem 4.2.1, which Lazić, Moraga and Tsakanikas follow, is not on arXiv and was not read. It is still for a person to read.

## Checklist for the person who compares

Compare the round trip with the docstring above and with the sources. Each item is a place where they could differ. Check each item, and write the answer next to it.

- [ ] Confirm with Fujino (2007), Theorem 4.2.1, or Shokurov (2003) the form of special termination, and name the theorem.
- [ ] Caveat (iii), the main point: `Termination m` is about extremal flips of projective lc varieties over `k`. Check whether the proof of special termination needs the termination of flips over a base, or of maps that are not extremal on the strata of `⌊Δ⌋`, and so whether the hypothesis of the statement is the one that the proof uses. If not, record the gap or ask for a change of the hypothesis to the relative form. Checked against Lazić, Moraga and Tsakanikas, see "Check of caveat (iii) against the source": the gap is not real. Confirm with Fujino (2007), Theorem 4.2.1.
- [ ] The docstring says that the spec writes the hypothesis as `T(n - 1)` and that the statement asks for `T(m)` for each `m < n`. Confirm this form against the source.
- [ ] Caveat (ii): the hypothesis is the termination for lc pairs, where the source assumes it for dlt pairs. Confirm that this is the class that the docstring means (Fujino for dlt pairs; Lazić, Moraga and Tsakanikas for lc pairs).
- [ ] `MMPStepData.IsIsoNear` (`Basic.lean`) asks that `f` and `g` be isomorphisms over an open set of `Z` that contains `f(⌊Δᵢ⌋)`. Confirm that this is "the program is an isomorphism near `⌊Δ⌋`" of the source.
- [ ] Check the shared conventions of `README.md` for this statement.

## Sign-off

When each item is checked and the round trip means the intended statement, record F5 with your name and the date of the comparison:

```
mmp fidelity set -content . -comparer "NAME|YYYY-MM-DD" MinimalModel.SpecialTermination F5=true
```
