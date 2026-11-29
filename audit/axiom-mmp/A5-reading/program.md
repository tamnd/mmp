# A5 reading: Program (draft)

> Draft by the `auditor` role (spec 10.3). This reading is not signed. Two readers must read it and sign it (F6). The verdict below is a proposal only, and the readers decide it.

| Field | Value |
|---|---|
| step | A5 of spec 04.3 |
| source | AxiomMath/MMP at `1f9ade367087ec711a2ce1382bad279a5a0284c3` |
| library | AxiomMath/Stacks at `c496df0d9beea9deaeabcea8492605f9a0a2313b`, the revision in the `lake-manifest.json` of the source |
| risk (06.5) | risk 1 (some vs every program), risk 3 (a hidden or dropped hypothesis), risk 8 (universe) and risk 9 (inconsistent hypotheses). |
| state | draft |
| readers | none yet |

The auditor read the `.lean` files as text only. Nothing was built and no Lean ran. Paths are relative to the root of each repository. KM98 numbers are not checked against the book (Q-11). BCHM10 numbers are from the arXiv text math/0610203v2. The numbers of the journal version are not checked.

## The Lean text

From `Fourfold/Program.lean`, with `variable [IsIntegral X] [CompactSpace X] [IsLocallyNoetherian X] [IsNormal X]` at line 217:

AxiomMath/MMP, `MMP/AlgebraicGeometry/MMP/Fourfold/Program.lean:219-280`:

```lean
/-- A *program* from a projective lc pair `(X, B)`, with canonical divisor `K`: a number
`n ∈ ℕ ∪ {∞}` of birational steps; models `(X_i, B_i)`, `X₀ = X`, `X_{i+1} = Y i`, with canonical
divisors `K_i` (`K₀ = K`); for each `i < n` a `(K_i + B_i)`-negative extremal ray `R_i` of
`NE̅(X_i)` with birational contraction `f_i : X_i ⟶ Z_i` and a permitted step
`(X_{i+1}, B_{i+1}, f_i⁺)` for `(X_i, B_i, R_i, f_i)`, so that `B_{i+1}` is the strict transform
of `(f_i)_* B_i` and `K_{i+1} = (f_i⁺)⁻¹_* (f_i)_* K_i`; and, when `n < ∞`, optionally
(`hasFinal`) a final `(K_n + B_n)`-negative extremal ray `R_n` of `NE̅(X_n)` whose contraction
`g : X_n ⟶ T` (onto a normal projective variety, with `ρ(X_n/T) = 1` and `-(K_n + B_n)`
`g`-ample) is of fibre type, `dim T < dim X_n`. Every `(X_i, B_i)`, `i ≤ n`, is then a projective
lc pair. The data indexed by `i ≥ n` are unconstrained. -/
@[mmp "def_oai4_program"]
structure Program (K : Divisor X) (B : QDivisor X) where
  /-- The number of birational steps. -/
  n : ℕ∞
  /-- The models after the first: `X_{i+1} = Y i`. -/
  Y : ℕ → Scheme.{u}
  /-- The structure morphism of `X_{i+1}`. -/
  sY : ∀ i, Y i ⟶ Spec (.of k)
  [isIntegral : ∀ i, IsIntegral (Y i)]
  [compactSpace : ∀ i, CompactSpace (Y i)]
  [isLocallyNoetherian : ∀ i, IsLocallyNoetherian (Y i)]
  [isNormal : ∀ i, IsNormal (Y i)]
  /-- The canonical divisor `K_{i+1}` of `X_{i+1}`. -/
  KY : ∀ i, Divisor (Y i)
  /-- The boundary `B_{i+1}` on `X_{i+1}`. -/
  BY : ∀ i, QDivisor (Y i)
  /-- The extremal ray `R_i ⊆ N₁(X_i)`. -/
  R : ∀ i, Set (NumericalCurveClasses (modelStr sX sY i))
  /-- The target `Z_i` of the contraction of `R_i`. -/
  Z : ℕ → Scheme.{u}
  /-- The structure morphism of `Z_i`. -/
  sZ : ∀ i, Z i ⟶ Spec (.of k)
  /-- The contraction `f_i : X_i ⟶ Z_i` of `R_i`. -/
  f : ∀ i, modelSeq X Y i ⟶ Z i
  /-- The small morphism `f_i⁺ : X_{i+1} ⟶ Z_i` of the step. -/
  fp : ∀ i, Y i ⟶ Z i
  isProjectiveVariety : MMP.Mori.IsProjectiveVariety k sX
  isLogCanonicalPair : MMP.Intersection.IsLogCanonicalPair sX B
  isCanonicalDivisor : ∃ m : ℕ, K.IsCanonicalDivisor sX m
  isPermittedStep : ∀ i : ℕ, (i : ℕ∞) < n →
    IsPermittedStep (modelStr sX sY i) (sZ i) (sY i) (divisorSeq K KY i) (divisorSeq B BY i)
      (R i) (f i) (fp i)
  KY_eq : ∀ i : ℕ, (i : ℕ∞) < n → KY i = flipTransform (f i) (fp i) (divisorSeq K KY i)
  BY_eq : ∀ i : ℕ, (i : ℕ∞) < n → BY i = flipTransform (f i) (fp i) (divisorSeq B BY i)
  /-- Whether the program ends with a fibre-type ray. -/
  hasFinal : Prop
  /-- The final ray `R_n`, used when `hasFinal`. -/
  finalRay : Set (NumericalCurveClasses (modelStr sX sY n.toNat))
  /-- The target of the final contraction. -/
  T : Scheme.{u}
  /-- The structure morphism of `T`. -/
  sT : T ⟶ Spec (.of k)
  /-- The final contraction `g : X_n ⟶ T`. -/
  g : modelSeq X Y n.toNat ⟶ T
  final_spec : hasFinal → n ≠ ⊤ ∧
    IsNegativeExtremalRayOf (modelStr sX sY n.toNat)
      (Divisor.toQDivisor (divisorSeq K KY n.toNat) + divisorSeq B BY n.toNat) finalRay ∧
    IsContractionOfRay (modelStr sX sY n.toNat) sT finalRay g ∧
    MMP.Mori.IsProjectiveVariety k sT ∧ relativePicardNumberN1 (modelStr sX sY n.toNat) g = 1 ∧
    (-(Divisor.toQDivisor (divisorSeq K KY n.toNat) +
      divisorSeq B BY n.toNat)).HasRelativelyAmpleMultiple g ∧
    topologicalKrullDim T < topologicalKrullDim (modelSeq X Y n.toNat)
```

The models and divisors by index:

AxiomMath/MMP, `MMP/AlgebraicGeometry/MMP/Fourfold/Program.lean:174-189`:

```lean
/-- The sequence `X₀ = X, X₁ = Y₀, X₂ = Y₁, …` of the models of a program. -/
def modelSeq (X : Scheme.{u}) (Y : ℕ → Scheme.{u}) : ℕ → Scheme.{u}
  | 0 => X
  | i + 1 => Y i

/-- The structure morphisms of the models of a program. -/
def modelStr {Y : ℕ → Scheme.{u}} (sY : ∀ i, Y i ⟶ Spec (.of k)) :
    ∀ i, modelSeq X Y i ⟶ Spec (.of k)
  | 0 => sX
  | i + 1 => sY i

/-- The divisors `D₀ = D, D₁ = E₀, …` on the models of a program. -/
def divisorSeq {R : Type*} [Zero R] {Y : ℕ → Scheme.{u}} (D : DivisorWithCoeffs R X)
    (E : ∀ i, DivisorWithCoeffs R (Y i)) : ∀ i, DivisorWithCoeffs R (modelSeq X Y i)
  | 0 => D
  | i + 1 => E i
```

