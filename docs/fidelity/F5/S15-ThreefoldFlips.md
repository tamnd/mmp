# F5 round trip of S15 `ThreefoldFlips`

- Lean name: `MinimalModel.ThreefoldFlips`, in `MinimalModel/Statements/LowDim.lean` of tamnd/mmp-lean. It is S15, the existence of 3-fold klt flips.
- Round trip: made on 2026-12-02 at mmp-lean commit 02061a1 by a fresh model instance, which read only a copy of `MinimalModel/Statements/LowDim.lean` and `Basic.lean` of `MinimalModel/Statements`, with every docstring and every comment removed.
- F5 in `records/fidelity.json`: no. A person must compare and sign, see `README.md`.

## The round trip

Lean reading: over an algebraically closed field of characteristic zero, let `A` be a `PairModel` (a projective normal variety `X`, a canonical divisor `K`, an effective `ℝ`-divisor `Δ` with `K + Δ` `ℝ`-Cartier, and intersection data `I`) with `dim X = 3`, `X` `ℚ`-factorial (each Weil divisor has a positive multiple that is Cartier) and `(X, Δ)` klt. Let `Z` be a projective normal variety and `f : X → Z` a morphism over `k` that is a contraction (proper, with an `f`-ample divisor, and `f_* 𝒪_X = 𝒪_Z`), small (an isomorphism over a dense open and over a neighbourhood of the image of each prime divisor of `X`, so the exceptional locus has codimension at least two), extremal (it contracts a curve `C₀`, and each contracted curve has a class that is a positive multiple of `[C₀]`, so `ρ(X/Z) = 1`), with `-(K + Δ)` ample over `Z` (`ℝ`-linearly equivalent to a positive combination of `f`-ample Cartier divisors). Then there are a `PairModel` `B = (X⁺, K⁺, Δ⁺, I⁺)` and a morphism `g : X⁺ → Z` over `k` that is a small contraction with `K⁺ + Δ⁺` ample over `Z`, and with `Δ⁺` the strict transform of `Δ`: each prime divisor `Q` of `X⁺` has a prime divisor `P` of `X` with `f(P) = g(Q)` and the same coefficient. In particular `X⁺` is projective.

Literature: the round trip named the existence of 3-fold log flips of Shokurov, 3-fold log flips (Izv. 1992), Kollár et al., Flips and abundance for algebraic threefolds (Astérisque 211, 1992), Kollár and Mori (1998), Chapter 6 (it was not sure of the numbers, perhaps 6.13 to 6.15), Mori (JAMS 1988) for the terminal case with `Δ = 0`, and BCHM (2010), Corollary 1.4.1, in all dimensions: for a `ℚ`-factorial klt 3-fold pair and a flipping contraction `f : X → Z` (small, extremal with `ρ(X/Z) = 1`, `-(K + Δ)` `f`-ample), there is a small projective `g : X⁺ → Z` with `K_{X⁺} + Δ⁺` `g`-ample, `Δ⁺` the strict transform of `Δ`; usually with `X⁺` `ℚ`-factorial, `(X⁺, Δ⁺)` klt and `ρ(X⁺/Z) = 1`.

Comparison: the `ℚ`-factorial klt pair of dimension three, the flipping contraction and the flip agree. Caveats: (i) `X` and `Z` are projective, where the literature allows a quasi-projective `X` or a base; the statement is weaker, but the flip is local over `Z` and the projective case is the one of the program; (ii) the conclusion does not say that `X⁺` is `ℚ`-factorial, that `(X⁺, Δ⁺)` is klt or that `ρ(X⁺/Z) = 1`; these follow, since the flip is unique (it is `Proj` of the algebra `⊕ f_* 𝒪(m (K + Δ))`); (iii) `Δ⁺` is fixed by the images of the prime divisors in `Z`, which is the strict transform since `f` and `g` are small; (iv) `K⁺` is any canonical divisor of `X⁺`, which does not matter since ampleness is kept by `ℝ`-linear equivalence; (v) extremal means that the contracted curves are proportional, which for a projective `Z` is the contraction of an extremal ray. The hypotheses can be met, for example by Francia's flip.

