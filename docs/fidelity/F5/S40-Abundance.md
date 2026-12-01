# F5 round trip of S40 `Abundance`

- Lean name: `MinimalModel.Abundance`, in `MinimalModel/Statements/Abundance.lean` of tamnd/mmp-lean.
- Round trip: the first round trip of the S0 statements, before tamnd/mmp-lean#101. The statement did not change after it, up to mmp-lean commit c20dd75. The definitions that it uses changed only as the section "Changes after the first round trip" of `README.md` says.
- F5 in `records/fidelity.json`: no. A person must compare and sign, see `README.md`.

## The round trip

The heading of the first round trip was "11. Abundance n (Statements/Abundance.lean:12)". Its line numbers are of a copy with the file headers removed.

Lean reading: for an n-dimensional projective lc pair with K+Δ nef, K+Δ is semiample, meaning ~R a non-negative combination of Cartier divisors with basepoint-free multiples.

Literature: abundance conjecture.

Comparison: allows R-boundaries, whose standard reduction is to Q-boundaries. ThreefoldAbundance adds a rational-boundary hypothesis; this general version does not.

Verdict: faithful.

## The intended statement

The docstring at mmp-lean commit c20dd75. The model that wrote the round trip did not see it.

> S40, the abundance conjecture in dimension `n` (KM98 3.12 in spec 03). For each projective lc pair of dimension `n`, if `K + Δ` is nef, then it is semiample. This is open for `n ≥ 4`.

The Lean statement at mmp-lean commit c20dd75:

```lean
def Abundance [IsAlgClosed k] [CharZero k] (n : ℕ) : Prop :=
  ∀ A : PairModel k, A.X.dim = n → IsLc A.P → IsNef A.I A.P.KΔ → IsSemiample A.P.KΔ
```

## Checklist for the person who compares

Compare the round trip with the docstring above and with the source. Each item is a place where they could differ. Check each item, and write the answer next to it.

- [ ] Semiample for an `ℝ`-divisor: `ℝ`-linearly equivalent to a nonnegative combination of Cartier divisors that each have a free multiple. Confirm that this is the semiampleness of the abundance conjecture for `ℝ`-divisors.
- [ ] The boundary is an `ℝ`-boundary. The round trip notes that the conjecture is often stated for `ℚ`-boundaries. Confirm that the `ℝ` form is intended.
- [ ] Nef is computed with the `IntersectionData` of the model, on all curves. Confirm.
- [ ] The shared conventions of `README.md` hold for this statement.

## Sign-off

When each item is checked and the round trip means the intended statement, record F5 with your name and the date of the comparison:

```
mmp fidelity set -content . -comparer "NAME|YYYY-MM-DD" MinimalModel.Abundance F5=true
```