The two main theorems that use it (statements only; the proofs are not part of A5):

AxiomMath/MMP, `MMP/AlgebraicGeometry/MMP/Fourfold/AlgClosed/Termination.lean:59-66`:

```lean
/-- **Termination.** Let `(X, B)` be a projective lc fourfold pair over an algebraically closed
field of characteristic zero, with rational boundary. Every program `P` from `(X, B)` has finitely
many birational steps. -/
@[mmp "thm_oai4_main"]
public theorem Program.n_ne_top_of_isAlgClosed {k : Type} [Field k] [IsAlgClosed k] [CharZero k]
    {X : Scheme.{0}} {sX : X ⟶ Spec (.of k)} [IsIntegral X] [CompactSpace X]
    [IsLocallyNoetherian X] [IsNormal X] {K : Divisor X} {B : QDivisor X}
    (hdim : topologicalKrullDim X = 4) (P : Program sX K B) : P.n ≠ ⊤ :=
```

AxiomMath/MMP, `MMP/AlgebraicGeometry/MMP/Fourfold/AlgClosed/ProgramEndpoints.lean:272-292`:

```lean
/-- **Endpoints of maximal programs.** Let `(X, B)` be a projective lc fourfold pair over an
algebraically closed field of characteristic zero, and `P` a maximal program from `(X, B)`. Then
`P` has finitely many birational steps, and either its last model `(X_n, B_n)` is a projective lc
pair with canonical divisor `K_n` and `K_n + B_n` nef, or `P` has a final fibre-type ray and its
final contraction `P.g : X_n ⟶ T` is a Mori fibre space structure on `(X_n, B_n)`. -/
@[mmp "thm_main"]
public theorem Program.IsMaximal.isNefOnCurves_or_isMoriFibreSpace {k : Type} [Field k]
    [IsAlgClosed k] [CharZero k] {X : Scheme.{0}} {sX : X ⟶ Spec (.of k)} [IsIntegral X]
    [CompactSpace X] [IsLocallyNoetherian X] [IsNormal X] {K : Divisor X} {B : QDivisor X}
    (hdim : topologicalKrullDim X = 4) {P : Program sX K B} (hP : P.IsMaximal) :
    P.n ≠ ⊤ ∧
      ((MMP.Mori.IsProjectiveVariety k (modelStr sX P.sY P.n.toNat) ∧
          MMP.Intersection.IsLogCanonicalPair (modelStr sX P.sY P.n.toNat)
            (divisorSeq B P.BY P.n.toNat) ∧
          (∃ m : ℕ, Divisor.IsCanonicalDivisor (modelStr sX P.sY P.n.toNat) m
            (divisorSeq K P.KY P.n.toNat)) ∧
          QDivisor.IsNefOnCurves (modelStr sX P.sY P.n.toNat)
            (Divisor.toQDivisor (divisorSeq K P.KY P.n.toNat) + divisorSeq B P.BY P.n.toNat)) ∨
        (P.hasFinal ∧
          IsMoriFibreSpace (modelStr sX P.sY P.n.toNat) P.sT (divisorSeq K P.KY P.n.toNat)
            (divisorSeq B P.BY P.n.toNat) P.g)) :=
```

The A1 inventory gives these two paths without the directory `AlgClosed/`. The paths above are the ones at the pinned commit.

## The textbook definition

- BCHM10, after Definition 3.10.6: "The objective of the MMP is to produce either a log terminal model or a Mori fibre space." The text also says that there are several versions of the MMP, "depending on the singularities that are allowed" and "depending on the choices of negative extremal rays that are allowed (traditionally any choice of an extremal ray is acceptable)".
- BCHM10, Remark 3.10.9: the MMP with scaling. BCHM10 does not claim that every sequence of flips terminates.
- KM98, Chapter 3 (the program for Q-factorial pairs; numbers not checked): start with a Q-factorial projective pair. If K + Δ is nef, stop. Else take a (K + Δ)-negative extremal ray R and its contraction. If it is of fibre type, stop with a Mori fibre space. If it is divisorial, replace X by Z. If it is small, replace X by the flip. Repeat.
- Decision table 6.2.3 of the spec: "KM98 runs the MMP on Q-factorial pairs; AxiomMath/MMP does not assume it (04.3, A5)".

