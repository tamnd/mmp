# A5 reading: log canonical (lc) (draft)

> Draft by the `auditor` role (spec 10.3). This reading is not signed. Two readers must read it and sign it (F6). The verdict below is a proposal only, and the readers decide it.

| Field | Value |
|---|---|
| step | A5 of spec 04.3 |
| source | AxiomMath/MMP at `1f9ade367087ec711a2ce1382bad279a5a0284c3` |
| library | AxiomMath/Stacks at `c496df0d9beea9deaeabcea8492605f9a0a2313b`, the revision in the `lake-manifest.json` of the source |
| risk (06.5) | risk 5 (discrepancy conventions) and risk 3 (a hidden or dropped hypothesis: the pair class and the coefficients). |
| state | draft |
| readers | none yet |

The auditor read the `.lean` files as text only. Nothing was built and no Lean ran. Paths are relative to the root of each repository. KM98 numbers are not checked against the book (Q-11). BCHM10 numbers are from the arXiv text math/0610203v2. The numbers of the journal version are not checked.

## The Lean text

AxiomMath/MMP, `MMP/AlgebraicGeometry/Singularities/LogDiscrepancy.lean:88-95`:

```lean
/-- **Log canonical pairs.** A pair `(X, Δ)` of a normal variety and an effective `ℚ`-divisor
with `K_X + Δ` `ℚ`-Cartier is *log canonical* if `A_{X,Δ}(v) ≥ 0` for every divisorial valuation
`v` of `X`. -/
@[mmp "def_shared_log_canonical_pair"]
def IsLogCanonicalPair (Δ : QDivisor X) : Prop :=
  MMP.Mori.IsPair sX Δ ∧ (∀ P, 0 ≤ Δ.coeff P) ∧
    ∀ (n : ℕ) (D : DivisorOver k sX) (a : ℝ),
      IsLogDiscrepancy sX n (MMP.Mori.QDivisor.toRDivisor Δ) D a → 0 ≤ a
```

The relation `IsLogDiscrepancy` and the structure `DivisorOver` are in `discrepancy.md`. The pair `MMP.Mori.IsPair` is in `canonical-divisor.md`.

## The textbook definition

- KM98, Definition 2.34 (not checked): let (X, Δ) be a pair with X normal, Δ = Σ a_i D_i with 0 ≤ a_i ≤ 1 (KM98 states the bound on the coefficients in the definition), and K_X + Δ Q-Cartier. The pair is log canonical if discrep(X, Δ) ≥ -1.
- BCHM10, Section 3.1: a log pair is "a normal variety X and an R-divisor ∆ ≥ 0 such that KX + ∆ is R-Cartier". The log discrepancy is 1 - b_i, and "the log discrepancy of (X, ∆) is then the infimum of the log discrepancy for every Γi and for every resolution". The pair is log canonical if this infimum is at least 0.

## The differences

- The Lean definition asks: a pair in the sense of `MMP.Mori.IsPair` (normal variety, K + Δ Q-Cartier), Δ ≥ 0, and a ≥ 0 for every log discrepancy a of every divisor D over X. This is BCHM10's definition, with the infimum written as "every value is at least 0".
- The divisors D over X include the non-exceptional ones, D = (X, id, E). For them the log discrepancy is 1 - coeff_E(Δ). So the Lean definition forces every coefficient of Δ to be at most 1. KM98 2.34, in the auditor's reading, states this bound separately. The source has lemmas named `coeff_le_one_of_isLogCanonicalPair` in several files. The two forms agree.
- KM98 uses the discrepancy over exceptional divisors only, with the bound on the coefficients. BCHM10 uses all divisors on all resolutions. For lc the two agree. The auditor recalls this as a standard fact of KM98, Chapter 2, but did not check the number of the statement.
- Only divisors over X with a proper `D.f` give a value (`discrepancy.md`). The auditor's reading is that this loses no divisorial valuation.
- The definition quantifies over all n. The canonical divisor condition forces n = dim X, so only one n gives a value.

## Proposed verdict

Draft proposal, waiting for two readers: **faithful with a note**. The note: the bound on the coefficients is not a separate clause. It follows from the non-exceptional divisors over X, as in BCHM10.

## A positive instance to try (F2)

- Show `IsLogCanonicalPair` for `(A^n_k, 0)` or `(P^4_k, 0)`. This needs the log discrepancy of every divisor over a smooth variety, which is at least 1. The source may have a lemma for smooth varieties or for log smooth pairs. A6 can look for it.
- Show `IsLogCanonicalPair` for `(A^2_k, L_1 + L_2)` with two lines through the origin.

## A trivial proof to try (F4)

- If no pair satisfied `IsLogCanonicalPair`, then `Program` would be an empty type and the termination theorem would be vacuous. So the positive instance above is also the F4 test for this definition.
- Try to prove `IsLogCanonicalPair` for `(A^2_k, 2L)` with a line L. It must fail, since the log discrepancy of L is -1.
- Try to prove it for the cuspidal cubic curve as a boundary with coefficient 1 in `A^2_k`. It must fail, since the pair is not lc at the cusp.

## What the auditor is not sure of

- The exact numbers of KM98 for the definition and for the corollary on exceptional divisors.
- Whether the source has a proof that a smooth variety with zero boundary is lc. The auditor did not search all files for it.
