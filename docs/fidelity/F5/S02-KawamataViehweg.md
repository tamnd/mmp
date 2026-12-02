# F5 round trip of S02 `KawamataViehweg`

- Lean name: `MinimalModel.KawamataViehweg`, in `MinimalModel/Statements/Foundations.lean` of tamnd/mmp-lean. It is S02, Kawamata-Viehweg vanishing.
- Round trip: made on 2026-12-02 at mmp-lean commit 7673b88 by a fresh model instance, which read only a copy of `MinimalModel/Statements/Foundations.lean`, `Basic.lean`, `Curves.lean` and `Cohomology.lean` of `MinimalModel/Statements`, with every docstring and every comment removed.
- F5 in `records/fidelity.json`: no. A person must compare and sign, see `README.md`.

## The round trip

Lean reading: over an algebraically closed field of characteristic zero, let `X` be a normal variety and `(X, Δ)` a klt pair with `Δ` a `ℚ`-divisor. Let `U` be any scheme locally of finite type over `k` (not necessarily separated or quasi-compact) and `π : X → U` a morphism over `k` that is projective: proper, with an integral Cartier divisor that is ample over each affine open of `U`. Let `N` be a `ℚ`-Cartier Weil divisor and `M` a `ℚ`-Cartier `ℚ`-divisor that is `π`-nef (`M · C ≥ 0` for each curve that `π` maps to a closed point) and `π`-big (`M` is `ℝ`-linearly equivalent on `X` to a positive combination of `π`-ample Cartier divisors plus an effective divisor), with `N - (K + Δ) - M` numerically trivial on the curves that `π` contracts. Then `H^i(π⁻¹ W, 𝒪_X(N)) = 0` for each affine open `W` of `U` and each `i > 0`, where `𝒪_X(N)` is the sheaf of rational functions `φ` with `div φ + N ≥ 0` and `H^i` is the sheaf cohomology of Mathlib. Since `𝒪_X(N)` is quasi-coherent and `π` is proper, this is `R^i π_* 𝒪_X(N) = 0` for `i > 0`.

Literature: the round trip named the relative Kawamata-Viehweg vanishing theorem for klt pairs, Kollár and Mori, Birational geometry of algebraic varieties (1998), Theorem 2.70, and Kawamata, Matsuda and Matsuki, Introduction to the minimal model problem (1987), Theorem 1-2-5. It was not sure whether KM98 2.70 takes `f` proper or projective, or `Δ` with rational or real coefficients.

Comparison: the klt pair, the `ℚ`-Cartier Weil divisor `N`, the condition `N ≡_π K + Δ + M` and the vanishing of the higher direct images agree. Caveats: (i) `π` is projective, so if KM98 allows a proper `f` the statement is a special case, which is the case that the program uses; (ii) `π`-big is an `ℝ`-linear equivalence on all of `X`, not over `U` and not on the generic fibre, so the hypothesis is stronger than the relative notion for a base that is not affine; the statement can be applied over each affine open `W` of `U`, since `π⁻¹ W` is again a normal variety, so in substance nothing is lost; (iii) the base `U` is any `k`-scheme locally of finite type, which is more general, and the statement is local on `U`. The klt condition over all divisorial valuations is equivalent to the one over log resolutions in characteristic zero, and the relative nef and numerically trivial conditions are not vacuous, since each divisor in them is `ℝ`-Cartier and the contracted curves are complete.

Verdict: Faithful with caveats: relative Kawamata-Viehweg vanishing for klt pairs with a rational boundary, for a projective morphism, with `π`-big as an absolute `ℝ`-linear equivalence.

