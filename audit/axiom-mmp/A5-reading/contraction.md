# A5 reading: contraction (draft)

> Draft by the `auditor` role (spec 10.3). This reading is not signed. Two readers must read it and sign it (F6). The verdict below is a proposal only, and the readers decide it.

| Field | Value |
|---|---|
| step | A5 of spec 04.3 |
| source | AxiomMath/MMP at `1f9ade367087ec711a2ce1382bad279a5a0284c3` |
| library | AxiomMath/Stacks at `c496df0d9beea9deaeabcea8492605f9a0a2313b`, the revision in the `lake-manifest.json` of the source |
| risk (06.5) | risk 10 (relative vs absolute) touches it: the contraction is a morphism over k with a relative ampleness condition. |
| state | draft |
| readers | none yet |

The auditor read the `.lean` files as text only. Nothing was built and no Lean ran. Paths are relative to the root of each repository. KM98 numbers are not checked against the book (Q-11). BCHM10 numbers are from the arXiv text math/0610203v2. The numbers of the journal version are not checked.

## The Lean text

From `Fourfold/Defs.lean`:

AxiomMath/MMP, `MMP/AlgebraicGeometry/MMP/Fourfold/Defs.lean:173-198`:

```lean
/-- A *contraction* `f : X ⟶ Z` is a projective surjective morphism of normal varieties over `k`
with `f_* 𝒪_X = 𝒪_Z`. -/
@[mmp "def_oai4_bg_contraction"]
structure IsContraction (sZ : Z ⟶ Spec (.of k)) (f : X ⟶ Z) : Prop where
  isNormalVariety_source : IsNormalVariety k sX
  isNormalVariety_target : IsNormalVariety k sZ
  comp_eq : f ≫ sZ = sX
  isProjectiveMorphism : IsProjectiveMorphism f
  surjective : Function.Surjective f
  /-- The map `𝒪_Z(U) → 𝒪_X(f⁻¹ U)` is an isomorphism for every open `U ⊆ Z`, that is,
  `f_* 𝒪_X = 𝒪_Z`. -/
  isIso_app : ∀ U : Z.Opens, IsIso (f.app U)

/-- A contraction is *of fibre type* if `dim Z < dim X`. -/
@[mmp "def_oai4_bg_contraction"]
def IsContraction.IsFibreType {sZ : Z ⟶ Spec (.of k)} {f : X ⟶ Z}
    (_ : IsContraction sX sZ f) : Prop :=
  topologicalKrullDim Z < topologicalKrullDim X

/-- A morphism `f : X ⟶ Z` is the *contraction of* a subset `R ⊆ N₁(X)_ℝ` (an extremal ray) if
it is a contraction contracting exactly the integral curves whose classes lie in `R`. -/
@[mmp "def_oai4_bg_contraction"]
structure IsContractionOfRay (sZ : Z ⟶ Spec (.of k)) (R : Set (NumericalCurveClasses sX))
    (f : X ⟶ Z) : Prop extends IsContraction sX sZ f where
  isContractedBy_iff : ∀ C : ProperCurve sX,
    C.IsContractedBy f ↔ OneCycle.numericalClass sX (C.cycle ℝ) ∈ R
```

The curves that a morphism contracts, from `ConeOfCurves/Relative.lean`:

AxiomMath/MMP, `MMP/AlgebraicGeometry/Intersection/ConeOfCurves/Relative.lean:113-117`:

```lean

/-- A proper curve `C ⊆ X` is *contracted* by a morphism `f : X ⟶ Y` if `f(C)` is a point:
`f` is constant on the closure of the generic point of `C`. -/
def ProperCurve.IsContractedBy {sX : X ⟶ Spec (.of k)} (C : ProperCurve sX) (f : X ⟶ Y) :
    Prop :=
```

`Program` adds, at each step, that the target is a projective variety, that `relativePicardNumberN1 f = 1`, and that -(K + B) is f-ample. These are in `flip.md`.

## The textbook definition

- KM98, Theorem 3.7 (the cone and contraction theorem; part numbers not checked): for a (K + Δ)-negative extremal ray R of a projective klt pair, there is a unique morphism cont_R : X → Z onto a normal projective variety such that (cont_R)_* O_X = O_Z and a curve C is mapped to a point if and only if [C] ∈ R. The same part says that ρ(X/Z) = 1 in the sense of the exact sequence of Picard groups.
- KM98, Theorem 3.7 is for klt pairs. `Program` runs on lc pairs. For lc pairs the cone and contraction theorem is in Fuj11. The auditor did not check the number of the theorem there.
- BCHM10 uses "contraction morphism" for a morphism f with f_* O_X = O_Z (Definition 3.10.6 uses the term). The auditor did not find the place where BCHM10 defines the term.

## The differences

- `IsContraction` asks for a projective, surjective morphism of normal varieties over k, with `f.app U` an isomorphism for every open U. The last condition is f_* O_X = O_Z. This is the textbook notion.
- `IsContractionOfRay` adds that a proper curve is contracted if and only if its class is in R. This is the textbook property of cont_R.
- `IsContractedBy` says that every point of the closure of the curve maps to the image of its generic point. That is, the image of the curve is one point. This is the usual "maps the curve to a point".
- The Lean definition is a property, not a construction. Uniqueness of the contraction is not part of it. Since a contraction is determined by the curves it contracts (KM98, Chapter 1, the rigidity lemma; not checked), this is not a problem.

## Proposed verdict

Draft proposal, waiting for two readers: **faithful**.

## A positive instance to try (F2)

- Show `IsContractionOfRay` for the blow-up `Bl_p P^2_k → P^2_k` and the ray of the exceptional curve.
- Show `IsContraction` for the projection `P^1_k × P^1_k → P^1_k`.

## A trivial proof to try (F4)

- Try to prove `IsContraction` for a finite map of degree two `P^1_k → P^1_k`. It must fail, since f_* O_X is not O_Z.
- Try to prove `IsContractionOfRay` for the identity of `P^2_k` and the ray of a line. It must fail, since the identity contracts no curve.

## What the auditor is not sure of

- The part numbers of KM98, Theorem 3.7.
- The auditor did not check that `IsIso (f.app U)` for every open U of Z is the same as an isomorphism of sheaves O_Z → f_* O_X. The auditor believes it is, since a map of sheaves is an isomorphism if it is one on every open.
