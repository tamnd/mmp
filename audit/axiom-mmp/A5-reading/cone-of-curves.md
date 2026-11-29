# A5 reading: the cone of curves (draft)

> Draft by the `auditor` role (spec 10.3). This reading is not signed. Two readers must read it and sign it (F6). The verdict below is a proposal only, and the readers decide it.

| Field | Value |
|---|---|
| step | A5 of spec 04.3 |
| source | AxiomMath/MMP at `1f9ade367087ec711a2ce1382bad279a5a0284c3` |
| library | AxiomMath/Stacks at `c496df0d9beea9deaeabcea8492605f9a0a2313b`, the revision in the `lake-manifest.json` of the source |
| risk (06.5) | risk 6 (the cone of curves: integral proper curves, numerical classes, the closure, the bridge to `closedConeOfCurves`). |
| state | draft |
| readers | none yet |

The auditor read the `.lean` files as text only. Nothing was built and no Lean ran. Paths are relative to the root of each repository. KM98 numbers are not checked against the book (Q-11). BCHM10 numbers are from the arXiv text math/0610203v2. The numbers of the journal version are not checked.

## The Lean text

One-cycles:

AxiomMath/MMP, `MMP/AlgebraicGeometry/Intersection/OneCycles.lean:492-496`:

```lean
formal finite sum `∑ᵢ aᵢ Cᵢ` of pairwise distinct proper curves `Cᵢ ⊆ X` with `aᵢ ∈ A`, that is,
a finitely supported function from proper curves to `A`. The *components* are the curves with
nonzero coefficient, the support of the function. -/
@[mmp "def_km1a_one_cycle"]
abbrev OneCycle (A : Type*) [Zero A] (sX : X ⟶ Spec (.of k)) : Type _ := ProperCurve sX →₀ A
```

Numerical equivalence and N₁(X):

AxiomMath/MMP, `MMP/AlgebraicGeometry/Intersection/OneCycles.lean:601-606`:

```lean
/-- The real 1-cycles which are *numerically trivial*: those `Z` with `(Z · L) = 0` for every
invertible sheaf `L` on `X`, the common kernel of the linear forms `Z ↦ (Z · L)`. -/
def OneCycle.numericallyTrivial : Submodule ℝ (OneCycle ℝ sX) :=
  ⨅ (L : X.Modules) (h : SheafOfModules.IsInvertible X.presheaf X.ringCatSheaf.2 L),
    haveI := h
    LinearMap.ker (OneCycle.degree ℝ sX L)
```

AxiomMath/MMP, `MMP/AlgebraicGeometry/Intersection/OneCycles.lean:617-623`:

```lean
/-- Two real 1-cycles `Z, Z'` on `X` are *numerically equivalent*, `Z ≡ Z'`, if
`(Z · L) = (Z' · L)` for every invertible sheaf `L` on `X`, that is, `(Z · D) = (Z' · D)` for the
invertible sheaf `L = 𝒪_X(D)` of every Cartier divisor `D`. -/
@[mmp "def_km1b_numerical_equivalence_one_cycles"]
def OneCycle.NumericallyEquivalent (Z Z' : OneCycle ℝ sX) : Prop :=
  ∀ (L : X.Modules) [SheafOfModules.IsInvertible X.presheaf X.ringCatSheaf.2 L],
    OneCycle.degree ℝ sX L Z = OneCycle.degree ℝ sX L Z'
```

AxiomMath/MMP, `MMP/AlgebraicGeometry/Intersection/OneCycles.lean:635-638`:

```lean
/-- The real vector space `N₁(X) = Z₁(X)_ℝ / ≡` of *numerical classes of curves*: the quotient
of the real 1-cycles by the subspace of numerically trivial ones. -/
@[mmp "def_km1b_numerical_curve_classes"]
abbrev NumericalCurveClasses : Type _ := OneCycle ℝ sX ⧸ OneCycle.numericallyTrivial sX
```

The topology on N₁(X):

AxiomMath/MMP, `MMP/AlgebraicGeometry/Intersection/OneCycles.lean:674-682`:

