# F5 round trip of S35 `MoriFibreSpaceOutput`

- Lean name: `MinimalModel.MoriFibreSpaceOutput`, in `MinimalModel/Statements/Models.lean` of tamnd/mmp-lean. It is S35, the Mori fibre space output of the program.
- Round trip: made on 2026-12-02 at mmp-lean commit d278229 by a fresh model instance, which read only a copy of `MinimalModel/Statements/Models.lean` and `Basic.lean` of `MinimalModel/Statements`, with every docstring and every comment removed.
- F5 in `records/fidelity.json`: no. A person must compare and sign, see `README.md`.

## The round trip

Lean reading: over an algebraically closed field of characteristic zero, let `A` be a `PairModel` (a projective normal variety `X`, a canonical divisor `K = div(ω)`, an effective `ℝ`-divisor `Δ` with `K + Δ` `ℝ`-Cartier, and intersection data) with `X` `ℚ`-factorial (each integral Weil divisor has a Cartier multiple), `(X, Δ)` klt (each coefficient of `Δ` below one and each log discrepancy over a divisorial valuation positive), and `K + Δ` not pseudo-effective (pseudo-effective means that for some ample `H`, `K + Δ + εH` is big for each `ε > 0`). Then there is a finite `Program` `A = A₀, A₁, …, Aₙ`, with a step `Aᵢ → Aᵢ₊₁` for each `i < n` (a birational extremal contraction with `-(K + Δ)` ample over its base, followed by a small contraction with `K + Δ` ample over the base, and the strict transform of the boundary), such that `Aₙ` is a Mori fibre space: there is a contraction `f : Xₙ → Z` over `k` with `dim Z < dim Xₙ`, extremal in the same sense, with `-(K + Δₙ)` ample over `Z`.

Literature: the round trip named Birkar, Cascini, Hacon and McKernan, Existence of minimal models for varieties of log general type, J. Amer. Math. Soc. 23 (2010), Corollary 1.3.3 (it was fairly sure of the number): if `(X, Δ)` is a `ℚ`-factorial projective klt pair with `K + Δ` not pseudo-effective, one can run a `(K + Δ)`-program with scaling of an ample divisor that ends with a Mori fibre space. The docstring cites Corollary 1.3.2.

Comparison: the `ℚ`-factorial klt pair, the hypothesis that `K + Δ` is not pseudo-effective and the program that ends with a Mori fibre space agree. Caveats: (1) BCHM work over `ℂ`, the statement over any algebraically closed field of characteristic zero, which is harmless; (2) BCHM give a program with scaling, the statement asks for some finite program, which matches "we may run" and is weaker; (3) the two kinds of step are one form (`g` the identity for a divisorial contraction, `g` small for a flip), and the later models need not be `ℚ`-factorial or klt, which holds in a real program; (4) the final Mori fibre space need not be `ℚ`-factorial or klt and its base need not be projective, so the conclusion is no stronger than the literature; (5) the extremality is "the contracted curves are numerically proportional", which agrees with the contraction of an extremal ray; (6) the intersection data are extra data, fixed on Cartier divisors, which adds a mild existence obligation for the later models; (7) klt, pseudo-effective, ample and big are the usual notions for `ℝ`-divisors; (8) prime divisors (coheight 1) and curves (height 1) depend on the order on the points of a scheme, which it could not check from these files; (9) the birational map is not recorded, and is implicit in the steps.

Verdict: Faithful with caveats: BCHM Corollary 1.3.3 with "some program" in place of "the program with scaling", over an algebraically closed field of characteristic zero, with no `ℚ`-factoriality, klt property or projective base asked of the final Mori fibre space. All these make the statement weaker than the literature, so BCHM implies it.

The round trip also listed definitions that it found suspicious, and said that none changes the meaning of the target: `NormalVariety.compactSpace` is only quasi-compactness, but `X` is projective and the base of a contraction is proper; `IsMoriFibreSpace` asks no `ℚ`-factoriality, klt property or projective base, which weakens the conclusion slightly but keeps `dim Z < dim X`, the extremality and the ampleness of `-(K + Δ)`; `IsStrictTransform` goes one way, which is enough since `g` is small; `MMPStepData` allows `g` the identity, for the divisorial steps, and `f` contracts a curve; `IntersectionData` is the riskiest part of the encoding but looks well defined; `LogDiscrepancyIs` is existential, and the presentations exist; `height` and `coheight` depend on the order convention (see point 4 of the first round trip above: Mathlib settles it).

## The intended statement

The docstring at mmp-lean commit d278229. The model that wrote the round trip did not see it.

> S35, the Mori fibre space output (BCHM Corollary 1.3.2, the absolute case). Let `(X, Δ)` be a projective `ℚ`-factorial klt pair such that `K + Δ` is not pseudo-effective. Then some program from `(X, Δ)` is finite and ends with a Mori fibre space. BCHM run the program with scaling of an ample divisor. The statement is about some program, as the source is. The row of spec 06.2.2 also asks that `Δ` is big; the source does not, and this statement does not.

The Lean statement at mmp-lean commit d278229:

```lean
def MoriFibreSpaceOutput [IsAlgClosed k] [CharZero k] : Prop :=
  ∀ A : PairModel k, IsQFactorial A.X → IsKlt A.P → ¬ IsPseudoEffective A.P.KΔ →
    ∃ p : Program A, ∃ n : ℕ, p.len = n ∧ IsMoriFibreSpace (p.model n)
```

## Checklist for the person who compares

Compare the round trip with the docstring above and with the sources. Each item is a place where they could differ. Check each item, and write the answer next to it.

- [ ] Confirm the number of the corollary in BCHM: the docstring cites Corollary 1.3.2, the round trip named Corollary 1.3.3.
- [ ] Caveat (2): the statement asks for some finite program, not the program with scaling. Confirm that this is what the docstring means.
- [ ] Caveat (4): `IsMoriFibreSpace` (`Basic.lean`) asks neither `ℚ`-factoriality nor the klt property of the end model, nor a projective base. Confirm that this weaker conclusion is the intended one.
- [ ] The docstring says that the row of spec 06.2.2 also asks that `Δ` be big, and that the source and the statement do not. Confirm this with BCHM.
- [ ] Check the shared conventions of `README.md` for this statement.

## Sign-off

When each item is checked and the round trip means the intended statement, record F5 with your name and the date of the comparison:

```
mmp fidelity set -content . -comparer "NAME|YYYY-MM-DD" MinimalModel.MoriFibreSpaceOutput F5=true
```
