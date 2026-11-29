# A5 reading: variety (draft)

> Draft by the `auditor` role (spec 10.3). This reading is not signed. Two readers must read it and sign it (F6). The verdict below is a proposal only, and the readers decide it.

| Field | Value |
|---|---|
| step | A5 of spec 04.3 |
| source | AxiomMath/MMP at `1f9ade367087ec711a2ce1382bad279a5a0284c3` |
| library | AxiomMath/Stacks at `c496df0d9beea9deaeabcea8492605f9a0a2313b`, the revision in the `lake-manifest.json` of the source |
| risk (06.5) | none listed. Risk 3 (a hidden or dropped hypothesis) and risk 8 (universe) touch the use of the class in the main theorems. |
| state | draft |
| readers | none yet |

The auditor read the `.lean` files as text only. Nothing was built and no Lean ran. Paths are relative to the root of each repository. KM98 numbers are not checked against the book (Q-11). BCHM10 numbers are from the arXiv text math/0610203v2. The numbers of the journal version are not checked.

## The Lean text

AxiomMath/MMP does not define a variety itself. It takes the class of AxiomMath/Stacks and gives it a local name.

AxiomMath/MMP, `MMP/AlgebraicGeometry/Divisor/Basic.lean:107-109`:

```lean
/-- A *variety* over a field `k` is a scheme `X` with a structure morphism `f : X ⟶ Spec k`
such that `X` is integral and `f` is separated and of finite type. -/
abbrev IsVariety : Prop := AlgebraicGeometry.IsVariety k f
```

AxiomMath/Stacks, `StacksFrontier/AlgebraicGeometry/Variety/Defs/Basic.lean:47-51`:

```lean
/-- A scheme over a field is a variety when it is integral and its structure morphism is
separated and of finite type. -/
@[stacks 020D, stacks 03RE "the variety clause"]
class IsVariety (k : Type u) [Field k] {X : Scheme.{u}} (f : X ⟶ Spec (.of k)) : Prop
    extends IsIntegral X, IsSeparated f, LocallyOfFiniteType f, QuasiCompact f
```

The projective variety:

AxiomMath/MMP, `MMP/AlgebraicGeometry/Divisor/Basic.lean:122-123`:

```lean
/-- A variety is *projective* when its structure morphism is projective. -/
abbrev IsProjectiveVariety : Prop := AlgebraicGeometry.IsProjectiveVariety k f
```

AxiomMath/Stacks, `StacksFrontier/AlgebraicGeometry/Variety/Defs/Projective.lean:80-86`:

```lean
/-- **Stacks Project, Tag 04L1.** A variety over a field is projective when its structure
morphism to the spectrum of the field is H-projective, equivalently projective. -/
@[stacks 04L1 "projective_variety"]
class IsProjectiveVariety (k : Type u) [Field k] {X : Scheme.{u}}
    (f : X ⟶ Spec (.of k)) : Prop extends IsVariety k f where
  /-- The structure morphism of a projective variety is H-projective. -/
  isProjective : IsProjectiveMorphism f
```

AxiomMath/Stacks, `StacksFrontier/AlgebraicGeometry/Morphisms/Proper/Projective.lean:105-110`:

```lean
/-- **Stacks Project, Tag 01W8 (H-projective).** A morphism `f : X ⟶ S` is H-projective if
for some `n` there is a closed immersion `X ⟶ ℙⁿ_S` over `S`. -/
@[stacks 01W8 "H-projective"]
def IsProjectiveMorphism (f : X ⟶ S) : Prop :=
  ∃ n : ℕ, ∃ i : X ⟶ projectiveSpaceOver n S,
    IsClosedImmersion i ∧ i ≫ (projectiveSpaceOver n S ↘ S) = f
```

## The textbook definition

- Stacks, Tag 020D: "Let k be a field. A variety is a scheme X over k such that X is integral and the structure morphism X → Spec(k) is separated and of finite type."
- Stacks, Tag 04L1, part (2): a variety X is projective if the structure morphism X → Spec(k) is projective. The tag also says that this holds if and only if X is isomorphic to a closed subscheme of a projective space over k.
- Stacks, Tag 01W8, part (2): a morphism X → S is H-projective if there is a closed immersion X → P^n_S over S.
- KM98, Notation 0.4 (as the module header of `Divisor/Basic.lean` cites it; not checked) and Har77, Chapter II, Section 4, use the same notion of variety, an integral separated scheme of finite type over k.

## The differences

- `LocallyOfFiniteType f` and `QuasiCompact f` together are "of finite type". This is the definition of a morphism of finite type in the Stacks Project. The Lean class is the text of Tag 020D.
- The Lean class does not ask for an algebraically closed field. Tag 020D does not ask for it either. The main theorems add `[IsAlgClosed k] [CharZero k]` as hypotheses, so the field matches KM98 and BCHM10 there. BCHM10 works over the complex numbers (Section 3.1). A field that is algebraically closed of characteristic zero is the usual setting of KM98.
- `IsProjectiveMorphism` is H-projective (Tag 01W8 (2)). Over a field the three notions of Tag 01W8 agree, as Tag 04L1 states. So the Lean class is the textbook projective variety.
- The main theorems do not take `IsVariety` as an instance. They take `[IsIntegral X] [CompactSpace X] [IsLocallyNoetherian X] [IsNormal X]`, and the field `isProjectiveVariety` of `Program` gives the rest. The auditor sees no dropped hypothesis here, but A6 must check that the instance hypotheses and the field agree.
- The main theorems fix `X : Scheme.{0}` and `k : Type`. This is risk 8 (universe). It does not change the mathematics, since every variety in the textbooks has a model in universe 0. The bridge must check that it can transport its objects to this universe.

## Proposed verdict

Draft proposal, waiting for two readers: **faithful**.

## A positive instance to try (F2)

- Show `IsVariety k (Spec k ⟶ Spec k)` for the identity, and `IsProjectiveVariety k` for `P^n_k`, with the closed immersion of `P^n_k` into itself.
- Show `IsProjectiveVariety k` for a closed integral subscheme of `P^n_k`, for example a smooth conic in `P^2_k`.

## A trivial proof to try (F4)

- Try to prove `IsVariety k f` for the empty scheme. It must fail, because the empty scheme is not integral.
- Try to prove `IsProjectiveVariety k` for the affine line. It must fail, because the affine line is not proper over k.

## What the auditor is not sure of

- The auditor did not read the Mathlib classes `IsIntegral`, `IsSeparated`, `LocallyOfFiniteType` and `QuasiCompact`. The reading assumes that they have their usual meaning.
