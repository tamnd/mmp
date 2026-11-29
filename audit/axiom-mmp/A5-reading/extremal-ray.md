# A5 reading: extremal ray (draft)

> Draft by the `auditor` role (spec 10.3). This reading is not signed. Two readers must read it and sign it (F6). The verdict below is a proposal only, and the readers decide it.

| Field | Value |
|---|---|
| step | A5 of spec 04.3 |
| source | AxiomMath/MMP at `1f9ade367087ec711a2ce1382bad279a5a0284c3` |
| library | AxiomMath/Stacks at `c496df0d9beea9deaeabcea8492605f9a0a2313b`, the revision in the `lake-manifest.json` of the source |
| risk (06.5) | risk 6 (the cone of curves), since the ray is a ray of `closedConeOfCurves`. |
| state | draft |
| readers | none yet |

The auditor read the `.lean` files as text only. Nothing was built and no Lean ran. Paths are relative to the root of each repository. KM98 numbers are not checked against the book (Q-11). BCHM10 numbers are from the arXiv text math/0610203v2. The numbers of the journal version are not checked.

## The Lean text

Cones, faces and rays, from `ConeOfCurves/Basic.lean`. The docstring of `IsExtremalFace` is at lines 133 to 135 and is not quoted here, because it holds a character that the writing rules of this repository do not allow. It says that an extremal face is a convex subcone M of N such that u + v ∈ M with u, v ∈ N implies u ∈ M and v ∈ M.

AxiomMath/MMP, `MMP/AlgebraicGeometry/Intersection/ConeOfCurves/Basic.lean:101-106`:

```lean
/-- A subset `N` of a `𝕜`-vector space is a *cone* if `0 ∈ N` and `λ v ∈ N` for every `v ∈ N`
and every `λ > 0`. A cone closed under addition is a *convex cone*, that is, a
`PointedCone 𝕜 V` (`MMP.Mori.isCone_and_add_mem_iff`). -/
@[mmp "def_km1b_cone"]
def IsCone (N : Set V) : Prop :=
  0 ∈ N ∧ ∀ v ∈ N, ∀ c : 𝕜, 0 < c → c • v ∈ N
```

AxiomMath/MMP, `MMP/AlgebraicGeometry/Intersection/ConeOfCurves/Basic.lean:136-145`:

```lean
@[mmp "def_km1b_extremal_face"]
def IsExtremalFace (N M : Set V) : Prop :=
  M ⊆ N ∧ IsCone 𝕜 M ∧ (∀ u ∈ M, ∀ v ∈ M, u + v ∈ M) ∧
    ∀ u ∈ N, ∀ v ∈ N, u + v ∈ M → u ∈ M ∧ v ∈ M

/-- An *extremal ray* of a cone `N` is an extremal face `R` of `N` of the form `R = 𝕜_{≥0} · v`
for some `v ≠ 0`. -/
@[mmp "def_km1b_extremal_ray"]
def IsExtremalRay (N R : Set V) : Prop :=
  IsExtremalFace 𝕜 N R ∧ ∃ v : V, v ≠ 0 ∧ R = {w | ∃ c : 𝕜, 0 ≤ c ∧ c • v = w}
```

The negative extremal ray that `Program` uses:

AxiomMath/MMP, `MMP/AlgebraicGeometry/MMP/Fourfold/Program.lean:91-96`:

```lean
/-- An extremal ray `R` of `NE̅(X)` is *`D`-negative*, for a `ℚ`-Cartier `ℚ`-divisor `D`, if
`(D · u) < 0` for every `0 ≠ u ∈ R`. -/
def IsNegativeExtremalRayOf (D : QDivisor X) (R : Set (NumericalCurveClasses sX)) : Prop :=
  ∃ h : D.IsQCartier,
    IsExtremalRay ℝ (closedConeOfCurves sX : Set (NumericalCurveClasses sX)) R ∧
      ∀ u ∈ R, u ≠ 0 → QDivisor.curveForm sX D h u < 0
```

## The textbook definition

- KM98, Definition 1.15 (as AxiomMath cites it; not checked): let N ⊂ V be a closed convex cone. A subcone F ⊂ N is extremal if u, v ∈ N and u + v ∈ F imply u, v ∈ F. An extremal subcone of dimension one is an extremal ray.
- KM98, Chapter 1 (not checked): for a Q-Cartier D, an extremal ray R of NE̅(X) is D-negative if D · R < 0.

## The differences

- `IsExtremalFace` is the KM98 notion of an extremal subcone. `IsExtremalRay` adds that the face is the ray R≥0 · v for a v ≠ 0. This is "an extremal face of dimension one".
- `IsNegativeExtremalRayOf` asks that D is Q-Cartier, that R is an extremal ray of NE̅(X), and that the form of D is negative on every nonzero vector of R. Since R is a ray, this is D · R < 0.
- The Fourfold file `Defs.lean` has a second notion, `IsNegativeExtremalRay` at line 166, for a Q-Cartier divisor of the type `KCartierDivisor ℚ X`. `Program` uses the Weil divisor form `IsNegativeExtremalRayOf` of `Program.lean`. The two must agree for the bridge, but `Program` does not depend on the first one.
- The ray need not contain the class of a curve. The cone theorem says that a (K + B)-negative extremal ray of an lc pair has a rational curve in it, but this is a theorem, not part of the definition. In `Program`, the contraction of a ray with no curve class would contract no curve and would then be finite and birational onto a normal variety, so an isomorphism. The condition `relativePicardNumberN1 = 1` excludes it. This is the auditor's argument.

## Proposed verdict

Draft proposal, waiting for two readers: **faithful**.

## A positive instance to try (F2)

- On the blow-up of `P^2_k` at a point, show that the ray of the class of the exceptional curve E is an extremal ray of NE̅, and that it is K-negative (K · E = -1).

## A trivial proof to try (F4)

- Try to prove that the zero set {0} is an extremal ray. It must fail, since v ≠ 0 is a condition.
- On `P^2_k`, try to prove that a ray is (-K)-negative. It must fail, since -K is ample.

## What the auditor is not sure of

- The KM98 numbers 1.15 and 1.17 are copied from the source and are not checked.
