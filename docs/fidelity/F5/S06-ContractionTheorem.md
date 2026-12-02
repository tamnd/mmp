# F5 round trip of S06 `ContractionTheorem`

- Lean name: `MinimalModel.ContractionTheorem`, in `MinimalModel/Statements/Foundations.lean` of tamnd/mmp-lean. It is S06, the contraction theorem.
- Round trip: made on 2026-12-02 at mmp-lean commit 7673b88 by a fresh model instance, which read only a copy of `MinimalModel/Statements/Foundations.lean`, `Basic.lean`, `Curves.lean` and `Cohomology.lean` of `MinimalModel/Statements`, with every docstring and every comment removed.
- F5 in `records/fidelity.json`: no. A person must compare and sign, see `README.md`.

## The round trip

Lean reading: over an algebraically closed field of characteristic zero, let `A` be a `PairModel` (a projective normal variety `X`, a pair `(X, Δ)` with `Δ ≥ 0` an `ℝ`-divisor and `K + Δ` `ℝ`-Cartier, and intersection data `I`) with `(X, Δ)` klt, and let `F` be an extremal face of the closed cone of curves `NE(X)` (a sub-cone with the face property, not necessarily closed, possibly `{0}`) with `(K + Δ) · z < 0` for each nonzero `z` in `F`. Then there are a normal variety `Z` and a morphism `f : X → Z` such that: (a) `f` is the contraction of `F`: it is a morphism over `k`, `Z` is projective, `f` is projective with `𝒪_Z → f_* 𝒪_X` an isomorphism, and a curve `C` is mapped to a closed point if and only if its class is in `F`; (b) for each other `(Z', f')` with (a) there is an isomorphism `e : Z ≅ Z'` of schemes with `f ≫ e = f'`; (c) for each integral Cartier divisor `L` with `L · C = 0` for each curve `C` with class in `F`, each point `z` of `Z` has an open neighbourhood `V` with `L` principal on `f⁻¹ V`. Since `f_* 𝒪_X = 𝒪_Z`, (c) says that `𝒪_X(L) ≅ f^* L_Z` for a line bundle `L_Z` on `Z`.

Literature: the round trip named the contraction theorem, Kollár and Mori (1998), Theorem 3.7, parts (3) and (4), due to Kawamata and Shokurov, also Kawamata, Matsuda and Matsuki (1987), Theorem 3-2-1, and for `ℝ`-boundaries Fujino, Fundamental theorems for the log minimal model program, Publ. RIMS 47 (2011). It was not sure of the numbering of the parts of KM98 3.7, or whether KM98 takes `ℚ`-boundaries only.

Comparison: the klt pair, the negative extremal face, the contraction with `f_* 𝒪_X = 𝒪_Z` that contracts exactly the curves with class in `F`, and the descent of the line bundles agree. Caveats: (i) `Δ` has real coefficients, which is more general than KM98 if KM98 takes `ℚ`-boundaries; the round trip said that the real case is known, by a small change of `Δ`; (ii) the face need not be closed, and `F = {0}` is allowed, but a face of a closed convex cone in finite dimension is closed, and for `F = {0}` the identity is the contraction, so this agrees with KM98; (iii) the uniqueness is among the projective contractions over `k` onto projective normal varieties, and asks for an isomorphism `e` with `f ≫ e = f'`, not for a unique one, which is essentially the uniqueness of KM98; (iv) the clause on line bundles is phrased with Cartier divisors and local principality, which is equivalent on a normal `X` with `f_* 𝒪_X = 𝒪_Z`; (v) the relative form over a base (KM98 3.25) is not covered. The intersection data are fixed on `ℝ`-Cartier divisors, and the round trip found no vacuous hypothesis.

Verdict: Faithful with caveats: KM98 Theorem 3.7 (3) and (4) for projective klt pairs, with `ℝ`-boundaries, the face `{0}` allowed, and the absolute case only.

