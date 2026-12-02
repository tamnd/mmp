# F5 round trip of `ToricFlipExists`

- Lean name: `MinimalModel.Toric.ToricFlipExists`, in `MinimalModel/Statements/ToricFlip.lean` of tamnd/mmp-lean. It is the existence of toric flips.
- Round trip: made on 2026-12-02 at mmp-lean commit c37fa4d by a fresh model instance, which read only a copy of `MinimalModel/Statements/Toric.lean`, `ToricFlip.lean`, `ToricMMP.lean` and `MinimalModel/Toric/Fan.lean`, `Wall.lean`, `Cone.lean`, `Divisor.lean`, `Program.lean` with every docstring and every comment removed.
- F5 in `records/fidelity.json`: no. A person must compare and sign, see `README.md`.

## The round trip

Lean reading: Take F complete and simplicial, a wall W, and a ray R = R≥0·c (c ≠ 0) in R^{rays}. Assume: R is a face of the cone spanned by the wall vectors (`V.degree D_ρ`) over ρ; W's vector lies in R; two distinct rays k ≠ k' have negative degree on W; D is any real divisor with `W.degree D` < 0. The conclusion is that there exists B with `IsToricStep ⟨F, D⟩ B` and `B.F.rays = F.rays`. Unfolded, that means some projective fan G is a coarsening of F with relative Picard number 1 and -D ample over G, and B is a simplicial fan refining G, with the same rays as G (hence as F), B.D ample over G, and B.D the strict transform of D.

Literature: Existence of toric flips for a small D-negative extremal ray (Reid 1983 §3, CLS Thm 15.3.13, Fujino and Sato, Matsuki Ch. 14). Having two negative D_ρ·R is Reid's α ≥ 2, the small case.

Comparison: 1. Main weakness: the conclusion does not tie G to R. Any small D-negative extremal contraction with a flip satisfies it, so the flip of R itself is never asserted. 2. Projectivity is not assumed explicitly, but it is forced: a half-line face exists only if the curve cone has no lineality, which gives a divisor positive on every wall, hence ample. So there is no false case for non-projective fans. 3. D is arbitrary rather than K_X, which is fine for toric geometry. 4. Curve classes are encoded as vectors (D_ρ·C) in R^{rays}, up to positive scaling. That is a faithful image of N_1.

Verdict: Not faithful as a flip statement (it is strictly weaker). It is true, but it says only "some D-flip exists", not "the flip of R exists".

The round trip also listed definitions that it found suspicious, and said that none makes one of the four statements false: `Fan.IsNef` (`MinimalModel/Toric/Wall.lean`) asks for a globally concave support function, which is stronger than nef for fans that are not complete, and it is only used with complete fans here; `Fan.WallData` and its `degree` (`MinimalModel/Toric/Wall.lean`) depend on the choice of the relation for cones that are not simplicial, and the degree is a positive multiple of `D · C`; `IsToricStep` (`MinimalModel/Toric/Program.lean`) asks a projective base `G`, so a complete fan that is not projective has no step, and from a fan that is not simplicial the first step may also make the fan simplicial; `IsQuasiFan` (`MinimalModel/Toric/Program.lean`) has no condition of completeness, which `Refines` gives.

## The intended statement

The docstring at mmp-lean commit c37fa4d. The model that wrote the round trip did not see it.

