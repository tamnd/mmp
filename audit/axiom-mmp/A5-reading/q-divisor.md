# A5 reading: Q-divisor (draft)

> Draft by the `auditor` role (spec 10.3). This reading is not signed. Two readers must read it and sign it (F6). The verdict below is a proposal only, and the readers decide it.

| Field | Value |
|---|---|
| step | A5 of spec 04.3 |
| source | AxiomMath/MMP at `1f9ade367087ec711a2ce1382bad279a5a0284c3` |
| library | AxiomMath/Stacks at `c496df0d9beea9deaeabcea8492605f9a0a2313b`, the revision in the `lake-manifest.json` of the source |
| risk (06.5) | risk 7 (Q vs R). The main theorems take a Q-divisor B, so the boundary is rational, as S22 states. |
| state | draft |
| readers | none yet |

The auditor read the `.lean` files as text only. Nothing was built and no Lean ran. Paths are relative to the root of each repository. KM98 numbers are not checked against the book (Q-11). BCHM10 numbers are from the arXiv text math/0610203v2. The numbers of the journal version are not checked.

## The Lean text

The divisors with coefficients:

AxiomMath/MMP, `MMP/AlgebraicGeometry/Divisor/Basic.lean:175-192`:

```lean
/-- A *divisor with coefficients in `R`* on `X` is a finite formal `R`-linear combination
`∑ dᵢ Dᵢ` of pairwise distinct prime divisors, that is, an element of the free `R`-module on the
prime divisors of `X`. -/
abbrev DivisorWithCoeffs (R : Type*) [Zero R] (X : Scheme.{u}) := PrimeDivisor X →₀ R

/-- A *divisor* (Weil divisor) on `X` is a finite formal `ℤ`-linear combination of pairwise
distinct prime divisors, an element of the free abelian group `Div(X)` on the prime divisors. -/
@[mmp "def_km0_divisor"]
abbrev Divisor (X : Scheme.{u}) := DivisorWithCoeffs ℤ X

/-- A *`ℚ`-divisor* on `X` is a finite formal `ℚ`-linear combination of pairwise distinct prime
divisors, an element of `Div(X) ⊗_ℤ ℚ`. -/
@[mmp "def_km0_q_divisor"]
abbrev QDivisor (X : Scheme.{u}) := DivisorWithCoeffs ℚ X

/-- An *`ℝ`-divisor* on `X` is a finite formal `ℝ`-linear combination of pairwise distinct prime
divisors, an element of `Div(X) ⊗_ℤ ℝ`. -/
@[mmp "def_km0_real_divisor"]
```

The map from divisors to Q-divisors:

AxiomMath/MMP, `MMP/AlgebraicGeometry/Divisor/Basic.lean:417-420`:

```lean
/-- A divisor, regarded as a `ℚ`-divisor. -/
@[mmp "def_km0_q_divisor"]
def Divisor.toQDivisor : Divisor X →+ QDivisor X :=
  mapCoeffsAddMonoidHom (Int.castAddHom ℚ)
```

Cartier and Q-Cartier, from `Divisor/Principal.lean`, in a section with `variable [IsLocallyNoetherian X] [IsNormal X]` at line 530:

AxiomMath/MMP, `MMP/AlgebraicGeometry/Divisor/Principal.lean:534-545`:

```lean
/-- A unit `φ` of `K(X)` is a *local equation* of the divisor `D` on the open `U` if `D` and
`div(φ)` have the same coefficient at every prime divisor meeting `U`:
`D|_U = div(φ)|_U`. -/
@[mmp "def_km0_cartier_weil_divisor"]
def IsLocalEquation (D : Divisor X) (U : X.Opens) (φ : (RationalFunctions X)ˣ) : Prop :=
  ∀ E : PrimeDivisor X, (E.support ∩ U).Nonempty → D.coeff E = E.ord φ

/-- A divisor `D` on a normal scheme is *Cartier* if every point has an open neighbourhood `U`
on which `D` has a local equation, a unit `φ` of `K(X)` with `D|_U = div(φ)|_U`. -/
@[mmp "def_km0_cartier_weil_divisor"]
def IsCartier (D : Divisor X) : Prop :=
  ∀ x : X, ∃ U : X.Opens, x ∈ U ∧ ∃ φ : (RationalFunctions X)ˣ, D.IsLocalEquation U φ
```

