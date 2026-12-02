# F5 round trip of S57 `NotEffectiveNonVanishing4`

- Lean name: `MinimalModel.NotEffectiveNonVanishing4`, in `MinimalModel/Statements/Effective.lean` of tamnd/mmp-lean. It is S57, the claim that Kawamata's effective non-vanishing fails in dimension 4.
- Round trip: made on 2026-12-02 at mmp-lean commit d876fa7 by a fresh model instance, which read only a copy of `MinimalModel/Statements/Effective.lean` and `Basic.lean` of `MinimalModel/Statements`, with every docstring and every comment removed.
- F5 in `records/fidelity.json`: no. A person must compare and sign, see `README.md`.

## The round trip

Lean reading: `EffectiveNonVanishing k n` says that over an algebraically closed field of characteristic zero, for each `PairModel` `A` (a projective normal variety `X`, a canonical divisor `K = div(ω)`, an effective `ℝ`-divisor `Δ` with `K + Δ` `ℝ`-Cartier, and intersection data `I`, which are the degree on Cartier divisors and linear on `ℝ`-Cartier divisors) with `dim X = n`, `(X, Δ)` klt (each coefficient of `Δ` below one and each log discrepancy over a divisorial valuation positive), and each integral Cartier divisor `D` with `D` nef, `D - (K + Δ)` nef and `D - (K + Δ)` big (`ℝ`-linearly equivalent to an ample divisor plus an effective divisor), `sections D ≠ ⊥`, that is `H⁰(X, O_X(D)) ≠ 0`, since `sections D` is the `k`-span of the `φ ≠ 0` with `D + div(φ) ≥ 0`. `NotEffectiveNonVanishing4` is its negation for `n = 4`: some projective klt pair of dimension 4 has an integral Cartier divisor `D` with `D` and `D - (K + Δ)` nef, `D - (K + Δ)` big and `H⁰(X, D) = 0`.

Literature: the round trip read `EffectiveNonVanishing` as Kawamata's effective non-vanishing conjecture (Y. Kawamata, On effective non-vanishing and base-point-freeness, Asian J. Math. 4 (2000), 173-181, Conjecture 2.1): for a complete normal variety `X`, an effective `ℝ`-divisor `B` with `(X, B)` klt and a Cartier divisor `D` with `D` nef and `D - (K_X + B)` nef and big, `H⁰(X, D) ≠ 0`. It named the known cases: curves, surfaces (Kawamata, same paper) and partial results in dimension 3 (Broustet and Höring, Adv. Geom. 10 (2010)). It knew no published counterexample in characteristic zero, so it read `NotEffectiveNonVanishing4` as the negative answer to an open problem. It did not know the source of the docstring, Ajit (arXiv:2610.09270 v2).

Comparison: the klt pair with an `ℝ`-boundary, the Cartier divisor `D`, the hypotheses that `D` is nef and `D - (K + Δ)` is nef and big, the conclusion `H⁰(X, D) ≠ 0` and the negation in dimension 4 agree with the reading of the docstring. Caveats: (1) `X` is projective where Kawamata says complete; the negation then asks for a projective counterexample, which is what the docstring gives; (2) the field is any algebraically closed field of characteristic zero in place of `ℂ`, which is equivalent by the Lefschetz principle; (3) `IsKlt` has a redundant condition that each coefficient of `Δ` is below one; (4) the intersection data are a field of the model, but they are fixed on `ℝ`-Cartier divisors, so in the negation the choice of `I` cannot make a hypothesis easier; (5) a change of `ω` moves `K` by a principal divisor, which changes no hypothesis; (6) big is "ample plus effective" up to `ℝ`-linear equivalence, which is the usual notion for `ℝ`-Cartier divisors.

Verdict: Matches with minor differences: the negation of Kawamata's effective non-vanishing conjecture in dimension 4, for projective varieties over an algebraically closed field of characteristic zero. The round trip did not know the claimed counterexample of the source.

The round trip also listed definitions that it found suspicious, and said that none changes the meaning of the target: `IntersectionData.dot` has free values on divisors that are not `ℝ`-Cartier, but only `ℝ`-Cartier divisors are used; `PrimeDivisor` (`coheight x = 1`) and `Curve` (`height c = 1`) depend on the specialisation order on the points, which it could not check, and with the opposite order divisors and curves would swap (see the shared conventions); `NormalVariety.dim` has a default value that a variety does not reach; `IsDivisorial` asks for a transcendence degree at least `dim X - 1`, which gives the divisorial valuations by Zariski and Abhyankar, and on a projective `X` each of them has a centre; `ordAt` uses `Scheme.ord` from a file that it did not read; `LogDiscrepancyIs` is existential, so `IsKlt` would be empty of content if no presentation existed, but one exists since `K + Δ` is `ℝ`-Cartier and `X` is proper, and the value does not depend on it.

## The intended statement

The docstring at mmp-lean commit d876fa7. The model that wrote the round trip did not see it.

> S57, effective non-vanishing fails in dimension 4 (Ajit, arXiv:2610.09270 v2, the counterexamples in dimension 4; claim C14 of spec 01.3). The statement is the negation of `EffectiveNonVanishing k 4`. The witness of the source is `X = E⁴/⟨ρ⟩`, with `E` the Fermat cubic curve and `ρ` an automorphism of order 3: `X` is terminal with `3 K_X ∼ 0`, and an ample Cartier divisor `D` on `X` has `D⁴ = 72` and `H⁰(X, D) = 0`. With `Δ = 0`, the divisor `D - K_X` is ample, so nef and big. The class of the statement is claimed until a referee accepts the source (spec 06.2.1). No statement of the tree takes it as a hypothesis.

The Lean statement at mmp-lean commit d876fa7:

```lean
def EffectiveNonVanishing [IsAlgClosed k] [CharZero k] (n : ℕ) : Prop :=
  ∀ A : PairModel k, A.X.dim = n → IsKlt A.P → ∀ D : Divisor ℤ A.X, IsCartier D →
    IsNef A.I D.toReal → IsNef A.I (D.toReal - A.P.KΔ) → IsBig (D.toReal - A.P.KΔ) →
      sections D ≠ ⊥

def NotEffectiveNonVanishing4 [IsAlgClosed k] [CharZero k] : Prop :=
  ¬ EffectiveNonVanishing k 4
```

## Checklist for the person who compares

Compare the round trip with the docstring above and with the sources. Each item is a place where they could differ. Check each item, and write the answer next to it.

- [ ] Confirm with Ajit (arXiv:2610.09270 v2) the counterexample in dimension 4: `X = E⁴/⟨ρ⟩` terminal with `3 K_X ∼ 0`, an ample Cartier `D` with `D⁴ = 72` and `H⁰(X, D) = 0`. The round trip did not know the source.
- [ ] Confirm with Kawamata (Asian J. Math. 4 (2000)), Conjecture 2.1, the hypotheses of `EffectiveNonVanishing`: klt with an `ℝ`-boundary, `D` Cartier and nef, `D - (K + Δ)` nef and big.
- [ ] Caveat (1): `X` is projective in place of complete. Confirm that the counterexample of the source is projective, so that it is a witness of the statement.
- [ ] Check the shared conventions of `README.md` for this statement.

## Sign-off

When each item is checked and the round trip means the intended statement, record F5 with your name and the date of the comparison:

```
mmp fidelity set -content . -comparer "NAME|YYYY-MM-DD" MinimalModel.NotEffectiveNonVanishing4 F5=true
```
