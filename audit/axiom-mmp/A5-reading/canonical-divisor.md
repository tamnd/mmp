# A5 reading: the canonical divisor K_X (draft)

> Draft by the `auditor` role (spec 10.3). This reading is not signed. Two readers must read it and sign it (F6). The verdict below is a proposal only, and the readers decide it.

| Field | Value |
|---|---|
| step | A5 of spec 04.3 |
| source | AxiomMath/MMP at `1f9ade367087ec711a2ce1382bad279a5a0284c3` |
| library | AxiomMath/Stacks at `c496df0d9beea9deaeabcea8492605f9a0a2313b`, the revision in the `lake-manifest.json` of the source |
| risk (06.5) | risk 3 (a hidden or dropped hypothesis: the field). Risk 5 (discrepancy conventions) depends on it. |
| state | draft |
| readers | none yet |

The auditor read the `.lean` files as text only. Nothing was built and no Lean ran. Paths are relative to the root of each repository. KM98 numbers are not checked against the book (Q-11). BCHM10 numbers are from the arXiv text math/0610203v2. The numbers of the journal version are not checked.

## The Lean text

The smooth locus:

AxiomMath/MMP, `MMP/AlgebraicGeometry/Divisor/Basic.lean:638-641`:

```lean
/-- The *smooth locus* `X_sm` of `f : X ⟶ Y`: the union of all opens `U ⊆ X` on which `f` is
smooth. -/
@[mmp "def_km0_smooth_locus"]
def smoothLocus : X.Opens := sSup {U : X.Opens | Smooth (U.ι ≫ f)}
```

The canonical sheaf of the smooth locus:

AxiomMath/MMP, `MMP/AlgebraicGeometry/Divisor/Canonical/Basic.lean:74-79`:

```lean
/-- The *canonical sheaf* `ω_{X_sm} = ⋀ⁿ Ω_{X_sm/k}` of the smooth locus `X_sm` of
`f : X ⟶ Spec k`: the `n`-th exterior power of the sheaf of relative differentials of
`X_sm ⟶ Spec k`. -/
@[mmp "def_km0_canonical_divisor"]
def canonicalSheaf (n : ℕ) : (smoothLocus f).toScheme.Modules :=
  Scheme.Hom.relativeDifferentialForms ((smoothLocus f).ι ≫ f) n
```

The canonical divisor. The docstring is at lines 85 to 91 and is not quoted here, because it holds a character that the writing rules of this repository do not allow. It says that the restriction of O_X(K) to the smooth locus is the canonical sheaf. It also says that over an imperfect field the smooth locus can be empty, and that then every divisor is a canonical divisor.

AxiomMath/MMP, `MMP/AlgebraicGeometry/Divisor/Canonical/Basic.lean:92-95`:

```lean
@[mmp "def_km0_canonical_divisor"]
def IsCanonicalDivisor (n : ℕ) (K : Divisor X) : Prop :=
  topologicalKrullDim X = n ∧
    Nonempty (K.divisorialSheaf.restrict (smoothLocus f).ι ≅ canonicalSheaf f n)
```

The divisorial sheaf O_X(D) is at `MMP/AlgebraicGeometry/Divisor/DivisorialSheaf.lean:461-467`. It is the subsheaf of rational functions φ with v_E(φ) + d_E ≥ 0 for every prime divisor E.

The pair, which uses the canonical divisor:

AxiomMath/MMP, `MMP/AlgebraicGeometry/Divisor/Canonical/Basic.lean:158-165`:

```lean
/-- A *pair* `(X, Δ)`: `X` is a normal variety over `k` and `Δ` is a `ℚ`-divisor on `X`, with
arbitrary rational coefficients, such that `K_X + Δ` is `ℚ`-Cartier for a canonical divisor `K_X`
of `X`. -/
@[mmp "def_km2a_pair"]
def IsPair (Δ : QDivisor X) : Prop :=
  IsNormalVariety k f ∧
    ∃ (n : ℕ) (K : Divisor X), K.IsCanonicalDivisor f n ∧
      (Divisor.toQDivisor K + Δ).IsQCartier
```

## The textbook definition

- Har77, Chapter II, Section 8: on a smooth variety X of dimension n, the canonical sheaf is ω_X = ∧^n Ω_{X/k}, and a canonical divisor K_X is a divisor with O_X(K_X) ≅ ω_X.
- KM98, Notation 0.4 (not checked): on a normal variety X, the canonical divisor K_X is the closure of a canonical divisor of the smooth locus. Since the singular locus of a normal variety has codimension at least two, K_X is well defined up to linear equivalence.
- BCHM10, Section 3.1: a log pair is "a normal variety X and an R-divisor ∆ ≥ 0 such that KX + ∆ is R-Cartier".

## The differences

- The Lean text asks that `O_X(K)` restricted to the smooth locus is isomorphic to `∧^n Ω` of the smooth locus. On a normal variety the complement of the smooth locus has codimension at least two (over a perfect field). A divisor on X is determined, up to linear equivalence, by its restriction to an open set whose complement has codimension at least two. So this is the KM98 notion.
- The number n must be the dimension of X, by the first conjunct. So `∃ n, K.IsCanonicalDivisor f n` does not let n be free.
- Over an imperfect field the smooth locus can be empty, and then every divisor is canonical. The docstring states this. The main theorems assume `[IsAlgClosed k] [CharZero k]`, so the case does not arise there.
- `MMP.Mori.IsPair` does not ask that Δ is effective. BCHM10 asks ∆ ≥ 0 for a log pair. The lc condition of the source adds `0 ≤ Δ.coeff P` (see `lc.md`), so the main theorems do have an effective boundary.
- `MMP.Mori.IsPair` asks for a Q-Cartier K + Δ. BCHM10 asks for R-Cartier. For a Q-divisor Δ the two are the same: if K + Δ is an R-linear combination of Cartier divisors, then it is also a Q-linear combination, since the conditions are linear equations with rational coefficients. This is the auditor's argument, not a Lean lemma.

## Proposed verdict

Draft proposal, waiting for two readers: **faithful with a note**. The note: the definition is vacuous over a field where the smooth locus is empty. This does not apply to the main theorems, which assume an algebraically closed field of characteristic zero.

## A positive instance to try (F2)

- On `A^n_k`, show that the zero divisor is canonical, since `Ω` is free of rank n.
- On `P^n_k`, show that -(n+1)H is canonical, for a hyperplane H.

## A trivial proof to try (F4)

- On `P^1_k`, try to prove that the zero divisor is canonical. It must fail, since the canonical sheaf of `P^1_k` has degree -2.
- Over an algebraically closed field, try to prove that every divisor of a normal variety is canonical. It must fail.

## What the auditor is not sure of

- The auditor did not read `relativeDifferentialForms` and assumes that it is the n-th exterior power of the sheaf of relative differentials.
- The isomorphism is of modules on the smooth locus. The auditor did not check that `restrict` is the restriction of a sheaf of modules to an open subscheme in the usual sense.
