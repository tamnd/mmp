# A5 reading: nef on curves (draft)

> Draft by the `auditor` role (spec 10.3). This reading is not signed. Two readers must read it and sign it (F6). The verdict below is a proposal only, and the readers decide it.

| Field | Value |
|---|---|
| step | A5 of spec 04.3 |
| source | AxiomMath/MMP at `1f9ade367087ec711a2ce1382bad279a5a0284c3` |
| library | AxiomMath/Stacks at `c496df0d9beea9deaeabcea8492605f9a0a2313b`, the revision in the `lake-manifest.json` of the source |
| risk (06.5) | risk 6 (the cone of curves: integral proper curves and numerical classes). It also uses the degree of an invertible sheaf on a curve. |
| state | draft |
| readers | none yet |

The auditor read the `.lean` files as text only. Nothing was built and no Lean ran. Paths are relative to the root of each repository. KM98 numbers are not checked against the book (Q-11). BCHM10 numbers are from the arXiv text math/0610203v2. The numbers of the journal version are not checked.

## The Lean text

The definition, from `Fourfold/Program.lean`, in a section with `variable [CompactSpace X] [IsLocallyNoetherian X] [IsNormal X]` at line 80:

AxiomMath/MMP, `MMP/AlgebraicGeometry/MMP/Fourfold/Program.lean:98-102`:

```lean
/-- A `ℚ`-Cartier `ℚ`-divisor `D` is *nef* if `(D · C) ≥ 0` for every integral curve `C ⊆ X`
proper over `k`. -/
def QDivisor.IsNefOnCurves (D : QDivisor X) : Prop :=
  ∃ h : D.IsQCartier, ∀ C : ProperCurve sX,
    0 ≤ QDivisor.curveForm sX D h (OneCycle.numericalClass sX (C.cycle ℝ))
```

The intersection form of a Q-Cartier Q-divisor:

AxiomMath/MMP, `MMP/AlgebraicGeometry/MMP/Fourfold/Program.lean:82-89`:

```lean
/-- The linear form `z ↦ (D · z)` on `N₁(X)_ℝ` of a `ℚ`-Cartier `ℚ`-divisor `D` on a normal
scheme: for the associated `ℚ`-Cartier divisor `⟨D⟩ = ∑ cⱼ Dⱼ` (`Dⱼ` Cartier divisors), the
form `∑ cⱼ deg 𝒪_X(Dⱼ)`. -/
def QDivisor.curveForm (D : QDivisor X) (h : D.IsQCartier) :
    NumericalCurveClasses sX →ₗ[ℝ] ℝ :=
  (D.associatedCartier h).sum fun E c =>
    haveI := (Divisor.mem_cartierSubgroup.mp E.2).isInvertibleModule_divisorialSheaf
    (c : ℝ) • NumericalCurveClasses.degree sX (E : Divisor X).divisorialSheaf
```

The curves:

AxiomMath/MMP, `MMP/AlgebraicGeometry/Intersection/OneCycles.lean:447-468`:

```lean
/-- A point `x` of a `k`-scheme `X` (structure morphism `sX`) is the generic point of a *proper
curve* if the integral closed subscheme `{x}⁻` has dimension one and is proper over `k`. -/
structure IsProperCurve (sX : X ⟶ Spec (.of k)) (x : X) : Prop where
  /-- The closure of `x` has dimension one. -/
  dim_eq : topologicalKrullDim (curveSubschemeAt x) = 1
  /-- The closure of `x` is proper over `k`. -/
  isProper : IsProper (curveSubschemeAtι x ≫ sX)

/-- On a proper `k`-scheme, the generic point of every one-dimensional integral closed subscheme
is the generic point of a proper curve. -/
theorem isProperCurve_of_isProper (sX : X ⟶ Spec (.of k)) [IsProper sX] {x : X}
    (h : topologicalKrullDim (curveSubschemeAt x) = 1) : IsProperCurve sX x :=
  ⟨h, inferInstance⟩

/-- A *proper curve* `C ⊆ X` on a `k`-scheme `X`: an irreducible and reduced closed subscheme of
dimension one which is proper over `k`, recorded by its generic point. Distinct points have
distinct closures, so distinct proper curves are distinct closed subschemes. -/
@[ext]
structure ProperCurve (sX : X ⟶ Spec (.of k)) where
  /-- The generic point of the curve. -/
  point : X
  isProperCurve : IsProperCurve sX point
```

The degree of an invertible sheaf on a curve:

AxiomMath/MMP, `MMP/AlgebraicGeometry/Intersection/InvertibleSheafCurveDegree.lean:62-69`:

```lean
/-- The degree `deg_C L` of an invertible sheaf `L` on a `k`-scheme `X` (structure morphism
`sX`) along a curve `i : C ⟶ X`, where `C` has dimension at most one and is proper over `k`:
the Euler characteristic of the pull-back `i^* L` on `C` minus that of `𝒪_C`. -/
@[mmp "def_km0_line_bundle_degree_curve"]
def degreeOn (sX : X ⟶ Spec (.of k)) (i : C ⟶ X) [IsProper (i ≫ sX)]
    (hdim : topologicalKrullDim C ≤ 1) (L : X.Modules)
    [SheafOfModules.IsInvertible X.presheaf X.ringCatSheaf.2 L] : ℤ :=
  invertibleCurveDegree k (i ≫ sX) hdim ((Scheme.Modules.pullback i).obj L)
```

## The textbook definition

- BCHM10, Definition 3.1.1 (6): "An R-Cartier divisor D on X is nef over U (or π-nef) if D · C ≥ 0 for any curve C ⊂ X, contracted by π." With U = Spec k, every complete curve counts.
- KM98, Chapter 1 (number not checked), has the same definition: a Q-Cartier divisor D on a proper variety is nef if D · C ≥ 0 for every irreducible curve C.
- Stacks, Tag 0AYR: for X proper over k of dimension at most one and an invertible sheaf L, deg(L) = χ(X, L) - χ(X, O_X). The intersection number D · C is the degree of O_X(D) restricted to C.

## The differences

- The Lean definition asks that D is Q-Cartier and that the form of D is at least 0 on the class of every integral curve that is proper over k. This is the textbook definition. On a projective X every closed integral curve is proper over k, so "proper over k" is no restriction there.
- The form of D is defined through `associatedCartier`, a presentation of D as Σ c_j D_j with Cartier D_j. The form is Σ c_j deg O_X(D_j). The auditor assumes that the value does not depend on the presentation, which the existence of a linear map on N₁(X) suggests. The auditor did not read `associatedCartier`.
- The degree is by Euler characteristics, as in Tag 0AYR. The module header of `InvertibleSheafCurveDegree.lean` cites 0AYR.
- The definition is not relative. The main theorems need nef over Spec k only, so this is enough. Relative nefness is risk 10 and is not used in `Program`.

## Proposed verdict

Draft proposal, waiting for two readers: **faithful**.

## A positive instance to try (F2)

- On `P^n_k`, show that a hyperplane H is nef: every curve has positive degree.
- On the blow-up of `P^2_k` at a point, show that the pull-back of a line is nef.

## A trivial proof to try (F4)

- On the blow-up of `P^2_k` at a point with exceptional curve E, try to prove that E is nef. It must fail, since E · E = -1.
- Try to prove that every Q-divisor is nef on `P^1_k`. It must fail for -H.

## What the auditor is not sure of

- The independence of `curveForm` from the presentation `associatedCartier`. A6 can look for the lemma.
- The auditor did not read `invertibleCurveDegree` and assumes the formula of the docstring.
