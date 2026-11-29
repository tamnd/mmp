# A5 reading: Mori fibre space (draft)

> Draft by the `auditor` role (spec 10.3). This reading is not signed. Two readers must read it and sign it (F6). The verdict below is a proposal only, and the readers decide it.

| Field | Value |
|---|---|
| step | A5 of spec 04.3 |
| source | AxiomMath/MMP at `1f9ade367087ec711a2ce1382bad279a5a0284c3` |
| library | AxiomMath/Stacks at `c496df0d9beea9deaeabcea8492605f9a0a2313b`, the revision in the `lake-manifest.json` of the source |
| risk (06.5) | risk 3 (a hidden or dropped hypothesis: Q-factoriality and the class of the pair). |
| state | draft |
| readers | none yet |

The auditor read the `.lean` files as text only. Nothing was built and no Lean ran. Paths are relative to the root of each repository. KM98 numbers are not checked against the book (Q-11). BCHM10 numbers are from the arXiv text math/0610203v2. The numbers of the journal version are not checked.

## The Lean text

From `Fourfold/Program.lean`, with `variable [IsIntegral X] [CompactSpace X] [IsLocallyNoetherian X] [IsNormal X]` at line 110:

AxiomMath/MMP, `MMP/AlgebraicGeometry/MMP/Fourfold/Program.lean:112-126`:

```lean
/-- A *Mori fibre space structure* on a projective lc pair `(X, B)`, with canonical divisor `K`:
a projective surjective morphism `g : X ⟶ T` onto a normal projective variety `T` with
`g_* 𝒪_X = 𝒪_T` (a contraction), `ρ(X/T) = 1`, `dim T < dim X` and `-(K + B)` `g`-ample. -/
@[mmp "def_oai4_mori_fibre_space_endpoint"]
structure IsMoriFibreSpace (sT : T ⟶ Spec (.of k)) (K : Divisor X) (B : QDivisor X)
    (g : X ⟶ T) : Prop where
  isProjectiveVariety : MMP.Mori.IsProjectiveVariety k sX
  isLogCanonicalPair : MMP.Intersection.IsLogCanonicalPair sX B
  isCanonicalDivisor : ∃ n : ℕ, K.IsCanonicalDivisor sX n
  isContraction : IsContraction sX sT g
  isProjectiveVariety_target : MMP.Mori.IsProjectiveVariety k sT
  relativePicardNumber_eq_one : relativePicardNumberN1 sX g = 1
  dim_lt : topologicalKrullDim T < topologicalKrullDim X
  /-- The divisor `-(K + B)` is `g`-ample. -/
  hasRelativelyAmpleMultiple : (-(Divisor.toQDivisor K + B)).HasRelativelyAmpleMultiple g
```

`IsContraction` is in `contraction.md`. `relativePicardNumberN1` and `HasRelativelyAmpleMultiple` are in `flip.md`. The fibre type contraction of the source at `MMP/AlgebraicGeometry/Intersection/ConeOfCurves/Relative.lean:470-476` is a second notion, which the main theorems do not use.

## The textbook definition

- BCHM10, Definition 3.10.6: "Let (X, ∆) be a log canonical pair and f : X → Z be a projective morphism of normal varieties. Then f is a Mori fibre space if (1) X is Q-factorial and ∆ is an R-divisor, (2) f is a contraction morphism, ρ(X/Z) = 1 and dim Z < dim X, and (3) -(KX + ∆) is f-ample."
- KM98, Chapter 3 (not checked) uses the Mori fibre space as the end of the program for Q-factorial pairs with klt or dlt singularities.

## The differences

- The Lean structure asks: X a projective variety, (X, B) lc, K canonical, g a contraction onto a normal projective variety T, ρ(X/T) = 1, dim T < dim X, and -(K + B) g-ample. This is BCHM10 3.10.6 without condition (1), Q-factoriality.
- The pair is lc, as in BCHM10 3.10.6. KM98 runs the program for Q-factorial dlt or klt pairs. The Lean endpoint is in the BCHM10 setting for the class of the pair, but not for Q-factoriality.
- ρ(X/T) is `relativePicardNumberN1`, the dimension of N¹(X) modulo the pull-back of N¹(T). See `flip.md` for its relation to the KM98 notion.
- The target T is a projective variety. BCHM10 asks only for a projective morphism of normal varieties, in a relative setting. In the absolute projective setting of the main theorems, T is projective in both.
- The endpoint theorem `Program.IsMaximal.isNefOnCurves_or_isMoriFibreSpace` (`MMP/AlgebraicGeometry/MMP/Fourfold/AlgClosed/ProgramEndpoints.lean:278`) gives this structure at the end of a maximal program. Without Q-factoriality, this endpoint is weaker in form than a Mori fibre space of BCHM10. This is the draft finding `findings/1.yaml`.

## Proposed verdict

Draft proposal, waiting for two readers: **faithful with a note**. The note: Q-factoriality is not a condition. So the structure is more general than BCHM10 3.10.6, and a Mori fibre space at the end of a program need not be Q-factorial. The readers must decide the effect, in the draft finding `findings/1.yaml`.

## A positive instance to try (F2)

- The projection `P^1_k × P^3_k → P^3_k`, or `P^4_k → Spec k`, with B = 0. For `P^4_k → Spec k`: ρ = 1, dim 0 < 4, and -K is ample.

## A trivial proof to try (F4)

- Try to prove `IsMoriFibreSpace` for the identity of `P^4_k`. It must fail, since dim T < dim X fails.
- Try to prove it for `P^4_k → Spec k` with K = 6H. It must fail, since 6H is not a canonical divisor of `P^4_k`. A canonical divisor is linearly equivalent to -5H.

## What the auditor is not sure of

- Whether the lack of Q-factoriality changes the meaning of the endpoint theorem in a way that matters to S22 and to the bridge. See the draft finding.
