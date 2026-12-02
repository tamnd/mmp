# F5 round trip of S31 `BCHM`

- Lean name: `MinimalModel.BCHM`, in `MinimalModel/Statements/Models.lean` of tamnd/mmp-lean. It is S31, the main theorem of Birkar, Cascini, Hacon and McKernan: log terminal models, log canonical models and the finite generation of the relative log canonical ring.
- Round trip: made on 2026-12-02 at mmp-lean commit 29d8c84 by a fresh model instance, which read only a copy of `Models.lean`, `BasicRelative.lean`, `Curves.lean` and `Basic.lean` of `MinimalModel/Statements`, with every docstring and every comment removed.
- F5 in `records/fidelity.json`: no. A person must compare and sign, see `README.md`.

## The round trip

Lean reading: over an algebraically closed field of characteristic zero, let `X` and `U` be normal varieties and `π : X → U` a projective morphism over `k` (proper, with a Cartier divisor that is ample on the preimage of each affine open set of `U`), with `U` quasi-projective (it has an ample Cartier divisor). Let `(X, Δ)` be a pair: `K = div(ω)` for a nonzero rational top form `ω`, `Δ ≥ 0` a real Weil divisor and `K + Δ` in the real span of the Cartier divisors. Let `(X, Δ)` be klt: the coefficients of `Δ` are below 1, and each divisorial valuation with a centre on `X` has a positive log discrepancy. If `Δ` is big over `U` and `K + Δ` is pseudo-effective over `U`, or `K + Δ` is big over `U`, then (1) `K + Δ` has a log terminal model over `U`, (2) if `K + Δ` is big over `U`, it has a log canonical model over `U`, and (3) if `K + Δ` is `ℚ`-Cartier, the relative log canonical ring is finitely generated. Big over `U` means `ℝ`-linearly equivalent to `A + E` with `A` ample over `U` and `E ≥ 0`; ample over `U` means `ℝ`-linearly equivalent to a positive real combination of Cartier divisors ample over `U`; pseudo-effective over `U` means that `D + ε A` is big over `U` for some `A` ample over `U` and each `ε > 0`. A log terminal model is a `ℚ`-factorial `Y`, projective over `U`, with a dlt pair `(Y, Δ_Y)`, `K_Y + Δ_Y` nef over `U`, and an isomorphism of function fields over `U` such that each prime divisor of `Y` comes from a prime divisor of `X` with the same coefficient and each prime divisor of `X` that `Y` contracts has a smaller log discrepancy on `X` than on `Y`. A log canonical model has `K_Y + Δ_Y` ample over `U`, no condition of `ℚ`-factoriality or dlt, and the inequality `≤`. The finite generation is read on each affine open set `V` of `U`: the subring `⊕ₘ H⁰(π⁻¹ V, ⌊m (K + Δ)⌋) Tᵐ` of `k(X)[T]` is generated over `𝒪_U(V)` by finitely many elements.

Literature: the round trip read the statement as C. Birkar, P. Cascini, C. Hacon and J. McKernan, Existence of minimal models for varieties of log general type, J. Amer. Math. Soc. 23 (2010), 405-468, Theorem 1.2, with the models of their Definition 3.6.7.

Comparison: the projective morphism to a quasi-projective base, the normal base, the klt pair, the two forms of the bigness hypothesis, the three conclusions and the definitions of the models agree with the reading of the docstring. The round trip checked that the condition on the discrepancies is not vacuous, since `g` is proper and so the centres on `Y` exist. Caveats: (1) bigness uses the global `∼_ℝ` in place of `∼_{ℝ,U}`, which is the same over a quasi-projective base; (2) the conditions that the coefficients of a klt boundary are below 1 and that `K_Y + Δ_Y` is `ℝ`-Cartier in a log terminal model are redundant; (3) the birational maps over `U` are isomorphisms of function fields that agree on the functions pulled back from `U`; (4) the field is any algebraically closed field of characteristic zero in place of `ℂ`.

Verdict: Matches with minor differences: the hypotheses, the three conclusions and the definitions of the models reproduce BCHM Theorem 1.2. The differences are choices of the encoding, and none changes the mathematical content.

