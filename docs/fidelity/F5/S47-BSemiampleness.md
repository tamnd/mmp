# F5 round trip of S47 `BSemiampleness`

- Lean name: `MinimalModel.BSemiampleness`, in `MinimalModel/Statements/Abundance.lean` of tamnd/mmp-lean. It is S47, the b-semiampleness conjecture of Prokhorov and Shokurov.
- Round trip: made on 2026-12-02 at mmp-lean commit 26f7b2e by a fresh model instance, which read only a copy of `MinimalModel/Statements/Abundance.lean`, `LcTrivial.lean`, `Basic.lean`, `BasicRelative.lean`, `Curves.lean` and `GeneralizedPairs.lean` of `MinimalModel/Statements`, with every docstring and every comment removed.
- F5 in `records/fidelity.json`: no. A person must compare and sign, see `README.md`.

## The round trip

Lean reading: over an algebraically closed field of characteristic zero, for each normal variety `X` (not necessarily projective) and each lc-trivial fibration `F` over `X` that is effective over the generic point, `F` is b-semiample. An lc-trivial fibration is a contraction `f : Y → X` (projective, `f_* 𝒪_Y = 𝒪_X`) with the embedding `σ : k(X) → k(Y)`, a sub-pair `(Y, Δ)` with rational coefficients and no sign condition that is sub-lc over the generic point of `X`, the rank one condition (the functions `φ` with `v(φ) ≤ ⌈A^*(v)⌉` over the generic point are `σ(k(X)) φ₀`), and an `ℝ`-divisor `L` on `X` with `mL` Cartier and `K_Y + Δ ∼_ℚ f^* L`. Effective over the generic point: `Δ_Q ≥ 0` for each horizontal prime divisor `Q`. The boundary part `B_D` is the supremum of `1 - A/m` over the divisorial valuations over the generic point of `D` with `v|k(X) = m ord_D`, so `1 - lct`. The moduli part `N` is given by `d(K_Y + Δ) + div φ = d f^*(K_X + B + N)`. b-semiample: there is a projective birational model `X' → X` and a crepant model `F'` over it with boundary part `B'` and moduli part `N'` such that `N'` is `ℚ`-semiample (some `mN'` is a free Cartier divisor) and, for each higher model `X'' → X'` with any model, boundary part `B''` and moduli part `N''`, `N'' ∼_ℚ π^* N'`.

Literature: the b-semiampleness conjecture, Prokhorov and Shokurov, Towards the second main theorem on complements, J. Algebraic Geom. 18 (2009), Conjecture 7.13 (1); also Ambro, Shokurov's boundary property (2004), and Fujino and Gongyo, On the moduli b-divisors of lc-trivial fibrations, Ann. Inst. Fourier (2014). The round trip did not check the number of the conjecture.

Comparison: the roles of `X` and `Y` are swapped with respect to the papers, which is notation. The set-up matches Ambro's definition: `Δ` a `ℚ`-divisor, sub-lc over the generic point, the rank one condition with `A^*`, and `K + Δ ∼_ℚ f^* L`. Caveats: the hypothesis that `Δ` is effective over the generic point is part of the setting of Prokhorov and Shokurov, and under it the rank one condition holds by itself; `X` need not be projective, and semiample means globally generated over `Spec k`, which should be equivalent to the projective case by Chow's lemma and a compactification; a model is any crepant birational lc-trivial fibration, not the main component of the fibre product, which does not matter since the boundary and moduli b-divisors are crepant birational invariants; the choices of `K_X`, `d`, `φ` and `L` are existential, and the checks are up to `∼_ℚ`.

Verdict: Faithful with caveats: the form of the conjecture of Prokhorov and Shokurov with `Δ` effective over the generic point, for bases that need not be complete.

The round trip also listed definitions that it found suspicious, and said that none changes the meaning: `PrimeDivisor` and `Curve` (`Basic.lean`) depend on the direction of the specialization order, which it could not check from these files (see point 4 of the first round trip above: Mathlib settles it); `IsDivisorial` (`Basic.lean`) uses `X.dim - 1` in `ℕ`, which matters only in dimension zero; `LogDiscrepancyOfIs` (`GeneralizedPairs.lean`) is an existential relation, but `K_Y + Δ ∼_ℚ f^* L` makes `K_Y + Δ` `ℝ`-Cartier, so the conditions over it are not vacuous; `IsBoundaryPart` (`LcTrivial.lean`) needs `IsLUB`, and the set is not empty and is bounded, so `B` exists; `IsModuliPart` with `IsRPullbackAlong` needs `K_X + B + N` to be `ℝ`-Cartier, which holds since it is `L` up to `∼_ℚ`, so the descent clause is not vacuous.

