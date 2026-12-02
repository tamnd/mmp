# F5 round trip of S45 `GeneralizedAbundance`

- Lean name: `MinimalModel.GeneralizedAbundance`, in `MinimalModel/Statements/Abundance.lean` of tamnd/mmp-lean. It is S45, the generalised abundance conjecture of Lazić and Peternell in dimension `n`.
- Round trip: made on 2026-12-02 at mmp-lean commit fbe2dda by a fresh model instance, which read only a copy of `MinimalModel/Statements/Abundance.lean`, `BasicRelative.lean` and `Basic.lean` of `MinimalModel/Statements`, with every docstring and every comment removed.
- F5 in `records/fidelity.json`: no. A person must compare and sign, see `README.md`.

## The round trip

Lean reading: over an algebraically closed field of characteristic zero, let `X` be a projective normal variety of dimension `n`, `(X, Δ)` a pair (a canonical divisor `K = div(ω)` and an effective `ℝ`-divisor `Δ` with `K + Δ` `ℝ`-Cartier) and `I` intersection data on `X`. Suppose that `(X, Δ)` is klt (each coefficient of `Δ` below 1 and each log discrepancy of a divisorial valuation positive), that the coefficients of `Δ` are rational and that `K + Δ` is pseudo-effective (`K + Δ + ε A` big for each `ε > 0`, for an ample `A`). Then for each integral divisor `L` that is Cartier, with `L` and `K + Δ + L` nef against each curve, there are a `ℚ`-divisor `M`, an integer `m > 0` and a free integral divisor `E` (Cartier and base point free) with `m M = E` and `K + Δ + L` numerically equivalent to `M` (both `ℝ`-Cartier, with the same `I.dot` against each curve): `K + Δ + L` is numerically equivalent to a semiample `ℚ`-divisor.

Literature: the round trip read the statement as the Generalised Abundance Conjecture of V. Lazić and T. Peternell, On generalised abundance, I, Publ. RIMS 56 (2020), 353-389, arXiv:1808.00438, stated without a number in the introduction, and quoted it from the arXiv text: "Let (X, Δ) be a projective klt pair such that K_X + Δ is pseudoeffective and let L be a nef Cartier divisor on X. If K_X + Δ + L is nef, then there exists a semiample Q-divisor M such that K_X + Δ + L ≡ M." A pair in the paper has `Δ` a Weil `ℚ`-divisor with `K + Δ` `ℚ`-Cartier. It named the known cases: dimension 2 (Corollary C), dimension 3 with `ν(K + Δ) > 0` (Corollary D), the conditional Theorem B, `L = 0` (numerical abundance), `K + Δ ≡ 0` (the semiampleness conjecture) and `L` big (the base point free theorem), and said that the conjecture fails for lc pairs and when `K + Δ` is not pseudo-effective.

Comparison: the klt pair, the rational boundary, the pseudo-effective hypothesis, the nef Cartier divisor `L`, the nef hypothesis on `K + Δ + L` and the conclusion agree with the reading of the docstring. Caveats: (1) the dimension `n` is fixed, and the conjecture is the statement for each `n`; (2) `Δ` is a real divisor with rational coefficients and `K + Δ` `ℝ`-Cartier, which is the `ℚ`-pair of the paper, since an `ℝ`-Cartier `ℚ`-divisor is `ℚ`-Cartier; (3) the field is any algebraically closed field of characteristic zero in place of `ℂ`. It checked that the statement does not depend on `I`, since only `ℝ`-Cartier divisors occur, nor on the choice of `K`, since it is numerical.

Verdict: Matches with minor differences: the Generalised Abundance Conjecture of Lazić and Peternell in dimension `n`. None of the differences makes the statement stronger, weaker or vacuous.

The round trip also listed definitions that it found suspicious, and said that none changes the meaning of the target: `IntersectionData.dot` has junk values on the divisors that are not `ℝ`-Cartier, which do not occur here; the bound of the coefficients below 1 in `IsKlt` is redundant; `NormalVariety.dim` has a default value only for an empty or infinite-dimensional space; `IsDivisorial` uses the natural subtraction `dim - 1`, which matters only in dimension 0; `Curve` and `PrimeDivisor` depend on the order on the points (see the shared conventions).

## The intended statement

The docstring at mmp-lean commit fbe2dda. The model that wrote the round trip did not see it.

> S45, the generalised abundance conjecture in dimension `n` (Lazić and Peternell, On generalised abundance, I, Publ. RIMS 56 (2020), arXiv:1808.00438, the Generalised Abundance Conjecture of Section 1). Let `(X, Δ)` be a projective klt pair of dimension `n` with `Δ` a `ℚ`-divisor and `K + Δ` pseudo-effective. Let `L` be a nef Cartier divisor such that `K + Δ + L` is nef. Then `K + Δ + L` is numerically equivalent to a semiample `ℚ`-divisor `M`: some positive multiple `m M` is a free Cartier divisor. The source takes `Δ` with rational coefficients (the start of its Section 2), `L` Cartier and `M` a `ℚ`-divisor, and so does this statement. With `L = 0` this is the abundance conjecture for klt pairs, up to numerical equivalence. It is open for `n ≥ 3`.

The Lean statement at mmp-lean commit fbe2dda:

```lean
def GeneralizedAbundance [IsAlgClosed k] [CharZero k] (n : ℕ) : Prop :=
  ∀ A : PairModel k, A.X.dim = n → IsKlt A.P → A.P.IsRationalBoundary →
    IsPseudoEffective A.P.KΔ → ∀ L : Divisor ℤ A.X, IsCartier L → IsNef A.I L.toReal →
      IsNef A.I (A.P.KΔ + L.toReal) →
        ∃ (M : Divisor ℚ A.X) (m : ℕ) (E : Divisor ℤ A.X), 0 < m ∧ IsFree E ∧
          (m : ℝ) • M.ratToReal = E.toReal ∧ NumEquiv A.I (A.P.KΔ + L.toReal) M.ratToReal
```

## Checklist for the person who compares

Compare the round trip with the docstring above and with the sources. Each item is a place where they could differ. Check each item, and write the answer next to it.

- [ ] Confirm with Lazić and Peternell (Publ. RIMS 56 (2020), arXiv:1808.00438) the quoted form of the conjecture and the convention that `Δ` is a `ℚ`-divisor.
- [ ] Caveat (1): the dimension `n` is a parameter. Confirm that the statement for one `n` is the intended form.
- [ ] Confirm that the conjecture is open for `n ≥ 3`, as the docstring says, against the known cases that the round trip named.
- [ ] Check the shared conventions of `README.md` for this statement.

## Sign-off

When each item is checked and the round trip means the intended statement, record F5 with your name and the date of the comparison:

```
mmp fidelity set -content . -comparer "NAME|YYYY-MM-DD" MinimalModel.GeneralizedAbundance F5=true
```
