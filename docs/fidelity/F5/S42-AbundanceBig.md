# F5 round trip of S42 `AbundanceBig`

- Lean name: `MinimalModel.AbundanceBig`, in `MinimalModel/Statements/Abundance.lean` of tamnd/mmp-lean. It is S42, abundance for a big log canonical divisor.
- Round trip: made on 2026-12-02 at mmp-lean commit 907aee7 by a fresh model instance, which read only a copy of `MinimalModel/Statements/Abundance.lean` and `Basic.lean` of `MinimalModel/Statements`, with every docstring and every comment removed.
- F5 in `records/fidelity.json`: no. A person must compare and sign, see `README.md`.

## The round trip

Lean reading: over an algebraically closed field of characteristic zero, let `A` be a `PairModel` (a projective normal variety `X`, a canonical divisor `K = div(ω)` of a rational top form, an effective `ℝ`-divisor `Δ` with `K + Δ` `ℝ`-Cartier, and intersection data `I`, which agree with the degree on Cartier divisors and are linear on `ℝ`-Cartier divisors) with `(X, Δ)` klt (each coefficient of `Δ` below one and each log discrepancy over a divisorial valuation positive), `K + Δ` nef (`(K + Δ) · C ≥ 0` for each integral curve `C`) and `K + Δ` big (`ℝ`-linearly equivalent to an ample divisor plus an effective divisor). Then `K + Δ` is semiample: it is `ℝ`-linearly equivalent to a combination with coefficients at least zero of Cartier divisors that have a free multiple. The statement covers each dimension at once.

Literature: the round trip read the statement as the big case of abundance, a theorem: for `ℚ`-boundaries the base point free theorem of Kawamata and Shokurov, KM98 Theorem 3.3 with `D = K + Δ` (and Kawamata, Matsuda and Matsuki, Theorem 3-1-1), since `a D - (K + Δ) = (a - 1)(K + Δ)` is nef and big for `a ≥ 2`; for `ℝ`-boundaries the base point free theorem of Birkar, Cascini, Hacon and McKernan, J. Amer. Math. Soc. 23 (2010), which it gave as Theorem 3.9.1 without certainty about the number, and Fujino's fundamental theorems of the log minimal model program.

Comparison: the klt pair, the hypotheses that `K + Δ` is nef and big and the conclusion that it is semiample agree with the reading of the docstring. Caveats: (1) `Δ` has real coefficients and semiample is the `ℝ`-version, a combination of semiample Cartier divisors, which matches BCHM rather than KM98 Theorem 3.3 and is equivalent to `K + Δ ∼_ℝ f*H` with `H` ample; (2) the statement is absolute, over `Spec k`, where the literature works over a base `U`, which is a special case; (3) the field is algebraically closed of characteristic zero, where the literature needs only characteristic zero; (4) the `PairModel` carries a chosen `K`, `ω` and `I`, but nefness does not depend on `I`, since `I` is the degree on `ℝ`-Cartier divisors, and such an `I` always exists; (5) big is "ample plus effective" up to `ℝ`-linear equivalence, not a positive volume, which is equivalent for `ℝ`-Cartier divisors on projective varieties; (6) the condition of `IsKlt` that each coefficient of `Δ` is below one follows from the log discrepancies, so it is redundant and harmless; (7) there is no parameter for the dimension, as in the theorem.

Verdict: Faithful with caveats: the absolute form with `ℝ`-boundary of the big case of abundance (the base point free theorem for a nef and big `K + Δ` of a klt pair), over an algebraically closed field of characteristic zero.

The round trip also listed definitions that it found suspicious, and said that none changes the meaning of the target: `PrimeDivisor` (`coheight x = 1`) and `Curve` (`height c = 1`) are right only if the generic point is the top of the order on the points of the scheme, as for the specialisation order; with the opposite order prime divisors and curves would swap, and the statement would be wrong outside dimension 2 (see the shared conventions); `Scheme.ord` in `ordAt` comes from a file that it did not read; `LogDiscrepancyIs` and `FormOrd` would make `IsKlt` collapse to "coefficients below one" if they could never hold, but it checked that they hold for each divisorial valuation; `IsDivisorial` truncates `X.dim - 1` in `ℕ` for `dim X ≤ 1`, which is still right; `IntersectionData.dot` is free on divisors that are not `ℝ`-Cartier, which does not matter for `K + Δ`; `IsSemiample` with no summand allows `K + Δ ∼_ℝ 0`, which is semiample; `NormalVariety.dim` has a default value that does not matter for varieties.

## The intended statement

The docstring at mmp-lean commit 907aee7. The model that wrote the round trip did not see it.

> S42, abundance for a big log canonical divisor (the base point free theorem with `D = K + Δ`, KM98 Theorem 3.3; for a boundary with real coefficients, BCHM). For each projective klt pair such that `K + Δ` is nef and big, `K + Δ` is semiample.

The Lean statement at mmp-lean commit 907aee7:

```lean
def AbundanceBig [IsAlgClosed k] [CharZero k] : Prop :=
  ∀ A : PairModel k, IsKlt A.P → IsNef A.I A.P.KΔ → IsBig A.P.KΔ → IsSemiample A.P.KΔ
```

## Checklist for the person who compares

Compare the round trip with the docstring above and with the sources. Each item is a place where they could differ. Check each item, and write the answer next to it.

- [ ] Confirm the number of the base point free theorem for `ℝ`-divisors in BCHM (the round trip gave Theorem 3.9.1 without certainty), or name the source of the case with `ℝ`-boundary that the docstring means by "BCHM".
- [ ] Caveat (1): `IsSemiample` (`Basic.lean`) is a combination with coefficients at least zero of Cartier divisors with a free multiple. Confirm that this is the semiampleness of the source for an `ℝ`-divisor.
- [ ] Caveat (2): the statement is the absolute case over `k`. Confirm that this is the case of the source or a special case of it.
- [ ] Check the shared conventions of `README.md` for this statement.

## Sign-off

When each item is checked and the round trip means the intended statement, record F5 with your name and the date of the comparison:

```
mmp fidelity set -content . -comparer "NAME|YYYY-MM-DD" MinimalModel.AbundanceBig F5=true
```