The round trip also listed definitions that it found suspicious, and said that none changes the meaning of the target: `PrimeDivisor` (coheight 1) and `Curve` (height 1) (`Basic.lean`) depend on the order on the points of a scheme, which it could not check from these files (see point 4 of the first round trip above: Mathlib settles it); `coneOfCurves` (`Basic.lean`) is right if `closure` is the topological closure for the product topology; `IntersectionData` (`Basic.lean`) is free on divisors that are not `ℝ`-Cartier; `ExtremalFace` (`Curves.lean`) allows a face that is not closed and `{0}` (caveat (ii)). It also remarked, on definitions that the target does not use, that `RationalityTheorem` bounds the denominator of `r / a`, which may be stronger than KM98 3.5 (see the round trip of S07), that `mld` (`Basic.lean`) is bottom when a log discrepancy is negative, and that `IsNefRel` and `IsNumTrivialRel` (`Curves.lean`) are vacuous on divisors that are not `ℝ`-Cartier.

## The intended statement

The docstring at mmp-lean commit 7673b88. The model that wrote the round trip did not see it.

> S06, the contraction theorem (KM98 Theorem 3.7, parts 3 and 4). Let `(X, Δ)` be a projective klt pair and `F` a `(K + Δ)`-negative extremal face of `NE(X)`. Then there is a morphism `cont_F : X → Z` over `k` onto a projective normal variety `Z` with `(cont_F)_* 𝒪_X = 𝒪_Z` that contracts a curve exactly when its class is in `F`. It is unique up to a unique isomorphism of `Z`. Each Cartier divisor `L` with `L · C = 0` for the curves `C` with class in `F` is trivial on the inverse image of an open neighbourhood of each point of `Z`. Because `(cont_F)_* 𝒪_X = 𝒪_Z`, this is the same as `𝒪_X(L) ≅ cont_F^* L_Z` for a line bundle `L_Z` on `Z`.

The Lean statement at mmp-lean commit 7673b88:

```lean
def ContractionTheorem [IsAlgClosed k] [CharZero k] : Prop :=
  ∀ A : PairModel k, IsKlt A.P → ∀ F : ExtremalFace A.I, F.IsNegative A.P.KΔR →
    ∃ (Z : NormalVariety k) (f : A.X.toScheme ⟶ Z.toScheme), IsContractionOfFace A F Z f ∧
      (∀ (Z' : NormalVariety k) (f' : A.X.toScheme ⟶ Z'.toScheme), IsContractionOfFace A F Z' f' →
        ∃ e : Z.toScheme ≅ Z'.toScheme, f ≫ e.hom = f') ∧
      ∀ L : Divisor ℤ A.X, IsCartier L →
        (∀ C : Curve A.X, A.I.curveClass C ∈ F.carrier → A.I.dot L.toReal C = 0) →
        ∀ z : Z.toScheme, ∃ V : Z.toScheme.Opens, z ∈ V ∧
          ∃ φ : FF A.X, IsDivOn L φ (f ⁻¹ᵁ V : Set A.X.toScheme)
```

## Checklist for the person who compares

Compare the round trip with the docstring above and with the sources. Each item is a place where they could differ. Check each item, and write the answer next to it.

- [ ] Confirm with KM98 Theorem 3.7 (3) and (4) the contraction, its properties, and the descent of a line bundle `L` with `L · C = 0` on `F`. If KM98 takes `ℚ`-boundaries, confirm the case of `ℝ`-boundaries (caveat (i)) with a source such as Fujino (2011).
- [ ] The docstring says that the contraction is unique up to a unique isomorphism of `Z`, and the statement asks only for an isomorphism `e` with `f ≫ e = f'`. Confirm that the uniqueness of `e` follows (since `f` is surjective), so that nothing is lost.
- [ ] The uniqueness compares only with contractions `f'` that are projective over `k` onto projective normal varieties (`IsContractionOfFace`). Confirm that this is the uniqueness of KM98.
- [ ] Caveat (ii): `ExtremalFace` does not ask that `F` be closed or nonzero. Confirm that each such face of `NE(X)` is an extremal face in the sense of KM98, and that the case `F = {0}` is harmless.
- [ ] Clause (c) is local principality of `L` on `f⁻¹ V` near each point of `Z`. Confirm that this is `L ≅ f^* L_Z` of KM98 3.7 (4), as the docstring says.
- [ ] Check the shared conventions of `README.md` for this statement.

## Sign-off

When each item is checked and the round trip means the intended statement, record F5 with your name and the date of the comparison:

```
mmp fidelity set -content . -comparer "NAME|YYYY-MM-DD" MinimalModel.ContractionTheorem F5=true
```
