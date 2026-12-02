# F5 round trip of S14 `SurfaceAbundance`

- Lean name: `MinimalModel.SurfaceAbundance`, in `MinimalModel/Statements/LowDim.lean` of tamnd/mmp-lean. It is S14, the abundance theorem for lc surface pairs.
- Round trip: made on 2026-12-02 at mmp-lean commit fbe2dda by a fresh model instance, which read only a copy of `MinimalModel/Statements/LowDim.lean` and `Basic.lean` of `MinimalModel/Statements`, with every docstring and every comment removed.
- F5 in `records/fidelity.json`: no. A person must compare and sign, see `README.md`.

## The round trip

Lean reading: over an algebraically closed field of characteristic zero, let `X` be a normal variety (an integral, separated scheme of finite type over `k` with integrally closed stalks) that is projective (proper over `k` with an integral Cartier divisor that is ample over `Spec k`), `(X, Δ)` a pair (a canonical divisor `K = div(ω)` of a rational top form and an effective `ℝ`-divisor `Δ` with `K + Δ` `ℝ`-Cartier) and `I` intersection data on `X` (a pairing of the `ℝ`-divisors with the curves, equal to the degree on the normalisation of the curve for an integral Cartier divisor and linear on the `ℝ`-Cartier divisors). If `dim X = 2`, `(X, Δ)` is lc (each coefficient of `Δ` at most 1 and each log discrepancy `1 + ord_v(ω) - Σ rᵢ ord_v(hᵢ)` of a divisorial valuation at least 0) and `K + Δ` is nef (`I.dot(K + Δ, C) ≥ 0` for each curve `C`), then `K + Δ` is semiample: `K + Δ ∼_ℝ Σ rᵢ Aᵢ` with `rᵢ ≥ 0` and integral divisors `Aᵢ` with a free positive multiple. There is no rationality hypothesis on `Δ`.

Literature: the round trip read the statement as the abundance theorem for lc surfaces, in O. Fujino, Minimal model theory for log surfaces, Publ. RIMS 48 (2012), 339-371, Theorem 1.1 with its section on abundance (it did not pin the number of the section): for a normal surface `X`, a boundary `ℝ`-divisor `Δ` with `K + Δ` `ℝ`-Cartier and a projective morphism `π : X → S`, if `(X, Δ)` is lc or `X` is `ℚ`-factorial and `K + Δ` is `π`-nef, then `K + Δ` is `π`-semiample. It also named H. Tanaka, Nagoya Math. J. 216 (2014), Theorem 1.1, for any algebraically closed field, and Fujita (J. Fac. Sci. Univ. Tokyo 30 (1984)) and Kollár et al. (Flips and abundance for algebraic threefolds, 1992) for `ℚ`-boundaries.

Comparison: the lc pair of dimension 2, the real boundary, the nef hypothesis and the conclusion agree with the reading of the docstring. Caveats: (1) the statement is absolute, the case `S = Spec k` of the projective morphism of Fujino; (2) only the lc branch is stated, not the branch "`X` `ℚ`-factorial with any boundary"; (3) the field is any algebraically closed field of characteristic zero in place of `ℂ`, which is equivalent by the Lefschetz principle and weaker than Tanaka. The round trip checked that `IsNef` is the usual nefness, since `I.dot` is fixed on the `ℝ`-Cartier divisor `K + Δ` by its value on the integral Cartier divisors and linearity, and that `IsSemiample` is the usual `ℝ`-semiampleness.

Verdict: Matches with minor differences: the absolute abundance theorem for projective lc surface pairs with a real boundary in characteristic zero, a special case of Fujino (2012). The differences only narrow the statement.

The round trip also listed definitions that it found suspicious, and said that none changes the meaning of the target: `IntersectionData.dot` has junk values on the divisors that are not `ℝ`-Cartier, which do not occur here, and the existence of intersection data matters only for non-vacuity; `Curve` (`height = 1`) and `PrimeDivisor` (`coheight = 1`) depend on the order on the points, which is harmless in dimension 2 (see the shared conventions); `IsLc` is vacuous for a valuation without a centre or a local representation, which cannot happen on a proper `X` with `K + Δ` `ℝ`-Cartier; `Place.degree` is an `sSup` over `ℕ`, which is 1 over an algebraically closed field; `NormalVariety.dim` has a default value only for an empty or infinite-dimensional space; `IsSemiample` allows the empty sum, `D ∼_ℝ 0`, which is right.

## The intended statement

The docstring at mmp-lean commit fbe2dda. The model that wrote the round trip did not see it.

> S14, abundance for lc surface pairs (Fujino, Minimal model theory for log surfaces, Publ. RIMS 48 (2012), Theorem 8.1). Let `(X, Δ)` be a projective lc pair of dimension 2 with a boundary `Δ` with real coefficients. If `K + Δ` is nef, then it is semiample. This is `Abundance 2` of family E, written out so that this file does not depend on family E.

The Lean statement at mmp-lean commit fbe2dda:

```lean
def SurfaceAbundance [IsAlgClosed k] [CharZero k] : Prop :=
  ∀ A : PairModel k, A.X.dim = 2 → IsLc A.P → IsNef A.I A.P.KΔ → IsSemiample A.P.KΔ
```

## Checklist for the person who compares

Compare the round trip with the docstring above and with the sources. Each item is a place where they could differ. Check each item, and write the answer next to it.

- [ ] Confirm with Fujino (Publ. RIMS 48 (2012)) the number of the theorem: the docstring cites Theorem 8.1, the round trip named Theorem 1.1 and a section on abundance.
- [ ] Caveats (1) and (2): the statement is absolute and has only the lc branch. Confirm that these special cases of the theorem of Fujino are the intended ones.
- [ ] Caveat (3): the field is any algebraically closed field of characteristic zero. Confirm that the source over `ℂ` is equivalent to it.
- [ ] Check the shared conventions of `README.md` for this statement.

## Sign-off

When each item is checked and the round trip means the intended statement, record F5 with your name and the date of the comparison:

```
mmp fidelity set -content . -comparer "NAME|YYYY-MM-DD" MinimalModel.SurfaceAbundance F5=true
```
