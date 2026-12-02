# F5 round trip of S07 `RationalityTheorem`

- Lean name: `MinimalModel.RationalityTheorem`, in `MinimalModel/Statements/Foundations.lean` of tamnd/mmp-lean. It is S07, the rationality theorem.
- Round trip: made on 2026-12-02 at mmp-lean commit 7673b88 by a fresh model instance, which read only a copy of `MinimalModel/Statements/Foundations.lean`, `Basic.lean`, `Curves.lean` and `Cohomology.lean` of `MinimalModel/Statements`, with every docstring and every comment removed.
- F5 in `records/fidelity.json`: no. A person must compare and sign, see `README.md`.

## The round trip

Lean reading: over an algebraically closed field of characteristic zero, let `A` be a `PairModel`: a projective normal variety `X`, a pair `(X, Δ)` with `K` the divisor of a rational top form, `Δ ≥ 0` an `ℝ`-divisor and `K + Δ` `ℝ`-Cartier, and intersection data `I`, which are the intersection numbers on Cartier divisors and are linear. Assume that `(X, Δ)` is klt, that `K + Δ` is not nef (some curve `C` has `(K + Δ) · C < 0`), that `a > 0` is a natural number with `a (K + Δ)` equal to an integral Cartier divisor, and that `H` is an integral Cartier divisor that is ample over `Spec k` in the sense of EGA (each point lies in an affine `X_s` for a section `s` of some `mH`). Let `r` be the nef threshold `sSup {t ≥ 0 : H + t (K + Δ) nef}`. Then `r / a = u / v` for natural numbers `u` and `v` with `0 < v ≤ a (dim X + 1)`. So `r / a` is a nonnegative rational whose reduced denominator is at most `a (dim X + 1)`.

Literature: the round trip named the rationality theorem of Kawamata, The cone of curves of algebraic varieties, Ann. of Math. 119 (1984), in the form of Kollár and Mori (1998), Theorem 3.5, and Kawamata, Matsuda and Matsuki (1987), Theorem 4-1-1. As it recalled KM98 3.5: `H` a nef and big Cartier divisor, `r = max {t : H + t (K + Δ) nef}`, and `r = u / v` with `0 < v ≤ a (dim X + 1)`. It was not sure whether KM98 bounds the denominator of `r` or of `r / a`, or whether KM98 takes `H` nef and big or ample.

Comparison: the klt pair, the Cartier index `a`, the hypothesis that `K + Δ` is not nef, the nef threshold and the bound `a (dim X + 1)` agree. Caveats: (i) `H` is ample, where KM98 (as the round trip recalled it) allows `H` nef and big, so the statement is a special case; (ii) the bound is on the denominator of `r / a`, where the round trip recalled a bound on the denominator of `r`; the form of the statement implies that form, since `r = a u / v`, but not the other way, so it is stronger; the round trip sketched why it still holds by the standard proof (with `r = u / v` reduced and `g = gcd(u, a)`, the count of the lines gives `v ≤ g (dim X + 1)`, so the reduced denominator `a v / g` of `r / a` is at most `a (dim X + 1)`), and `ℙⁿ` with `a = 2` reaches the bound; (iii) `u` is a natural number, which is harmless since `r > 0`. The `sSup` is the maximum: the set contains `0` since `H` is ample, is bounded since `K + Δ` is not nef, and is closed. The hypothesis on `a` makes `Δ` a `ℚ`-divisor, as in KM98.

Verdict: Faithful with caveats: KM98 Theorem 3.5 with `H` ample, and with the bound on the denominator of `r / a`, which may be stronger than the form in KM98 but follows from the standard proof.

The round trip also listed definitions that it found suspicious, and said that none changes the meaning of the target: `PrimeDivisor` (coheight 1) and `Curve` (height 1) (`Basic.lean`) depend on the order on the points of a scheme, which it could not check from these files (see point 4 of the first round trip above: Mathlib settles it); `IntersectionData` (`Basic.lean`) is data over which the statement quantifies, but it is fixed on `ℝ`-Cartier divisors; `IsKlt` has a redundant bound on the coefficients; `Place.degree` is one over an algebraically closed field; `Divisor.roundDown m D` is `⌊m D⌋`, and `lct`, `iitakaDim`, `numericalDim` and `scalingThreshold` give junk values on degenerate sets, but the target does not use them.

## The intended statement

The docstring at mmp-lean commit 7673b88. The model that wrote the round trip did not see it.

> S07, the rationality theorem (KM98 Theorem 3.5). Let `(X, Δ)` be a projective klt pair such that `K + Δ` is not nef. Let `a > 0` be an integer such that `a (K + Δ)` is Cartier, and let `H` be an ample Cartier divisor. Let `r` be the nef threshold, the largest `t` such that `H + t (K + Δ)` is nef. Then `r / a = u / v` for natural numbers `u` and `v` with `0 < v ≤ a (dim X + 1)`. This statement takes `H` ample, as the node of the map does. The `reader` role compares the hypothesis on `H` with KM98 before F5.

The Lean statement at mmp-lean commit 7673b88:

```lean
def RationalityTheorem [IsAlgClosed k] [CharZero k] : Prop :=
  ∀ A : PairModel k, IsKlt A.P → ¬ IsNef A.I A.P.KΔ → ∀ a : ℕ, 0 < a →
    (∃ E : Divisor ℤ A.X, IsCartier E ∧ (a : ℝ) • A.P.KΔ = E.toReal) →
    ∀ H : Divisor ℤ A.X, IsRelAmple H A.X.str →
      ∃ u v : ℕ, 0 < v ∧ v ≤ a * (A.X.dim + 1) ∧
        nefThreshold A.I H.toReal A.P.KΔ / a = (u : ℝ) / v
```

## Checklist for the person who compares

Compare the round trip with the docstring above and with the sources. Each item is a place where they could differ. Check each item, and write the answer next to it.

- [ ] Caveat (i), which the docstring also names: the statement takes `H` ample. Compare with the hypothesis on `H` in KM98 Theorem 3.5, and confirm that the ample case is the one that the cone and contraction theorems use.
- [ ] Caveat (ii): the statement bounds the denominator of `r / a`. Confirm with KM98 Theorem 3.5 whether it bounds `r`, `a r` or `r / a`. If KM98 bounds `r`, confirm that the form of the statement still follows from the proof (the argument of the round trip above), or say that the statement must change.
- [ ] `nefThreshold` is `sSup {t ≥ 0 : H + t (K + Δ) nef}`. Confirm that under the hypotheses this set is not empty and is bounded, so that it is the maximum of KM98.
- [ ] `a` is any natural number with `a (K + Δ)` Cartier, not the least one. Confirm that KM98 3.5 allows this.
- [ ] Check the shared conventions of `README.md` for this statement.

## Sign-off

When each item is checked and the round trip means the intended statement, record F5 with your name and the date of the comparison:

```
mmp fidelity set -content . -comparer "NAME|YYYY-MM-DD" MinimalModel.RationalityTheorem F5=true
```
