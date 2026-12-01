# F5 round trip of S41 `NonVanishing`

- Lean name: `MinimalModel.NonVanishing`, in `MinimalModel/Statements/Abundance.lean` of tamnd/mmp-lean.
- Round trip: the first round trip of the S0 statements, before tamnd/mmp-lean#101. The statement did not change after it, up to mmp-lean commit c20dd75. The definitions that it uses changed only as the section "Changes after the first round trip" of `README.md` says.
- F5 in `records/fidelity.json`: no. A person must compare and sign, see `README.md`.

## The round trip

The heading of the first round trip was "12. NonVanishing n (Statements/Abundance.lean:15)". Its line numbers are of a copy with the file headers removed.

Lean reading: for an n-dimensional projective lc pair with K+Δ pseudo-effective, K+Δ is R-linearly equivalent to an effective R-divisor.

Literature: non-vanishing conjecture.

Verdict: faithful (R-linear form).

## The intended statement

The docstring at mmp-lean commit c20dd75. The model that wrote the round trip did not see it.

> S41, the non-vanishing conjecture in dimension `n` (spec 03). For each projective lc pair of dimension `n`, if `K + Δ` is pseudo-effective, then it is `ℝ`-linearly equivalent to an effective divisor. This is open for `n ≥ 4`.

The Lean statement at mmp-lean commit c20dd75:

```lean
def NonVanishing [IsAlgClosed k] [CharZero k] (n : ℕ) : Prop :=
  ∀ A : PairModel k, A.X.dim = n → IsLc A.P → IsPseudoEffective A.P.KΔ → IsREffective A.P.KΔ
```

## Checklist for the person who compares

Compare the round trip with the docstring above and with the source. Each item is a place where they could differ. Check each item, and write the answer next to it.

- [ ] The conclusion is `ℝ`-linear equivalence to an effective `ℝ`-divisor. Some sources state non-vanishing as `κ(K + Δ) ≥ 0` (a `ℚ`-linear form for `ℚ`-divisors). Confirm that the `ℝ`-linear form is intended.
- [ ] Pseudo-effective as in S33. Confirm.
- [ ] lc pairs with an `ℝ`-boundary, projective over `k`, dimension `n`. Confirm.
- [ ] The shared conventions of `README.md` hold for this statement.

## Sign-off

When each item is checked and the round trip means the intended statement, record F5 with your name and the date of the comparison:

```
mmp fidelity set -content . -comparer "NAME|YYYY-MM-DD" MinimalModel.NonVanishing F5=true
```
