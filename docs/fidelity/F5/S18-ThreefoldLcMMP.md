# F5 round trip of S18 `ThreefoldLcMMP`

- Lean name: `MinimalModel.ThreefoldLcMMP`, in `MinimalModel/Statements/LowDim.lean` of tamnd/mmp-lean. It is S18, the minimal model program for lc 3-folds.
- Round trip: made on 2026-12-02 at mmp-lean commit 9dff84e by a fresh model instance, which read only a copy of `MinimalModel/Statements/LowDim.lean` and `Basic.lean` of `MinimalModel/Statements`, with every docstring and every comment removed.
- F5 in `records/fidelity.json`: no. A person must compare and sign, see `README.md`.

## The round trip

Lean reading: over an algebraically closed field of characteristic zero, let `A` be a `PairModel` (a projective normal variety `X`, a canonical divisor `K = div(ω)` of a nonzero top form, an effective `ℝ`-divisor `Δ` with `K + Δ` `ℝ`-Cartier, and intersection data `I`, fixed to the degree on Cartier divisors and so to the usual pairing on `ℝ`-Cartier divisors) with `dim X = 3` and `(X, Δ)` lc (each coefficient of `Δ` at most one and each log discrepancy over a divisorial valuation at least zero). Then `EveryProgramEnds A`: (a) there is no infinite sequence `A = A₀, A₁, …` with a step `Aᵢ → Aᵢ₊₁` for each `i`, and (b) the last model of each program of finite length is minimal (`K + Δ` nef), or a Mori fibre space (an extremal contraction to a normal variety of smaller dimension with `-(K + Δ)` ample over it), or the start of a further step. A step `A → B` is a normal variety `Z` with a birational contraction `f : X_A → Z` that contracts a curve `C₀` and only curves whose classes are positive multiples of `[C₀]`, with `-(K + Δ)` ample over `Z`, and a small contraction `g : X_B → Z` with `K_B + Δ_B` ample over `Z` and `Δ_B` the strict transform of `Δ`; this is the format without `ℚ`-factoriality, a divisorial or flipping contraction followed by the lc model over `Z`. So each program from a projective lc 3-fold pair stops after finitely many steps, and it can stop only at a minimal model or a Mori fibre space.

Literature: the round trip did not know one theorem with exactly this form, and named its parts (it was not sure of the numbers): the cone and contraction theorems for lc pairs of Ambro (2003) and Fujino, Fundamental theorems for the log minimal model program, Publ. RIMS 47 (2011), which also sets out the program without `ℚ`-factoriality in the format of the statement; the existence of 3-fold log flips of Shokurov (1992) and Kollár et al. (1992), and of lc flips of Birkar (2012) and Hacon and Xu (2013); the termination of 3-fold log flips of Kawamata (1992) and Shokurov, 3-fold log models (1996), and Kollár and Mori (1998), Theorem 6.17, for the `ℚ`-factorial dlt case. It named Fujino, Foundations of the minimal model program (2017), as the closest single reference.

Comparison: the lc pair of dimension three, the steps, the termination and the two ends agree. Caveats: (i) `ℚ`-factoriality is not asked and the steps are those of Fujino, which is more general than the `ℚ`-factorial dlt program of Kollár and Mori but matches the lc literature; (ii) `Δ` has real coefficients, where some sources take `ℚ`-divisors; it believed the real case is known, but was not sure of the reference; (iii) the termination is for each program, not only for a program with scaling, a strong form that it believed is known in dimension three; (iv) `IsMinimal` asks only that `K + Δ` be nef, the usual end of a program; (v) `k` is any algebraically closed field of characteristic zero; (vi) `ω` and `I` are data, fixed up to choices that do not matter, and the ampleness of `K_B + Δ_B` over `Z` makes `X_B` the unique lc model over `Z`; (vii) the steps are not asked to keep the lc condition, which they do. It is a combination of several theorems, not one cited result.

Verdict: Faithful with caveats: the minimal model program for projective lc 3-fold pairs with an `ℝ`-boundary and without `ℚ`-factoriality (each program terminates, and it can go on until a nef model or a Mori fibre space), a combination of several theorems.

The round trip also listed definitions that it found suspicious, and said that none changes the meaning of the target: `PrimeDivisor` (coheight 1) and `Curve` (height 1) (`Basic.lean`) depend on the order on the points of a scheme, which it could not check from these files (see point 4 of the first round trip above: Mathlib settles it); `IntersectionData` (`Basic.lean`) would make the target vacuous if `IsIntersectionNumber` could not be met, but it found it can be met on projective varieties; `LogDiscrepancyIs` and `IsLc` (`Basic.lean`) have a value that does not depend on the local expression; `IsSmallHom` and `IsContraction` express small and `f_* 𝒪 = 𝒪`; `IsStrictTransform` goes one way, which fixes `Δ_B` since `f` is an isomorphism over the points of codimension one of `Z`; `IsExtremalContraction` asks for a contracted curve, which rules out trivial infinite programs; `IsRAmpleOver` is the usual ampleness over `Z`.

## The intended statement

The docstring at mmp-lean commit 9dff84e. The model that wrote the round trip did not see it.

> S18, the minimal model program for lc 3-folds (AxiomMath/MMP `projectiveLowerLogMMP_three`). Let `(X, Δ)` be a projective lc pair of dimension 3. Then each program from `(X, Δ)` runs and ends: each sequence of steps is finite, and each finite program extends to a program that ends with a minimal model or a Mori fibre space. The proof in the literature uses the existence of lc flips in dimension 3, the termination `T(3)` (S16), and the cone and contraction theorems for lc pairs (Fujino).

The Lean statement at mmp-lean commit 9dff84e:

```lean
def ThreefoldLcMMP [IsAlgClosed k] [CharZero k] : Prop :=
  ∀ A : PairModel k, A.X.dim = 3 → IsLc A.P → EveryProgramEnds A
```

## Checklist for the person who compares

Compare the round trip with the docstring above and with the sources. Each item is a place where they could differ. Check each item, and write the answer next to it.

- [ ] Confirm with Fujino (2011, 2017) and the termination of Kawamata (1992) or Shokurov (1996) that each program from a projective lc 3-fold pair with an `ℝ`-boundary terminates, without `ℚ`-factoriality and for any choice of the steps, and name the theorems.
- [ ] Caveat (iii): the termination is for each program, not only a program with scaling. Confirm that the sources give this for lc 3-folds without `ℚ`-factoriality.
- [ ] The docstring says that each finite program extends to one that ends with a minimal model or a Mori fibre space. Confirm that part (b) of `EveryProgramEnds` (`Basic.lean`), with the end "a further step starts here", is this.
- [ ] Caveat (ii): `Δ` has real coefficients. Confirm the reference for the real case.
- [ ] Check the shared conventions of `README.md` for this statement.

## Sign-off

When each item is checked and the round trip means the intended statement, record F5 with your name and the date of the comparison:

```
mmp fidelity set -content . -comparer "NAME|YYYY-MM-DD" MinimalModel.ThreefoldLcMMP F5=true
```