The round trip also listed definitions that it found suspicious, and said that none changes the meaning under the hypotheses of the statement: `IsBigRel` (`Curves.lean`) uses `ℝ`-linear equivalence on `X` and not over `U` (caveat (ii)); `IsNefRel`, `IsNumTrivialRel` and `IsRIntersectionNumber` (`Curves.lean`) quantify over the representations of the intersection number, which would be vacuous for a divisor that is not `ℝ`-Cartier, but every divisor here is `ℝ`-Cartier; `PrimeDivisor` (coheight 1) and `Curve` (height 1) (`Basic.lean`) depend on the order on the points of a scheme, which it could not check from these files (see point 4 of the first round trip above: Mathlib settles it); `IsKlt` (`Basic.lean`) also covers the valuations of the prime divisors of `X`, which is redundant with the bound on the coefficients; `Place.degree` (`Basic.lean`) is one over an algebraically closed field. It also remarked that `RationalityTheorem`, which is not the target, bounds the denominator of `r / a` and not of `r`; see the round trip of S07.

## The intended statement

The docstring at mmp-lean commit 7673b88. The model that wrote the round trip did not see it.

> S02, Kawamata-Viehweg vanishing (KM98 Theorem 2.70). Let `(X, Δ)` be a klt pair with `Δ` a `ℚ`-divisor, and `π : X → U` a projective morphism to a scheme `U` of finite type over `k`. Let `N` be a `ℚ`-Cartier Weil divisor and `M` a `ℚ`-Cartier `ℚ`-divisor that is `π`-nef and `π`-big, with `N ≡_π K + Δ + M`. Then `R^i π_* 𝒪_X(N) = 0` for each `i > 0`. The relative notions are the ones of `Curves.lean`: they use the curves that `π` contracts, which are complete. The higher direct images are the ones of `Cohomology.lean`. A `π`-big divisor here is an `f`-ample divisor plus an effective one, which needs `π` projective.

The Lean statement at mmp-lean commit 7673b88:

```lean
def KawamataViehweg [IsAlgClosed k] [CharZero k] : Prop :=
  ∀ (X : NormalVariety k) (P : Pair X), IsKlt P → P.IsRationalBoundary →
    ∀ (U : Scheme.{u}) (g : U ⟶ Spec (CommRingCat.of k)) (π : X.toScheme ⟶ U),
      LocallyOfFiniteType g → π ≫ g = X.str → IsProjectiveHom (X := X) π →
      ∀ N : Divisor ℤ X, IsQCartier N.toRat → ∀ M : Divisor ℚ X, IsQCartier M →
        IsNefRel M.ratToReal π → IsBigRel M.ratToReal π →
        IsNumTrivialRel (N.toReal - P.KΔ - M.ratToReal) π → HigherDirectImagesVanish N π
```

## Checklist for the person who compares

Compare the round trip with the docstring above and with the sources. Each item is a place where they could differ. Check each item, and write the answer next to it.

- [ ] Confirm with KM98 Theorem 2.70 that it takes a klt pair with `Δ` a `ℚ`-divisor, a `ℚ`-Cartier Weil divisor `N`, and `M` a `ℚ`-Cartier `ℚ`-divisor that is nef and big over the base with `N ≡ K + Δ + M` over the base.
- [ ] Caveat (i): the statement takes `π` projective, as the docstring says ("which needs `π` projective"). If KM98 2.70 is for a proper morphism, confirm that the projective case is the one the program uses.
- [ ] Caveat (ii): `IsBigRel` asks that `M` be `ℝ`-linearly equivalent on `X` to a `π`-ample divisor plus an effective one. Confirm that this is KM98's `f`-big when the base is affine, and that the statement over each affine open of `U` gives the general case.
- [ ] The base `U` is any scheme locally of finite type over `k`, and `π` need not be surjective. Confirm that this is not weaker than KM98 2.70.
- [ ] `HigherDirectImagesVanish N π` is the vanishing of `H^i(π⁻¹ W, 𝒪_X(N))` for `i > 0` and each affine open `W` of `U` (`Cohomology.lean`). Confirm that this is `R^i π_* 𝒪_X(N) = 0`.
- [ ] Check the shared conventions of `README.md` for this statement.

## Sign-off

When each item is checked and the round trip means the intended statement, record F5 with your name and the date of the comparison:

```
mmp fidelity set -content . -comparer "NAME|YYYY-MM-DD" MinimalModel.KawamataViehweg F5=true
```
