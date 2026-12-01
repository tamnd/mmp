# F5 round trip of S28 `ShokurovReduction`

- Lean name: `MinimalModel.ShokurovReduction`, in `MinimalModel/Statements/Termination.lean` of tamnd/mmp-lean.
- Round trip: the first round trip of the S0 statements, before tamnd/mmp-lean#101. The statement did not change after it, up to mmp-lean commit c20dd75. The definitions that it uses changed only as the section "Changes after the first round trip" of `README.md` says.
- F5 in `records/fidelity.json`: no. A person must compare and sign, see `README.md`.

## The round trip

The heading of the first round trip was "7. ShokurovReduction n (Statements/Termination.lean:31)". Its line numbers are of a copy with the file headers removed.

Lean reading: ACCMld n ∧ LSCMld n ⇒ Termination n.

Literature: Shokurov (2004, Letters of a bi-rationalist V): ACC + LSC for mlds in dimension n imply termination of log flips in dimension n.

Comparison: the implication's shape matches. CHECK: confirm Shokurov's theorem covers lc pairs and non-Q-factorial flips with R-coefficients, as Termination n is stated, rather than only Q-factorial klt/dlt pairs. Note that both hypotheses are full-strength (all DCC coefficient sets, all lc pairs), which is the standard form.

Verdict: faithful in shape; scope needs a source check.

## The intended statement

The docstring at mmp-lean commit c20dd75. The model that wrote the round trip did not see it.

> S28, Shokurov's reduction (Shokurov 2004). The ACC and the lower semicontinuity of the minimal log discrepancies in dimension `n` give the termination of flips in dimension `n`. The `reader` role checks the class of pairs of the source (klt or lc) before F5.

The Lean statement at mmp-lean commit c20dd75:

```lean
def ShokurovReduction [IsAlgClosed k] [CharZero k] (n : ℕ) : Prop :=
  ACCMld k n → LSCMld k n → Termination k n
```

## Checklist for the person who compares

Compare the round trip with the docstring above and with the source. Each item is a place where they could differ. Check each item, and write the answer next to it.

- [ ] The shape: `ACCMld k n → LSCMld k n → Termination k n`, with the same `n` in the three. Confirm that Shokurov 2004 has the same dimension in the hypotheses and the conclusion.
- [ ] The class of pairs: `Termination k n` is for lc pairs with `ℝ`-boundary and flips without `ℚ`-factoriality. The docstring says that the `reader` role checks the class of pairs of the source (klt or lc). Compare with Shokurov 2004.
- [ ] The hypotheses are the full conjectures S49 and S50 for all DCC sets and all lc pairs, including pairs that are not projective. Confirm that the source uses them in this form.
- [ ] The shared conventions of `README.md` hold for this statement.

## Sign-off

When each item is checked and the round trip means the intended statement, record F5 with your name and the date of the comparison:

```
mmp fidelity set -content . -comparer "NAME|YYYY-MM-DD" MinimalModel.ShokurovReduction F5=true
```
