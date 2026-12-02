# F5 round trip of S58 `CharP3foldLcMMP`

- Lean name: `MinimalModel.CharP3foldLcMMP`, in `MinimalModel/Statements/OtherSettings.lean` of tamnd/mmp-lean. It is S58, the minimal model program for lc 3-folds in characteristic `p`.
- Round trip: made on 2026-12-02 at mmp-lean commit 26f7b2e by a fresh model instance, which read only a copy of `MinimalModel/Statements/OtherSettings.lean`, `Basic.lean`, `BasicRelative.lean`, `Curves.lean` and `Foliations.lean` of `MinimalModel/Statements`, with every docstring and every comment removed.
- F5 in `records/fidelity.json`: no. A person must compare and sign, see `README.md`.

## The round trip

Lean reading: let `k` be a perfect field of characteristic `p`. If `p ≥ 5`, then for each `PairModel` `A` over `k` with `dim X = 3` and `(X, Δ)` lc, some program from `A` is complete. In characteristic zero `p = 0` and the statement holds for a trivial reason. A `PairModel` is a projective normal variety, a top form with its canonical divisor `K`, a boundary `Δ ≥ 0` with real coefficients and `K + Δ` `ℝ`-Cartier, and intersection data, which are fixed on `ℝ`-Cartier divisors. `IsLc`: the coefficients of `Δ` are at most one and each divisorial valuation has log discrepancy at least zero. A program has a length in `ℕ∞`, and each step is a projective birational extremal contraction `f : A → Z` with `-(K + Δ)` `f`-ample, followed by a small projective contraction `g : B → Z` with `K_B + Δ_B` `g`-ample and `Δ_B` the strict transform: a divisorial contraction or a flip, followed by the lc model over `Z`. A program is complete when its length is finite and the last model has `K + Δ` nef or is a Mori fibre space. The perfect field makes the rank of `Ω_{k(X)/k}` the transcendence degree, so the canonical divisor of a top form is the right one.

Literature: Hashizume, Nakamura and Tanaka, The minimal model program for log canonical threefolds in positive characteristic, Math. Res. Lett. 27 (2020), for `p > 5`, on Hacon and Xu (2015) and Birkar (2016); Gongyo, Nakamura and Tanaka for perfect fields; Hacon and Witaszek, The minimal model program for threefolds in characteristic five, for `p = 5`. The round trip named these from memory.

Comparison: the dimension three, lc pairs with real coefficients, projective, no `ℚ`-factoriality, the steps with flips, the two ends and the perfect field agree. Caveats: the statement asks only that some program ends, and the sources prove that the program runs and each program ends, so the statement is weaker and follows from them; for `p = 5` the lc case that is not `ℚ`-factorial may follow from Hacon and Witaszek only with the results of HNT, and not be stated in one place; the steps on varieties that are not `ℚ`-factorial (the lc model over `Z` after a divisorial contraction) are those of Fujino and HNT, not the steps of the textbook program; `X` need not be geometrically connected. The round trip found that the objects exist in characteristic `p` in this encoding, so the statement is not vacuous, and that both ends of `IsComplete` need real curves and contractions.

Verdict: Faithful with caveats: it asks only for some program that ends, and the lc case at `p = 5` may not be stated in one place in the sources.

The round trip also listed definitions that it found suspicious, and said that none changes the meaning: `IntersectionData` (`Basic.lean`) is arbitrary on divisors that are not `ℝ`-Cartier, and it is only used on `ℝ`-Cartier divisors; `IsStrictTransform` (`Basic.lean`) goes in one direction, but `g` is small and `Z` normal, so it fixes `Δ_B`; `IsDivisorial` (`Basic.lean`) uses the Abhyankar inequality, which is equivalent; `NormalVariety.dim` uses `ENat.toNat`, which matters only for an infinite or empty dimension; `CharP` with a free `p` makes the statement true in characteristic zero, which is intended.

## The intended statement

The docstring at mmp-lean commit 26f7b2e. The model that wrote the round trip did not see it.

> S58, the minimal model program for lc 3-folds in positive characteristic. Let `k` be a perfect field of characteristic `p ≥ 5`, and let `(X, Δ)` be a projective lc pair of dimension 3 over `k`, with a boundary `Δ` with real coefficients. Then some `(K + Δ)`-program from `(X, Δ)` ends: there is a finite sequence of divisorial contractions and flips that ends with a minimal model or a Mori fibre space.
>
> For `p > 5` this is Hashizume, Nakamura and Tanaka, Minimal model program for log canonical threefolds in positive characteristic, Math. Res. Lett. 27 (2020), arXiv:1711.10706, Theorem 1.1 with `Z = Spec k`. The steps of their program are the steps of Fujino (their 4.9.1), which are the steps of `MMPStepData`. For `p = 5`, Hacon and Witaszek, The minimal model program for threefolds in characteristic five, Duke Math. J. 171 (2022), arXiv:1911.12895, prove the existence of flips for `ℚ`-factorial dlt 3-folds (Theorem 1.1), and they say that the results of HNT extend to characteristic five with this theorem (Section 1).

The Lean statement at mmp-lean commit 26f7b2e:

```lean
def CharP3foldLcMMP (k : Type u) [Field k] [PerfectField k] (p : ℕ) [CharP k p] : Prop :=
  5 ≤ p → ∀ A : PairModel k, A.X.dim = 3 → IsLc A.P → ∃ q : Program A, q.IsComplete
```

## Checklist for the person who compares

Compare the round trip with the docstring above and with the sources. Each item is a place where they could differ. Check each item, and write the answer next to it.

- [ ] The statement asks that some program from `(X, Δ)` is complete, not that each program ends. Confirm that the docstring means this ("some `(K + Δ)`-program from `(X, Δ)` ends"), and that HNT Theorem 1.1 with `Z = Spec k` gives it.
- [ ] For `p = 5`: confirm that Hacon and Witaszek, Theorem 1.1 and Section 1, with HNT give the program for lc 3-folds that are not `ℚ`-factorial, over a perfect field.
- [ ] The steps are those of `MMPStepData`: an extremal contraction followed by a small contraction with `K_B + Δ_B` ample over `Z`. Confirm that these are the steps of Fujino that HNT use (their 4.9.1).
- [ ] The field is perfect and need not be algebraically closed, and `X` need not be geometrically connected. Confirm that HNT cover this generality.
- [ ] The boundary has real coefficients. Confirm that HNT Theorem 1.1 allows `ℝ`-boundaries.
- [ ] Check the cited sources: HNT, arXiv:1711.10706, Theorem 1.1; Hacon and Witaszek, arXiv:1911.12895, Theorem 1.1 and Section 1.
- [ ] Check the shared conventions of `README.md` for this statement.

## Sign-off

When each item is checked and the round trip means the intended statement, record F5 with your name and the date of the comparison:

```
mmp fidelity set -content . -comparer "NAME|YYYY-MM-DD" MinimalModel.CharP3foldLcMMP F5=true
```
