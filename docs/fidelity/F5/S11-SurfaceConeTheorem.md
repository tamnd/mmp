# F5 round trip of S11 `SurfaceConeTheorem`

- Lean name: `MinimalModel.SurfaceConeTheorem`, in `MinimalModel/Statements/LowDim.lean` of tamnd/mmp-lean.
- Round trip: the first round trip of the S0 statements, before tamnd/mmp-lean#101. The statement did not change after it, up to mmp-lean commit c20dd75. The definitions that it uses changed only as the section "Changes after the first round trip" of `README.md` says.
- F5 in `records/fidelity.json`: no. A person must compare and sign, see `README.md`.

## The round trip

The heading of the first round trip was "3. SurfaceConeTheorem (Statements/LowDim.lean:25)". Its line numbers are of a copy with the file headers removed.

Lean reading: every smooth projective surface (Δ = 0) satisfies ConeDecomposition for K_X.

Literature: Mori's cone theorem for smooth surfaces.

Verdict: faithful (and a special case of ConeTheoremKlt).

## The intended statement

The docstring at mmp-lean commit c20dd75. The model that wrote the round trip did not see it.

> S11, the cone theorem for smooth projective surfaces (Mori; KM98 Theorem 1.24 in dimension 2). This is the conclusion of S04 for a smooth projective surface with the boundary 0.

The Lean statement at mmp-lean commit c20dd75:

```lean
def SurfaceConeTheorem [IsAlgClosed k] [CharZero k] : Prop :=
  ∀ A : PairModel k, A.IsSmoothSurface → ConeDecomposition A
```

## Checklist for the person who compares

Compare the round trip with the docstring above and with the source. Each item is a place where they could differ. Check each item, and write the answer next to it.

- [ ] The setting: a smooth projective surface with the boundary `0`, so the divisor is `K_X`. KM98 Theorem 1.24 is for smooth projective varieties. Confirm that the docstring ("KM98 Theorem 1.24 in dimension 2") is the intended scope.
- [ ] Scope: as for S04, the statement has the decomposition, the extremality and the local finiteness, but not the rationality of the curves or the bound `-K · C_i ≤ 3`. Confirm that this is intended.
- [ ] The round trip says that S11 is a special case of S04. Confirm that a smooth surface with `Δ = 0` is klt in the sense of `IsKlt`, so S04 implies S11.
- [ ] The shared conventions of `README.md` hold for this statement.

## Sign-off

When each item is checked and the round trip means the intended statement, record F5 with your name and the date of the comparison:

```
mmp fidelity set -content . -comparer "NAME|YYYY-MM-DD" MinimalModel.SurfaceConeTheorem F5=true
```
