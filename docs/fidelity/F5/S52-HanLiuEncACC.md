# F5 round trip of S52 `HanLiuEncACC`

- Lean name: `MinimalModel.HanLiuEncACC`, in `MinimalModel/Statements/Boundedness.lean` of tamnd/mmp-lean. It is S52, the conjecture of Han and Liu on the ACC for the mlds of enc pairs of dimension 4.
- Round trip: made on 2026-12-02 at mmp-lean commit d876fa7 by a fresh model instance, which read only a copy of `MinimalModel/Statements/Boundedness.lean`, `Enc.lean` and `Basic.lean` of `MinimalModel/Statements`, with every docstring and every comment removed.
- F5 in `records/fidelity.json`: no. A person must compare and sign, see `README.md`.

## The round trip

Lean reading: over an algebraically closed field of characteristic zero, for each finite set `Γ ⊆ [0, 1]` there is no strictly increasing real sequence `a` such that each `aᵢ` is `globalMld(X, Δ)` for an enc pair `(X, Δ)` of dimension 4 with each coefficient of `Δ` in `Γ ∪ {0}`: the set of these global mlds satisfies the ACC. Here a normal variety is an integral, separated scheme of finite type over `k` with integrally closed stalks, not required to be quasi-projective; a pair is a canonical divisor `K = div(ω)` and an effective `ℝ`-divisor `Δ` with `K + Δ` `ℝ`-Cartier, with no lc condition; `globalMld` is `⊥` if some exceptional divisorial valuation has a negative log discrepancy, and otherwise the `sInf` of the log discrepancies over the exceptional divisorial valuations (those with no centre of codimension one); and `IsEnc` says `globalMld < 1` and exactly one exceptional divisorial valuation has a log discrepancy at most `1`.