The round trip also listed definitions that it found suspicious, and said that none is clearly wrong: `PrimeDivisor` and `Curve` depend on the direction of the order on the points (see the shared conventions); nefness over `U` and the comparison of the discrepancies are of the form "for each witness", and they are vacuous where no witness exists, which the round trip checked does not happen here; `IsBigRel` is applied to `Δ`, which need not be `ℝ`-Cartier; `IsDlt` asks a positive log discrepancy for all the divisorial valuations with a centre in the closed set, not only the exceptional ones, which is the same after shrinking the set; `IsQCartierReal` asks `m D` to be a Cartier divisor, which forces rational coefficients, as usual.

## The intended statement

The docstring at mmp-lean commit 29d8c84. The model that wrote the round trip did not see it.

> S31, the main theorem of BCHM (Birkar, Cascini, Hacon and McKernan, Existence of minimal models for varieties of log general type, J. Amer. Math. Soc. 23 (2010), Theorem 1.2; Theorem 3.10 of spec 03). Let `π : X → U` be a projective morphism to a quasi-projective variety, and let `(X, Δ)` be a klt pair (the pair asks that `K + Δ` is `ℝ`-Cartier). Assume that `Δ` is big over `U` and `K + Δ` is pseudo-effective over `U`, or that `K + Δ` is big over `U`. Then:
> 1. `(X, Δ)` has a log terminal model over `U`;
> 2. if `K + Δ` is big over `U`, then `(X, Δ)` has a log canonical model over `U`;
> 3. if `K + Δ` is `ℚ`-Cartier, then `R(π, K + Δ) = ⊕ₘ π_* 𝒪_X(⌊m (K + Δ)⌋)` is a finitely generated `𝒪_U`-algebra.
>
> The models are those of BCHM Definition 3.6.6 (`HasLogTerminalModelOver`, `HasLcModelOver`). The base `U` is a normal variety here. This is no loss: `X` is normal, so `π` factors through the normalization of its image, which is finite over `U`, and each notion of the statement is the same over the normalization.
>
> The row of spec 06.2.2 also names the six statements `A_n` to `F_n` of the induction of BCHM (Theorems A to F of the source). They are the steps of the proof, not part of Theorem 1.2, and they are not stated here.

The Lean statement at mmp-lean commit 29d8c84:

```lean
def BCHM [IsAlgClosed k] [CharZero k] : Prop :=
  ∀ (X U : NormalVariety k) (π : X.toScheme ⟶ U.toScheme), π ≫ U.str = X.str →
    IsProjectiveHom π → IsQuasiProjective U → ∀ P : Pair X, IsKlt P →
    ((IsBigRel P.Δ π ∧ IsPseudoEffectiveOver P.KΔ π) ∨ IsBigRel P.KΔ π) →
      HasLogTerminalModelOver P π ∧ (IsBigRel P.KΔ π → HasLcModelOver P π) ∧
        (IsQCartierReal P.KΔ → IsRelFG P.KΔ π)
```

## Checklist for the person who compares

Compare the round trip with the docstring above and with the sources. Each item is a place where they could differ. Check each item, and write the answer next to it.

- [ ] Confirm with BCHM, J. Amer. Math. Soc. 23 (2010), Theorem 1.2, that the models are the ones of the statement, in particular the strict inequality for the log terminal model, and the number of the definition of the models (the docstring cites Definition 3.6.6, the round trip Definition 3.6.7).
- [ ] Caveat (1): confirm that bigness with the global `∼_ℝ` is the same as BCHM's `∼_{ℝ,U}` over a quasi-projective base, as the docstring of `IsBigRel` says.
- [ ] Confirm the reduction of the docstring from a quasi-projective base to a normal one, through the normalization of the image of `π`.
- [ ] Check the shared conventions of `README.md` for this statement.

## Sign-off

When each item is checked and the round trip means the intended statement, record F5 with your name and the date of the comparison:

```
mmp fidelity set -content . -comparer "NAME|YYYY-MM-DD" MinimalModel.BCHM F5=true
```
