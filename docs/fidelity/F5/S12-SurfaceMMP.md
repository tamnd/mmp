# F5 round trip of S12 `SurfaceMMP`

- Lean name: `MinimalModel.SurfaceMMP`, in `MinimalModel/Statements/LowDim.lean` of tamnd/mmp-lean.
- Round trip: the first round trip of the S0 statements, before tamnd/mmp-lean#101. The statement did not change after it, up to mmp-lean commit c20dd75. The definitions that it uses changed only as the section "Changes after the first round trip" of `README.md` says.
- F5 in `records/fidelity.json`: no. A person must compare and sign, see `README.md`.

## The round trip

The heading of the first round trip was "4. SurfaceMMP (Statements/LowDim.lean:28)". Its line numbers are of a copy with the file headers removed.

Lean reading: every smooth projective surface X has a proper birational k-morphism to a smooth projective surface B (Δ = 0), where either K_B is nef or B is a Mori fibre space. A Mori fibre space here is an extremal contraction to a lower-dimensional normal variety with −K_B relatively ample.

Literature: the MMP for smooth surfaces. A sequence of (−1)-curve contractions ends in a minimal surface, P², or a ruled surface over a curve.

Comparison: the Lean statement only asserts the existence of the endpoint morphism. It does not require f to factor as blow-downs of (−1)-curves, but that is the standard content.

Verdict: faithful.

## The intended statement

The docstring at mmp-lean commit c20dd75. The model that wrote the round trip did not see it.

> S12, the minimal model program for smooth projective surfaces. Each smooth projective surface `X` has a birational morphism to a smooth projective surface `Y` such that `K_Y` is nef, or `Y` has a Mori fibre space structure (a ruled surface over a curve, or `ℙ²`).

The Lean statement at mmp-lean commit c20dd75:

```lean
def SurfaceMMP [IsAlgClosed k] [CharZero k] : Prop :=
  ∀ A : PairModel k, A.IsSmoothSurface →
    ∃ B : PairModel k, B.IsSmoothSurface ∧
      ∃ f : A.X.toScheme ⟶ B.X.toScheme, f ≫ B.X.str = A.X.str ∧ IsProper f ∧
        IsBirationalHom f ∧ (IsMinimal B ∨ IsMoriFibreSpace B)
```

## Checklist for the person who compares

Compare the round trip with the docstring above and with the source. Each item is a place where they could differ. Check each item, and write the answer next to it.

- [ ] The conclusion asks only for a proper birational morphism `f : X → B` to a smooth projective surface `B` with `K_B` nef or with a Mori fibre space structure. It does not say that `f` is a composition of blow-downs of `(-1)`-curves. Confirm that this matches the docstring, which also asks only for a birational morphism.
- [ ] The Mori fibre space: `IsMoriFibreSpace` is a contraction of a `K`-negative extremal ray (the contracted curves are numerically proportional) to a normal variety of smaller dimension. The docstring says "a ruled surface over a curve, or `ℙ²`". Confirm that the base may be a point (for `ℙ²`) and a curve (for a ruled surface), and that the definition does not allow more.
- [ ] Minimal: `IsMinimal B` is `K_B + Δ_B` nef, and here `Δ_B = 0`. Confirm.
- [ ] Both `X` and `B` have the boundary `0` (from `IsSmoothSurface`). Confirm that the round trip reads this.
- [ ] The shared conventions of `README.md` hold for this statement.

## Sign-off

When each item is checked and the round trip means the intended statement, record F5 with your name and the date of the comparison:

```
mmp fidelity set -content . -comparer "NAME|YYYY-MM-DD" MinimalModel.SurfaceMMP F5=true
```
