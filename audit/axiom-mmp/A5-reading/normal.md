# A5 reading: normal (draft)

> Draft by the `auditor` role (spec 10.3). This reading is not signed. Two readers must read it and sign it (F6). The verdict below is a proposal only, and the readers decide it.

| Field | Value |
|---|---|
| step | A5 of spec 04.3 |
| source | AxiomMath/MMP at `1f9ade367087ec711a2ce1382bad279a5a0284c3` |
| library | AxiomMath/Stacks at `c496df0d9beea9deaeabcea8492605f9a0a2313b`, the revision in the `lake-manifest.json` of the source |
| risk (06.5) | none listed. It is part of risk 3 (a hidden or dropped hypothesis), since lc must not admit a non-normal X (14.5, severity 1 example). |
| state | draft |
| readers | none yet |

The auditor read the `.lean` files as text only. Nothing was built and no Lean ran. Paths are relative to the root of each repository. KM98 numbers are not checked against the book (Q-11). BCHM10 numbers are from the arXiv text math/0610203v2. The numbers of the journal version are not checked.

## The Lean text

The class `IsNormal` that the source uses is the class of AxiomMath/Stacks:

AxiomMath/Stacks, `StacksFrontier/AlgebraicGeometry/Properties/Normal.lean:84-90`:

```lean
/-- A scheme is normal if each stalk of its structure sheaf is a normal domain. -/
@[stacks 033I] class IsNormal (X : Scheme.{u}) : Prop where
  /-- Every local ring of a normal scheme is a domain. -/
  stalk_isDomain (x : X) : IsDomain (X.presheaf.stalk x)
  /-- Every local ring of a normal scheme is normal. -/
  stalk_normal (x : X) :
    IsIntegrallyClosed (X.presheaf.stalk x)
```

The normal variety of the source:

AxiomMath/MMP, `MMP/AlgebraicGeometry/Divisor/Basic.lean:114-117`:

```lean
/-- A variety is *normal* when it is normal as a scheme: every local ring is an integrally
closed domain. -/
@[mmp "def_km0_variety"]
def IsNormalVariety : Prop := IsVariety k f ∧ IsNormal X
```

## The textbook definition

- Stacks, Tag 033I: "A scheme X is normal if and only if for all x ∈ X the local ring O_{X,x} is a normal domain."
- A normal domain is a domain that is integrally closed in its field of fractions. KM98 and BCHM10 use the word normal in this sense.

## The differences

- The Lean class asks that each stalk is a domain and is integrally closed. This is the text of Tag 033I.
- `IsNormalVariety` is a variety in the sense of `variety.md` that is normal. This is the textbook normal variety.
- The auditor found no other `class IsNormal` in AxiomMath/MMP or in AxiomMath/Stacks. The auditor did not search Mathlib, since Mathlib is not on this machine. A4 must confirm that the name `IsNormal` in the source resolves to `AlgebraicGeometry.IsNormal` of AxiomMath/Stacks.

## Proposed verdict

Draft proposal, waiting for two readers: **faithful**.

## A positive instance to try (F2)

- Show `IsNormal` for the affine space `A^n_k`, from the fact that a polynomial ring over a field is integrally closed.
- Show `IsNormalVariety k` for `P^n_k`.

## A trivial proof to try (F4)

- Try to prove `IsNormal` for the cuspidal curve `Spec k[x, y]/(y^2 - x^3)`. It must fail, since the local ring at the origin is not integrally closed (the element y/x is integral and not in the ring).

## What the auditor is not sure of

- The name resolution of `IsNormal`, which A4 must confirm.
- The meaning of the Mathlib class `IsIntegrallyClosed` on a domain. The reading assumes the usual meaning.
