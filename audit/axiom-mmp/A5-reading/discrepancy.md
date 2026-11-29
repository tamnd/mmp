# A5 reading: discrepancy (draft)

> Draft by the `auditor` role (spec 10.3). This reading is not signed. Two readers must read it and sign it (F6). The verdict below is a proposal only, and the readers decide it.

| Field | Value |
|---|---|
| step | A5 of spec 04.3 |
| source | AxiomMath/MMP at `1f9ade367087ec711a2ce1382bad279a5a0284c3` |
| library | AxiomMath/Stacks at `c496df0d9beea9deaeabcea8492605f9a0a2313b`, the revision in the `lake-manifest.json` of the source |
| risk (06.5) | risk 5 (discrepancy conventions). |
| state | draft |
| readers | none yet |

The auditor read the `.lean` files as text only. Nothing was built and no Lean ran. Paths are relative to the root of each repository. KM98 numbers are not checked against the book (Q-11). BCHM10 numbers are from the arXiv text math/0610203v2. The numbers of the journal version are not checked.

## The Lean text

The source defines the log discrepancy, not the discrepancy. The variables of the section are at line 67 and 68: `[IsIntegral X] [IsLocallyNoetherian X] [IsNormal X]`. The docstring is at lines 70 to 74 and is not quoted here, because it holds a character that the writing rules of this repository do not allow. It says that a is the log discrepancy if a = 1 + coeff_F(K_{Y'} - g^*(K_X + B)), with K_X = div(ω) for a nonzero rational n-form ω, K_{Y'} = div(g^*ω), and K_X + B = Σ r_i C_i with C_i Cartier.

AxiomMath/MMP, `MMP/AlgebraicGeometry/Singularities/LogDiscrepancy.lean:75-86`:

```lean
@[mmp "def_shared_log_discrepancy"]
def IsLogDiscrepancy (n : ℕ) (B : RDivisor X) (D : DivisorOver k sX) (a : ℝ) : Prop :=
  haveI := D.isLocallyNoetherian
  haveI := D.isNormal
  MMP.Mori.IsNormalVariety k sX ∧ IsProper D.f ∧
    ∃ ω : MMP.Mori.RationalPluriForms sX n 1, ω ≠ 0 ∧
      (∃ K : Divisor X, K.IsCanonicalDivisor sX n ∧ ∀ Γ, K.coeff Γ = Γ.ordForm ω) ∧
      ∃ (m : ℕ) (r : Fin m → ℝ) (C : Fin m → Divisor X) (C' : Fin m → Divisor D.Y),
        (∀ i, (C i).IsCartier) ∧
        (∀ Γ : MMP.Mori.PrimeDivisor X, (Γ.ordForm ω : ℝ) + B.coeff Γ = ∑ i, r i * (C i).coeff Γ) ∧
        (∀ i, ∃ hC, (C i).IsPullback D.f hC (C' i)) ∧
        a = 1 + (D.ordPullback ω : ℝ) - ∑ i, r i * (C' i).coeff D.E
```

The divisor over X:

AxiomMath/MMP, `MMP/AlgebraicGeometry/Singularities/Discrepancy/Valuation.lean:196-212`:

```lean

/-- A *divisor over* a `k`-scheme `X` (a variety, in the source) is a triple `(Y, f, E)`, where
`f : Y ⟶ X` is a (not necessarily proper) birational morphism from a normal variety `Y` over `k`,
whose structure morphism is `f ≫ s_X`, and `E ⊆ Y` is a prime divisor. Two divisors over `X`
with the same valuation are identified by `MMP.Mori.DivisorOver.valuationSetoid`. -/
@[mmp "def_km2b_divisor_over"]
structure DivisorOver where
  /-- The normal variety `Y` on which the divisor lives. -/
  Y : Scheme.{u}
  /-- The birational morphism `f : Y ⟶ X`. -/
  f : Y ⟶ X
  /-- `Y`, with structure morphism `f ≫ s_X`, is a normal variety. -/
  isNormalVariety : IsNormalVariety k (f ≫ sX)
  /-- `f` is birational. -/
  isBirationalMorphism : IsBirationalMorphism f
  /-- The prime divisor `E ⊆ Y`. -/
  E : PrimeDivisor Y
```

## The textbook definition

- KM98, Definition 2.25 (not checked): for a birational morphism f : Y → X from a normal variety and K_X + Δ Q-Cartier, write K_Y + f^{-1}_*Δ = f^*(K_X + Δ) + Σ a(E, X, Δ) E. The number a(E, X, Δ) is the discrepancy. KM98 sets a(E, X, Δ) = -coeff_E(Δ) for a non-exceptional E.
- BCHM10, Section 3.1: "If we write K_Y + Γ = K_Y + Σ b_i Γ_i = g^*(K_X + ∆), where Γ_i are distinct prime divisors then the log discrepancy a(Γ_i, X, ∆) of Γ_i is 1 - b_i."
- So the log discrepancy is 1 plus the discrepancy of KM98.

## The differences

- The Lean relation gives a = 1 + ord_E(g^*ω) - coeff_E(Σ r_i g^*C_i). With K_X = div(ω) and K_Y = div(g^*ω), this is 1 + coeff_E(K_Y - g^*(K_X + B)). This is 1 plus the discrepancy of KM98 2.25, and it is the log discrepancy of BCHM10. The sign and the shift by 1 agree.
- The pull-back of K_X + B is computed from one presentation as an R-linear combination of Cartier divisors. This is the usual definition of the pull-back of an R-Cartier divisor.
- `IsLogDiscrepancy` is a relation, not a function. A priori, two choices of ω or of the presentation could give two values. The source has a uniqueness theorem, `IsLogDiscrepancy.unique`, at `MMP/AlgebraicGeometry/Singularities/LogDiscrepancyComparison.lean:507`. Its docstring says that the value does not depend on the form, on the presentation, or on n. The auditor did not read its proof or its section hypotheses. A6 can check it.
- The relation asks that `D.f` is proper. KM98 2.25 takes a birational morphism, and the divisors over X are the divisorial valuations with a centre on X. The auditor's reading is that this restriction loses no valuation, since every such valuation also lives on a normal variety proper and birational over X (take the closure of a model in a compactification over X and normalize). The auditor did not find the lemma for this in KM98 and is not sure of its number.
- The relation is empty for a D with an improper `D.f`. So the lc condition, which quantifies over all D, is over the proper ones only. See `lc.md`.
- The coefficients r_i are real, so the relation is in the R-divisor setting of BCHM10. For a Q-divisor B the value is rational. The auditor sees no Q vs R problem.

## Proposed verdict

Draft proposal, waiting for two readers: **faithful with a note**. The note: the definition is a relation, and the uniqueness of the value is a separate theorem of the source.

## A positive instance to try (F2)

- For the blow-up g : Y → A^2 of a point with exceptional curve E and B = 0, show `IsLogDiscrepancy` with a = 2.
- For the cone over the rational normal curve of degree d and the blow-up of the vertex, show the value a = 2/d.

## A trivial proof to try (F4)

- For `D = (X, id, E)` with a prime divisor E of X, show that the relation holds with a = 1 - coeff_E(B). This shows that the relation is not empty.
- Try to prove the relation for two different values of a for one D. It must fail, by `IsLogDiscrepancy.unique`.

## What the auditor is not sure of

- The auditor did not read `ordForm`, `ordPullback` and `IsPullback`. The reading assumes the usual order of a rational form along a prime divisor and the usual pull-back of a Cartier divisor.
- The exact KM98 reference for the fact that every divisorial valuation with a centre on X lives on a proper birational model.
