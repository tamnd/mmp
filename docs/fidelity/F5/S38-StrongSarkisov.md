# F5 round trip of S38 `StrongSarkisov`

- Lean name: `MinimalModel.StrongSarkisov`, in `MinimalModel/Statements/Models.lean` of tamnd/mmp-lean. It is S38, the strong Sarkisov program in dimension `n`.
- Round trip: made on 2026-12-02 at mmp-lean commit 26f7b2e by a fresh model instance, which read only a copy of `MinimalModel/Statements/Models.lean`, `SarkisovDegree.lean`, `Sarkisov.lean`, `LinearSystems.lean`, `Basic.lean`, `BasicRelative.lean`, `Curves.lean`, `Cones.lean`, `GeneralizedPairs.lean` and `LcTrivial.lean` of `MinimalModel/Statements`, with every docstring and every comment removed.
- F5 in `records/fidelity.json`: no. A person must compare and sign, see `README.md`.

## The round trip

Lean reading: for each terminal `ℚ`-factorial Mori fibre space `N` (`Δ = 0`) of dimension `n` and each polarization `D' = m(φ^* A' - K_N)` with `m > 0`, `A'` very ample on the base and `D'` very ample: (a) for each terminal Mori fibre space `M` and each birational map `τ : M ⇢ N` that is not a square isomorphism, `τ` factors as `M ⇢ M' ⇢ N` where `M ⇢ M'` is an untwisting of `τ`; (b) there is no infinite sequence `M₀ ⇢ M₁ ⇢ ...`, with `M₀` terminal, in which each step is an untwisting of the current map to `N`. An untwisting is a Sarkisov link to a terminal `M'`, chosen by the threshold `μ` and the canonical threshold `c` of the transformed system `H`: when `c < 1/μ`, a link of type I or II that starts with a maximal extraction, crepant for `K + cH`; when `c ≥ 1/μ`, a link of type III or IV whose base contraction contracts the face cut out by `K + μ⁻¹H + r₀ L`, so `K + μ⁻¹H` is not nef. The links are those of Hacon and McKernan, chains of flops of a klt pair `(Z, Ξ)` with `K + Ξ ≡ 0` over the base. The Sarkisov degree `(μ, c, e)` and its order are defined but not used by the statement.

Literature: the round trip named Corti, Factoring birational maps of threefolds after Sarkisov, J. Algebraic Geom. 4 (1995), the program of untwistings driven by the Noether-Fano inequality, proved for `n ≤ 3` and open for `n ≥ 4`; Hacon and McKernan, The Sarkisov program, J. Algebraic Geom. 22 (2013), prove the factorization into links but not the termination of the algorithm. It did not name He.

Comparison: the category of terminal `ℚ`-factorial Mori fibre spaces, the polarization, `μ`, `c`, the crepant divisors, the case split at `c = 1/μ` and the termination as "no infinite chain of untwistings" agree. Caveats: (i) part (a) contains the conclusion of the Noether-Fano inequality: when `c ≥ 1/μ` and `K + μ⁻¹H` is nef, no untwisting exists, so the map must be a square isomorphism; this is right if the inequality gives an isomorphism and not only a square birational map. (ii) The degree does not decrease in the statement; only the termination is stated. (iii) The links are flop chains of Hacon and McKernan, not two-ray games; with relative Picard number two they should agree. (iv) In the case III or IV the divisor `L` is existential, so several faces may be chosen, which makes (a) easier and (b) stronger. (v) Only `Δ = 0`, over an algebraically closed field of characteristic zero.

Verdict: Faithful with caveats: the termination of the program of untwistings, without the degree, with the Noether-Fano step built into (a).

The round trip also listed definitions that it found suspicious, and said that none changes the meaning under the hypotheses of the statement: `sarkisovMu` uses `sInf`, which is `0` on the empty set, but `H` is big so the set is not empty; `canonicalThreshold` is `⊤` for a free system and `.toReal` is used only when `c < 1/μ`; `IsUntwistingFace` uses `sSup` over curves, which can only make a branch false; `crepantCount` uses `Set.ncard`, which is `0` on an infinite set, and the statement does not use it; `IsTerminal`, `IsCanonicalLinSys` and `IsCrepantLinSys` quantify over witnesses of `LogDiscrepancyIs`, which exist on `ℚ`-factorial varieties; `IsSquareIso` asks for an isomorphism, which bears on caveat (i). All are in `MinimalModel/Statements/SarkisovDegree.lean` or `Basic.lean`.

## The intended statement

The docstring at mmp-lean commit 26f7b2e. The model that wrote the round trip did not see it.

