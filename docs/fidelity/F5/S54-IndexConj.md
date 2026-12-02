# F5 round trip of S54 `IndexConj`

- Lean name: `MinimalModel.IndexConj`, in `MinimalModel/Statements/Boundedness.lean` of tamnd/mmp-lean. It is S54, the index conjecture for klt log Calabi-Yau pairs.
- Round trip: made on 2026-12-02 at mmp-lean commit f110bc9 by a fresh model instance, which read only a copy of `Boundedness.lean`, `Enc.lean`, `Cones.lean` and `Basic.lean` of `MinimalModel/Statements`, with every docstring and every comment removed.
- F5 in `records/fidelity.json`: no. A person must compare and sign, see `README.md`.

## The round trip

Lean reading: over an algebraically closed field of characteristic zero, for each finite set `I` of rational numbers in `[0, 1]` there is an `N > 0` such that for each normal variety `X` (integral, separated, of finite type) and each pair `(X, Δ)` (`K = div ω`, `Δ ≥ 0` a real Weil divisor, `K + Δ` in the real span of the Cartier divisors): if `X` is projective of topological Krull dimension `n`, `(X, Δ)` is klt (coefficients below 1, and each divisorial valuation has a positive log discrepancy), the coefficients of `Δ` are in `I ∪ {0}` and `K + Δ ∼_ℝ 0` (in the real span of the principal divisors), then `N (K + Δ)` is a principal integral divisor, that is `N (K + Δ)` is integral and `∼ 0`.

Literature: the round trip read the statement as the index conjecture for klt log Calabi-Yau pairs, as in Y. Xu, Some results about the index conjecture for log Calabi-Yau pairs, arXiv:1905.00297, Conjectures 1.4 (`B = 0`) and 1.5 (`B ≠ 0`), after Shokurov and Prokhorov-Shokurov. It is known in dimension at most 2, in dimension 3 for lc pairs with DCC rational coefficients (Xu, Theorem 1.13), and partly in dimension 4 (Xu for klt with `B ≠ 0`; J. Jiang and H. Liu, arXiv:2002.11928, for lc pairs that are not klt). E. Esser, B. Totaro and C. Wang, arXiv:2209.04597, give examples of large index. It is open in general.

Comparison: the finite set of rationals (the finite form; the DCC form is stronger and not stated), the condition that the nonzero coefficients are in `I` (by `insert 0`), the projective variety of dimension `n`, and the order of the quantifiers (`∀ I ∃ N ∀ (X, Δ)`, with `n` fixed outside) agree with the reading of the docstring. Caveats: (1) the statement is the klt form, weaker than the lc form; (2) `1 ∈ I` is allowed and harmless for klt pairs; (3) `K + Δ ∼_ℝ 0` in place of `K + Δ ≡ 0`, the same for klt pairs (Nakayama, Kawamata) and lc pairs (Gongyo); (4) the field is any algebraically closed field of characteristic zero.

Verdict: Matches with minor differences: the klt form with a finite set of rational coefficients (Xu, Conjectures 1.4 and 1.5), and `∼_ℝ` in place of `≡` in the hypothesis, which are the same for klt pairs.

The round trip found nothing trivial or vacuous. It checked that `LogDiscrepancyIs` is well defined, that the centres exist by properness so that klt is not vacuous, and that the sign conventions of the orders are right. `IsDivisorial` includes the valuations of the prime divisors of `X`, which is harmless. `IsProjective` asks ampleness over all the affine open sets, the empty one too, which is harmless. The hypotheses can be met: by `ℙ¹` with `½ (p₁ + p₂ + p₃ + p₄)`, and by an abelian variety with `Δ = 0`. `dim` is junk only for empty or infinite dimensional spaces, which cannot occur.

## The intended statement

The docstring at mmp-lean commit f110bc9. The model that wrote the round trip did not see it.

> S54, the index conjecture for klt log Calabi-Yau pairs in dimension `n` (Shokurov; the form of spec 03.9). Fix a finite set `I ⊆ [0, 1]` of rational numbers. There is a positive integer `N` with the following property. Let `(X, Δ)` be a projective klt pair of dimension `n` with the coefficients of `Δ` in `I`, such that `K + Δ ∼_ℝ 0`. Then `N (K + Δ)` is the divisor of a rational function, that is `N (K + Δ) ∼ 0`. So the index of `K + Δ` is at most `N`, and divides `N`. The coefficient of a prime divisor outside the support is `0`, so the statement adds `0` to `I`. It is known in low dimensions and open in general.

The Lean statement at mmp-lean commit f110bc9:

```lean
def IndexConj [IsAlgClosed k] [CharZero k] (n : ℕ) : Prop :=
  ∀ I : Set ℝ, I.Finite → I ⊆ Set.Icc 0 1 ∩ Set.range ((↑) : ℚ → ℝ) →
    ∃ N : ℕ, 0 < N ∧ ∀ (X : NormalVariety k) (P : Pair X), IsProjective X → X.dim = n →
      IsKlt P → P.Δ.CoeffsIn (insert 0 I) → RLinEquiv P.KΔ 0 →
        ∃ E : Divisor ℤ X, IsPrincipal E ∧ (N : ℝ) • P.KΔ = E.toReal
```

## Checklist for the person who compares

Compare the round trip with the docstring above and with the sources. Each item is a place where they could differ. Check each item, and write the answer next to it.

- [ ] Confirm with Xu, arXiv:1905.00297, Conjectures 1.4 and 1.5, that the klt form with a finite set of rational coefficients is the intended statement, and with the source the docstring names (the form of spec 03.9).
- [ ] Caveat (3): confirm that `K + Δ ∼_ℝ 0` is the same as `K + Δ ≡ 0` for projective klt pairs.
- [ ] Confirm the status the round trip gives: known in dimension at most 3 and partly in dimension 4.
- [ ] Check the shared conventions of `README.md` for this statement.

## Sign-off

When each item is checked and the round trip means the intended statement, record F5 with your name and the date of the comparison:

```
mmp fidelity set -content . -comparer "NAME|YYYY-MM-DD" MinimalModel.IndexConj F5=true
```
