# F5 round trip of S26 `LcFlips`

- Lean name: `MinimalModel.LcFlips`, in `MinimalModel/Statements/Termination.lean` of tamnd/mmp-lean. It is S26, the existence of lc flips.
- Round trip: made on 2026-12-02 at mmp-lean commit d278229 by a fresh model instance, which read only a copy of `MinimalModel/Statements/Termination.lean` and `Basic.lean` of `MinimalModel/Statements`, with every docstring and every comment removed.
- F5 in `records/fidelity.json`: no. A person must compare and sign, see `README.md`.

## The round trip

Lean reading: over an algebraically closed field of characteristic zero, let `A` be a projective `PairModel` (a normal variety `X`, a canonical divisor `K = div(ω)`, an effective `ℝ`-divisor `Δ` with `K + Δ` `ℝ`-Cartier, and intersection data) with `(X, Δ)` lc (each coefficient of `Δ` at most one and each log discrepancy over a divisorial valuation at least zero). Let `f : X → Z` be a morphism over `k` to a projective normal variety `Z` that is a contraction (projective with `f_* O_X = O_Z`), small (an isomorphism over a nonempty open set and over a neighbourhood of the image of each prime divisor of `X`), extremal (it contracts a curve, and each contracted curve is numerically a positive multiple of it), with `-(K + Δ)` ample over `Z`. Then there are a projective `PairModel` `B = (X⁺, Δ⁺)` and a morphism `g : X⁺ → Z` over `k` that is a small contraction with `K + Δ⁺` ample over `Z`, where `Δ⁺` is the strict transform of `Δ`: each prime divisor of `X⁺` has a prime divisor of `X` with the same image in `Z` and the same coefficient. So each lc flipping contraction of a projective lc pair has a flip.

Literature: the round trip named the existence of lc flips, a conjecture of Shokurov, proved by Birkar, Existence of log canonical flips and a special LMMP, Publ. Math. IHÉS 115 (2012), Corollary 1.2 (it believed), and by Hacon and Xu, Existence of log canonical closures, Invent. Math. 192 (2013), Corollary 1.2 or 1.3 (it was not sure of the number), after reductions of Fujino.

Comparison: the lc pair, the flipping contraction and the existence of the flip agree. Caveats: (1) `X` and `Z` are both projective, where the literature works with `X` quasi-projective or projective over a base; a special case, which is still the core content, and the hypothesis that `Z` is projective is redundant for a contraction of a projective `X`; (2) the extremality is "the contracted curves span one numerical ray", which agrees with relative Picard number one for a projective contraction; (3) `ℝ`-boundaries are allowed, where Birkar's abstract is for `ℚ`-divisors; the `ℝ` case follows by a perturbation in the Shokurov polytope; (4) the conclusion does not ask that `(X⁺, Δ⁺)` be lc or that the flip be unique, which follow; the strict transform goes one way, which is enough since `f` and `g` are small; (5) the trivial witnesses are blocked: `X⁺ = Z` with `g` the identity fails since `K_Z + f_* Δ` is not `ℝ`-Cartier, and `B = A` with `g = f` fails since no divisor is ample and anti-ample over `Z` when a curve is contracted; (6) "ample over `Z`" uses a global `ℝ`-linear equivalence, and lc is defined with valuations, both equivalent in characteristic zero.

Verdict: Faithful with caveats: the projective case (`X` and `Z` projective) of the theorem of Birkar and of Hacon and Xu on lc flips, with `ℝ`-boundaries and with the extremal ray written as "the contracted curves are numerically proportional".

The round trip also listed definitions that it found suspicious, and said that none changes the meaning of the target under the expected conventions: `IntersectionData` is a field of `PairModel`, and a missing one would make the conclusion fail for a missing `B`, but it read `IsIntersectionNumber` by hand and found it right; `Curve` (height 1) and `PrimeDivisor` (coheight 1) depend on the order on the points of a scheme, which it could not check from these files (see point 4 of the first round trip above: Mathlib settles it); `LogDiscrepancyIs` is existential, and the local presentations exist since `K + Δ` is `ℝ`-Cartier; `IsExtremalContraction` and the small condition force a contracted curve; the lc property and the intersection data of `B` are not constrained, which is harmless by caveat (4).

## The intended statement

The docstring at mmp-lean commit d278229. The model that wrote the round trip did not see it.

> S26, the existence of lc flips (Birkar 2012; Hacon and Xu 2013). Let `(X, Δ)` be a projective lc pair, and let `f : X → Z` be a flipping contraction to a projective variety `Z`: a small contraction of relative Picard number one with `-(K + Δ)` ample over `Z`. The base `Z` is projective, as the contraction of an extremal ray of a projective variety is. The flip `X⁺` is projective over `Z`, so this makes `X⁺` projective, as the model `B` must be. Then the flip `g : X⁺ → Z` exists. This is S30 for lc pairs.

The Lean statement at mmp-lean commit d278229:

```lean
def LcFlips [IsAlgClosed k] [CharZero k] : Prop :=
  ∀ A : PairModel k, IsLc A.P → ∀ (Z : NormalVariety k) (f : A.X.toScheme ⟶ Z.toScheme),
    f ≫ Z.str = A.X.str → IsProjective Z → IsContraction f → IsSmallHom f →
    IsExtremalContraction A.I f → IsRAmpleOver (-A.P.KΔ) f →
    ∃ (B : PairModel k) (g : B.X.toScheme ⟶ Z.toScheme), g ≫ Z.str = B.X.str ∧
      IsContraction g ∧ IsSmallHom g ∧ IsRAmpleOver B.P.KΔ g ∧ IsStrictTransform A B f g
```

## Checklist for the person who compares

Compare the round trip with the docstring above and with the sources. Each item is a place where they could differ. Check each item, and write the answer next to it.

- [ ] Confirm with Birkar (Publ. Math. IHÉS 115, 2012) and Hacon and Xu (Invent. Math. 192, 2013) the theorem that the docstring names, and its number.
- [ ] Caveat (1): `X` and `Z` are projective. Confirm that this case is what the docstring means and that it follows from the source.
- [ ] Caveat (3): `Δ` has real coefficients. Confirm that the source, or a standard perturbation, covers `ℝ`-boundaries.
- [ ] `IsSmallHom` and `IsExtremalContraction` (`Basic.lean`): confirm that they give a flipping contraction of the source (small, relative Picard number one).
- [ ] Check the shared conventions of `README.md` for this statement.

## Sign-off

When each item is checked and the round trip means the intended statement, record F5 with your name and the date of the comparison:

```
mmp fidelity set -content . -comparer "NAME|YYYY-MM-DD" MinimalModel.LcFlips F5=true
```
