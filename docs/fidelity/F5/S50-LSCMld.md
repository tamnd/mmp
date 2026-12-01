# F5 round trip of S50 `LSCMld`

- Lean name: `MinimalModel.LSCMld`, in `MinimalModel/Statements/Termination.lean` of tamnd/mmp-lean.
- Round trip: the first round trip of the S0 statements, before tamnd/mmp-lean#101. The statement did not change after it, up to mmp-lean commit c20dd75. The definitions that it uses changed only as the section "Changes after the first round trip" of `README.md` says.
- F5 in `records/fidelity.json`: no. A person must compare and sign, see `README.md`.

## The round trip

The heading of the first round trip was "14. LSCMld n (Statements/Termination.lean:26)". Its line numbers are of a copy with the file headers removed.

Lean reading: for every n-dimensional lc pair (X need not be projective) and every t ∈ R, there is an open U whose closed points are exactly the closed points x with mld(x) > t. In other words, x ↦ mld(x) on closed points is lower semicontinuous in the Zariski topology.

Literature: Ambro's LSC conjecture.

Comparison: stated only for lc pairs; Ambro allows all pairs, with mld = −∞. This is harmless.

Verdict: faithful.

## The intended statement

The docstring at mmp-lean commit c20dd75. The model that wrote the round trip did not see it.

> S50, the lower semicontinuity conjecture for minimal log discrepancies in dimension `n` (Ambro). For each lc pair of dimension `n` and each real `t`, the closed points `x` with `mld(x) > t` are the closed points of an open set.

The Lean statement at mmp-lean commit c20dd75:

```lean
def LSCMld [IsAlgClosed k] [CharZero k] (n : ℕ) : Prop :=
  ∀ (X : NormalVariety k) (P : Pair X), X.dim = n → IsLc P → ∀ t : ℝ,
    ∃ U : Set X.toScheme, IsOpen U ∧ ∀ x : X.toScheme, IsClosed ({x} : Set X.toScheme) →
      (x ∈ U ↔ (t : WithBot ℝ) < mld P x)
```

## Checklist for the person who compares

Compare the round trip with the docstring above and with the source. Each item is a place where they could differ. Check each item, and write the answer next to it.

- [ ] The form: for each `t`, there is an open set `U` whose closed points are exactly the closed points `x` with `mld(x) > t`. Confirm that this is lower semicontinuity of `x ↦ mld(x)` on the closed points, as Ambro states it.
- [ ] lc pairs only. Ambro's conjecture is for all pairs (with `mld = -∞` at points that are not lc). The round trip says that this is harmless. Confirm.
- [ ] The pairs need not be projective. Confirm.
- [ ] The shared conventions of `README.md` hold for this statement.

## Sign-off

When each item is checked and the round trip means the intended statement, record F5 with your name and the date of the comparison:

```
mmp fidelity set -content . -comparer "NAME|YYYY-MM-DD" MinimalModel.LSCMld F5=true
```
