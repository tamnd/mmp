# A5 reading: prime divisor (draft)

> Draft by the `auditor` role (spec 10.3). This reading is not signed. Two readers must read it and sign it (F6). The verdict below is a proposal only, and the readers decide it.

| Field | Value |
|---|---|
| step | A5 of spec 04.3 |
| source | AxiomMath/MMP at `1f9ade367087ec711a2ce1382bad279a5a0284c3` |
| library | AxiomMath/Stacks at `c496df0d9beea9deaeabcea8492605f9a0a2313b`, the revision in the `lake-manifest.json` of the source |
| risk (06.5) | none listed. |
| state | draft |
| readers | none yet |

The auditor read the `.lean` files as text only. Nothing was built and no Lean ran. Paths are relative to the root of each repository. KM98 numbers are not checked against the book (Q-11). BCHM10 numbers are from the arXiv text math/0610203v2. The numbers of the journal version are not checked.

## The Lean text

The source takes the structure of AxiomMath/Stacks:

AxiomMath/MMP, `MMP/AlgebraicGeometry/Divisor/Basic.lean:150-153`:

```lean
/-- A *prime divisor* on a scheme `X` is an irreducible and reduced closed subscheme of
codimension one, that is, an integral closed subscheme whose generic point has closure of
codimension one in `X`. -/
abbrev PrimeDivisor (X : Scheme.{u}) : Type u := AlgebraicGeometry.PrimeDivisor X
```

AxiomMath/Stacks, `StacksFrontier/AlgebraicGeometry/Divisors/PrimeDivisor.lean:54-67`:

```lean
/-- A prime divisor of a scheme is an integral closed subscheme of codimension one, presented by
its ideal sheaf. The codimension is that of the closure in the ambient scheme of the image of the
generic point of the subscheme. -/
@[stacks 0BE2 "part (1): prime divisors"]
structure PrimeDivisor (X : Scheme.{u}) where
  /-- The ideal sheaf cutting out the closed subscheme. -/
  idealSheaf : X.IdealSheafData
  /-- The closed subscheme is integral. -/
  integral : IsIntegral idealSheaf.subscheme
  /-- The closure of the image of the generic point has codimension one in the ambient scheme. -/
  codimension_one :
    letI := integral
    codimension (IrreducibleCloseds.closureSingleton
      (idealSheaf.subschemeι (_root_.genericPoint idealSheaf.subscheme))) = 1
```

## The textbook definition

- Stacks, Tag 0BE2, part (1): "Let X be a locally Noetherian integral scheme. A prime divisor is an integral closed subscheme Z ⊂ X of codimension 1."
- Har77, Chapter II, Section 6, and KM98, Notation 0.4 (not checked), use the same notion on a normal variety.

## The differences

- The Lean structure has no hypothesis on X. Tag 0BE2 states the definition for a locally Noetherian integral scheme. Every use in the main theorems is on a normal variety, so the extra generality does not change the meaning there.
- A prime divisor is given by its ideal sheaf, with the condition that the closed subscheme is integral. An integral closed subscheme is reduced, and a reduced closed subscheme is determined by its underlying closed set. So two different values of the structure are two different closed sets, and the free module `PrimeDivisor X →₀ R` does not count one prime divisor twice. This is the auditor's argument. A Lean lemma for it would help the readers.
- The codimension is the codimension in X of the closure of the image of the generic point. For an integral closed subscheme this closure is its support. So the condition is the codimension of the subscheme, as in Tag 0BE2.

## Proposed verdict

Draft proposal, waiting for two readers: **faithful with a note**. The note: the Lean structure has no hypothesis on X, so it is more general than Tag 0BE2. The two agree on a locally Noetherian integral scheme.

## A positive instance to try (F2)

- On `A^2_k = Spec k[x, y]`, build the prime divisor `V(x)`, with the ideal sheaf of the prime ideal `(x)`, and show that its codimension is one.

## A trivial proof to try (F4)

- Show that `PrimeDivisor (Spec k)` is empty, since the only irreducible closed set of a point has codimension zero.
- Try to build a prime divisor from a closed point of `A^2_k`. It must fail, since the codimension is two.

## What the auditor is not sure of

- The auditor did not read the definition of `codimension` on irreducible closed sets. The reading assumes that it is the Krull codimension, the supremum of the lengths of chains of irreducible closed sets that start at the given set.
