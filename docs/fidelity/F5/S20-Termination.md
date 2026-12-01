# F5 round trip of S20 `Termination`

- Lean name: `MinimalModel.Termination`, in `MinimalModel/Statements/Termination.lean` of tamnd/mmp-lean.
- Round trip: the first round trip of the S0 statements, before tamnd/mmp-lean#101. The statement did not change after it, up to mmp-lean commit c20dd75. The definitions that it uses changed only as the section "Changes after the first round trip" of `README.md` says.
- F5 in `records/fidelity.json`: no. A person must compare and sign, see `README.md`.

## The round trip

The heading of the first round trip was "5. Termination n (Statements/Termination.lean:14)". Its line numbers are of a copy with the file headers removed.

Lean reading: no n-dimensional projective lc pair admits an infinite sequence of flips, with flips as in the conventions above (no Q-factoriality, R-boundary).

Literature: termination of (log) flips for lc pairs in dimension n (Shokurov; Kollár-Mori conj.).

Comparison: absolute (projective over k), not relative over a quasi-projective base, so it is weaker than the fully relative conjecture. Otherwise it matches.

Verdict: faithful (absolute form).

## The intended statement

The docstring at mmp-lean commit c20dd75. The model that wrote the round trip did not see it.

> S20, the termination conjecture `T(n)`. For each projective lc pair of dimension `n`, each sequence of `(K + Δ)`-flips is finite. This is open for `n ≥ 4`.

The Lean statement at mmp-lean commit c20dd75:

```lean
def Termination [IsAlgClosed k] [CharZero k] (n : ℕ) : Prop :=
  ∀ A : PairModel k, A.X.dim = n → IsLc A.P → ¬ HasInfiniteFlips A
```

## Checklist for the person who compares

Compare the round trip with the docstring above and with the source. Each item is a place where they could differ. Check each item, and write the answer next to it.

- [ ] Flips: a flip is a step of `MMPStepData` whose contraction `f` is small. A step asks that `f` is a birational projective contraction with `-(K + Δ)` ample over `Z` and with relative Picard number one in the form "the contracted curves are positive multiples of one class". Confirm that this is the flip of KM98 Definition 3.33 (or of Fujino for lc pairs), as the docstring intends.
- [ ] The sequence: `HasInfiniteFlips A` is an infinite sequence of models from `A`, each a flip of the previous model, with the boundary carried as the strict transform. Confirm that this is "each sequence of `(K + Δ)`-flips" of the docstring, and that each flip is for the `K + Δ` of the model before it.
- [ ] No `ℚ`-factoriality, lc pairs, `ℝ`-boundary. The termination conjecture is often stated for `ℚ`-factorial dlt pairs or for lc pairs. Confirm that this form is the intended one.
- [ ] Absolute, not relative: the round trip notes that the conjecture is often relative over a base. Confirm that the absolute form is intended.
- [ ] `n` is any natural number. The docstring says that the statement is open for `n ≥ 4`. Confirm.
- [ ] The shared conventions of `README.md` hold for this statement.

## Sign-off

When each item is checked and the round trip means the intended statement, record F5 with your name and the date of the comparison:

```
mmp fidelity set -content . -comparer "NAME|YYYY-MM-DD" MinimalModel.Termination F5=true
```
