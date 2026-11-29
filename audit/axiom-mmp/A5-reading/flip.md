# A5 reading: flip (draft)

> Draft by the `auditor` role (spec 10.3). This reading is not signed. Two readers must read it and sign it (F6). The verdict below is a proposal only, and the readers decide it.

| Field | Value |
|---|---|
| step | A5 of spec 04.3 |
| source | AxiomMath/MMP at `1f9ade367087ec711a2ce1382bad279a5a0284c3` |
| library | AxiomMath/Stacks at `c496df0d9beea9deaeabcea8492605f9a0a2313b`, the revision in the `lake-manifest.json` of the source |
| risk (06.5) | risk 2 (a flip that is not a flip) and risk 3 (a hidden or dropped hypothesis: Q-factoriality). |
| state | draft |
| readers | none yet |

The auditor read the `.lean` files as text only. Nothing was built and no Lean ran. Paths are relative to the root of each repository. KM98 numbers are not checked against the book (Q-11). BCHM10 numbers are from the arXiv text math/0610203v2. The numbers of the journal version are not checked.

## The Lean text

`Program` does not use a separate flip structure. Its step is `IsPermittedStep`, which covers both the flip and the divisorial step. The section variables at lines 134 and 135 make X and X⁺ integral, quasi-compact, locally Noetherian and normal.

AxiomMath/MMP, `MMP/AlgebraicGeometry/MMP/Fourfold/Program.lean:137-166`:

```lean
/-- A *permitted step* `(X⁺, B⁺, f⁺)` for `(X, B, R, f)`. The setting: `(X, B)` is a projective lc
pair with canonical divisor `K`, `D = K + B`, `R` is a `D`-negative extremal ray of `NE̅(X)` and
`f : X ⟶ Z` is a birational contraction of `R` onto a normal projective variety, with
`ρ(X/Z) = 1` and `-D` `f`-ample. The step: `X⁺` is a normal projective variety,
`f⁺ : X⁺ ⟶ Z` is a small projective birational morphism (possibly an isomorphism),
`B⁺ = (f⁺)⁻¹_* f_* B` is the strict transform of `f_* B`, `(X⁺, B⁺)` is lc and `K_{X⁺} + B⁺` is
`f⁺`-ample, where `K_{X⁺} = (f⁺)⁻¹_* f_* K` (the canonical divisors of all models are cut out by
one rational top form). No condition is imposed on `ρ(X⁺/Z)`. -/
@[mmp "def_oai4_permitted_step"]
structure IsPermittedStep (sZ : Z ⟶ Spec (.of k)) (sX' : X' ⟶ Spec (.of k)) (K : Divisor X)
    (B : QDivisor X) (R : Set (NumericalCurveClasses sX)) (f : X ⟶ Z) (fp : X' ⟶ Z) :
    Prop where
  isProjectiveVariety : MMP.Mori.IsProjectiveVariety k sX
  isLogCanonicalPair : MMP.Intersection.IsLogCanonicalPair sX B
  isCanonicalDivisor : ∃ n : ℕ, K.IsCanonicalDivisor sX n
  isNegativeExtremalRayOf : IsNegativeExtremalRayOf sX (Divisor.toQDivisor K + B) R
  isContractionOfRay : IsContractionOfRay sX sZ R f
  isProjectiveVariety_target : MMP.Mori.IsProjectiveVariety k sZ
  relativePicardNumber_eq_one : relativePicardNumberN1 sX f = 1
  /-- The divisor `-(K + B)` is `f`-ample. -/
  hasRelativelyAmpleMultiple : (-(Divisor.toQDivisor K + B)).HasRelativelyAmpleMultiple f
  isBirationalMorphism : IsBirationalMorphism f
  isProjectiveVariety_step : MMP.Mori.IsProjectiveVariety k sX'
  isSmallMorphism_step : IsSmallMorphism sX' sZ fp
  isProjectiveMorphism_step : IsProjectiveMorphism fp
  isLogCanonicalPair_step : MMP.Intersection.IsLogCanonicalPair sX' (flipTransform f fp B)
  /-- The divisor `K_{X⁺} + B⁺` is `f⁺`-ample. -/
  hasRelativelyAmpleMultiple_step :
    (Divisor.toQDivisor (flipTransform f fp K) + flipTransform f fp B).HasRelativelyAmpleMultiple
      fp
```

The module docstring of the file:

AxiomMath/MMP, `MMP/AlgebraicGeometry/MMP/Fourfold/Program.lean:6-14`:

```lean
/-!
# Steps of the minimal model program in the fourfold source

The fourfold source runs the minimal model program for projective lc pairs `(X, B)` with an
explicit list of *permitted steps*: the contraction `f : X ⟶ Z` of a `(K_X + B)`-negative
extremal ray with `ρ(X/Z) = 1`, followed by a small projective birational `f⁺ : X⁺ ⟶ Z` (a flip,
or `f` itself when `f` is small, or an isomorphism) such that `K_{X⁺} + B⁺` is `f⁺`-ample. A run
ends with a *Mori fibre space*. The relative Picard number of the source is the codimension of
`f^* N¹(Z)_ℝ` in `N¹(X)_ℝ`.
```

The relative Picard number:

AxiomMath/MMP, `MMP/AlgebraicGeometry/MMP/Fourfold/Program.lean:70-74`:

```lean
/-- The relative Picard number of the fourfold source, for a morphism `f : X ⟶ Z`:
`ρ(X/Z) = dim_ℝ (N¹(X)_ℝ / f^* N¹(Z)_ℝ) ∈ ℕ ∪ {∞}`. -/
@[mmp "def_oai4_bg_relative_picard_number"]
def relativePicardNumberN1 (f : X ⟶ Z) : ℕ∞ :=
  (Module.rank ℝ (NumericalDivisorClasses sX ⧸ pullbackNumericalClasses sX f)).toENat
```

The small morphism:

AxiomMath/MMP, `MMP/AlgebraicGeometry/MMP/Fourfold/Defs.lean:224-233`:

```lean
/-- A proper birational morphism `f : X ⟶ Z` of normal varieties over `k` is *small* if its
exceptional locus has codimension at least two in `X` (this includes `Ex(f) = ∅`). -/
@[mmp "def_oai4_bg_small_morphism"]
structure IsSmallMorphism (sZ : Z ⟶ Spec (.of k)) (f : X ⟶ Z) : Prop where
  isNormalVariety_source : IsNormalVariety k sX
  isNormalVariety_target : IsNormalVariety k sZ
  comp_eq : f ≫ sZ = sX
  isProper : IsProper f
  isBirationalMorphism : IsBirationalMorphism f
  two_le_codimension : 2 ≤ closedsCodimension (exceptionalSet f)
```

The relative ampleness and the transform of divisors, from `Models.lean`:

AxiomMath/MMP, `MMP/AlgebraicGeometry/MMP/Models.lean:203-208`:

```lean
/-- A `ℚ`-divisor `D` on `X` is *`f`-ample* for `f : X ⟶ Y` if some positive multiple `mD` is a
Cartier divisor whose invertible sheaf is `f`-ample. -/
def QDivisor.HasRelativelyAmpleMultiple [CompactSpace X] [IsLocallyNoetherian X] [IsNormal X]
    (D : QDivisor X) (f : X ⟶ Y) : Prop :=
  ∃ m : ℕ, 0 < m ∧ ∃ (L : Divisor X) (hL : L.IsCartier),
    Divisor.toQDivisor L = (m : ℤ) • D ∧ L.IsRelativelyAmple f hL
```

AxiomMath/MMP, `MMP/AlgebraicGeometry/MMP/Models.lean:231-235`:

```lean
/-- The birational transform `(f⁺)⁻¹_* f_* D` on `X⁺` of a divisor `D` on `X`, for morphisms
`f : X ⟶ Y` and `f⁺ : X⁺ ⟶ Y`. -/
def flipTransform {R : Type*} [AddCommMonoid R] (f : X ⟶ Y) (fp : X' ⟶ Y) :
    DivisorWithCoeffs R X →+ DivisorWithCoeffs R X' :=
  (inverseTransformDivisor fp).comp (RationalMap.transformDivisor (X := X) f.toRationalMap)
```

The exceptional set, from `Morphisms/Birational/RationalMap.lean`:

AxiomMath/MMP, `MMP/AlgebraicGeometry/Morphisms/Birational/RationalMap.lean:216-228`:

```lean

/-- An open `V ⊆ Y` is *`f`-biregular* if `f` restricts to an isomorphism `f⁻¹(V) ⟶ V`. -/
@[mmp "def_km0_exceptional_set"]
def IsBiregular (f : X ⟶ Y) (V : Y.Opens) : Prop := IsIso (f ∣_ V)

/-- The union `V_f` of all `f`-biregular opens of `Y`. -/
@[mmp "def_km0_exceptional_set"]
def biregularLocus (f : X ⟶ Y) : Y.Opens := sSup {V | IsBiregular f V}

/-- The *exceptional set* `Ex(f) = X ∖ f⁻¹(V_f)` of a morphism `f : X ⟶ Y`, where `V_f` is the
union of all `f`-biregular opens of `Y`. -/
@[mmp "def_km0_exceptional_set"]
def exceptionalSet (f : X ⟶ Y) : TopologicalSpace.Closeds X :=
```

The source also has a flip in the style of KM98, which `Program` does not use. The module header of `Models.lean` cites KM98 Definition 3.33 for it.

AxiomMath/MMP, `MMP/AlgebraicGeometry/MMP/Models.lean:213-229`:

```lean
/-- A *`(K + D)`-flipping contraction*: for a normal variety `X` over `k` with canonical divisor
`K` and a `ℚ`-divisor `D` such that `K + D` is `ℚ`-Cartier, a proper birational morphism
`f : X ⟶ Y` over `k` onto a normal variety `Y` such that `Ex(f)` has codimension at least two in
`X` and `-(K + D)` is `f`-ample. -/
@[mmp "def_km3c_flipping_contraction"]
structure IsFlippingContraction (K : Divisor X) (D : QDivisor X) (f : X ⟶ Y) : Prop where
  isNormalVariety_source : IsNormalVariety k sX
  isNormalVariety_target : IsNormalVariety k sY
  comp_eq : f ≫ sY = sX
  isCanonicalDivisor : ∃ n : ℕ, K.IsCanonicalDivisor sX n
  /-- The divisor `K + D` is `ℚ`-Cartier. -/
  isQCartier : (Divisor.toQDivisor K + D).IsQCartier
  isProper : IsProper f
  isBirationalMorphism : IsBirationalMorphism f
  two_le_codimension : 2 ≤ closedsCodimension (exceptionalSet f)
  /-- The divisor `-(K + D)` is `f`-ample. -/
  hasRelativelyAmpleMultiple : (-(Divisor.toQDivisor K + D)).HasRelativelyAmpleMultiple f
```

AxiomMath/MMP, `MMP/AlgebraicGeometry/MMP/Models.lean:239-255`:

```lean
/-- A *`(K + D)`-flip* of a `(K + D)`-flipping contraction `f : X ⟶ Y`: a normal variety `X⁺`
over `k` with a proper birational morphism `f⁺ : X⁺ ⟶ Y` over `k` such that, with
`D⁺ = (f⁺)⁻¹_* f_* D` and `K_{X⁺} = (f⁺)⁻¹_* f_* K`, `K_{X⁺} + D⁺` is `ℚ`-Cartier and `f⁺`-ample
and `Ex(f⁺)` has codimension at least two in `X⁺`. -/
@[mmp "def_km3c_flip"]
structure IsFlip (K : Divisor X) (D : QDivisor X) (f : X ⟶ Y) (fp : X' ⟶ Y) : Prop where
  isFlippingContraction : IsFlippingContraction sX sY K D f
  isNormalVariety : IsNormalVariety k sX'
  comp_eq : fp ≫ sY = sX'
  isProper : IsProper fp
  isBirationalMorphism : IsBirationalMorphism fp
  /-- The divisor `K_{X⁺} + D⁺` is `ℚ`-Cartier. -/
  isQCartier : (Divisor.toQDivisor (flipTransform f fp K) + flipTransform f fp D).IsQCartier
  /-- The divisor `K_{X⁺} + D⁺` is `f⁺`-ample. -/
  hasRelativelyAmpleMultiple :
    (Divisor.toQDivisor (flipTransform f fp K) + flipTransform f fp D).HasRelativelyAmpleMultiple fp
  two_le_codimension : 2 ≤ closedsCodimension (exceptionalSet fp)
```

## The textbook definition

- BCHM10, Definition 3.10.1: "Let (X, ∆) be a log canonical pair and f : X → Z be a projective morphism of normal varieties. Then f is a flipping contraction if (1) X is Q-factorial and ∆ is an R-divisor, (2) f is a small birational morphism of relative Picard number ρ(X/Z) = 1, and (3) -(KX + ∆) is f-ample. The flip f⁺ : X⁺ → Z of a flipping contraction f : X → Z is a small birational projective morphism of normal varieties f⁺ : X⁺ → Z such that KX⁺ + ∆⁺ is f⁺-ample, where ∆⁺ is the strict transform of ∆."
- BCHM10, Lemma 3.10.2: for the flip, φ : X ⇢ X⁺ is the log canonical model of (X, ∆) over Z, (X⁺, ∆⁺) is lc, X⁺ is Q-factorial, and ρ(X⁺/Z) = 1.
- BCHM10, Definition 3.10.4: a divisorial contraction is the same with (2) replaced by "f is a birational morphism of relative Picard number ρ(X/Z) = 1 with exceptional locus a divisor". Remark 3.10.5: then Z is Q-factorial and (Z, f_*∆) is lc.
- BCHM10, Lemma 3.6.5 (1): two ample models of a divisor over U are isomorphic over U.
- KM98, Definition 3.33 and the following text (as the source cites them; not checked), and KM98, Chapter 6 (not checked): the flip in the Q-factorial setting.

## The differences

