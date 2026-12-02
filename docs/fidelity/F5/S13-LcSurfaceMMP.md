# F5 round trip of S13 `LcSurfaceMMP`

- Lean name: `MinimalModel.LcSurfaceMMP`, in `MinimalModel/Statements/LowDim.lean` of tamnd/mmp-lean. It is S13, the minimal model program for lc surface pairs.
- Round trip: made on 2026-12-02 at mmp-lean commit 02061a1 by a fresh model instance, which read only a copy of `MinimalModel/Statements/LowDim.lean` and `Basic.lean` of `MinimalModel/Statements`, with every docstring and every comment removed.
- F5 in `records/fidelity.json`: no. A person must compare and sign, see `README.md`.

## The round trip

Lean reading: over an algebraically closed field of characteristic zero, let `A` be a `PairModel` (a projective normal variety `X`, a canonical divisor `K`, an effective `ℝ`-divisor `Δ` with `K + Δ` `ℝ`-Cartier, and intersection data `I`) with `dim X = 2` (the Krull dimension) and `(X, Δ)` lc (each coefficient of `Δ` at most one and each log discrepancy over a divisorial valuation at least zero; `X` need not be `ℚ`-factorial). Then `EveryProgramEnds A`: (i) there is no infinite sequence `A = M₀, M₁, …` with a step `Mᵢ → Mᵢ₊₁` for each `i`, and (ii) for each program of finite length `n`, the last model is minimal (`K + Δ` nef), or a Mori fibre space (an extremal contraction to a variety of smaller dimension with `-(K + Δ)` ample over it), or the start of a further step. A step `A → B` is a birational contraction `f : X → Z` that contracts a curve `C₀` and only curves whose classes are positive multiples of `[C₀]`, with `-(K + Δ)` ample over `Z`, together with a small birational contraction `g : X_B → Z` with `K_B + Δ_B` ample over `Z` and `Δ_B` the strict transform of `Δ`. On a surface `g` is an isomorphism, so each step is a divisorial contraction. So each run of the program from a projective lc surface pair, with any choice of the steps, ends with a minimal model or a Mori fibre space.

Literature: the round trip named Fujino, Minimal model theory for log surfaces, Publ. RIMS 48 (2012), Theorem 1.1 with the cone and contraction theorems of that paper (it was not sure of their numbers), for a normal surface over an algebraically closed field of characteristic zero, a boundary `ℝ`-divisor `Δ` with `K + Δ` `ℝ`-Cartier, `(X, Δ)` lc and `π : X → S` projective: the program over `S` runs, and ends with a minimal model or a Mori fibre space; it terminates since the Picard number drops at each step. It also named Tanaka (Nagoya Math. J. 216, 2014) for positive characteristic and Kollár and Mori (1998), Section 3.7, for the `ℚ`-factorial case.

Comparison: the lc pair of dimension two, the termination and the two ends agree. Caveats: (i) the statement is the absolute case, with `X` projective over `k`, not the case over a base `S`, so it is weaker than Fujino's form; (ii) an extremal contraction asks only that the contracted curves have proportional classes, not that they span an extremal ray of the closed cone; this allows possibly more steps, so the part on termination is stronger, but it still holds since each step contracts a curve and the Picard number drops; (iii) the statement is about every program, with any choice of the steps, and the further step must reach a projective `PairModel`, which Fujino's contraction gives, since the target is projective and `K + Δ` stays `ℝ`-Cartier; (iv) the models after the first step are not asked to be lc, which they are. The lc condition, the canonical divisor and the intersection numbers are the usual ones.

Verdict: Faithful with caveats: Fujino's minimal model program for lc surfaces in the absolute case, with steps given by proportional contracted curves rather than extremal rays of the closed cone, which makes termination slightly stronger but still true for surfaces.

The round trip also listed definitions that it found suspicious, and said that none changes the meaning of the target: `IsExtremalContraction` (`Basic.lean`) does not ask for an extremal ray of the closed cone (caveat (ii)); `IntersectionData` (`Basic.lean`) is free on divisors that are not `ℝ`-Cartier, which the target does not test; `IsMMPStep` and `MMPStepData` (`Basic.lean`) do not ask that the models after a step be lc, and the intersection data of `B` are free off the `ℝ`-Cartier divisors; `LogDiscrepancyIs` (`Basic.lean`) is a relation, with a unique value; `NormalVariety.dim` sends the degenerate values to zero; `Program` allows the length `⊤`, which `HasInfiniteProgram` covers.

## The intended statement

The docstring at mmp-lean commit 02061a1. The model that wrote the round trip did not see it.

> S13, the minimal model program for lc surface pairs (Fujino 2012, minimal model theory for log surfaces). Let `(X, Δ)` be a projective lc pair of dimension 2. Then each program from `(X, Δ)` runs and ends: each sequence of steps is finite, and each finite program extends to a program that ends with a minimal model or a Mori fibre space. A surface has no small contraction, so each step is a divisorial contraction.

The Lean statement at mmp-lean commit 02061a1:

```lean
def LcSurfaceMMP [IsAlgClosed k] [CharZero k] : Prop :=
  ∀ A : PairModel k, A.X.dim = 2 → IsLc A.P → EveryProgramEnds A
```

## Checklist for the person who compares

Compare the round trip with the docstring above and with the sources. Each item is a place where they could differ. Check each item, and write the answer next to it.

- [ ] Confirm with Fujino (2012) that the minimal model program for lc surfaces holds for a projective lc surface pair with a boundary `Δ` with real coefficients and `K + Δ` `ℝ`-Cartier, without `ℚ`-factoriality, and name the theorem.
- [ ] Caveat (i): the statement is the absolute case. Confirm that this is the case that the program and the docstring mean.
- [ ] Caveat (ii): `IsExtremalContraction` asks that the contracted curves have proportional classes. Confirm that each such contraction on a projective lc surface is a step of Fujino's program, or that termination still holds for these steps (the drop of the Picard number).
- [ ] `EveryProgramEnds` asks that no infinite program exists and that each finite program ends with a minimal model, a Mori fibre space or a further step (`Basic.lean`). Confirm that this is "each program runs and ends" of the docstring.
- [ ] Check the shared conventions of `README.md` for this statement.

## Sign-off

When each item is checked and the round trip means the intended statement, record F5 with your name and the date of the comparison:

```
mmp fidelity set -content . -comparer "NAME|YYYY-MM-DD" MinimalModel.LcSurfaceMMP F5=true
```
