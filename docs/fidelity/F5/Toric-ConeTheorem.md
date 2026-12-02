# F5 round trip of `ToricConeTheorem`

- Lean name: `MinimalModel.Toric.ToricConeTheorem`, in `MinimalModel/Statements/Toric.lean` of tamnd/mmp-lean. It is the toric cone theorem, in combinatorial form.
- Round trip: made on 2026-12-02 at mmp-lean commit c37fa4d by a fresh model instance, which read only a copy of `MinimalModel/Statements/Toric.lean`, `ToricFlip.lean`, `ToricMMP.lean` and `MinimalModel/Toric/Fan.lean`, `Wall.lean`, `Cone.lean`, `Divisor.lean`, `Program.lean` with every docstring and every comment removed.
- F5 in `records/fidelity.json`: no. A person must compare and sign, see `README.md`.

## The round trip

Lean reading: For every n, every complete simplicial fan F and every R-Cartier real T-divisor D, the following are equivalent: D is nef, meaning some support function φ of D is concave on all of R^n; and for every wall pair and every `WallData` W, `W.degree D` is at least 0 (so D·C is at least 0 for every torus-invariant curve C).

Literature: The toric nef criterion, CLS Thm 6.3.12 together with Thm 6.1.7. Dually, it is the toric cone theorem NE(X) = Σ R≥0[V(τ)] (CLS Thm 6.3.20, Reid 1983 §1).

Comparison: Curves never appear. The statement is "local convexity across every wall is equivalent to global convexity", which is the real combinatorial content. It is weaker than Reid's cone theorem: there is no K_X, no description of extremal rays, and no contraction. The simplicial hypothesis is not needed in the literature (it makes `degree` well defined here), and R-Cartier is automatic for simplicial fans. The case n = 0 holds trivially. A `WallData` exists for every wall of a complete simplicial fan, so the right-hand side is not vacuous.

Verdict: Faithful with caveats: it is the nef-criterion (dual) form only; it adds a simplicial hypothesis; `degree` is a positive multiple of D·C, not the intersection number.

The round trip also listed definitions that it found suspicious, and said that none makes one of the four statements false: `Fan.IsNef` (`MinimalModel/Toric/Wall.lean`) asks for a globally concave support function, which is stronger than nef for fans that are not complete, and it is only used with complete fans here; `Fan.WallData` and its `degree` (`MinimalModel/Toric/Wall.lean`) depend on the choice of the relation for cones that are not simplicial, and the degree is a positive multiple of `D · C`; `IsToricStep` (`MinimalModel/Toric/Program.lean`) asks a projective base `G`, so a complete fan that is not projective has no step, and from a fan that is not simplicial the first step may also make the fan simplicial; `IsQuasiFan` (`MinimalModel/Toric/Program.lean`) has no condition of completeness, which `Refines` gives.

## The intended statement

The docstring at mmp-lean commit c37fa4d. The model that wrote the round trip did not see it.

> The toric cone theorem, combinatorial form (Cox, Little and Schenck, Theorem 6.3.12 and Proposition 6.4.4; Reid 1983, Decomposition of toric morphisms). Let `F` be a complete simplicial fan in `ℝⁿ` and `D` an R-Cartier torus-invariant divisor. Then `D` is nef, in the sense that its support function is convex (`Fan.IsNef`), exactly when its degree on the curve of each wall `σ ∩ σ'` of two maximal cones is nonnegative. The degree is read off the fan with the data of the wall (`Fan.WallData.degree`).
>
> This is the combinatorial form of the theorem. The geometric form says that the cone of curves of the toric variety is spanned by the classes of the wall curves `V(τ)`. It needs the toric variety as a scheme, with its curves and intersection numbers.

The Lean statement at mmp-lean commit c37fa4d:

```lean
def ToricConeTheorem : Prop :=
  ∀ (n : ℕ) (F : Fan n), F.IsComplete → F.IsSimplicialFan → ∀ D : F.TDivisor ℝ, F.IsRCartier D →
    (F.IsNef D ↔ ∀ σ σ' : PointedCone ℝ (NR n), F.IsWallPair σ σ' →
      ∀ W : F.WallData σ σ', 0 ≤ W.degree D)
```

## Checklist for the person who compares

Compare the round trip with the docstring above and with the sources. Each item is a place where they could differ. Check each item, and write the answer next to it.

- [ ] The statement is the nef criterion, the dual form of the cone theorem: `D` is nef exactly when its degree on each wall curve is nonnegative. The docstring says so too. Confirm that this form is the one that spec 14.2 asks for the toric cone theorem.
- [ ] The degree `Fan.WallData.degree` is a positive multiple of `D · C`, not the intersection number. Confirm that only its sign matters here, so the multiple does not change the meaning.
- [ ] Nef is `Fan.IsNef`: a support function of `D` that is concave on all of `ℝⁿ` (convex in the convention of Cox, Little and Schenck). Confirm that the sign convention of the support function (`φ(u_ρ) = -D_ρ`) agrees with CLS Theorem 6.1.7.
- [ ] The hypothesis that `F` is simplicial is not needed in the literature. Confirm that it is harmless (it makes the degree independent of the wall data) and that the docstring asks it too.
- [ ] Check the cited theorem numbers: CLS Theorem 6.3.12 and Proposition 6.4.4, and Reid 1983.

## Sign-off

When each item is checked and the round trip means the intended statement, record F5 with your name and the date of the comparison:

```
mmp fidelity set -content . -comparer "NAME|YYYY-MM-DD" MinimalModel.Toric.ToricConeTheorem F5=true
```