## The intended statement

The docstring at mmp-lean commit 26f7b2e. The model that wrote the round trip did not see it.

> S47, the b-semiampleness conjecture of Prokhorov and Shokurov (Towards the second main theorem on complements, J. Algebraic Geom. 18 (2009), arXiv:math/0511489, Conjecture 7.13.1), in the form of Bakker, Filipazzi, Mauri and Tsimerman. Let `f : (Y, Δ) → X` be an lc-trivial fibration such that `Δ` is effective over the generic point of `X`. Then the moduli b-divisor of `f` is b-semiample: on some birational model `X'` of `X` it descends and its trace is semiample.
>
> Bakker, Filipazzi, Mauri and Tsimerman claim this in Baily-Borel compactifications of period images and the b-semiampleness conjecture, arXiv:2508.19215 v2, Theorem 1.5, with the lc-trivial fibrations of Definition 6.18. Hu, Liu and Shen claim it in Semiampleness of Hodge line bundles and b-semiampleness of the moduli part, arXiv:2611.12744, Corollary 5.10. Both claims are not refereed, so the class is claimed and no statement takes S47 as a hypothesis (spec 06.6). The sources work over `ℂ`. The statement is over an algebraically closed field of characteristic zero (spec 06.2.3). The field and its two instances are binders of the definition, because Lean drops the instance variables of a section that a definition does not use.
>
> The statement uses Shokurov's moduli divisor `N` (BFMT Definition 6.21). Theorem 1.5 of BFMT is for the Hodge-theoretic moduli part `M`, and their Remark 6.30 says that the b-semiampleness of `N` is equivalent to the b-semiampleness of `M`.

The Lean statement at mmp-lean commit 26f7b2e:

```lean
def BSemiampleness [IsAlgClosed k] [CharZero k] : Prop :=
  ∀ (X : NormalVariety k) (F : LcTrivialFibration X), F.IsEffectiveOverGeneric → F.IsBSemiample
```

## Checklist for the person who compares

Compare the round trip with the docstring above and with the sources. Each item is a place where they could differ. Check each item, and write the answer next to it.

- [ ] The statement uses Shokurov's moduli divisor `N` (BFMT Definition 6.21), and BFMT Theorem 1.5 is for the Hodge-theoretic moduli part `M`. Confirm with BFMT Remark 6.30 that b-semiampleness of `N` and of `M` are equivalent.
- [ ] The lc-trivial fibrations of the statement have `Δ` effective over the generic point. Confirm that BFMT Theorem 1.5, with Definition 6.18, and Prokhorov and Shokurov, Conjecture 7.13.1, have this hypothesis.
- [ ] `X` need not be projective, and `IsQSemiample` means that some multiple is a free Cartier divisor on `X'`. Confirm that the sources cover this, or that it is equivalent to the projective case.
- [ ] The descent clause asks that each moduli part `N''` on a higher model is `ℚ`-linearly equivalent to the pullback of `N'`. Confirm that this is the descent of the moduli b-divisor of BFMT Section 6.1.
- [ ] A model is any lc-trivial fibration over the higher model that is crepant birational to `F` (`IsModelOf`). Confirm that this agrees with the models of the sources.
- [ ] Check the cited sources: Prokhorov and Shokurov, arXiv:math/0511489, Conjecture 7.13.1; Bakker, Filipazzi, Mauri and Tsimerman, arXiv:2508.19215 v2, Theorem 1.5; Hu, Liu and Shen, arXiv:2611.12744, Corollary 5.10. The class is claimed because both claims are not refereed.
- [ ] Check the shared conventions of `README.md` for this statement.

## Sign-off

When each item is checked and the round trip means the intended statement, record F5 with your name and the date of the comparison:

```
mmp fidelity set -content . -comparer "NAME|YYYY-MM-DD" MinimalModel.BSemiampleness F5=true
```