Verdict: Faithful with caveats: the existence of 3-fold klt flips with `X` and `Z` projective, and without the `ℚ`-factoriality, the klt condition and `ρ = 1` of the flip in the conclusion, which follow since the flip is unique.

The round trip also listed definitions that it found suspicious, and said that none changes the meaning of the target: `PrimeDivisor` (coheight 1) and `Curve` (height 1) (`Basic.lean`) depend on the order on the points of a scheme, which it could not check from these files (see point 4 of the first round trip above: Mathlib settles it); `IntersectionData` (`Basic.lean`) is free on divisors that are not `ℝ`-Cartier; `IsKlt` and `LogDiscrepancyIs` (`Basic.lean`) quantify over each value of a relation, which has a unique value; `IsStrictTransform` (`Basic.lean`) fixes only the coefficients of `Δ⁺`, and does not say that `X⁺` is birational to `X`, which follows since `f` and `g` are small and birational over `Z`; `IsSmallHom` (`Basic.lean`) asks for an isomorphism over a neighbourhood of the image of each prime divisor, which is that the exceptional locus has codimension at least two; `NormalVariety.dim` matters only for the empty scheme.

## The intended statement

The docstring at mmp-lean commit 02061a1. The model that wrote the round trip did not see it.

> S15, the existence of 3-fold klt flips (Mori 1988; Shokurov; KM98 Chapter 6). Let `(X, Δ)` be a projective `ℚ`-factorial klt pair of dimension 3, and let `f : X → Z` be a flipping contraction to a projective variety `Z`: a small contraction of relative Picard number one with `-(K + Δ)` ample over `Z`. The base `Z` is projective, as the contraction of an extremal ray of a projective variety is. The flip `X⁺` is projective over `Z`, so this makes `X⁺` projective, as the model `B` must be. Then the flip `g : X⁺ → Z` exists. This is S30 in dimension 3, with the hypothesis of `ℚ`-factoriality of the source.

The Lean statement at mmp-lean commit 02061a1:

```lean
def ThreefoldFlips [IsAlgClosed k] [CharZero k] : Prop :=
  ∀ A : PairModel k, A.X.dim = 3 → IsQFactorial A.X → IsKlt A.P →
    ∀ (Z : NormalVariety k) (f : A.X.toScheme ⟶ Z.toScheme),
    f ≫ Z.str = A.X.str → IsProjective Z → IsContraction f → IsSmallHom f →
    IsExtremalContraction A.I f → IsRAmpleOver (-A.P.KΔ) f →
    ∃ (B : PairModel k) (g : B.X.toScheme ⟶ Z.toScheme), g ≫ Z.str = B.X.str ∧
      IsContraction g ∧ IsSmallHom g ∧ IsRAmpleOver B.P.KΔ g ∧ IsStrictTransform A B f g
```

## Checklist for the person who compares

Compare the round trip with the docstring above and with the sources. Each item is a place where they could differ. Check each item, and write the answer next to it.

- [ ] Confirm with Kollár and Mori (1998), Chapter 6, or Shokurov (1992) the form of the existence of 3-fold klt flips, and name the theorem.
- [ ] Caveat (i), which the docstring also names: `X` and `Z` are projective. Confirm that this is the case that the program uses.
- [ ] Caveat (ii): the conclusion does not ask that `X⁺` be `ℚ`-factorial or that `(X⁺, Δ⁺)` be klt. Confirm that these follow from the uniqueness of the flip, and that the statement means the flip of the literature.
- [ ] `IsStrictTransform` asks that each prime divisor of `X⁺` have one of `X` with the same image in `Z` and the same coefficient. Confirm that with `f` and `g` small this is that `Δ⁺` is the strict transform of `Δ`.
- [ ] `IsExtremalContraction` asks that the contracted curves have proportional classes. Confirm that with `Z` projective this is `ρ(X/Z) = 1`.
- [ ] Check the shared conventions of `README.md` for this statement.

## Sign-off

When each item is checked and the round trip means the intended statement, record F5 with your name and the date of the comparison:

```
mmp fidelity set -content . -comparer "NAME|YYYY-MM-DD" MinimalModel.ThreefoldFlips F5=true
```
