# F5 round trip of S24 `TerminationBigLe5`

- Lean name: `MinimalModel.TerminationBigLe5`, in `MinimalModel/Statements/Termination.lean` of tamnd/mmp-lean. It is S24, a fresh claim: the termination of klt programs with a big boundary or a big `K + Δ` in dimension at most 5.
- Round trip: made on 2026-12-02 at mmp-lean commit 74dfc68 by a fresh model instance, which read only a copy of `MinimalModel/Statements/Termination.lean` and `Basic.lean` of `MinimalModel/Statements`, with every docstring and every comment removed.
- F5 in `records/fidelity.json`: no. A person must compare and sign, see `README.md`.

## The round trip

Lean reading: over an algebraically closed field of characteristic zero, let `A` be a `PairModel` (a projective normal variety `X`, a canonical divisor `K = div(ω)`, an effective `ℝ`-divisor `Δ` with `K + Δ` `ℝ`-Cartier, and intersection data) with `dim X ≤ 5` and `(X, Δ)` klt (each coefficient of `Δ` below one and each log discrepancy over a divisorial valuation positive). Assume one of: (a) `K + Δ` is big (`ℝ`-linearly equivalent to an ample divisor plus an effective one); (b) `K + Δ` is pseudo-effective (there is an ample `H` with `K + Δ + εH` big for each `ε > 0`) and `Δ` is big; (c) `dim X = 4` and `Δ` is big. Then there is no infinite sequence `A = A₀, A₁, …` with a step `Aᵢ → Aᵢ₊₁` for each `i`. A step is a birational extremal contraction `f : Xᵢ → Z` with `-(K + Δ)` ample over `Z`, a small contraction `g : Xᵢ₊₁ → Z` with `K + Δ` ample over `Z`, and the boundary of `Xᵢ₊₁` the strict transform of `Δᵢ`; so a divisorial contraction or a flip, and a Mori fibre space is not a step.

Literature: the round trip did not find one source. It named Shokurov and Kawamata in dimension at most 3, Alexeev, Hacon and Kawamata, Termination of (many) 4-dimensional log flips (Invent. Math. 2007), and Birkar (Duke 2007, Math. Ann. 2010) in dimension 4, and for dimension 5 it thought of Moraga, of Hacon and Moraga (MRL 2020) and of Han and Liu, with no theorem numbers. It noted that BCHM Corollary 1.4.2 gives only the termination of the programs with scaling.

Comparison: the klt pair, the three cases and the termination of each sequence of steps agree with the reading of the docstring. Caveats: (1) case (a) reduces to case (b): if `K + Δ` is big, then `(1 + ε)(K + Δ)` is `K + Δ'` for a klt pair with a big boundary and the same steps; harmless; (2) case (c) has no hypothesis that `K + Δ` is pseudo-effective, so it claims the termination for klt 4-folds with a big boundary and `K + Δ` not pseudo-effective; it is the case most likely to go beyond the source; (3) the sequences may mix divisorial contractions and flips, where papers often say "each sequence of flips", which is the same since the divisorial contractions are finitely many; (4) `X` need not be `ℚ`-factorial, which may be more general than a source for `ℚ`-factorial pairs; (5) "`Δ` big" is defined for a `Δ` that need not be `ℝ`-Cartier; (6) `k` is any algebraically closed field of characteristic zero; (7) the hypotheses are on the first model only, which is standard; (8) the steps match the usual definition.

Verdict: Faithful with caveats: each sequence of steps of a klt program of dimension at most 5 terminates when `K + Δ` is big, or `K + Δ` is pseudo-effective and `Δ` is big, or the dimension is 4 and `Δ` is big. The source of case (c) and of dimension 5 is not certain, the statement is not restricted to `ℚ`-factorial varieties, and it uses the bigness of a Weil divisor `Δ`.

The round trip also listed definitions that it found suspicious, and said that none makes the target trivial or vacuous: `MMPStepData` asks that `g` be small but not `f`, which covers the divisorial contractions and the flips, with no change; `IntersectionData` is data, fixed on `ℝ`-Cartier divisors, with no change if `IsIntersectionNumber` gives one value; `NormalVariety.dim` has a default value that does not matter for varieties; `IsBig` of a `Δ` that is not `ℝ`-Cartier may make the target slightly stronger than the literature for varieties that are not `ℚ`-factorial; the disjunct of dimension 4 with no hypothesis of pseudo-effectivity may make the target stronger than its source; `IsKlt` and `LogDiscrepancyIs` look right.

## The intended statement

The docstring at mmp-lean commit 74dfc68. The model that wrote the round trip did not see it.

> S24, a fresh claim (Han, Liu and Zhuang, arXiv:2509.01501 v1, Corollary 3.2 in the absolute case, and Theorem 1.1 in dimension 5; spec 01.3). Let `(X, Δ)` be a projective klt pair of dimension at most 5 such that `K + Δ` is big, or `K + Δ` is pseudo-effective and `Δ` is big, or `X` has dimension 4 and `Δ` is big. Then each sequence of steps of the minimal model program is finite. The statement asked before that `Δ` is big or `K + Δ` is big in each dimension at most 5. That was more than the source: Han, Liu and Zhuang do not treat dimension 5 with `Δ` big and `K + Δ` not pseudo-effective, and that case is Hashizume's claim S25. The case of dimension at most 3 with `Δ` big and `K + Δ` not pseudo-effective is not in Corollary 3.2, so it is not here either, though the termination of 3-fold programs is known. The class is `claimed`: this statement is never a hypothesis of another proof (spec 06.6).

The Lean statement at mmp-lean commit 74dfc68:

```lean
def TerminationBigLe5 [IsAlgClosed k] [CharZero k] : Prop :=
  ∀ A : PairModel k, A.X.dim ≤ 5 → IsKlt A.P →
    (IsBig A.P.KΔ ∨ (IsPseudoEffective A.P.KΔ ∧ IsBig A.P.Δ) ∨ (A.X.dim = 4 ∧ IsBig A.P.Δ)) →
    ¬ HasInfiniteProgram A
```

## Checklist for the person who compares

Compare the round trip with the docstring above and with the sources. Each item is a place where they could differ. Check each item, and write the answer next to it.

- [ ] Confirm with Han, Liu and Zhuang (arXiv:2509.01501 v1), Corollary 3.2 and Theorem 1.1, each of the three cases of the docstring, in the absolute case.
- [ ] Caveat (2), the main point: case (c) asks for the termination for klt 4-folds with `Δ` big and no hypothesis on `K + Δ`. Confirm that Corollary 3.2 of the source covers this case, or record the gap.
- [ ] Caveats (4) and (5): `X` need not be `ℚ`-factorial and `Δ` need not be `ℝ`-Cartier. Confirm that the source is in this generality, or record the difference.
- [ ] Caveat (3): `HasInfiniteProgram` forbids sequences of divisorial contractions and flips. Confirm that this is "each sequence of steps" of the docstring.
- [ ] Check the shared conventions of `README.md` for this statement.

## Sign-off

When each item is checked and the round trip means the intended statement, record F5 with your name and the date of the comparison:

```
mmp fidelity set -content . -comparer "NAME|YYYY-MM-DD" MinimalModel.TerminationBigLe5 F5=true
```