> The existence of toric flips (Reid 1983, Theorem 3.4; Matsuki, Introduction to the Mori program, Proposition 14-2-5; Cox, Little and Schenck, Theorems 15.3.13 and 15.4.3). Let `F` be a complete simplicial fan, `W` a wall `σ ∩ σ'` of two maximal cones with curve `C`, and `R` an extremal ray of the cone of curves of `F` that contains the class of `C`. Let `D` be a torus-invariant divisor with real coefficients and `D · C < 0`. Let the contraction of `R` be small: `D_k · C < 0` and `D_k' · C < 0` for two different rays `k` and `k'`. Then there is a toric step from `(F, D)` to a model whose fan has the same rays as `F`: the flip of `R`.
>
> The class of a wall curve `C` is the function `ρ ↦ D_ρ · C` on the rays, where `D_ρ` is the prime divisor `Finsupp.single ρ 1` of the ray and `D · C` is `Fan.WallData.degree`. The cone of curves is the conic hull of the classes of the wall curves. An extremal ray `R` is a face of it in the sense of Mathlib (`PointedCone.IsFaceOf`) that is the hull of one nonzero vector. These are the definitions `Fan.WallData.curveClass`, `Fan.curveCone` and `Fan.IsExtremalRay` of `MinimalModel/Toric/FlipRay.lean`, written out here, because `FlipRay.lean` imports the proof of the toric cone theorem, which row Q4 checks against `MinimalModel/Statements/Toric.lean`.
>
> The step `IsToricStep` has a projective base `G`: `F` refines `G` with relative Picard number one and `-D` is ample over `G`, the new fan is simplicial, refines `G` and has the rays of `G`, the new divisor is ample over `G`, and it has the coefficients of `D` at the common rays. With the same rays as `F`, the new divisor is the strict transform of `D`. The proof takes for `G` the contraction fan of `R` and for the new fan the flipped fan of Reid (`Fan.IsExtremalRay.flipExists` in `MinimalModel/Toric/FlipExists.lean`).

The Lean statement at mmp-lean commit c37fa4d:

```lean
def ToricFlipExists : Prop :=
  ∀ (n : ℕ) (F : Fan n), F.IsComplete → F.IsSimplicialFan →
    ∀ σ σ' : PointedCone ℝ (NR n), F.IsWallPair σ σ' → ∀ W : F.WallData σ σ',
      ∀ R : PointedCone ℝ (F.Ray → ℝ),
        R.IsFaceOf (PointedCone.hull ℝ {c | ∃ τ τ' : PointedCone ℝ (NR n), F.IsWallPair τ τ' ∧
          ∃ V : F.WallData τ τ', (fun ρ => V.degree (Finsupp.single ρ 1)) = c}) →
        (∃ c : F.Ray → ℝ, c ≠ 0 ∧ R = PointedCone.hull ℝ {c}) →
        (fun ρ => W.degree (Finsupp.single ρ 1)) ∈ R →
        ∀ k k' : F.Ray, k ≠ k' → W.degree (Finsupp.single k 1) < 0 →
          W.degree (Finsupp.single k' 1) < 0 →
          ∀ D : F.TDivisor ℝ, W.degree D < 0 →
            ∃ B : ToricModel n, IsToricStep ⟨F, D⟩ B ∧ B.F.rays = F.rays
```

## Checklist for the person who compares

Compare the round trip with the docstring above and with the sources. Each item is a place where they could differ. Check each item, and write the answer next to it.

- [ ] The round trip found that the conclusion does not tie the step to `R` or to the wall: it asks only for a toric step from `(F, D)` to a model with the rays of `F`, that is a flip of some `D`-negative extremal ray. The docstring says "the flip of `R`". Decide whether this weaker form is acceptable for the statement of S4, or whether the statement must also say that the base `G` contracts `R` (for example that the class of each wall curve inside a cone of `G` lies in `R`). The proof `Fan.IsExtremalRay.flipExists` builds the flip of `R` itself.
- [ ] The extremal ray: `R` is a face of the hull of the classes of the wall curves and is the hull of one nonzero vector. Confirm that this is an extremal ray of the cone of curves of a complete simplicial toric variety, with classes as functions on the rays.
- [ ] The small case: two different rays `k ≠ k'` with negative degree on the wall curve. Confirm that this is Reid's condition that the contraction of `R` is small.
- [ ] `D` is any torus-invariant `ℝ`-divisor with `D · C < 0`, not `K`. Confirm that the sources cover this generality.
- [ ] Check the cited theorem numbers: Reid 1983 Theorem 3.4, Matsuki Proposition 14-2-5, CLS Theorems 15.3.13 and 15.4.3.

## Sign-off

When each item is checked and the round trip means the intended statement, record F5 with your name and the date of the comparison:

```
mmp fidelity set -content . -comparer "NAME|YYYY-MM-DD" MinimalModel.Toric.ToricFlipExists F5=true
```