- In `IsPermittedStep`, f is the birational contraction of a (K + B)-negative extremal ray, with ρ = 1 in the sense of `relativePicardNumberN1` and -(K + B) f-ample. f may be small or divisorial. The step is a small projective birational f⁺ : X⁺ → Z with (X⁺, B⁺) lc and K⁺ + B⁺ f⁺-ample.
- If f is small, the step is the flip of BCHM10 3.10.1, except that X need not be Q-factorial.
- If f is divisorial and X is Q-factorial, then Z is Q-factorial (BCHM10 Remark 3.10.5), so K_Z + f_*B is Q-Cartier and is ample over Z for the identity. So f⁺ = id_Z is a permitted step. This is the divisorial step of the textbook program.
- In both cases, X⁺ is an ample model of K + B over Z, so it is unique up to isomorphism over Z (BCHM10 3.6.5 (1)). So, with a Q-factorial X, every permitted step is the textbook step. This is the auditor's argument. It uses that a small f⁺ with K⁺ + B⁺ f⁺-ample is the ample model, which BCHM10 shows for the flip in the proof of 3.10.2. The readers should check the argument.
- If X is not Q-factorial, the definition still makes sense. In the divisorial case, K_Z + f_*B may fail to be Q-Cartier, and then the step is a small modification of Z. This is more general than BCHM10. See the draft finding `findings/1.yaml`.
- The definition does not exclude a trivial step. The condition `relativePicardNumberN1 f = 1` excludes an isomorphism f, since then the pull-back is all of N¹(X) and the rank is 0. So f contracts a curve C, with (K + B) · C < 0. Then f⁺ = f is not a permitted step, since K + B would be both f-ample and f-antiample on C. This is the auditor's argument.
- The module docstring says that the step can be "f itself when f is small". By the argument above, this case cannot occur. The code is right and the docstring is not. This is a docstring note for the readers. It does not change a theorem.
- ρ(X⁺/Z) is not constrained (docstring at line 144). In the Q-factorial case BCHM10 3.10.2 (4) gives ρ(X⁺/Z) = 1 as a theorem, so no condition is lost.
- `relativePicardNumberN1` is the dimension of N¹(X) modulo the pull-back of N¹(Z). KM98 defines ρ(X/Z) as the dimension of N¹(X/Z), the divisors modulo numerical equivalence on the contracted curves. For the contraction of a K-negative extremal ray, the two agree, by the exact sequence of KM98 Theorem 3.7 (4) (not checked). In general the auditor is not sure that they agree.
- The step asks that (X⁺, B⁺) is lc and that the next step has a canonical K⁺ (through the next `IsPermittedStep`). In the textbook these are theorems (BCHM10 3.10.2 (2), and the strict transform of a canonical divisor by a map that is an isomorphism in codimension one). They are conditions here, not results. If one of them failed for a real flip, programs would be shorter than in the textbook, and the termination theorem would be easier. See the F4 test below.
- The field is not restricted in the definition. The main theorems restrict it.

## Proposed verdict

Draft proposal, waiting for two readers: **faithful with a note**. The note: the step is the log canonical model of K + B over the target of the contraction. It is the textbook flip or divisorial step when X is Q-factorial. Without Q-factoriality it is more general. The docstring of the module names a case that cannot occur.

## A positive instance to try (F2)

- The blow-up f : Bl_p P^4_k → P^4_k of a point, with B = 0, its K-negative ray, and f⁺ = id. Show `IsPermittedStep`. This gives a program with n = 1.
- Francia's flip, as risk 2 of 06.5 asks. It is a threefold flip. `IsPermittedStep` does not fix the dimension, so the test applies to the definition, but not to the fourfold theorems.
- A toric flip of a 4-fold. A local model is the C^* action on A^5 with weights (1, 1, -1, -1, -1). The two quotients have exceptional loci P^2 and P^1. The auditor's computation: on the side with the P^2, K · ℓ = -3 + 2 = -1 for a line ℓ, so that side is K-negative and flips to the side with the P^1. The local model is not projective, so the test needs a projective toric 4-fold that contains it. The auditor did not build one.

## A trivial proof to try (F4)

- Try to prove `IsPermittedStep` with f⁺ = f for a small contraction. It must fail.
- Try to prove `IsPermittedStep` with f an isomorphism. It must fail, by ρ = 1.
- For the blow-up above, show that K⁺ = flipTransform f f⁺ K is canonical on X⁺ = P^4_k. If such a statement could not be proved, programs with n ≥ 2 could not exist. The source has `MMP/AlgebraicGeometry/MMP/Flip/FlipPreservesCanonical.lean`. A6 should check whether it covers the permitted step.

## What the auditor is not sure of

- The argument that every permitted step is the ample model, and so unique.
- The agreement of `relativePicardNumberN1` with the KM98 relative Picard number outside the case of an extremal ray.
- The auditor did not read `inverseTransformDivisor` and `RationalMap.transformDivisor`. The reading assumes that they are the strict transform and the push-forward.
- The toric example above is a sketch. It is not checked.