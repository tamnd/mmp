# F5 round trip of `ToricFlipExists`

- Lean name: `MinimalModel.Toric.ToricFlipExists`, in `MinimalModel/Statements/ToricFlip.lean` of tamnd/mmp-lean. It is the existence of toric flips.
- Round trip: made again on 2026-12-02 for the statement of tamnd/mmp-lean#168 (commit 68c34a8), which ties the toric step to the extremal ray `R`. A fresh model instance made it. It read only a copy of `MinimalModel/Statements/ToricFlip.lean` and `MinimalModel/Toric/Fan.lean`, `Wall.lean`, `Cone.lean`, `Divisor.lean`, `Program.lean` with every docstring and every comment removed.
- The first round trip, at mmp-lean commit c37fa4d, found that the conclusion did not tie the step to `R`: it said only that some flip of some `D`-negative extremal ray exists, while the docstring says "the flip of `R`". tamnd/mmp-lean#168 changed the statement for this.
- F5 in `records/fidelity.json`: no. A person must compare and sign, see `README.md`.

## The round trip

Lean reading: Fix n and a complete simplicial fan F in ℝ^n. A wall is an ordered pair (σ, σ') of distinct maximal cones of F whose intersection has dimension n-1. `WallData` for a wall records the ray ρ' of σ' that is not in σ, a finite set of rays of σ, and real coefficients with u_ρ' = Σ c_ρ u_ρ, where u is the primitive generator; because σ is simplicial these coefficients are unique. For a real T-divisor D = Σ D_ρ D_ρ, the degree is W.degree(D) = D_ρ' - Σ c_ρ D_ρ, which is D · V(σ ∩ σ') times a positive constant that depends only on the wall. Each wall V gives a vector c_V = (V.degree(D_ρ))_ρ in ℝ^rays, and the cone C spanned by all the c_V is the toric Mori cone NE(X_F), embedded in ℝ^rays. The hypotheses: (a) W is a wall of F; (b) R is a face of C and R = ℝ≥0·c for some c ≠ 0, so R is an extremal ray of NE; (c) c_W ∈ R; (d) two distinct rays k ≠ k' with D_k · C_W < 0 and D_k' · C_W < 0. For every real divisor D with D · C_W < 0, the statement gives a fan G and a model (F+, D+) such that: (1) G is projective; (2) F refines G; (3) F has relative Picard number one over G; (4) -D is ample over G on F; (5) F+ is simplicial, refines G, and has the rays of G; (6) D+ is ample over G on F+; (7) D+ has the coefficient of D on every common ray; (8) the rays of F+ are the rays of F; (9) for every wall V = (τ, τ') of F, τ and τ' lie in a common cone of G if and only if c_V ∈ R.

Literature: The existence of toric flips, in the form of the D-flip, for a small extremal contraction of a complete (in effect projective) ℚ-factorial toric variety: Reid, Decomposition of toric morphisms (1983), Section 3 (α ≥ 2 negative coefficients in the wall relation means small, and the construction of the flip); Matsuki, Introduction to the Mori program, Chapter 14; Cox, Little and Schenck, Chapter 15 (the round trip believed the main result to be near Theorem 15.3.13, but was not sure of the number); Fujino and Sato (2004). If X_Σ is simplicial and projective, R an extremal ray with small contraction φ_R : X → Y, and D · R < 0, then the D-flip X+ → Y exists: X+ is simplicial and projective, the map is small, and the strict transform D+ is ample over Y. The literature usually takes D = K_X; Reid's construction works for each D with D · R < 0.

Comparison: 1. R is tied correctly. Clause (9) says that the walls merged by F → G are exactly the walls whose classes lie in R. G is complete and refined by F, so its maximal cones are unions of maximal cones of F connected across merged walls, and (9) pins G down as the fan of the contraction φ_R, not the contraction of another extremal ray. 2. F+ is pinned down as the flip of R: its rays are those of G and of F, it is simplicial, and D+ is ample over G, which characterises the D-flip. F+ cannot be F: the two cones of W lie in one cone of G by (9), and D and -D cannot both be relatively ample there. 3. The condition k ≠ k' is Reid's α ≥ 2, the small case. Each wall in R has a vector that is a positive multiple of c_W, and c_W ≠ 0 because its entry at ρ' is 1, so the condition is a property of R and not only of W. 4. F is only assumed complete, while G must be projective. This is not a gap: if NE contained a line, no half-line could be a face, so the hypothesis forces NE to be pointed, and by the toric Kleiman criterion F is projective. On fans that are not projective the hypotheses are vacuous. This uses the standard fact that a complete toric variety is projective exactly when NE is strongly convex, which the round trip did not derive from the Lean definitions. 5. D is any real divisor with D · R < 0, as in Reid and in the D-flip of Cox, Little and Schenck; it is ℝ-Cartier because F is simplicial. 6. The conclusion does not state that the flip is unique, that F+ is projective (this follows from (5), (6) and the projectivity of G), or that F+ → G is an extremal contraction with D+ positive on the flipped ray. The conclusions (1) to (4) hold for the true contraction, so they do not make the statement false. 7. The degrees are positive multiples of intersection numbers, which does not change the cone, its faces or the signs. 8. Nothing in the conclusion holds for a trivial reason: G is forced by (9) and F+ by the relative ampleness of D+. The hypotheses can hold in dimension 3 and up; in dimension at most 2 they are vacuous, since there α ≤ 1, which matches the literature.

Verdict: Faithful with caveats. It is the toric D-flip existence theorem for the given extremal ray R, and both the contraction and the flip are tied to R. The caveats: "complete" works as "projective" only through the extremal-ray hypothesis, uniqueness and projectivity of the flip are not stated, and degrees are rescaled intersection numbers.

The round trip also listed definitions to look at, and found that none makes the statement false or vacuous: `Fan.WallData` allows any set of rays of σ with any coefficients that satisfy the relation, and the degree is still well defined because σ is simplicial; the cone of curves is the hull over the `WallData` of the ordered wall pairs, and reversing a wall only rescales its vector; `IsAmpleOver` asks strict concavity only at the maximal cones of F inside a cone of G, which is right because only the full-dimensional cones of G matter; `HasRelPicardOne` and `IsProjectiveFan` look correct. It noted that `ToricTermination`, in the same file, quantifies over each `D` and not only `K`; its own round trip is in `Toric-Termination.md`.

## The intended statement

The docstring at tamnd/mmp-lean#168 (commit 68c34a8). The model that wrote the round trip did not see it.

> The existence of toric flips (Reid 1983, Theorem 3.4; Matsuki, Introduction to the Mori program, Proposition 14-2-5; Cox, Little and Schenck, Theorems 15.3.13 and 15.4.3). Let `F` be a complete simplicial fan, `W` a wall `σ ∩ σ'` of two maximal cones with curve `C`, and `R` an extremal ray of the cone of curves of `F` that contains the class of `C`. Let `D` be a torus-invariant divisor with real coefficients and `D · C < 0`. Let the contraction of `R` be small: `D_k · C < 0` and `D_k' · C < 0` for two different rays `k` and `k'`. Then there is a toric step from `(F, D)` to a model whose fan has the same rays as `F`, over a base `G` that contracts exactly the curves of `R`: the flip of `R`.
>
> The class of a wall curve `C` is the function `ρ ↦ D_ρ · C` on the rays, where `D_ρ` is the prime divisor `Finsupp.single ρ 1` of the ray and `D · C` is `Fan.WallData.degree`. The cone of curves is the conic hull of the classes of the wall curves. An extremal ray `R` is a face of it in the sense of Mathlib (`PointedCone.IsFaceOf`) that is the hull of one nonzero vector. These are the definitions `Fan.WallData.curveClass`, `Fan.curveCone` and `Fan.IsExtremalRay` of `MinimalModel/Toric/FlipRay.lean`, written out here, because `FlipRay.lean` imports the proof of the toric cone theorem, which row Q4 checks against `MinimalModel/Statements/Toric.lean`.
>
> The first part of the conclusion is the step `IsToricStep ⟨F, D⟩ B` of `MinimalModel/Toric/Program.lean`, written out so that its base `G` has a name: `G` is projective, `F` refines `G` with relative Picard number one and `-D` is ample over `G`, the new fan is simplicial, refines `G` and has the rays of `G`, the new divisor is ample over `G`, and it has the coefficients of `D` at the common rays. With the same rays as `F`, the new divisor is the strict transform of `D`. The last part ties the step to `R`: a cone of `G` contains the two maximal cones of a wall of `F` exactly when the class of the curve of the wall is in `R`. So `G` contracts the curve `C`, and the curves that it contracts are the curves of `R`. Without this part the step could be the flip of another extremal ray. The proof takes for `G` the contraction fan of `R` and for the new fan the flipped fan of Reid (`Fan.IsExtremalRay.flipExists` and `Fan.IsExtremalRay.exists_le_contractionFan_iff` in `MinimalModel/Toric/FlipExists.lean`).

The Lean statement at tamnd/mmp-lean#168 (commit 68c34a8):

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
            ∃ (G : Fan n) (B : ToricModel n),
              (G.IsProjectiveFan ∧ F.Refines G.cones ∧ F.HasRelPicardOne G.cones ∧
                F.IsAmpleOver G.cones (-D) ∧ B.F.IsSimplicialFan ∧ B.F.Refines G.cones ∧
                B.F.rays = G.rays ∧ B.F.IsAmpleOver G.cones B.D ∧
                ∀ (ρ' : B.F.Ray) (ρ : F.Ray), ρ'.1 = ρ.1 → B.D ρ' = D ρ) ∧
              B.F.rays = F.rays ∧
              ∀ τ τ' : PointedCone ℝ (NR n), F.IsWallPair τ τ' → ∀ V : F.WallData τ τ',
                ((∃ K ∈ G.cones, τ ≤ K ∧ τ' ≤ K) ↔
                  (fun ρ => V.degree (Finsupp.single ρ 1)) ∈ R)
```

## Checklist for the person who compares

Compare the round trip with the docstring above and with the sources. Each item is a place where they could differ. Check each item, and write the answer next to it.

- [ ] The tie to `R`: the last conjunct says that a cone of `G` contains the two maximal cones of a wall of `F` exactly when the class of the wall curve is in `R`. Confirm that this makes `G` the contraction of `R` and the step the flip of `R`, as the docstring says.
- [ ] The extremal ray: `R` is a face of the hull of the classes of the wall curves and is the hull of one nonzero vector. Confirm that this is an extremal ray of the cone of curves of a complete simplicial toric variety, with classes as functions on the rays.
- [ ] Completeness and projectivity: `F` is only assumed complete. Confirm the argument of item 4 of the comparison, that the extremal ray forces `F` to be projective, so the statement is not false for complete fans that are not projective.
- [ ] The small case: two different rays `k ≠ k'` with negative degree on the wall curve. Confirm that this is Reid's condition that the contraction of `R` is small.
- [ ] `D` is any torus-invariant `ℝ`-divisor with `D · C < 0`, not `K`. Confirm that the sources cover this generality.
- [ ] Check the cited theorem numbers: Reid 1983 Theorem 3.4, Matsuki Proposition 14-2-5, CLS Theorems 15.3.13 and 15.4.3.

## Sign-off

When each item is checked and the round trip means the intended statement, record F5 with your name and the date of the comparison:

```
mmp fidelity set -content . -comparer "NAME|YYYY-MM-DD" MinimalModel.Toric.ToricFlipExists F5=true
```
