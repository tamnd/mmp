# F5 round trip of S44 `LiuXuReduction`

- Lean name: `MinimalModel.LiuXuReduction`, in `MinimalModel/Statements/Abundance.lean` of tamnd/mmp-lean. It is S44, the reduction of Liu and Xu: non-vanishing gives abundance in numerical dimension at most one.
- Round trip: made on 2026-12-02 at mmp-lean commit 907aee7 by a fresh model instance, which read only a copy of `MinimalModel/Statements/Abundance.lean` and `Basic.lean` of `MinimalModel/Statements`, with every docstring and every comment removed.
- F5 in `records/fidelity.json`: no. A person must compare and sign, see `README.md`.

## The round trip

Lean reading: over an algebraically closed field of characteristic zero, fix `d` and assume `NonVanishing k d`: for each projective lc pair of dimension `d` with `K + Δ` pseudo-effective, `K + Δ` is `ℝ`-linearly equivalent to an effective `ℝ`-divisor. Let `A` be a `PairModel` (a projective normal variety `X`, a canonical divisor `K = div(ω)`, an effective `ℝ`-divisor `Δ` with `K + Δ` `ℝ`-Cartier, and intersection data, which are the degree on `ℝ`-Cartier divisors) with `dim X = d`, `(X, Δ)` lc (each coefficient of `Δ` at most one and each log discrepancy over a divisorial valuation at least zero), `K + Δ` nef and `numericalDim (K + Δ) ≤ 1`. Then `K + Δ` is semiample. `numericalDim D` is `⊥` if `D` is not pseudo-effective, and otherwise the largest `κ` such that `h⁰(⌊m D⌋ + A) ≥ c mᵏ` for infinitely many `m`, for some ample Cartier `A` and some `c > 0`: Nakayama's `κ_σ` on `X` itself, which is the usual numerical dimension for a nef `ℝ`-Cartier `D`.

Literature: the round trip read the statement as the reduction "non-vanishing implies abundance in numerical dimension one" for lc pairs, but it could not confirm the authors, the paper or the number of the theorem. It named related work: Lazić and Peternell, On generalised abundance I and II, for klt pairs with hypotheses of the program; Gongyo and Lehmann on reduction maps; Hashizume on lc pairs. It said that the case `ν = 0` is a theorem, of Nakayama for klt pairs and of Gongyo for lc pairs. It did not know the source of the docstring, Liu and Xu (arXiv:2505.05250).

Comparison: the hypothesis of non-vanishing in dimension `d`, the lc pair of dimension `d`, the hypotheses that `K + Δ` is nef with `ν ≤ 1` and the conclusion that it is semiample agree with the reading of the docstring. Caveats: (1) the statement assumes non-vanishing in dimension `d` for lc pairs with `ℝ`-boundaries; if the source assumes it only for klt pairs or `ℚ`-boundaries, the statement is weaker than the source, which is harmless; (2) the statement assumes nothing in dimension below `d`; if the source also needs the program, termination or abundance in lower dimensions, the statement is stronger than the theorem, and the round trip could not check this; (3) the case `ν = 0` is included, which is a theorem (S43); (4) `ν = ⊥` for a divisor that is not pseudo-effective also satisfies `ν ≤ 1`, but a nef divisor is pseudo-effective, so nothing changes; (5) `ν` is `κ_σ` on `X` with round-downs and an ample twist, not the numerical dimension by intersection numbers, and the two agree for a nef `ℝ`-Cartier divisor; (6) projective, absolute, `ℝ`-boundaries, over an algebraically closed field of characteristic zero; (7) nefness is measured with the intersection data of the model, which are fixed on `ℝ`-Cartier divisors.

Verdict: Faithful with caveats: the attribution to Liu and Xu could not be confirmed by the round trip, and a person must check whether the source needs hypotheses in dimension below `d` (caveat (2)).

The round trip also listed definitions that it found suspicious, and said that none changes the meaning of the target: `PrimeDivisor` (`coheight x = 1`) and `Curve` (`height c = 1`) are right only if the generic point is the top of the order on the points of the scheme (see the shared conventions); `IntersectionData` is model data, and the target would be empty if it could not exist, but it exists and is fixed on `ℝ`-Cartier divisors; `numericalDim` takes an `sSup` in `ℕ`, which is `0` for an empty or unbounded set and would then satisfy `ν ≤ 1` wrongly, but the set is bounded by `dim X` and contains `0` for a pseudo-effective `D` and a large `A`; `LogDiscrepancyIs` is existential, but a witness exists since `K + Δ` is `ℝ`-Cartier and `X` is proper; `IsDivisorial` asks for a transcendence degree at least `n - 1`, which by Abhyankar's inequality gives exactly the divisorial valuations; the hypothesis `NonVanishing` would make the target true for an empty reason if the definitions were broken, but with these definitions it is the open conjecture, known for `d ≤ 3`.

## The intended statement

The docstring at mmp-lean commit 907aee7. The model that wrote the round trip did not see it.

> S44, the reduction of Liu and Xu (arXiv:2505.05250). Fix `d`. Non-vanishing in dimension `d` (S41) gives abundance for the projective lc pairs of dimension `d` whose numerical dimension is at most one: if `K + Δ` is nef and `ν(K + Δ) ≤ 1`, then `K + Δ` is semiample. The numerical dimension is Nakayama's `κ_σ` (spec 06.5, risk 4). For a nef divisor it is the usual numerical dimension. The class is reduction.

The Lean statement at mmp-lean commit 907aee7:

```lean
def LiuXuReduction [IsAlgClosed k] [CharZero k] (d : ℕ) : Prop :=
  NonVanishing k d → ∀ A : PairModel k, A.X.dim = d → IsLc A.P → IsNef A.I A.P.KΔ →
    numericalDim A.P.KΔ ≤ 1 → IsSemiample A.P.KΔ
```

## Checklist for the person who compares

Compare the round trip with the docstring above and with the sources. Each item is a place where they could differ. Check each item, and write the answer next to it.

- [ ] Confirm with Liu and Xu (arXiv:2505.05250) the theorem that the statement records, and its number. The round trip could not confirm the source.
- [ ] Caveat (2): the statement assumes non-vanishing in dimension `d` only. Confirm that the source needs no hypothesis in dimension below `d` (the program, termination or abundance), or record the difference.
- [ ] Caveat (1): confirm that the source assumes non-vanishing for lc pairs with `ℝ`-boundaries, or for a smaller class, and that its conclusion is for lc pairs with `ℝ`-boundaries.
- [ ] Caveat (5): `numericalDim` (`Basic.lean`) is Nakayama's `κ_σ` on `X`. Confirm that for a nef `K + Δ` it is the numerical dimension of the source.
- [ ] Check the shared conventions of `README.md` for this statement.

## Sign-off

When each item is checked and the round trip means the intended statement, record F5 with your name and the date of the comparison:

```
mmp fidelity set -content . -comparer "NAME|YYYY-MM-DD" MinimalModel.LiuXuReduction F5=true
```
