# F5 round trip of S17 `ThreefoldAbundance`

- Lean name: `MinimalModel.ThreefoldAbundance`, in `MinimalModel/Statements/LowDim.lean` of tamnd/mmp-lean. It is S17, the abundance theorem for lc pairs of dimension 3.
- Round trip: made on 2026-12-02 at mmp-lean commit fbe2dda by a fresh model instance, which read only a copy of `MinimalModel/Statements/LowDim.lean` and `Basic.lean` of `MinimalModel/Statements`, with every docstring and every comment removed.
- F5 in `records/fidelity.json`: no. A person must compare and sign, see `README.md`.

## The round trip

Lean reading: over an algebraically closed field of characteristic zero, let `X` be a projective normal variety, `(X, Δ)` a pair (a canonical divisor `K = div(ω)` and an effective `ℝ`-divisor `Δ` with `K + Δ` `ℝ`-Cartier) and `I` intersection data on `X`. If `dim X = 3`, `(X, Δ)` is lc (each coefficient of `Δ` at most 1 and each log discrepancy of a divisorial valuation at least 0), each coefficient of `Δ` is rational and `K + Δ` is nef against each curve, then `K + Δ` is semiample: `K + Δ ∼_ℝ Σ rᵢ Aᵢ` with `rᵢ ≥ 0` real and integral divisors `Aᵢ` with a positive multiple that is Cartier and base point free.

Literature: the round trip read the statement as the log abundance theorem for threefolds of S. Keel, K. Matsuki and J. McKernan, Log abundance theorem for threefolds, Duke Math. J. 75 (1994), 99-119, main theorem (it thought it is Theorem 1.1 but could not check), with corrections in Duke Math. J. 122 (2004): for a projective lc threefold `(X, Δ)` over `ℂ` with `Δ` a `ℚ`-divisor and `K + Δ` nef, `K + Δ` is semiample. It gave the history: Kawamata (Invent. Math. 79 (1985)) for the big case and `κ = ν`, Miyaoka (Compositio Math. 68 (1988), Math. Ann. 281 (1988)), Kawamata, Abundance theorem for minimal threefolds (Invent. Math. 108 (1992)) for the case without boundary, Kollár et al., Astérisque 211 (1992), Chapters 9-15, for the klt and dlt case, and Keel, Matsuki and McKernan for the lc case.

Comparison: the lc pair of dimension 3, the rational boundary, the nef hypothesis and the conclusion agree with the reading of the docstring. Caveats: (1) the field is any algebraically closed field of characteristic zero in place of `ℂ`, which is equivalent by the Lefschetz principle; (2) the conclusion is `ℝ`-semiampleness, which for a `ℚ`-Cartier `ℚ`-divisor is equivalent to "`m(K + Δ)` is base point free for some `m > 0`", since the linear system for the weights has rational coefficients and so a rational solution; (3) the bound of the coefficients by 1 in `IsLc` is redundant, since the prime divisors of `X` are divisorial valuations. It checked that the nef hypothesis is the usual one, since `I.dot` is fixed on `K + Δ`.

Verdict: Matches with minor differences: the log abundance theorem of Keel, Matsuki and McKernan for projective lc threefolds with a rational boundary. The differences are cosmetic.

The round trip also listed definitions that it found suspicious: `PrimeDivisor` (`coheight = 1`) and `Curve` (`height = 1`) are right only if the order on the points of the scheme puts the closed points at the bottom; with the opposite order the prime divisors of a threefold would be curves, and it could not check the order without Mathlib (see the shared conventions, which settle it); `IntersectionData` is data, with junk values on the divisors that are not `ℝ`-Cartier, which do not occur here; `Place.degree` is 1 over an algebraically closed field; `NormalVariety.dim` has a default value only for an empty or infinite-dimensional space.

## The intended statement

The docstring at mmp-lean commit fbe2dda. The model that wrote the round trip did not see it.

> S17, abundance for lc 3-folds (Miyaoka 1988 and Kawamata 1992 for terminal 3-folds; Keel, Matsuki and McKernan, Log abundance theorem for threefolds, Duke Math. J. 75 (1994), Theorem 1.1, for lc pairs). Let `(X, Δ)` be a projective lc pair of dimension 3 with a boundary `Δ` with rational coefficients. If `K + Δ` is nef, then it is semiample. The source states the theorem for `ℚ`-divisors, so the statement asks that the coefficients are rational. The case of real coefficients follows by the usual reduction to rational boundaries (Shokurov polytopes), which is not part of the source.

The Lean statement at mmp-lean commit fbe2dda:

```lean
def ThreefoldAbundance [IsAlgClosed k] [CharZero k] : Prop :=
  ∀ A : PairModel k, A.X.dim = 3 → IsLc A.P → A.P.IsRationalBoundary → IsNef A.I A.P.KΔ →
    IsSemiample A.P.KΔ
```

## Checklist for the person who compares

Compare the round trip with the docstring above and with the sources. Each item is a place where they could differ. Check each item, and write the answer next to it.

- [ ] Confirm with Keel, Matsuki and McKernan (Duke Math. J. 75 (1994)) the number of the theorem (the docstring cites Theorem 1.1) and that the source asks for a `ℚ`-boundary.
- [ ] Caveat (2): the conclusion is `ℝ`-semiampleness. Confirm that for a rational boundary it is equivalent to the semiampleness of the source.
- [ ] Confirm the order on the points of the scheme with the shared conventions, which the round trip flagged for `PrimeDivisor` and `Curve` in dimension 3.
- [ ] Check the shared conventions of `README.md` for this statement.

## Sign-off

When each item is checked and the round trip means the intended statement, record F5 with your name and the date of the comparison:

```
mmp fidelity set -content . -comparer "NAME|YYYY-MM-DD" MinimalModel.ThreefoldAbundance F5=true
```
