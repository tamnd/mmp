# A5 reading: divisorial contraction (draft)

> Draft by the `auditor` role (spec 10.3). This reading is not signed. Two readers must read it and sign it (F6). The verdict below is a proposal only, and the readers decide it.

| Field | Value |
|---|---|
| step | A5 of spec 04.3 |
| source | AxiomMath/MMP at `1f9ade367087ec711a2ce1382bad279a5a0284c3` |
| library | AxiomMath/Stacks at `c496df0d9beea9deaeabcea8492605f9a0a2313b`, the revision in the `lake-manifest.json` of the source |
| risk (06.5) | risk 3 (a hidden or dropped hypothesis: Q-factoriality). |
| state | draft |
| readers | none yet |

The auditor read the `.lean` files as text only. Nothing was built and no Lean ran. Paths are relative to the root of each repository. KM98 numbers are not checked against the book (Q-11). BCHM10 numbers are from the arXiv text math/0610203v2. The numbers of the journal version are not checked.

## The Lean text

The source has a divisorial contraction in the general part of the library. Its tag `def_km2a_divisorial_contraction` points to KM98, Section 2.1 by the naming scheme of the source; the auditor did not check this.

AxiomMath/MMP, `MMP/AlgebraicGeometry/Intersection/ConeOfCurves/Relative.lean:478-489`:

```lean
/-- A contraction `f : X ⟶ Y` of an extremal ray `R` of `NE̅(X)`, for `X` a normal projective
variety, is *divisorial* if `f` is birational and its exceptional set `Ex(f)` is a prime divisor
of `X`. -/
@[mmp "def_km2a_divisorial_contraction"]
structure IsDivisorialContraction (sY : Y ⟶ Spec (.of k)) (R : Set (NumericalCurveClasses sX))
    (f : X ⟶ Y) : Prop where
  isNormalVariety : IsNormalVariety k sX
  isExtremalRay : IsExtremalRay ℝ (closedConeOfCurves sX : Set (NumericalCurveClasses sX)) R
  isContractionOfFace : IsContractionOfFace k sX sY R f
  isBirationalMorphism : IsBirationalMorphism f
  exists_primeDivisor : ∃ E : PrimeDivisor X, (exceptionalSet f : Set X) = E.support

```

The contraction of a face that it uses:

AxiomMath/MMP, `MMP/AlgebraicGeometry/Intersection/ConeOfCurves/Relative.lean:430-443`:

```lean
/-- A morphism `φ : X ⟶ Z` of `k`-schemes is a *contraction of `F`*, for a subset `F ⊆ N₁(X)`,
if `X` and `Z` are projective varieties, `F` is an extremal face of `NE̅(X)`, `φ` maps a curve
`C ⊆ X` to a point if and only if `[C] ∈ F`, and `φ_* 𝒪_X = 𝒪_Z`. -/
@[mmp "def_km1b_contraction_of_extremal_face"]
structure IsContractionOfFace (sZ : Z ⟶ Spec (.of k)) (F : Set (NumericalCurveClasses sX))
    (φ : X ⟶ Z) : Prop where
  isProjectiveVariety_source : IsProjectiveVariety k sX
  isProjectiveVariety_target : IsProjectiveVariety k sZ
  comp_eq : φ ≫ sZ = sX
  isExtremalFace : IsExtremalFace ℝ (closedConeOfCurves sX : Set (NumericalCurveClasses sX)) F
  isContractedBy_iff : ∀ C : ProperCurve sX,
    C.IsContractedBy φ ↔ OneCycle.numericalClass sX (C.cycle ℝ) ∈ F
  /-- `φ_* 𝒪_X = 𝒪_Z`: the map `𝒪_Z(U) → 𝒪_X(φ⁻¹ U)` is an isomorphism for every open `U`. -/
  isIso_app : ∀ U : Z.Opens, IsIso (φ.app U)
```

`Program` does not use `IsDivisorialContraction`. Its divisorial step is a case of `IsPermittedStep` (see `flip.md`): f is a birational contraction of a ray, and f⁺ is a small morphism, for example the identity of Z. The structure is used in the files `MMP/AlgebraicGeometry/MMP/Contraction/*.lean` and `MMP/AlgebraicGeometry/MMP/Surface/*.lean`, among others.

## The textbook definition

- BCHM10, Definition 3.10.4: "Let (X, ∆) be a log canonical pair and f : X → Z be a projective morphism of normal varieties. Then f is a divisorial contraction if (1) X is Q-factorial and ∆ is an R-divisor, (2) f is a birational morphism of relative Picard number ρ(X/Z) = 1 with exceptional locus a divisor, and (3) -(KX + ∆) is f-ample."
- KM98, Proposition 2.5 (not checked): for a Q-factorial projective X and the contraction of a K-negative extremal ray, the contraction is of fibre type, or divisorial with exceptional set a prime divisor, or small.

## The differences

- `IsDivisorialContraction` asks for the contraction of an extremal ray of NE̅(X), birational, with exceptional set equal to the support of a prime divisor. It does not ask for a pair, for Q-factoriality, or for K-negativity. It is a property of a ray contraction, as in the trichotomy of KM98 Proposition 2.5, not the full BCHM10 3.10.4.
- BCHM10 asks that the exceptional locus is "a divisor". The Lean text asks for one prime divisor. For the contraction of an extremal ray of a Q-factorial X the exceptional locus is irreducible (KM98 Proposition 2.5, not checked), so the two agree there.
- Without Q-factoriality, the exceptional set of a birational ray contraction can have a divisorial part and a part of higher codimension. Then the set is not the support of a prime divisor, and the structure does not hold. The structure is still a well defined property.
- ρ(X/Z) = 1 is not a clause. For the contraction of a K-negative extremal ray, it follows from KM98 Theorem 3.7 (4) (not checked).
- In `Program` the divisorial case is not this structure but a permitted step. That case has no Q-factoriality either. See `flip.md` and the draft finding `findings/1.yaml`.

## Proposed verdict

Draft proposal, waiting for two readers: **faithful with a note**. The note: the structure is the divisorial case of a ray contraction, without the pair, Q-factoriality and negativity of BCHM10 3.10.4. The files that use it add those hypotheses where needed. The main theorems do not use it.

## A positive instance to try (F2)

- The blow-up `Bl_p P^n_k → P^n_k` of a point, with its exceptional divisor E and the ray of a line in E.

## A trivial proof to try (F4)

- Try to prove `IsDivisorialContraction` for a small contraction, for example the contraction of a curve with normal bundle O(-1) ⊕ O(-1) in a projective threefold. It must fail, since the exceptional set is a curve.

## What the auditor is not sure of

- The KM98 number of the trichotomy, and the claim that the exceptional locus of a divisorial ray contraction of a Q-factorial X is irreducible.
- Whether every file that uses `IsDivisorialContraction` adds Q-factoriality when it needs it. The auditor did not read those files.