## The differences

- A `Program` is a sequence of n ∈ ℕ ∪ {∞} steps. Each step i < n is a permitted step for any (K_i + B_i)-negative extremal ray R_i (see `flip.md`). The ray is not fixed by a rule such as scaling. So the type contains every program, not one chosen program, as in the traditional MMP of the BCHM10 quote.
- The termination theorem `Program.n_ne_top_of_isAlgClosed` takes an arbitrary `P : Program sX K B` and concludes `P.n ≠ ⊤`. So it says that every program terminates, not that some program does. This is the form that risk 1 asks for. A6 must confirm it.
- The start is a projective lc pair with a canonical K. Q-factoriality is not a condition, on X or on the models. A Q-factorial lc program in the sense of BCHM10 3.10.1 and 3.10.4 is a `Program`, in the auditor's reading: a flip is a permitted step, and a divisorial contraction with f⁺ = id is a permitted step (see `flip.md`). So the termination theorem implies the termination of every Q-factorial lc program of the textbook. The readers must check this argument, and A6 must check it against the bridge.
- In the other direction, a `Program` can be more general than a textbook program, since its models need not be Q-factorial. A theorem about every `Program` is then a theorem about a larger class. The auditor sees no way in which this weakens the termination theorem.
- The boundary B is a Q-divisor and the pair is lc. The main theorems add an algebraically closed field of characteristic zero and dim X = 4. This matches S22, "every MMP for a projective lc 4-fold with rational boundary terminates".
- The data for i ≥ n are free (docstring at line 228). They do not change the meaning, since every condition is for i < n or at n.
- The last model has no own conditions in the structure. For n ≥ 1, the step n - 1 gives that (X_n, B_n) is lc and projective. The structure does not state that K_n is canonical. The endpoint theorem proves it in its conclusion.
- The theorems fix `X : Scheme.{0}` and `k : Type` (risk 8). The bridge must transport its objects to universe 0.
- Risk 9 asks whether the hypotheses can hold at all. A program with n = 0 needs only a projective lc pair with a canonical K, since all other data can be chosen freely. See the F4 test below.

## Proposed verdict

Draft proposal, waiting for two readers: **faithful with a note**. The note: Q-factoriality is not a condition, and the steps are the log canonical models of `flip.md`. Every Q-factorial lc program of the textbook is a `Program`, in the auditor's reading. The draft finding `findings/1.yaml` records the difference for the readers.

## A positive instance to try (F2)

- The program of length one from `Bl_p P^4_k` with B = 0: the blow-down to `P^4_k` with f⁺ = id. Then a final fibre type ray, `P^4_k → Spec k`. This program is maximal.
- A program for `Bl_p P^2 × P^2`, as in 04.3 A6, if the API allows it.

## A trivial proof to try (F4)

- Show that `Program sX K B` is not empty for `(P^4_k, 0)` with K = -5H. Take n = 0, `hasFinal` false, and any data for the rest. This shows that the termination theorem is not vacuous because of an empty type. It needs the lc test of `lc.md`.
- Build a program with n = 2, for example two blow-downs of a point blown up twice at different points of `P^4_k`. This tests that the step condition on the canonical divisor of the next model can hold (see `flip.md`).

## What the auditor is not sure of

- The argument that every Q-factorial textbook program is a `Program`. It uses the ample model argument of `flip.md` and the agreement of the two relative Picard numbers for ray contractions.
- Whether the paper behind the claim S22 runs the program in the same form, without Q-factoriality. The auditor did not read the paper for A5.