```lean
/-- The *numerical topology* on `N₁(X)`: the coarsest topology for which every linear form
`z ↦ (z · L)`, `L` an invertible sheaf (for instance `𝒪_X(D)` for a Cartier divisor `D`), is
continuous. -/
@[mmp "def_km1b_numerical_topology"]
instance NumericalCurveClasses.instTopologicalSpace :
    TopologicalSpace (NumericalCurveClasses sX) :=
  ⨅ (L : X.Modules) (h : SheafOfModules.IsInvertible X.presheaf X.ringCatSheaf.2 L),
    haveI := h
    TopologicalSpace.induced (NumericalCurveClasses.degree sX L) inferInstance
```

The cone and its closure:

AxiomMath/MMP, `MMP/AlgebraicGeometry/Intersection/ConeOfCurves/Basic.lean:323-333`:

```lean
/-- The *cone of curves* `NE(X) ⊆ N₁(X)`: the convex cone of the classes
`∑ aᵢ [Cᵢ]`, `aᵢ ≥ 0`, of the curves `Cᵢ ⊆ X`. -/
@[mmp "def_km1b_cone_of_curves"]
def coneOfCurves : PointedCone ℝ (NumericalCurveClasses sX) :=
  PointedCone.hull ℝ (Set.range fun C : ProperCurve sX => OneCycle.numericalClass sX (C.cycle ℝ))

/-- The *closed cone of curves* `NE̅(X)`: the closure of `NE(X)` in `N₁(X)` for the numerical
topology. -/
@[mmp "def_km1b_closed_cone_of_curves"]
def closedConeOfCurves : PointedCone ℝ (NumericalCurveClasses sX) :=
  (coneOfCurves sX).closure
```

The Fourfold source tags the closed cone with its own key:

AxiomMath/MMP, `MMP/AlgebraicGeometry/MMP/Fourfold/Defs.lean:160-161`:

```lean
attribute [mmp "def_oai4_bg_cone_of_curves"] MMP.Mori.closedConeOfCurves
attribute [mmp "def_oai4_bg_extremal_ray"] MMP.Mori.IsExtremalRay
```

## The textbook definition

- KM98, Chapter 1 (the module header of `ConeOfCurves/Basic.lean` cites KM 1.15 and 1.17; not checked): for a proper variety X, Z₁(X) is the group of 1-cycles, N₁(X) is Z₁(X) ⊗ R modulo numerical equivalence, NE(X) is the convex cone of the classes of effective 1-cycles, and NE̅(X) is its closure in N₁(X).
- N₁(X) is a finite dimensional real vector space for a proper X (KM98, Chapter 1, not checked). Its topology is the Euclidean topology.

## The differences

- A 1-cycle is a finite formal sum of proper curves. Numerical equivalence is against every invertible sheaf. This is the textbook notion. The docstring at lines 617 to 619 says that this is the same as against every Cartier divisor, which holds on an integral X.
- NE(X) is the convex cone spanned by the classes of the proper curves. This is the textbook NE(X).
- The topology on N₁(X) is the coarsest one that makes every degree form continuous. The textbook uses the Euclidean topology. The auditor's argument that the two agree on a projective X: N₁(X) is finite dimensional, the degree forms separate the points of N₁(X) by its definition as a quotient, so they span the dual space, and the coarsest topology that makes a basis of the dual continuous is the Euclidean one. So the closures agree. This needs the finite dimension of N₁(X), which the auditor did not look for in the source.
- If N₁(X) were not finite dimensional, the two topologies could differ. This case does not arise for a projective variety.
- Risk 6 also names the bridge to `closedConeOfCurves`. The bridge is not part of this reading.

## Proposed verdict

Draft proposal, waiting for two readers: **faithful with a note**. The note: the closure is in the weak topology of the degree forms. It agrees with the Euclidean closure when N₁(X) is finite dimensional, which holds on a projective variety.

## A positive instance to try (F2)

- On `P^2_k`, show that N₁ has dimension one and that NE̅ is the ray of the class of a line.
- On a Hirzebruch surface F_n, show that NE̅ is spanned by the negative section and a fibre.

## A trivial proof to try (F4)

- Try to prove that NE̅(P^2_k) is all of N₁. It must fail, since the degree against a line is positive on every curve.
- Try to prove that the class of a curve is zero in N₁(P^n_k). It must fail.

## What the auditor is not sure of

- Where the source proves that N₁(X) is finite dimensional for a projective X, and whether the main theorems use it.
- The auditor did not read `ProperCurve.cycle` and `OneCycle.numericalClass` in detail.
