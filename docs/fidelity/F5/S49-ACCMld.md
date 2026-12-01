# F5 round trip of S49 `ACCMld`

- Lean name: `MinimalModel.ACCMld`, in `MinimalModel/Statements/Termination.lean` of tamnd/mmp-lean.
- Round trip: the first round trip of the S0 statements, before tamnd/mmp-lean#101. The statement did not change after it, up to mmp-lean commit c20dd75. The definitions that it uses changed only as the section "Changes after the first round trip" of `README.md` says.
- F5 in `records/fidelity.json`: no. A person must compare and sign, see `README.md`.

## The round trip

The heading of the first round trip was "13. ACCMld n (Statements/Termination.lean:20)". Its line numbers are of a copy with the file headers removed.

Lean reading: fix a DCC set I ⊆ [0,1]; Set.IsWF means no strictly decreasing sequences. Take any sequence a_i in which each a_i equals mld(x; X, Δ) for some n-dimensional lc pair with coefficients in I and some closed point x. Then (a_i) is not strictly increasing.

Literature: Shokurov's ACC conjecture for mlds.

Comparison: restricted to closed points. That is equivalent to the all-points version, because mld at a non-closed point η_Z equals mld at a general closed point of Z minus dim Z (Ambro).

Verdict: faithful.

## The intended statement

The docstring at mmp-lean commit c20dd75. The model that wrote the round trip did not see it.

> S49, the ACC conjecture for minimal log discrepancies in dimension `n` (Shokurov; KM98 3.16 in spec 03). For each set `I ⊆ [0, 1]` that satisfies the DCC, the set of the mlds at the closed points of the lc pairs of dimension `n` with coefficients in `I` satisfies the ACC.

The Lean statement at mmp-lean commit c20dd75:

```lean
def ACCMld [IsAlgClosed k] [CharZero k] (n : ℕ) : Prop :=
  ∀ I : Set ℝ, I ⊆ Set.Icc 0 1 → I.IsWF →
    ∀ a : ℕ → ℝ, (∀ i, ∃ (X : NormalVariety k) (P : Pair X) (x : X.toScheme), X.dim = n ∧
      IsLc P ∧ P.Δ.CoeffsIn I ∧ IsClosed ({x} : Set X.toScheme) ∧ mld P x = (a i : WithBot ℝ)) →
    ¬ StrictMono a
```

## Checklist for the person who compares

Compare the round trip with the docstring above and with the source. Each item is a place where they could differ. Check each item, and write the answer next to it.

- [ ] Coefficients in `I`: `Δ.CoeffsIn I` asks that the coefficient of each prime divisor is in `I`, also the coefficient `0` of the prime divisors that are not in `Δ`. So a pair counts only when `0 ∈ I`. The round trip does not mention this. Since the statement is for each DCC set `I ⊆ [0, 1]`, and `I ∪ {0}` is again such a set, the statement is equivalent to the form with the coefficients of the components of `Δ` only. Confirm.
- [ ] Closed points only. The round trip says that this is equivalent to the form at all points (Ambro). Confirm with the source of the docstring (Shokurov; KM98 3.16 in spec 03).
- [ ] The pairs need not be projective: `X` is any normal variety of dimension `n`. Confirm.
- [ ] ACC as "no strictly increasing sequence". Confirm.
- [ ] The shared conventions of `README.md` hold for this statement.

## Sign-off

When each item is checked and the round trip means the intended statement, record F5 with your name and the date of the comparison:

```
mmp fidelity set -content . -comparer "NAME|YYYY-MM-DD" MinimalModel.ACCMld F5=true
```
