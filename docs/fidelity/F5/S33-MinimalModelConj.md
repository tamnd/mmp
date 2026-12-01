# F5 round trip of S33 `MinimalModelConj`

- Lean name: `MinimalModel.MinimalModelConj`, in `MinimalModel/Statements/Models.lean` of tamnd/mmp-lean.
- Round trip: the first round trip of the S0 statements, before tamnd/mmp-lean#101. The statement did not change after it, up to mmp-lean commit c20dd75. The definitions that it uses changed only as the section "Changes after the first round trip" of `README.md` says.
- F5 in `records/fidelity.json`: no. A person must compare and sign, see `README.md`.

## The round trip

The heading of the first round trip was "10. MinimalModelConj n (Statements/Models.lean:29)". Its line numbers are of a copy with the file headers removed.

Lean reading: every n-dimensional projective lc pair (X,Δ) with K+Δ pseudo-effective has a minimal model B, meaning:
- (B,Δ_B) is projective and lc, with K_B+Δ_B nef;
- there is a birational map (field iso FF B ≅ FF X) under which every prime divisor of B is a divisor of X with the same Δ-coefficient (a birational contraction, Δ_B = pushforward of Δ);
- every divisor P of X contracted on B satisfies a(P,X,Δ) < a(P,B,Δ_B).

Literature: existence of log minimal models for lc pairs with pseudo-effective K+Δ (e.g. Birkar).

Comparison: the Lean definition does not require (B,Δ_B) to be Q-factorial dlt, which Birkar's notion of log minimal model does. Since a Q-factorial dlt minimal model is in particular lc, the literature statement implies the Lean one, so the Lean conjecture is at most as strong. Also absolute (projective over k), not relative.

Verdict: faithful (slightly weaker formulation).

## The intended statement

The docstring at mmp-lean commit c20dd75. The model that wrote the round trip did not see it.

> S33, the existence of minimal models (spec 03). Each projective lc pair of dimension `n` with `K + Δ` pseudo-effective has a minimal model in the sense of KM98 Definition 3.50. This is known for `n ≤ 4` and open for `n ≥ 5` (spec 01.1).

The Lean statement at mmp-lean commit c20dd75:

```lean
def MinimalModelConj [IsAlgClosed k] [CharZero k] (n : ℕ) : Prop :=
  ∀ A : PairModel k, A.X.dim = n → IsLc A.P → IsPseudoEffective A.P.KΔ → ∃ B, IsMinimalModel A B
```

## Checklist for the person who compares

Compare the round trip with the docstring above and with the source. Each item is a place where they could differ. Check each item, and write the answer next to it.

- [ ] The minimal model: `IsMinimalModel A B` asks that `B` is a projective lc pair with `K_B + Δ_B` nef, a birational map `X ⇢ B` given by an isomorphism of function fields, under which each prime divisor of `B` is a prime divisor of `X` with the same coefficient, and each divisor of `X` that `B` contracts has a smaller log discrepancy on `X` than on `B`. Compare with KM98 Definition 3.50, which the docstring cites.
- [ ] `ℚ`-factorial dlt: the round trip notes that `B` is not asked to be `ℚ`-factorial dlt, as in Birkar's log minimal models, so the Lean statement is at most as strong. Decide whether the intended statement is KM98 3.50 (as the docstring says) or Birkar's form.
- [ ] Absolute, not relative over a base. Confirm.
- [ ] The hypothesis: `K + Δ` pseudo-effective, `IsPseudoEffective`: for one ample `A`, `D + εA` is big for each `ε > 0`. Confirm that this is pseudo-effective in the usual sense.
- [ ] The shared conventions of `README.md` hold for this statement.

## Sign-off

When each item is checked and the round trip means the intended statement, record F5 with your name and the date of the comparison:

```
mmp fidelity set -content . -comparer "NAME|YYYY-MM-DD" MinimalModel.MinimalModelConj F5=true
```