> S38, the strong Sarkisov program in dimension `n` (Y. He, On the strong Sarkisov program, J. Pure Appl. Algebra 230 (2026), arXiv:2311.08750, Conjecture 3.2). Let `f' : X' → S'` be a Mori fibre space with `ℚ`-factorial terminal singularities, of dimension `n`, and let `ℋ' = |m(-K_{X'} + f'^* A')|` be a very ample complete linear system, with `A'` very ample on `S'`. For each Mori fibre space `X → S` with `ℚ`-factorial terminal singularities and each birational map `Φ : X ⇢ X'`:
> * when `Φ` is not a square isomorphism, there is an untwisting of `Φ` with respect to `ℋ'`: the Sarkisov link `X ⇢ X₁` of He, Construction 3.1, that the numbers `μ` and `c` of the Sarkisov degree `(μ, c, e)` of `Φ` choose (`IsUntwisting`);
> * there is no infinite sequence of untwistings `X = X₀ ⇢ X₁ ⇢ X₂ ⇢ ...`, where each link `Xᵢ ⇢ Xᵢ₊₁` is an untwisting of the induced map `Xᵢ ⇢ X'`.
>
> So each sequence of untwistings ends at a square isomorphism, and `Φ` is the composition of the links of the sequence and the square isomorphism. He proves the conjecture in dimension `d` from the termination of certain flips (Theorem 1.8, also Theorem 3.3), and so in dimension at most four (Corollary 1.9, also Corollary 3.4). Han, Liu and Zhuang, arXiv:2509.01501 v1, Corollary 3.12, claim it in dimension five, from the termination of 4-fold flips with big boundary (their Corollary 3.2) and He's Corollary 3.5, and Hashizume, arXiv:2609.33679 v2, Corollary 1.7, claims it in all dimensions, from He's Theorem 1.8. The numbers of He are those of arXiv:2311.08750 v2. The claims of Han, Liu and Zhuang and of Hashizume are not refereed, so the statement is open.
>
> What the Lean form changes:
> * An informal form of the program asks for a chain of links along which the Sarkisov degree strictly decreases. He shows that the degree may stay the same along an untwisting, in the cases 2-(IIIb) and 2-(IVb) of the proof of Theorem 3.3. His augmented degree (Definition 4.2) decreases along each untwisting, strictly except in the case 2-(IVb) (Proposition 4.3 and 4.4). So this statement is He's conjecture: the existence of the untwistings, and the termination of each sequence of them. The degree enters through the choice of the untwisting.
> * He takes `m` sufficiently divisible. This statement takes each positive `m` for which `m(-K_{X'} + f'^* A')` is very ample (`IsSarkisovPolarization`).
> * The links are those of Hacon and McKernan (`Sarkisov.lean`), with a klt pair `Ξ` such that the 2-ray game is a sequence of `(K + Ξ)`-flops. He's links (Definition 2.15) are the 2-ray games of Construction 3.1. Each of these is of this form, as the top variety of the link is of Fano type over the bottom.
> * A birational map from `X` to `X'` is `τ : k(X') ≅ k(X)` over `k`, and the sequence of untwistings is a sequence of Mori fibre spaces `Ms i`, with the maps `τs i : k(X') ≅ k(Xᵢ)` and the links `σs i : k(Xᵢ₊₁) ≅ k(Xᵢ)`, with `τs i = σs i ∘ τs (i + 1)`.
> * `k` is algebraically closed of characteristic zero, where He works over `ℂ`.

The Lean statement at mmp-lean commit 26f7b2e:

```lean
def StrongSarkisov [IsAlgClosed k] [CharZero k] (n : ℕ) : Prop :=
  ∀ (N : MoriFibreSpace k) (D' : Divisor ℤ N.A.X), N.A.X.dim = n → IsTerminalMFS N →
    IsSarkisovPolarization N D' →
    (∀ (M : MoriFibreSpace k) (τ : FF N.A.X ≃ₐ[k] FF M.A.X), IsTerminalMFS M → ¬ IsSquareIso M N τ →
      ∃ (M' : MoriFibreSpace k) (σ : FF M'.A.X ≃ₐ[k] FF M.A.X) (τ' : FF N.A.X ≃ₐ[k] FF M'.A.X),
        τ = τ'.trans σ ∧ IsUntwisting N D' M M' τ σ) ∧
    ¬ ∃ (Ms : ℕ → MoriFibreSpace k) (τs : ∀ i, FF N.A.X ≃ₐ[k] FF (Ms i).A.X)
        (σs : ∀ i, FF (Ms (i + 1)).A.X ≃ₐ[k] FF (Ms i).A.X),
        IsTerminalMFS (Ms 0) ∧
          ∀ i, τs i = (τs (i + 1)).trans (σs i) ∧ IsUntwisting N D' (Ms i) (Ms (i + 1)) (τs i) (σs i)
```

## Checklist for the person who compares

Compare the round trip with the docstring above and with the sources. Each item is a place where they could differ. Check each item, and write the answer next to it.

- [ ] The round trip named Corti's program, while the docstring cites He, Conjecture 3.2, the strong Sarkisov program. Confirm that He's conjecture is the existence of the untwistings and the termination of each sequence of them, with the numbers of arXiv:2311.08750 v2.
- [ ] Caveat (i): part (a) asks for an untwisting of each map that is not a square isomorphism. Confirm, with Corti 1995 and He, Theorem 3.3, that when `c ≥ 1/μ` and `K + μ⁻¹H` is nef the map is a square isomorphism (the Noether-Fano inequality), so (a) is not false in that case.
- [ ] The degree `(μ, c, e)` is not required to decrease. The docstring says why: He shows that it may stay the same along an untwisting (cases 2-(IIIb) and 2-(IVb)). Confirm that this matches He's paper.
- [ ] He takes `m` sufficiently divisible, and the statement takes each `m > 0` for which `D'` is very ample. Confirm that the conjecture is not weaker or stronger for this reason in a way that matters.
- [ ] The links are the flop chains of Hacon and McKernan (`Sarkisov.lean`). Confirm that the links of He, Construction 3.1, are of this form.
- [ ] Caveat (iv): the divisor `L` of the case III or IV is existential. Confirm that He allows this choice.
- [ ] Check the cited sources: He, arXiv:2311.08750 v2, Conjecture 3.2, Theorem 1.8, Corollary 1.9; Han, Liu and Zhuang, arXiv:2509.01501 v1, Corollary 3.12; Hashizume, arXiv:2609.33679 v2, Corollary 1.7. The class is open because the last two claims are not refereed.
- [ ] Check the shared conventions of `README.md` for this statement.

## Sign-off

When each item is checked and the round trip means the intended statement, record F5 with your name and the date of the comparison:

```
mmp fidelity set -content . -comparer "NAME|YYYY-MM-DD" MinimalModel.StrongSarkisov F5=true
```
