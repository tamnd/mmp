# F5 round trip of S43 `AbundanceNuZero`

- Lean name: `MinimalModel.AbundanceNuZero`, in `MinimalModel/Statements/Abundance.lean` of tamnd/mmp-lean. It is S43, abundance for numerical dimension zero.
- Round trip: made on 2026-12-02 at mmp-lean commit fbe2dda by a fresh model instance, which read only a copy of `MinimalModel/Statements/Abundance.lean`, `BasicRelative.lean` and `Basic.lean` of `MinimalModel/Statements`, with every docstring and every comment removed.
- F5 in `records/fidelity.json`: no. A person must compare and sign, see `README.md`.

## The round trip

Lean reading: over an algebraically closed field of characteristic zero, let `X` be a projective normal variety, `(X, Δ)` a pair (a canonical divisor `K = div(ω)` and an effective `ℝ`-divisor `Δ` with `K + Δ` `ℝ`-Cartier) and `I` intersection data on `X`, in any dimension. If `(X, Δ)` is lc, `K + Δ` is nef against each curve and `numericalDim(K + Δ) = 0`, then `K + Δ` is semiample. Here `numericalDim D` is `⊥` if `D` is not pseudo-effective, and otherwise the largest `κ` such that for some ample Cartier `A` and some `c > 0`, `h⁰(⌊m D⌋ + A) ≥ c m^κ` for infinitely many `m`: Nakayama's `κ_σ` in its limsup form, not the intersection-theoretic `ν`. Pseudo-effective is "`D + ε A` big for each `ε > 0`" for an ample `A`, big is "`∼_ℝ` ample plus effective", and semiample allows the empty sum, so `D ∼_ℝ 0` is semiample.

Literature: the round trip read the statement as abundance for numerically trivial lc divisors: for a projective lc pair with `K + Δ` nef and `ν(K + Δ) = 0`, equivalently `K + Δ ≡ 0`, `K + Δ ∼_ℝ 0`. It named Kawamata (Invent. Math. 79 (1985), Theorem 8.2) and Nakayama (Zariski-decomposition and abundance, MSJ Memoirs 14 (2004), Chapter V, Section 4) for klt pairs with rational coefficients; Kawamata (Amer. J. Math. 135 (2013)) and Campana, Koziarz and Păun (Ann. Inst. Fourier 2012) for lc pairs with rational coefficients; Gongyo, Abundance theorem for numerically trivial log canonical divisors of semi-log canonical pairs, J. Algebraic Geom. 22 (2013), Theorem 1.2, for lc and slc pairs with real coefficients; and Gongyo (Math. Res. Lett. 18 (2011)) for `ν = κ_σ = 0` without nef. It asked that the numbers of the theorems are checked.

Comparison: the lc pair, the nef hypothesis, the numerical dimension `κ_σ` and the conclusion agree with the reading of the docstring. Caveats: (1) the hypothesis is `κ_σ = 0`, while the sources mostly state `ν = 0` or `K + Δ ≡ 0`; for a nef divisor `κ_σ = ν` (Nakayama, Chapter V, Section 2), so the hypotheses agree; (2) the conclusion is semiample, weaker than the `K + Δ ∼_ℝ 0` of the sources, and equivalent to it under the hypotheses, since a semiample divisor that is numerically trivial is `∼_ℝ 0`; (3) the field is any algebraically closed field of characteristic zero in place of `ℂ`.

Verdict: Matches with minor differences: under the hypotheses, the statement is equivalent to the theorem that a numerically trivial log canonical divisor of a projective lc `ℝ`-pair is `ℝ`-linearly trivial. The differences are equivalent reformulations.

The round trip also listed definitions that it found suspicious, and said that none changes the meaning of the target: the name `numericalDim` is misleading if `ν` was meant, since it computes `κ_σ`, which is harmless here; `sSup` of an empty set of naturals is 0 and `h⁰` is 0 on an infinite-dimensional space, neither of which happens on a projective `X`; the nef hypothesis relies on `IsIntersectionNumber` being the degree on the curve, and if its encoding were unsatisfiable `PairModel` would be empty and the statement vacuous, which it did not check in full; `PrimeDivisor` and `Curve` depend on the order on the points (see the shared conventions); `IsSemiample` allows the empty sum, which is intended.

## The intended statement

The docstring at mmp-lean commit fbe2dda. The model that wrote the round trip did not see it.

> S43, abundance for numerical dimension zero. Nakayama proves it for klt pairs with rational coefficients (Zariski-decomposition and abundance, MSJ Memoirs 14 (2004), Corollary V.4.9). Gongyo proves it for lc pairs with real coefficients (On the minimal model theory for dlt pairs of numerical log Kodaira dimension zero, Math. Res. Lett. 18 (2011), arXiv:1101.1394, Theorem 6.1 and Lemma 6.2). For each projective lc pair, if `K + Δ` is nef and its numerical dimension is `0`, then `K + Δ` is semiample. For a nef divisor, numerical dimension `0` says that the divisor is numerically trivial (Gongyo, Lemma 2.6(3)). Then Gongyo, Lemma 6.2, gives `K + Δ ∼_ℝ 0`, which is semiample. For rational coefficients this lemma is Gongyo, arXiv:1005.2796, Theorem 1.2. The numerical dimension is Nakayama's `κ_σ` (spec 06.5, risk 4), as in Gongyo, Remark 2.8.

The Lean statement at mmp-lean commit fbe2dda:

```lean
def AbundanceNuZero [IsAlgClosed k] [CharZero k] : Prop :=
  ∀ A : PairModel k, IsLc A.P → IsNef A.I A.P.KΔ → numericalDim A.P.KΔ = 0 → IsSemiample A.P.KΔ
```

## Checklist for the person who compares

Compare the round trip with the docstring above and with the sources. Each item is a place where they could differ. Check each item, and write the answer next to it.

- [ ] Confirm with Gongyo the source of the lemma `K + Δ ≡ 0 ⇒ K + Δ ∼_ℝ 0` for lc pairs with real coefficients: the docstring cites Math. Res. Lett. 18 (2011), Theorem 6.1 and Lemma 6.2, and arXiv:1005.2796, Theorem 1.2, for rational coefficients; the round trip named J. Algebraic Geom. 22 (2013), Theorem 1.2 (the journal version of arXiv:1005.2796), for real coefficients.
- [ ] Caveat (1): confirm with Nakayama, Chapter V, and Gongyo, Lemma 2.6(3) and Remark 2.8, that for a nef divisor `κ_σ = 0` says that the divisor is numerically trivial.
- [ ] Caveat (2): the conclusion is semiample, not `∼_ℝ 0`. Confirm that this is the intended form.
- [ ] Check the shared conventions of `README.md` for this statement.

## Sign-off

When each item is checked and the round trip means the intended statement, record F5 with your name and the date of the comparison:

```
mmp fidelity set -content . -comparer "NAME|YYYY-MM-DD" MinimalModel.AbundanceNuZero F5=true
```
