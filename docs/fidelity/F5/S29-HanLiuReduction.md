# F5 round trip of S29 `HanLiuReduction`

- Lean name: `MinimalModel.HanLiuReduction`, in `MinimalModel/Statements/Termination.lean` of tamnd/mmp-lean. It is S29, the reduction of Han and Liu of the termination of lc flips to the ACC for the mlds of enc pairs and the termination of `ℚ`-factorial terminal flips.
- Round trip: made on 2026-12-02 at mmp-lean commit ef4c03f by a fresh model instance, which read only a copy of `Termination.lean`, `Boundedness.lean`, `Enc.lean`, `Cones.lean`, `BasicRelative.lean`, `Curves.lean` and `Basic.lean` of `MinimalModel/Statements`, with every docstring and every comment removed.
- F5 in `records/fidelity.json`: no. A person must compare and sign, see `README.md`.

## The round trip

Lean reading: over an algebraically closed field of characteristic zero, `HanLiuReduction k d` says that (A) and (B) imply (C). (A) `EncMldACC k d`: for each finite set `Γ ⊆ [0, 1]`, the global mlds of the enc pairs `(X, Δ)` of dimension `d` with the coefficients of `Δ` in `Γ ∪ {0}` satisfy the ACC. Here `X` is any normal variety, not necessarily projective; the global mld is the infimum of the log discrepancies of the exceptional divisorial valuations with a centre on `X`; and `(X, Δ)` is enc when its global mld is below 1 and exactly one exceptional divisorial valuation has log discrepancy at most 1. (B) `QFactorialTerminalTermination k d`: for each projective pair of dimension `d` with `X` `ℚ`-factorial and `(X, Δ)` terminal, there is no infinite sequence of flips. (C) for each `m ≤ d`, `Termination k m`: for each projective lc pair of dimension `m`, there is no infinite sequence of flips. A flip is a small birational projective contraction `f : X → Z` with `𝒪_Z = f_* 𝒪_X`, extremal for the intersection data of the model, with `-(K + Δ)` `f`-ample, followed by a small contraction `g : X⁺ → Z` with `K⁺ + Δ⁺` `g`-ample and `Δ⁺` the strict transform. All divisors have real coefficients.

Literature: the round trip read the statement as J. Han and J. Liu, On termination of flips and exceptionally non-canonical singularities, arXiv:2209.13122, Theorem 1.1: for a positive integer `d`, if the ACC holds for the mlds of enc pairs of dimension `d` with coefficients in a finite set `Γ ⊂ [0, 1]` (their Conjecture 1.9(2')) and each sequence of `ℚ`-factorial terminal flips in dimension `d` terminates, then each sequence of lc flips in dimension at most `d` terminates. It named Definition 3.8 (enc pairs), Lemma 3.9 (an enc pair is klt) and Lemma 4.1 (the lower dimensions, by the product with an elliptic curve).

Comparison: the class of enc pairs, the ACC for global mlds in dimension `d` with a finite `Γ`, the hypothesis on `ℚ`-factorial terminal flips in dimension `d` and the conclusion for lc flips in each dimension `m ≤ d` agree with the reading of the docstring. Caveats: (1) the statement is about projective `X` and extremal flips only, while the source works with quasi-projective varieties and flips that need not be extremal; this shrinks the hypothesis (B) and the conclusion in step, and the round trip checked that the proof of the source still works, since the flips it builds come from BCHM over a projective base and so are extremal on projective varieties; (2) the class of (A) contains varieties that are not quasi-projective, which makes the hypothesis at most slightly stronger; (3) the cases `d = 0` and `m ≤ 1` are trivial; (4) the field is any algebraically closed field of characteristic zero.

Verdict: Matches with minor differences: Theorem 1.1 of Han and Liu, restricted to projective varieties and extremal flips. The restrictions shrink the hypothesis and the conclusion in step, and none changes the mathematical content.

The round trip also listed definitions that it found suspicious, and said that none changes the meaning of the target: `globalMld` is `sInf ∅ = 0` when no exceptional divisor has a log discrepancy, which the `∃!` clause of `IsEnc` masks; `LogDiscrepancyIs` is a relation, and it could not confirm by reading alone that it gives one value for each valuation; `IsTerminal` has no bound on the coefficients of `Δ`, which a terminal pair forces anyway; `IsStrictTransform` is weak but adequate for small maps; extremality is read with the `IntersectionData` of the model, which is fixed on the `ℝ`-Cartier divisors; `IsDivisorial` asks only a lower bound on the transcendence degree, and Abhyankar's inequality gives the upper bound; `PrimeDivisor` and `IsExceptional` use `coheight = 1` (see the shared conventions).

## The intended statement

The docstrings at mmp-lean commit ef4c03f. The model that wrote the round trip did not see them.

> S29, the reduction of Han and Liu (arXiv:2209.13122, Theorem 1.1). Let `d` be a positive integer. Assume the ACC for the global mlds of enc pairs of dimension `d` with coefficients in a finite set (`EncMldACC` of `Boundedness.lean`, which is Conjecture 1.9(2') of the source), and the termination of `ℚ`-factorial terminal flips in dimension `d`. Then each sequence of lc flips in each dimension `m ≤ d` terminates. Theorem 1.2 of the source is the case `d = 4`, where the second hypothesis is known. The flips of the source are not asked to be projective; this statement is about the projective pairs of `Termination`. The class is reduction.

> The hypothesis (2) of Han and Liu, Theorem 1.1: each sequence of `ℚ`-factorial terminal flips in dimension `d` terminates. For each projective `ℚ`-factorial terminal pair of dimension `d`, each sequence of `(K + Δ)`-flips is finite. A flip keeps the source `ℚ`-factorial and terminal, so the hypothesis is asked of the first model.

The Lean statements at mmp-lean commit ef4c03f:

```lean
def HanLiuReduction [IsAlgClosed k] [CharZero k] (d : ℕ) : Prop :=
  EncMldACC k d → QFactorialTerminalTermination k d → ∀ m ≤ d, Termination k m

def QFactorialTerminalTermination [IsAlgClosed k] [CharZero k] (d : ℕ) : Prop :=
  ∀ A : PairModel k, A.X.dim = d → IsQFactorial A.X → IsTerminal A.P → ¬ HasInfiniteFlips A
```

## Checklist for the person who compares

Compare the round trip with the docstrings above and with the sources. Each item is a place where they could differ. Check each item, and write the answer next to it.

- [ ] Confirm with Han and Liu (arXiv:2209.13122) Theorem 1.1, Conjecture 1.9(2') and Definition 3.8, and that the mld of the source is the global mld over the exceptional divisors.
- [ ] Caveat (1): the statement is about projective varieties and extremal flips. Confirm that the proof of the source gives this form, as the round trip argued, and as the docstring says for the projectivity.
- [ ] Confirm that `LogDiscrepancyIs` gives one value for each divisorial valuation, so that `globalMld` and `IsEnc` mean what the source means.
- [ ] Check the shared conventions of `README.md` for this statement.

## Sign-off

When each item is checked and the round trip means the intended statement, record F5 with your name and the date of the comparison:

```
mmp fidelity set -content . -comparer "NAME|YYYY-MM-DD" MinimalModel.HanLiuReduction F5=true
```