AxiomMath/MMP, `MMP/AlgebraicGeometry/Divisor/Principal.lean:642-646`:

```lean

/-- A `ℚ`-divisor *is a Cartier divisor* if it has integral coefficients and the corresponding
divisor is Cartier. -/
@[mmp "def_km0_q_cartier"]
def IsCartierDivisor (D : QDivisor X) : Prop :=
```

AxiomMath/MMP, `MMP/AlgebraicGeometry/Divisor/Principal.lean:660-665`:

```lean

/-- A `ℚ`-divisor `D` on a normal scheme is *`ℚ`-Cartier* if there is a nonzero integer `m` such
that `mD` is a divisor (has integral coefficients) and is Cartier. -/
@[mmp "def_km0_q_cartier"]
def IsQCartier (D : QDivisor X) : Prop :=
  ∃ m : ℤ, m ≠ 0 ∧ (m • D).IsCartierDivisor
```

## The textbook definition

- Stacks, Tag 0BE2, part (2): a Weil divisor is a formal sum D = Σ n_Z Z over the prime divisors, where the set {Z | n_Z ≠ 0} is locally finite.
- BCHM10, Section 3.1: "We say that a Q-divisor D is Q-Cartier if some integral multiple is Cartier. We say that X is Q-factorial if every Weil divisor is Q-Cartier."
- BCHM10, Definition 3.1.1 (1) and (2): an R-divisor is an R-linear combination of prime divisors, and an R-Cartier divisor is an R-linear combination of Cartier divisors.
- KM98, Notation 0.4 (not checked) has the same notions of Q-divisor and Q-Cartier.
- On a normal scheme, a Weil divisor is Cartier if it is locally principal, that is, locally the divisor of a rational function (Har77, Chapter II, Section 6).

## The differences

- `PrimeDivisor X →₀ R` has finite support. A Weil divisor in Tag 0BE2 has locally finite support. On a quasi-compact X, locally finite and finite are the same. The main theorems take `[CompactSpace X]`, so the two agree there.
- `IsQCartier` asks for a nonzero integer m with mD integral and Cartier. BCHM10 says "some integral multiple". The integer must be nonzero, else every divisor is Q-Cartier. The Lean text has `m ≠ 0`. A negative m is allowed, which is the same, since -D is Cartier when D is (the lemma `IsCartierDivisor.neg` at line 655).
- `IsCartier` asks that every point has an open neighbourhood U and a unit φ of the function field with `D.coeff E = E.ord φ` for every prime divisor E that meets U. This is "locally principal" on a normal scheme, as in Har77.
- The boundary in the main theorems is a `QDivisor`. So the boundary is rational, as S22 says ("with rational boundary"). BCHM10 works with R-divisors. The log discrepancy of the source takes an `RDivisor` and the lc condition casts B to it (see `discrepancy.md`). The auditor sees no Q vs R problem here.

## Proposed verdict

Draft proposal, waiting for two readers: **faithful with a note**. The note: the support is finite, not locally finite. This agrees with the textbook on a quasi-compact X, which is the case of the main theorems.

## A positive instance to try (F2)

- On the quadric cone `Spec k[x, y, z]/(xz - y^2)`, show that a ruling L = V(x, y) is Q-Cartier (2L is the divisor of x) and that L is not Cartier.
- On `A^2_k`, show that `V(x)` is Cartier with local equation x.

## A trivial proof to try (F4)

- Try to show `IsQCartier` with `m = 0`. It must fail, since `m ≠ 0` is a condition. Without it, every Q-divisor would be Q-Cartier.
- Show that the Q-divisor (1/2)L on the quadric cone is Q-Cartier (m = 4), and that it is not a Cartier divisor (no integral coefficients).

## What the auditor is not sure of

- The auditor did not read the definition of `E.ord` on rational functions. The reading assumes that it is the valuation of the discrete valuation ring at the generic point of E.
