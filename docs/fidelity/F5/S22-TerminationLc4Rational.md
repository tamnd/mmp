# F5 round trip of S22 `TerminationLc4Rational`

- Lean name: `MinimalModel.TerminationLc4Rational`, in `MinimalModel/Statements/Termination.lean` of tamnd/mmp-lean.
- Round trip: the first round trip of the S0 statements, before tamnd/mmp-lean#101. The statement did not change after it, up to mmp-lean commit c20dd75. The definitions that it uses changed only as the section "Changes after the first round trip" of `README.md` says.
- F5 in `records/fidelity.json`: no. A person must compare and sign, see `README.md`.

## The round trip

The heading of the first round trip was "6. TerminationLc4Rational (Statements/Termination.lean:17)". Its line numbers are of a copy with the file headers removed.

Lean reading: no 4-dimensional projective lc pair with Q-coefficients has an infinite sequence of MMP steps. That covers every step type: divisorial contractions (with g the small log-canonical model over Z, e.g. the identity) and flips.

Literature: termination of the 4-fold lc MMP with rational boundary.

Comparison: stated for every MMP sequence (HasInfiniteProgram), not just flips (contrast Termination/ThreefoldTermination). The two are equivalent, because divisorial steps strictly reduce the number of prime divisors. CHECK: confirm the cited source proves exactly this generality: lc, non-Q-factorial allowed, arbitrary steps rather than MMP with scaling, R vs Q coefficients.

Verdict: readback is clear; scope needs a source check.

## The intended statement

The docstring at mmp-lean commit c20dd75. The model that wrote the round trip did not see it.

> S22, a fresh claim (OpenAI 056, AxiomMath/MMP; spec 01.3). For each projective lc pair of dimension 4 with a rational boundary, each sequence of steps of the minimal model program is finite. The class is `claimed`: this statement is never a hypothesis of another proof (spec 06.6).

The Lean statement at mmp-lean commit c20dd75:

```lean
def TerminationLc4Rational [IsAlgClosed k] [CharZero k] : Prop :=
  ∀ A : PairModel k, A.X.dim = 4 → IsLc A.P → A.P.IsRationalBoundary → ¬ HasInfiniteProgram A
```

## Checklist for the person who compares

Compare the round trip with the docstring above and with the source. Each item is a place where they could differ. Check each item, and write the answer next to it.

- [ ] Every program, not some: the statement says that no infinite sequence of steps (divisorial contractions and flips) starts at the pair. Confirm that the claim of the source (OpenAI 056, AxiomMath/MMP, spec 01.3) is about each sequence of steps, and not only about a program with scaling.
- [ ] The round trip says that termination of all steps and termination of flips are equivalent "because divisorial steps strictly reduce the number of prime divisors". This is the model's argument, not the statement. Check whether it is right without `ℚ`-factoriality, or decide that it does not matter for F5.
- [ ] Rational boundary: `IsRationalBoundary` asks that each coefficient of `Δ` is rational. Confirm that the source asks a `ℚ`-boundary, and not an `ℝ`-boundary.
- [ ] lc and not `ℚ`-factorial: the source may run the program on `ℚ`-factorial dlt pairs. Compare the class of pairs with the source.
- [ ] Dimension exactly four, projective over `k`. Confirm.
- [ ] The shared conventions of `README.md` hold for this statement.

## Sign-off

When each item is checked and the round trip means the intended statement, record F5 with your name and the date of the comparison:

```
mmp fidelity set -content . -comparer "NAME|YYYY-MM-DD" MinimalModel.TerminationLc4Rational F5=true
```