Literature: the round trip read the statement as Conjecture 1.9(2') of J. Han and J. Liu, On termination of flips and exceptionally non-canonical singularities, arXiv:2209.13122, with `d = 4`: for a finite `Γ ⊆ [0, 1]`, the set `eMLD_d(Γ)` of the mlds of the enc pairs of dimension `d` with coefficients in `Γ` satisfies the ACC. It gave Definition 3.8 (a pair is enc if `mld(X, B) < 1` and exactly one exceptional prime divisor over `X` has `a(E, X, B) ≤ 1`) and Theorem 1.2 (the conjecture with `d = 4` gives the termination of lc flips in dimension 4), and said that the statement is the hypothesis of Theorem 1.2. Unlike the other round trips, it read the paper on arXiv to check these numbers; it did not see the docstring.

Comparison: the finite set `Γ`, the dimension 4, the definition of enc, the global mld and the ACC agree with the reading of the docstring. Caveats: (1) `globalMld` runs over the exceptional divisors only; the round trip found this supported by the remark of the paper that the global mld of a normal variety is at most 2, but could not settle from the text that it read whether the paper means all the divisors over `X`, in which case the values would change by a minimum with `1 - b` for `b ∈ Γ`; (2) a pair that is not lc has `globalMld = ⊥ < 1`, but in dimension at least 2 a negative log discrepancy gives infinitely many exceptional divisors with a log discrepancy at most `1`, so the uniqueness rules it out, as Lemma 3.9 of the paper (enc implies klt); (3) in dimension 4 the set of the log discrepancies is non-empty and bounded below by zero, so the junk value `sInf ∅ = 0` does not occur; (4) `Γ ∪ {0}` is needed only because `CoeffsIn` asks the condition at the zero coefficients too, and is equivalent to the condition on the nonzero coefficients; (5) `X` need not be quasi-projective, which gives the same set of values, since an affine open set that contains the centre of the unique divisor is again enc with the same global mld; (6) the field is any algebraically closed field of characteristic zero in place of `ℂ`, which makes the statement formally a little stronger; (7) the germ version of Definition 3.8(2) is not used, as in the conjecture of the source.

Verdict: Matches with minor differences: Conjecture 1.9(2') of Han and Liu with `d = 4`, as used in Theorem 1.2. The point a person must settle is whether the global mld of the source runs over the exceptional divisors only (caveat (1)).

The round trip also listed definitions that it found suspicious, and said that none changes the meaning of the target: `IsExceptional` holds for a valuation with no centre on `X`, which does no harm, since `LogDiscrepancyIs` needs a centre, but would be wrong on its own; `globalMld` has the junk value `sInf ∅ = 0` in dimension at most 1, where no pair is enc, so the statement is empty there and not in dimension 4; `LogDiscrepancyIs` is a relation, and it checked that it is single-valued (the valuation ring is a discrete valuation ring essentially of finite type, so the lattice of forms is free of rank one, and two representations differ by units at the centre), though a mistake there would give junk values and no error; `PrimeDivisor` (`coheight x = 1`) is right with the specialisation order on the points, which agrees with `Curve` (`height c = 1`) and which it did not check (see the shared conventions); `NormalVariety.dim` has default values that a variety does not reach; `Pair` allows coefficients above one, which `CoeffsIn` with `Γ ⊆ [0, 1]` and the uniqueness exclude here.

## The intended statement

The docstring at mmp-lean commit d876fa7. The model that wrote the round trip did not see it.

> S52, the Han-Liu conjecture on enc pairs in dimension 4 (J. Han and J. Liu, "On termination of flips and exceptionally non-canonical singularities", Geom. Topol. 29 (2025), arXiv:2209.13122, Conjecture 1.9(2') with `d = 4`). For each finite set `Γ ⊆ [0, 1]`, the mlds of the enc pairs of dimension 4 with coefficients in `Γ` satisfy the ACC. By Han-Liu Theorem 1.2, this conjecture gives the termination of lc flips in dimension 4. The source states the conjecture for enc pairs and the global mld, so this statement does too. An enc germ `(X ∋ x, B)` of Definition 3.8(2) is an enc pair near `x` with `mld(X ∋ x, B) = mld(X, B)`, so its mld is in the same set.

The Lean statement at mmp-lean commit d876fa7:

```lean
def EncMldACC [IsAlgClosed k] [CharZero k] (d : ℕ) : Prop :=
  ∀ Γ : Set ℝ, Γ ⊆ Set.Icc 0 1 → Γ.Finite → ∀ a : ℕ → ℝ,
    (∀ i, ∃ (X : NormalVariety k) (P : Pair X), X.dim = d ∧ IsEnc P ∧
      P.Δ.CoeffsIn (insert 0 Γ) ∧ globalMld P = (a i : WithBot ℝ)) →
    ¬ StrictMono a

def HanLiuEncACC [IsAlgClosed k] [CharZero k] : Prop :=
  EncMldACC k 4
```

## Checklist for the person who compares

Compare the round trip with the docstring above and with the sources. Each item is a place where they could differ. Check each item, and write the answer next to it.

- [ ] Caveat (1): `globalMld` (`Enc.lean`) takes the infimum over the exceptional divisors only. Confirm with Han and Liu (arXiv:2209.13122) that the mld of Conjecture 1.9(2') is this global mld, and not the infimum over all the divisors over `X`.
- [ ] Confirm with Han and Liu Definition 3.8(1) the definition of enc: `mld(X, B) < 1` and exactly one exceptional divisor with `a(E, X, B) ≤ 1`.
- [ ] Confirm the numbers that the docstring and the round trip give: Conjecture 1.9(2') and Theorem 1.2 of arXiv:2209.13122, and the version published in Geom. Topol. 29 (2025).
- [ ] Caveat (5): `X` need not be quasi-projective. Confirm that this does not change the set of values.
- [ ] Check the shared conventions of `README.md` for this statement.

## Sign-off

When each item is checked and the round trip means the intended statement, record F5 with your name and the date of the comparison:

```
mmp fidelity set -content . -comparer "NAME|YYYY-MM-DD" MinimalModel.HanLiuEncACC F5=true
```
