# A5 reading: IsMaximal (draft)

> Draft by the `auditor` role (spec 10.3). This reading is not signed. Two readers must read it and sign it (F6). The verdict below is a proposal only, and the readers decide it.

| Field | Value |
|---|---|
| step | A5 of spec 04.3 |
| source | AxiomMath/MMP at `1f9ade367087ec711a2ce1382bad279a5a0284c3` |
| library | AxiomMath/Stacks at `c496df0d9beea9deaeabcea8492605f9a0a2313b`, the revision in the `lake-manifest.json` of the source |
| risk (06.5) | risk 1 (some vs every program), in its second part: a program that stops early must not be maximal. |
| state | draft |
| readers | none yet |

The auditor read the `.lean` files as text only. Nothing was built and no Lean ran. Paths are relative to the root of each repository. KM98 numbers are not checked against the book (Q-11). BCHM10 numbers are from the arXiv text math/0610203v2. The numbers of the journal version are not checked.

## The Lean text

AxiomMath/MMP, `MMP/AlgebraicGeometry/MMP/Fourfold/Program.lean:287-294`:

```lean
/-- A program with `n` birational steps is *maximal* if `n = ∞`, or `n < ∞` and
`D_n = K_{X_n} + B_n` is nef, or `n < ∞` and the program has a final fibre-type ray. -/
@[mmp "def_oai4_maximal_program"]
def Program.IsMaximal (P : Program sX K B) : Prop :=
  P.n = ⊤ ∨
    (P.n ≠ ⊤ ∧ QDivisor.IsNefOnCurves (modelStr sX P.sY P.n.toNat)
      (Divisor.toQDivisor (divisorSeq K P.KY P.n.toNat) + divisorSeq B P.BY P.n.toNat)) ∨
    P.hasFinal
```

The field `hasFinal` and its condition `final_spec` are in `program.md`, lines 263 to 280 of `Fourfold/Program.lean`.

## The textbook definition

- KM98, Chapter 3 (not checked), and BCHM10, after Definition 3.10.6: the program ends when K + Δ is nef (a minimal model), or when the contraction of the chosen negative ray is of fibre type (a Mori fibre space). If K + Δ is not nef and the contraction is birational, the program goes on.

## The differences

- `IsMaximal` holds in three cases: n = ∞; n < ∞ and K_n + B_n is nef; or the program has a final fibre type ray. These are the textbook ends, plus the infinite program.
- The infinite case is not a textbook end, but the termination theorem says that it does not occur. So for the endpoint theorem it is harmless.
- A program that stops at a finite n with K_n + B_n not nef and no final ray is not maximal. This is the condition that 04.3 A6 and the severity 1 example of 14.5 ask for.
- A program can stop with a fibre type ray even when a birational ray also exists. The textbook allows this, since any negative ray may be chosen.
- `hasFinal` is a field of the program, so it is data the program carries, not a property of the last model. `final_spec` gives the ray, the contraction and its conditions whenever `hasFinal` holds. So `P.hasFinal` cannot hold without a real final contraction.
- The nef condition uses `QDivisor.IsNefOnCurves`, which asks that K_n + B_n is Q-Cartier (see `nef-on-curves.md`).

## Proposed verdict

Draft proposal, waiting for two readers: **faithful**.

## A positive instance to try (F2)

- The program from `P^4_k` with B = 0, n = 0, and the final ray of `P^4_k → Spec k`. Show that it is maximal by its third case.

## A trivial proof to try (F4)

- Take the program with n = 0 from `(P^4_k, 0)` and `hasFinal` false. Try to prove `IsMaximal`. It must fail, since -5H is not nef. This is the test that a program that stops early is not maximal.
- Try to prove `IsMaximal` for every program with n = 0. It must fail by the test above.

## What the auditor is not sure of

- The auditor did not try to construct the final ray data in Lean. The F2 test needs the class of a line in `P^4_k` and the contraction to a point.
